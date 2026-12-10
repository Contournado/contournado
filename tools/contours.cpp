// contours <grid.rgb> <width> <height> <interval m> <tolerance px> <out.bin> <origin x> <origin y> <x0> <y0> <x1> <y1>
//
// Contour lines of one block of terrarium elevation tiles, by marching squares, cut exactly to the block.
//
// grid.rgb: the pixels of the tiles around the block, three bytes each, rows from the north; elevation in meters is
// red * 256 + green + blue / 256 - 32768. Black pixels are places without data; no line runs through them. The grid
// is smoothed a little first (two passes of a 3x3 binomial filter), contour lines are traced at every multiple of
// the interval, joined, cut to the rectangle x0..x1, y0..y1 (grid pixels, the block itself; the grid reaches past
// it so the smoothing near the block's edge is the same whichever block is made), and only then thinned
// (Douglas-Peucker) to the tolerance, keeping the points where a line leaves the block.
//
// Neighbouring blocks therefore end their lines at the very same points: everything that decides a point on the
// shared edge (the smoothed pixels, the crossing of the segment, computed from its ends in a fixed order and in
// world pixels) is the same in both.
//
// Output, little endian, per line: int32 step (elevation = step * interval), uint32 count, then count pairs of
// float64 x y in world pixels (grid pixel + origin).
//
// Derived from maps/vector/contours.cpp of JinxMesh (same author). No dependencies: g++ -O2 -std=c++17
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <unordered_map>
#include <vector>

struct P {
    double x, y;
};

static void thin(const std::vector<P> &in, size_t a, size_t b, double tolerance, std::vector<char> &keep)
{
    std::vector<std::pair<size_t, size_t>> todo{{a, b}};
    while (!todo.empty()) {
        auto [from, to] = todo.back();
        todo.pop_back();
        if (to <= from + 1)
            continue;
        const double dx = in[to].x - in[from].x, dy = in[to].y - in[from].y;
        const double length = std::sqrt(dx * dx + dy * dy);
        double worst = 0;
        size_t at = from;
        for (size_t i = from + 1; i < to; i++) {
            const double ex = in[i].x - in[from].x, ey = in[i].y - in[from].y;
            const double d = length > 0 ? std::fabs(ex * dy - ey * dx) / length : std::sqrt(ex * ex + ey * ey);
            if (d > worst) {
                worst = d;
                at = i;
            }
        }
        if (worst > tolerance) {
            keep[at] = 1;
            todo.push_back({from, at});
            todo.push_back({at, to});
        }
    }
}

// the point where segment p-q crosses the vertical line x = c (or horizontal y = c), from its ends in a fixed order
static P crossX(P p, P q, double c)
{
    if (q.x < p.x || (q.x == p.x && q.y < p.y))
        std::swap(p, q);
    return P{c, p.y + (c - p.x) * (q.y - p.y) / (q.x - p.x)};
}
static P crossY(P p, P q, double c)
{
    if (q.y < p.y || (q.y == p.y && q.x < p.x))
        std::swap(p, q);
    return P{p.x + (c - p.y) * (q.x - p.x) / (q.y - p.y), c};
}

// cut a line to the rectangle, one side at a time (a line can leave and come back: several pieces)
static std::vector<std::vector<P>> cut(const std::vector<std::vector<P>> &lines, int side, double c)
{
    auto inside = [&](const P &p) {
        switch (side) {
        case 0: return p.x >= c;
        case 1: return p.x < c;
        case 2: return p.y >= c;
        default: return p.y < c;
        }
    };
    auto cross = [&](const P &p, const P &q) { return side < 2 ? crossX(p, q, c) : crossY(p, q, c); };
    std::vector<std::vector<P>> out;
    for (const auto &line : lines) {
        std::vector<P> piece;
        for (size_t i = 0; i < line.size(); i++) {
            const bool in = inside(line[i]);
            if (i > 0 && in != inside(line[i - 1])) {
                piece.push_back(cross(line[i - 1], line[i]));
                if (!in) {
                    if (piece.size() >= 2)
                        out.push_back(piece);
                    piece.clear();
                }
            }
            if (in)
                piece.push_back(line[i]);
        }
        if (piece.size() >= 2)
            out.push_back(piece);
    }
    return out;
}

