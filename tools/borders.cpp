// borders EXTRACT.osm.pbf LEVEL > areas.tsv     (or .osm)
//
// The administrative areas of one admin_level in an OpenStreetMap extract, one a line: relation, ISO 3166-2 code, name,
// English name, and the geometry (WKB in hexadecimal). Tabs and line ends in names become spaces. An area whose border
// is not whole in the extract is left out and said on stderr.
#include <osmium/area/assembler.hpp>
#include <osmium/area/multipolygon_manager.hpp>
#include <osmium/geom/wkb.hpp>
#include <osmium/handler.hpp>
#include <osmium/index/id_set.hpp>
#include <osmium/index/map/sparse_mem_array.hpp>
#include <osmium/io/pbf_input.hpp>
#include <osmium/io/xml_input.hpp>
#include <osmium/visitor.hpp>
#include <cstdio>
#include <string>

using Ids = osmium::index::IdSetDense<osmium::unsigned_object_id_type>;

static std::string text(const osmium::TagList& t, const char* key) {
    std::string s = t.get_value_by_key(key, "");
    for (char& c : s) if (c == '\t' || c == '\n' || c == '\r') c = ' ';
    return s;
}

struct Members : osmium::handler::Handler {
    const char* level; Ids ways;
    explicit Members(const char* l) : level(l) {}
    void relation(const osmium::Relation& r) {
        if (!r.tags().has_tag("admin_level", level) || !r.tags().has_tag("boundary", "administrative")) return;
        for (const auto& m : r.members()) if (m.type() == osmium::item_type::way) ways.set(m.positive_ref());
    }
};

struct Nodes : osmium::handler::Handler {
    const Ids& ways; Ids nodes;
    explicit Nodes(const Ids& w) : ways(w) {}
    void way(const osmium::Way& w) {
        if (ways.get(w.positive_id())) for (const auto& n : w.nodes()) nodes.set(n.positive_ref());
    }
};

struct Places : osmium::handler::Handler {
    const Ids& ways; const Ids& nodes; bool sorted = false;
    osmium::index::map::SparseMemArray<osmium::unsigned_object_id_type, osmium::Location> index;
    Places(const Ids& w, const Ids& n) : ways(w), nodes(n) {}
    void node(const osmium::Node& n) { if (nodes.get(n.positive_id())) index.set(n.positive_id(), n.location()); }
    void way(osmium::Way& w) {
        if (!ways.get(w.positive_id())) return;
        if (!sorted) { index.sort(); sorted = true; }
        for (auto& n : w.nodes()) n.set_location(index.get_noexcept(n.positive_ref()));
    }
};

struct Print : osmium::handler::Handler {
    const char* level;
    osmium::geom::WKBFactory<> wkb{osmium::geom::wkb_type::wkb, osmium::geom::out_type::hex};
    explicit Print(const char* l) : level(l) {}
    void area(const osmium::Area& a) {
        if (!a.tags().has_tag("admin_level", level) || !a.tags().has_tag("boundary", "administrative")) return;
        const std::string name = text(a.tags(), "name");
        try {
            const std::string g = wkb.create_multipolygon(a);
            std::printf("%lld\t%s\t%s\t%s\t%s\n", static_cast<long long>(a.orig_id()), text(a.tags(), "ISO3166-2").c_str(), name.c_str(),
                        text(a.tags(), "name:en").c_str(), g.c_str());
        } catch (const std::exception& e) {
            std::fprintf(stderr, "%s: %s\n", name.c_str(), e.what());
        }
    }
};

int main(int argc, char** argv) {
    if (argc != 3) { std::fprintf(stderr, "borders EXTRACT.osm.pbf LEVEL\n"); return 2; }
    try {
        const osmium::io::File file{argv[1]};
        Members members{argv[2]};
        { osmium::io::Reader r{file, osmium::osm_entity_bits::relation}; osmium::apply(r, members); r.close(); }
        Nodes nodes{members.ways};
        { osmium::io::Reader r{file, osmium::osm_entity_bits::way}; osmium::apply(r, nodes); r.close(); }
        osmium::TagsFilter filter{false};
        filter.add_rule(true, "admin_level", argv[2]);
        osmium::area::MultipolygonManager<osmium::area::Assembler> areas{osmium::area::Assembler::config_type{}, filter};
        osmium::relations::read_relations(file, areas);
        Places places{members.ways, nodes.nodes};
        Print print{argv[2]};
        osmium::io::Reader r{file};
        osmium::apply(r, places, areas.handler([&print](osmium::memory::Buffer&& b) { osmium::apply(b, print); }));
        r.close();
        areas.for_each_incomplete_relation([](const osmium::relations::RelationHandle& h) {
            std::fprintf(stderr, "not whole in the extract: %s\n", h->tags().get_value_by_key("name", "?"));
        });
    } catch (const std::exception& e) { std::fprintf(stderr, "%s\n", e.what()); return 1; }
}
