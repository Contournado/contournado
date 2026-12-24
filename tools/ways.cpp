// ways EXTRACT.osm.pbf GRID.bin > lengths.json
//
// Adds up the length of the roads, trails, tracks, streams, and railways of an OpenStreetMap extract by district, and
// lists its named peaks. GRID.bin says which district a place is in: "x0 y0 step width height\n" as text, then
// width * height little-endian uint16, rows from the south, 0 for no district. Each segment counts for the district
// its middle is in.
//
//   roads    motorways to residential streets and their ramps; a one-way half of a divided highway counts half, so
//            that a divided highway counts once
//   trails   paths, footpaths, bridleways, cycleways, and steps; not sidewalks, crossings, or private ones
//   tracks   farm, forest, and other land roads
#include <osmium/geom/haversine.hpp>
#include <osmium/handler.hpp>
#include <osmium/handler/node_locations_for_ways.hpp>
#include <osmium/index/id_set.hpp>
#include <osmium/index/map/sparse_mem_array.hpp>
#include <osmium/io/pbf_input.hpp>
#include <osmium/visitor.hpp>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <map>
#include <string>
#include <vector>

enum Kind { NONE, ROAD, TRAIL, TRACK, STREAM, RAIL, KINDS };
static const char* const NAMES[] = {"", "roads", "trails", "tracks", "streams", "rail"};

static bool in(const char* v, std::initializer_list<const char*> l) {
    for (const char* x : l) if (!std::strcmp(v, x)) return true;
    return false;
}

static Kind kind(const osmium::TagList& t, double& weight) {
    weight = 1;
    if (t.has_tag("area", "yes")) return NONE;
    if (const char* h = t["highway"]) {
        if (in(h, {"motorway", "trunk", "primary", "secondary", "motorway_link", "trunk_link", "primary_link", "secondary_link", "tertiary_link",
                   "tertiary", "unclassified", "residential", "living_street", "road"})) {
            const char* one = t["oneway"];
            const bool oneway = one ? in(one, {"yes", "1", "-1", "true"}) : !std::strcmp(h, "motorway");
            if (oneway && in(h, {"motorway", "trunk", "primary", "secondary"})) weight = 0.5;
            return ROAD;
        }
        if (!std::strcmp(h, "track")) return TRACK;
        if (in(h, {"path", "footway", "bridleway", "cycleway", "steps"})) {
            const char* a = t["access"];
            const char* f = t["foot"];
            if (a && in(a, {"no", "private"}) && !(f && in(f, {"yes", "designated", "permissive"}))) return NONE;
            for (const char* k : {"footway", "cycleway", "path"})
                if (const char* v = t[k]) if (in(v, {"sidewalk", "crossing", "traffic_island", "link", "access_aisle"})) return NONE;
            if (const char* v = t["is_sidepath"]) if (!std::strcmp(v, "yes")) return NONE;
            if (t.has_key("indoor")) return NONE;
            return TRAIL;
        }
        return NONE;
    }
    if (const char* w = t["waterway"]) return in(w, {"river", "stream", "canal"}) && !t.has_key("tunnel") ? STREAM : NONE;
    if (const char* r = t["railway"]) return in(r, {"rail", "narrow_gauge", "light_rail", "subway"}) && !t.has_key("service") ? RAIL : NONE;
    return NONE;
}

struct Grid {
    double x0, y0, step;
    long w, h;
    std::vector<uint16_t> cell;
    explicit Grid(const char* path) {
        std::ifstream f(path, std::ios::binary);
        std::string line;
        std::getline(f, line);
        if (std::sscanf(line.c_str(), "%lf %lf %lf %ld %ld", &x0, &y0, &step, &w, &h) != 5) throw std::runtime_error("bad grid");
        cell.resize(size_t(w) * h);
        f.read(reinterpret_cast<char*>(cell.data()), std::streamsize(cell.size() * 2));
        if (!f) throw std::runtime_error("short grid");
    }
    uint16_t at(double x, double y) const {
        const long i = long((x - x0) / step), j = long((y - y0) / step);
        return x < x0 || y < y0 || i >= w || j >= h ? 0 : cell[size_t(j) * w + i];
    }
};