int main(int argc, char **argv)
{
    if (argc < 13) {
        fprintf(stderr, "usage: contours grid.rgb width height interval tolerance out.bin ox oy x0 y0 x1 y1\n");
        return 2;
    }
    const int W = atoi(argv[2]), H = atoi(argv[3]);
    const double interval = atof(argv[4]);
    const double tolerance = atof(argv[5]);
    const double ox = atof(argv[7]), oy = atof(argv[8]);
    const double cx0 = atof(argv[9]) + ox, cy0 = atof(argv[10]) + oy, cx1 = atof(argv[11]) + ox, cy1 = atof(argv[12]) + oy;
    std::vector<float> raw((size_t)W * H), g((size_t)W * H);
    FILE *f = fopen(argv[1], "rb");
    std::vector<uint8_t> row((size_t)W * 3);
    for (int y = 0; y < H; y++) {
        if (!f || fread(row.data(), 1, row.size(), f) != row.size()) {
            fprintf(stderr, "cannot read the grid\n");
            return 1;
        }
        for (int x = 0; x < W; x++) {
            const uint8_t *p = &row[(size_t)x * 3];
            const float v = p[0] * 256.0f + p[1] + p[2] / 256.0f - 32768.0f;
            // no data where the tile is black, or where the value cannot be ground: below the lowest land (the Dead
            // Sea shore is -430 m) or above the highest (Everest is 8,849 m). Such spikes are faults in a source, and
            // one of them would otherwise ring itself with thousands of lines.
            raw[(size_t)y * W + x] = (p[0] | p[1] | p[2]) && v > -500.0f && v < 9000.0f ? v : NAN;
        }
    }
    fclose(f);
    for (int pass = 0; pass < 2; pass++) {
        for (int y = 0; y < H; y++)
            for (int x = 0; x < W; x++) {
                double sum = 0, weight = 0;
                for (int dy = -1; dy <= 1; dy++)
                    for (int dx = -1; dx <= 1; dx++) {
                        const int xx = x + dx, yy = y + dy;
                        if (xx < 0 || yy < 0 || xx >= W || yy >= H)
                            continue;
                        const float v = raw[(size_t)yy * W + xx];
                        if (std::isnan(v))
                            continue;
                        const double w = (dx ? 1 : 2) * (dy ? 1 : 2);
                        sum += w * v;
                        weight += w;
                    }
                g[(size_t)y * W + x] = std::isnan(raw[(size_t)y * W + x]) || weight == 0 ? NAN : (float)(sum / weight);
            }
        raw = g;
    }
    float low = 1e9f, high = -1e9f;
    for (float v : g) {
        if (std::isnan(v))
            continue;
        low = std::fmin(low, v);
        high = std::fmax(high, v);
    }
    if (low > high)
        return 0;
    FILE *out = fopen(argv[6], "wb");
    if (!out)
        return 1;
    size_t lines = 0, kept = 0;
    for (long step = (long)std::ceil(low / interval); step * interval <= high; step++) {
        if (step == 0)
            continue; // sea level: the coast, which the base map draws
        const float level = (float)(step * interval) + 1e-4f;
        std::unordered_map<uint64_t, std::vector<uint64_t>> links;
        auto edgeH = [&](int x, int y) { return ((uint64_t)y * W + x) * 2; };
        auto edgeV = [&](int x, int y) { return ((uint64_t)y * W + x) * 2 + 1; };
        for (int y = 0; y + 1 < H; y++)
            for (int x = 0; x + 1 < W; x++) {
                const float a = g[(size_t)y * W + x], b = g[(size_t)y * W + x + 1], c = g[(size_t)(y + 1) * W + x + 1],
                            d = g[(size_t)(y + 1) * W + x];
                if (std::isnan(a + b + c + d))
                    continue;
                const int code = (a > level) | (b > level) << 1 | (c > level) << 2 | (d > level) << 3;
                if (code == 0 || code == 15)
                    continue;
                const uint64_t top = edgeH(x, y), right = edgeV(x + 1, y), bottom = edgeH(x, y + 1), left = edgeV(x, y);
                auto join = [&](uint64_t p, uint64_t q) {
                    links[p].push_back(q);
                    links[q].push_back(p);
                };
                switch (code) {
                case 1: case 14: join(left, top); break;
                case 2: case 13: join(top, right); break;
                case 3: case 12: join(left, right); break;
                case 4: case 11: join(right, bottom); break;
                case 6: case 9: join(top, bottom); break;
                case 7: case 8: join(left, bottom); break;
                case 5:
                case 10: {
                    const bool mid = (a + b + c + d) / 4 > level;
                    if ((code == 5) == mid) {
                        join(left, bottom);
                        join(top, right);
                    } else {
                        join(left, top);
                        join(right, bottom);
                    }
                    break;
                }
                }
            }
        // a point in world pixels: the grid's whole pixel plus the crossing within the cell, in double
        auto where = [&](uint64_t e) {
            const uint64_t cell = e / 2;
            const int x = (int)(cell % W), y = (int)(cell / W);
            const float v0 = g[(size_t)y * W + x];
            if (e & 1) {
                const float v1 = g[(size_t)(y + 1) * W + x];
                return P{ox + x, oy + y + (double)((level - v0) / (v1 - v0))};
            }
            const float v1 = g[(size_t)y * W + x + 1];
            return P{ox + x + (double)((level - v0) / (v1 - v0)), oy + y};
        };
        std::unordered_map<uint64_t, char> used;
        auto walk = [&](uint64_t start, std::vector<P> &line) {
            uint64_t at = start, before = UINT64_MAX;
            for (;;) {
                used[at] = 1;
                line.push_back(where(at));
                uint64_t next = UINT64_MAX;
                for (uint64_t n : links[at])
                    if (n != before && !used.count(n)) {
                        next = n;
                        break;
                    }
                if (next == UINT64_MAX) {
                    for (uint64_t n : links[at])
                        if (n == start && n != before && line.size() > 2) {
                            line.push_back(where(start));
                            break;
                        }
                    return;
                }
                before = at;
                at = next;
            }
        };
        auto emit = [&](std::vector<P> &line) {
            // a speck: a closed line a few pixels around (decided on the whole line, the same in every block)
            if (line.size() < 12 && line.front().x == line.back().x && line.front().y == line.back().y)
                return;
            std::vector<std::vector<P>> pieces{line};
            pieces = cut(pieces, 0, cx0);
            pieces = cut(pieces, 1, cx1);
            pieces = cut(pieces, 2, cy0);
            pieces = cut(pieces, 3, cy1);
            const int32_t s = (int32_t)step;
            for (auto &piece : pieces) {
                std::vector<char> keep(piece.size(), 0);
                keep.front() = keep.back() = 1;
                thin(piece, 0, piece.size() - 1, tolerance, keep);
                std::vector<P> thinned;
                for (size_t i = 0; i < piece.size(); i++)
                    if (keep[i])
                        thinned.push_back(piece[i]);
                const uint32_t count = (uint32_t)thinned.size();
                fwrite(&s, 4, 1, out);
                fwrite(&count, 4, 1, out);
                fwrite(thinned.data(), 16, count, out);
                lines++;
                kept += count;
            }
        };
        for (auto &[e, to] : links)
            if (to.size() == 1 && !used.count(e)) {
                std::vector<P> line;
                walk(e, line);
                emit(line);
            }
        for (auto &[e, to] : links)
            if (!used.count(e)) {
                std::vector<P> line;
                walk(e, line);
                emit(line);
            }
    }
    fclose(out);
    fprintf(stderr, "elevation %.0f to %.0f m, %zu pieces, %zu points\n", low, high, lines, kept);
    return 0;
}
