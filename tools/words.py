"""The languages of the website. The English of every page is its only source: sentences in tools/site.py go through T(),
the hand-written pages (site/index.html, about, examples) are taken apart into their paragraphs, and the longer texts of
the districts are in text/en/<cc>.txt.

A language is a file text/<language>.json, for example text/fr.json:

    {"_name": "Français", "_number": ["\\u202f", ","], "sentences": {"English": "French", ...}, "names": {"Germany": "Allemagne", ...}}

and, when they are written, text/fr/us.txt and so on. `python3 tools/site.py --strings fr` makes that file, or brings it up
to date: every English sentence the pages use, with "" where there is no translation yet, and those no page uses anymore
taken out. A sentence without a translation is shown in English. With "_ready": true the pages of the language are made at
contournado.com/fr/..., and every page gets the links between its languages and the picker (site/lang.js), which keeps the
reader's choice. Words in braces are filled in and stay as they are.

A regional version, such as text/es-es.json for Spain beside text/es.json, has "_base": "es" and only what is different there;
everything else, also in text/es-es/us.txt, comes from its base.
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = os.path.join(ROOT, "text")
BASE = "https://contournado.com"
RTL = ("ar", "fa", "he", "ur")
LOCALES = {"en": "en_US", "es": "es_LA", "es-es": "es_ES", "fr": "fr_FR", "fr-ca": "fr_CA", "pt": "pt_BR", "pt-pt": "pt_PT", "zh-hans": "zh_CN", "zh-hant": "zh_TW",
           "hi": "hi_IN", "bn": "bn_IN", "ur": "ur_PK", "ar": "ar_AR", "ru": "ru_RU", "id": "id_ID"}
MACHINE = ('This page was translated by machine and may have mistakes. If you find one, please tell us at '
           '<a href="mailto:incognati@incognati.com">incognati@incognati.com</a>. If you want to help improve the language quality please '
           'let us know and we can collaborate. We do not have native speakers of most languages on the team.')

# the same without the address, for a page whose footer says so (class="noaddress")
MACHINE_PLAIN = MACHINE.replace(' at <a href="mailto:incognati@incognati.com">incognati@incognati.com</a>', '')

lang = "en"             # the language being made
said = {}               # every English sentence asked for: {"sentences": {...}, "names": {...}}
_books = {"en": {}}


def book(code=None):
    code = code or lang
    if code not in _books:
        with open(os.path.join(TEXT, code + ".json"), encoding="utf-8") as fh:
            _books[code] = json.load(fh)
    return _books[code]


def look(part, text):
    """The translation of a sentence or a name, from the language or the one it is a version of; the English without one."""
    b = book()
    while True:
        found = b.get(part, {}).get(text)
        if found or not b.get("_base"):
            return found or text
        b = book(b["_base"])


def languages():
    """English, and the languages whose file says they are ready."""
    more = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(TEXT, "*.json")))
    return ["en"] + [x for x in more if x != "en" and book(x).get("_ready")]


def T(sentence, **fill):
    """The sentence in the language being made, with what is in braces filled in. What follows " // " is a note to
    the translator, for a word that has two meanings: "Area // how large it is"."""
    said.setdefault("sentences", {})[sentence] = 1
    out = look("sentences", sentence).split(" // ")[0]
    return re.sub(r"\{(\w+)\}", lambda m: str(fill[m[1]]) if m[1] in fill else m[0], out) if fill else out


def N(name):
    """The name of a country or a district."""
    for sentence, part in (("{name}, part {n}", r"(?P<name>.+), part (?P<n>\d+)"), ("Other parts of {name}", r"Other parts of (?P<name>.+)")):
        m = re.fullmatch(part, name)
        if m:
            return T(sentence, **{**m.groupdict(), "name": N(m["name"])})
    said.setdefault("names", {})[name] = 1
    return look("names", name)


def number(text):
    """A number written the English way, in the way of the language."""
    thousands, point = book().get("_number", [",", "."])
    return text if thousands == "," else text.translate({ord(","): thousands, ord("."): point})


def join(items):
    if len(items) < 2:
        return "".join(items)
    if len(items) == 2:
        return T("{a} and {b}", a=items[0], b=items[1])
    return T("{a}, and {b}", a=T("{a}, {b}", a="{a}", b="{b}").replace("{a}", "").replace("{b}", "").join(items[:-1]), b=items[-1])


_entries = {}


def entry(code):
    """What text/<language>/<cc>.txt says about a country or a district: {"lead", "live", "peaks", "when", "body": [...]}, or {}."""
    return _entry(lang, code) or (_entry(book()["_base"], code) if book().get("_base") else {})


def _entry(of, code):
    path = os.path.join(TEXT, of, code.split("-")[0] + ".txt")
    if path not in _entries:
        out, now = {}, None
        if os.path.exists(path):
            for l in open(path, encoding="utf-8"):
                l = l.strip()
                if l.startswith("@"):
                    now = out.setdefault(l[1:], {"body": []})
                elif l and not l.startswith("#") and now is not None:
                    k = re.match(r"(lead|live|peaks|when): (.*)", l)
                    if k:
                        now[k[1]] = k[2]
                    else:
                        now["body"].append(l)
        _entries[path] = out
    return _entries[path].get(code, {})


# ---------- whole pages ----------

def address(path, code):
    """/country/us/ in English, /fr/country/us/ in French."""
    return path if code == "en" else "/" + code + path


def finish(page, path, codes, mine=None):
    """What a page needs to be one of several languages: its language, its own address, the links to the others, and the picker.
    path: its English address; codes: the languages it exists in; mine: the English addresses that exist in this language."""
    page = re.sub(r"\n?<!-- languages -->.*?<!-- /languages -->", "", page, flags=re.S)
    links = "".join('<link rel="alternate" hreflang="%s" href="%s%s">\n' % (c, BASE, address(path, c)) for c in codes)
    if len(codes) > 1:
        links += '<link rel="alternate" hreflang="x-default" href="%s%s">\n' % (BASE, path)
    page = page.replace("</head>", '<!-- languages -->\n%s<script src="/lang.js"></script>\n<!-- /languages -->\n</head>' % links, 1).replace("\n\n<!-- languages -->", "\n<!-- languages -->")
    if lang == "en":
        return page
    page = page.replace("</footer>", '<p class="machine">%s</p></footer>' % T(MACHINE_PLAIN if '<footer class="noaddress">' in page else MACHINE), 1)
    page = re.sub(r'<html lang="en" data-units="us"', '<html lang="en" data-units="metric"', page, count=1)      # feet first only in English
    page = re.sub(r'<html lang="en"', '<html lang="%s"%s' % (lang, ' dir="rtl"' if lang.split("-")[0] in RTL else ""), page, count=1)
    here = BASE + address(path, lang)
    page = page.replace('<link rel="canonical" href="%s%s">' % (BASE, path), '<link rel="canonical" href="%s">' % here)
    page = page.replace('<meta property="og:url" content="%s%s">' % (BASE, path), '<meta property="og:url" content="%s">' % here)
    page = page.replace('content="en_US"', 'content="%s"' % LOCALES.get(lang, lang)).replace('"inLanguage":"en-US"', '"inLanguage":"%s"' % lang)
    page = page.replace('"url":"%s%s"' % (BASE, path), '"url":"%s"' % here)
    if path.startswith("/examples/"):                # the examples' scripts find their data beside the English page
        page = re.sub(r"(['\"`])data/", r"\1/examples/data/", page)

    def go(m):                                       # a link to a page that exists in this language stays in it
        to, rest = re.match(r"([^#?]*)(.*)", m[2], re.S).groups()
        full = to if to.startswith("/") else os.path.normpath(os.path.join(path if path.endswith("/") else os.path.dirname(path), to)) + ("/" if to.endswith("/") else "")
        full = re.sub(r"^//+", "/", full)
        return '%s="%s%s"' % (m[1], address(full, lang) if to and full in (mine or ()) else full if to else "", rest)
    return re.sub(r'\b(href|src)="((?![a-z]+:|//|#)[^"]*)"', go, page)


BLOCK = r"<(title|h[1-4]|p|li|dt|dd|td|th|summary|figcaption|caption|button|option|label)\b([^>]*)>(.*?)</\1>"
LEAVE = r"<(script|style|pre|svg)\b.*?</\1>|<!-- (countries|map|languages) -->.*?<!-- /\2 -->"


def translated(page):
    """A hand-written page in the language being made: each paragraph, heading, list entry, cell, and label by itself."""
    kept = []

    def keep(m):
        kept.append(m[0])
        return "\0%d\0" % (len(kept) - 1)
    page = re.sub(LEAVE, keep, page, flags=re.S)

    def block(m):
        inner = m[3]
        if re.search(BLOCK, inner, re.S):            # a list entry with paragraphs in it
            return "<%s%s>%s</%s>" % (m[1], m[2], re.sub(BLOCK, block, inner, flags=re.S), m[1])
        text = re.sub(r"\s+", " ", inner).strip()
        return m[0] if not re.search(r"[^\W\d_]{2}", re.sub(r"<[^>]*>|\0\d+\0", "", text)) else "<%s%s>%s</%s>" % (m[1], m[2], T(text), m[1])
    page = re.sub(BLOCK, block, page, flags=re.S)
    page = re.sub(r'(<a class="btn[^>]*>)([^<]+)(</a>)', lambda m: m[1] + T(m[2]) + m[3], page)       # the buttons that stand by themselves
    page = re.sub(r'(<meta (?:name|property)="(?:description|og:description|og:title|og:image:alt|twitter:title|twitter:description|twitter:image:alt)" content=")([^"]*)(")',
                  lambda m: m[1] + html.escape(T(html.unescape(m[2]))) + m[3], page)
    page = re.sub(r'( (?:aria-label|placeholder|alt|title)=")([^"]+)(")', lambda m: m[1] + html.escape(T(html.unescape(m[2]))) + m[3], page)
    return re.sub(r"\0(\d+)\0", lambda m: kept[int(m[1])], page)


def write(code):
    """text/<code>.json with every sentence and name asked for since the start."""
    path = os.path.join(TEXT, code + ".json")
    T(MACHINE)
    T(MACHINE_PLAIN)
    b = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"_name": code, "_number": [",", "."], "_ready": False}
    for part in ("sentences", "names"):
        had = b.get(part, {})
        b[part] = {k: had.get(k, "") for k in sorted(said.get(part, {})) if had.get(k) or not b.get("_base")}
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(b, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    return {part: (sum(1 for v in b[part].values() if v), len(b[part])) for part in ("sentences", "names")}