struct Needed : osmium::handler::Handler {
    osmium::index::IdSetDense<osmium::unsigned_object_id_type> nodes;
    void way(const osmium::Way& w) {
        double weight;
        if (kind(w.tags(), weight) != NONE)
            for (const auto& n : w.nodes()) nodes.set(n.positive_ref());
    }
};

using Index = osmium::index::map::SparseMemArray<osmium::unsigned_object_id_type, osmium::Location>;

static void json_string(const char* s) {
    std::putchar('"');
    for (; *s; ++s) {
        if (*s == '"' || *s == '\\') std::printf("\\%c", *s);
        else if (static_cast<unsigned char>(*s) < 32) std::putchar(' ');
        else std::putchar(*s);
    }
    std::putchar('"');
}

struct Add : osmium::handler::Handler {
    const Grid& grid;
    const Needed& needed;
    Index index;
    bool sorted = false, first = true;
    std::map<uint16_t, std::vector<double>> sum;
    Add(const Grid& g, const Needed& n) : grid(g), needed(n) {}
    void node(const osmium::Node& n) {
        if (!n.location().valid()) return;
        if (needed.nodes.get(n.positive_id())) index.set(n.positive_id(), n.location());
        if (n.tags().empty()) return;
        if (n.tags().has_tag("natural", "peak") || n.tags().has_tag("natural", "volcano")) {
            const char* name = n.tags()["name:en"];
            if (!name) name = n.tags()["int_name"];
            if (!name) name = n.tags()["name"];
            const uint16_t d = grid.at(n.location().lon(), n.location().lat());
            if (!name || !d) return;
            std::printf("%s\n[%u,%.6f,%.6f,", first ? "" : ",", d, n.location().lon(), n.location().lat());
            json_string(name);
            std::putchar(',');
            json_string(n.tags().get_value_by_key("ele", ""));
            std::putchar(']');
            first = false;
        }
    }
    void way(const osmium::Way& w) {
        double weight;
        const Kind k = kind(w.tags(), weight);
        if (k == NONE) return;
        if (!sorted) { index.sort(); sorted = true; }
        osmium::Location last;
        for (const auto& n : w.nodes()) {
            const osmium::Location here = index.get_noexcept(n.positive_ref());
            if (here.valid() && last.valid()) {
                const uint16_t d = grid.at((here.lon() + last.lon()) / 2, (here.lat() + last.lat()) / 2);
                if (d) {
                    auto& s = sum[d];
                    if (s.empty()) s.resize(KINDS);
                    s[k] += weight * osmium::geom::haversine::distance(osmium::geom::Coordinates{last}, osmium::geom::Coordinates{here});
                }
            }
            last = here;
        }
    }
};

int main(int argc, char** argv) try {
    if (argc != 3) { std::fprintf(stderr, "usage: ways EXTRACT.osm.pbf GRID.bin\n"); return 2; }
    const Grid grid(argv[2]);
    const osmium::io::File file(argv[1]);
    Needed needed;
    { osmium::io::Reader r(file, osmium::osm_entity_bits::way); osmium::apply(r, needed); r.close(); }
    std::printf("{\"peaks\":[");
    Add add(grid, needed);
    { osmium::io::Reader r(file, osmium::osm_entity_bits::node | osmium::osm_entity_bits::way); osmium::apply(r, add); r.close(); }
    std::printf("],\n\"meters\":{");
    bool first = true;
    for (const auto& [d, s] : add.sum) {
        std::printf("%s\"%u\":{", first ? "" : ",", d);
        for (int k = 1; k < KINDS; ++k) std::printf("%s\"%s\":%.0f", k > 1 ? "," : "", NAMES[k], s[k]);
        std::printf("}");
        first = false;
    }
    std::printf("}}\n");
    return 0;
} catch (const std::exception& e) {
    std::fprintf(stderr, "ways: %s\n", e.what());
    return 1;
}
