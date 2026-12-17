#!/usr/bin/env python3
"""Build the Collex documentation site.

Reads the Markdown in docs/ and site/src/pages/, renders it with the shared
template and writes static files to site/dist/.

Usage:  python3 site/build.py
Env:    SITE_URL  public site URL (default https://sc-collex.github.io/Collex-Bot)
"""
import html, json, os, posixpath, re, shutil, sys
from datetime import date
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DIST = SITE / "dist"
SITE_URL = os.environ.get("SITE_URL", "https://sc-collex.github.io/Collex-Bot").rstrip("/")
BASE = "/" + SITE_URL.split("//", 1)[1].split("/", 1)[1] if SITE_URL.count("/") > 2 else ""
REPO = "https://github.com/SC-Collex/Collex-Bot"
INVITE = "https://discord.com/oauth2/authorize?client_id=1504883703694758080&scope=bot&permissions=52288"
SUPPORT = "https://discord.gg/RFNVxd6TzD"
TODAY = date.today().isoformat()
NAME = "Collex"

# Source Markdown file (relative to repo root) -> URL path
DOC_PAGES = {
    "docs/COMMANDS.md": "commands",
    "docs/FAQ.md": "faq",
    "docs/FORMATS.md": "formats",
    "docs/GLOSSARY.md": "glossary",
    "docs/SUPPORT.md": "support",
    "docs/PRIVACY.md": "privacy",
    "docs/TERMS.md": "terms",
    "docs/CHANGELOG.md": "changelog",
    "docs/GUIDES/README.md": "guides",
}
for p in sorted((ROOT / "docs" / "GUIDES").glob("*.md")):
    if p.name != "README.md":
        DOC_PAGES[f"docs/GUIDES/{p.name}"] = f"guides/{p.stem}"

META = {  # slug -> (title, description)
    "commands": ("Collex Commands: Full Command Reference", "Every Collex command with aliases, usage and examples: asset search, 3D model conversion, texture tools, SC scene export and faceraw."),
    "faq": ("Collex FAQ: Brawl Stars Modding Bot Questions", "Answers to common questions about Collex, the Discord bot for Brawl Stars and Clash Royale modding: setup, 3D models, textures, SC files and troubleshooting."),
    "formats": ("Supported File Formats: GLB, FBX, SC, SCTX and More", "File formats Collex can convert or process: GLB, FBX, OBJ, STL, DAE, BLEND, SCW, SC, SCTX, KTX, PVR, PNG and CSV."),
    "glossary": ("Supercell Modding Glossary", "Plain-language definitions of Supercell modding terms such as faceraw, export name, fingerprint, SC, SCTX, UV and geo."),
    "support": ("Collex Support and Troubleshooting", "Fix common Collex problems, report a bug or request a feature, and join the official support server."),
    "privacy": ("Collex Privacy Policy", "Privacy Policy for the Collex Discord bot. Free service with no accounts. It does not track users or servers, keeps no personal data and sells nothing."),
    "terms": ("Collex Terms of Service", "Terms of Service for the Collex Discord bot: free to use, no accounts, acceptable use and disclaimers."),
    "changelog": ("Collex Changelog", "Notable changes to the Collex Discord bot and its documentation."),
}
META["guides"] = ("Collex Guides: Step-by-Step Tutorials", "Step-by-step Collex tutorials: basic usage, finding assets, converting and fixing 3D models and extracting CN faceraws.")

SIDE = [
    ("Start", [("Home", ""), ("Quick start", "guides/basic-usage")]),
    ("Reference", [("commands", "commands"), ("faq", "faq"), ("formats", "formats"), ("glossary", "glossary")]),
    ("Guides", [("find-and-download", "guides/find-and-download-assets"), ("3d-models", "guides/convert-and-fix-3d-models"), ("cn-faceraw", "guides/cn-faceraw")]),
    ("Popular", [("brawl-stars-modding-bot", "brawl-stars-modding-bot"), ("brawl-stars-3d-models", "brawl-stars-3d-models"), ("glb-to-fbx", "convert-glb-to-fbx"), ("sc-to-png", "convert-sc-to-png")]),
    ("Info", [("support", "support"), ("privacy", "privacy"), ("terms", "terms"), ("changelog", "changelog")]),
]

NAV = [("Commands", "/commands/"), ("Guides", "/guides/"), ("FAQ", "/faq/"), ("Formats", "/formats/"), ("Support", "/support/")]

# ---------------------------------------------------------------- commands data
CONV = [("glb", "fbx"), ("glb", "obj"), ("glb", "stl"), ("glb", "dae"), ("glb", "blend"),
        ("fbx", "blend"), ("obj", "blend"), ("stl", "blend"), ("dae", "blend"), ("fbx", "dae"),
        ("scw", "dae")]


def command_data():
    c = []
    def add(cat, name, aliases, summary, usage=None):
        c.append({"name": name, "aliases": aliases, "category": cat, "summary": summary, "usage": usage or f"!{name}"})
    S = "Search and download"
    add(S, "find", ["f", "search"], "Search game files by keyword, version or region.", "!find shelly geo")
    add(S, "send", ["s", "d", "download"], "Download files by name or by result number.", "!send 1 2 3")
    add(S, "tex", ["texture"], "Get a game texture, or apply it to a face image.", "!tex colette")
    add("Version comparison", "compare", ["diff", "comp"], "Compare two game versions, optionally filtered.", "!compare v67 v68")
    add("Version comparison", "scdiff", ["scdi"], "Compare the exports of two SC files.", "!scdiff v69 v70 characters.sc")
    M = "3D model tools"
    add(M, "fixglb", ["f2g", "glb2glb", "glbfix", "girlfriend", "gf"], "Fix a flat or broken GLB into a proper 3D model.")
    add(M, "glb2sc", ["glb2flat", "g2sc"], "Flatten a GLB. Reverse of fixglb.")
    add(M, "uv", ["uvf", "uvfix", "fixuv"], "Repair UV mapping on a GLB.")
    add(M, "smoothshade", ["ss", "smooth", "shadesmooth"], "Apply smooth shading to a GLB or FBX.")
    add(M, "glbanim", ["ga", "gay", "glbanime"], "Combine a geometry GLB with an animation GLB.", "!glbanim v67 colette_geo colette_win")
    add(M, "scwanim", ["scwa", "sa"], "Animate an SCW model.")
    for a, b in CONV:
        add("3D model conversion", f"{a}2{b}", [], f"Convert {a.upper()} to {b.upper()}.")
        add("3D model conversion", f"{b}2{a}", [], f"Convert {b.upper()} to {a.upper()}.")
    T = "Textures"
    add(T, "sctx2png", ["sctx2"], "Convert SCTX textures to PNG.")
    add(T, "png2sctx", [], "Convert PNG images to SCTX.")
    add(T, "sctxdecode", ["decode"], "Decode SCTX data (beta).")
    add(T, "ktx2png", ["ktx2"], "Convert KTX textures to PNG.")
    add(T, "png2ktx", [], "Convert PNG images to KTX.")
    add(T, "pvr2png", ["pvr2"], "Convert PVR textures to PNG.")
    add(T, "png2pvr", [], "Convert PNG images to PVR.")
    C = "SC scenes"
    add(C, "scinfo", ["sci"], "Show metadata and export names of an SC file.")
    add(C, "sc2png", ["sc2"], "Render an SC file to PNG.")
    add(C, "sc2gif", [], "Export an SC scene as an animated GIF.")
    add(C, "sc2frames", ["sc2f"], "Export every frame as a PNG.", "!sc2frames shelly_run")
    add(C, "firstframe", ["ff"], "Extract the first frame as a face image.", "!firstframe colette_def_win")
    add(C, "exportname", ["export"], "Export a scene resource by name.")
    add(C, "scdowngrade", ["scd"], "Downgrade an SC file to version 1.")
    F = "Faces"
    add(F, "faceraw", [], "Get a character face as a transparent PNG.", "!faceraw colette")
    add(F, "faceraws", [], "Search the available faceraw exports.", "!faceraws colette")
    add(F, "face", ["fc"], "Retrieve a face with the face utility.")
    D = "Data and utilities"
    add(D, "csvc", ["csvcompress"], "Compress a CSV file.")
    add(D, "csvd", ["csvdecompress"], "Decompress a CSV file.")
    add(D, "embed", ["json2embed", "j2e"], "Convert JSON into a Discord embed.")
    add(D, "help", ["h", "assist"], "Show the help interface.")
    add(D, "commands", ["cmd"], "List the available commands.")
    add(D, "ping", ["latency"], "Check bot latency.")
    add(D, "load", ["cpu", "server"], "Show host CPU and RAM usage.")
    add(D, "credits", ["c", "credit"], "Show contributors and credits.")
    add(D, "invite", ["inv"], "Get the bot and support server links.")
    return c


# ---------------------------------------------------------------- markdown
def gh_slug(value, sep="-"):
    v = re.sub(r"[^\w\- ]", "", value.strip().lower())
    return v.replace(" ", sep)


def render_md(text, src_rel):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"],
                           extension_configs={"toc": {"slugify": gh_slug, "permalink": False}})
    out = md.convert(text)
    return rewrite_links(out, src_rel)


def url_for(slug):
    return f"{BASE}/{slug}/" if slug else f"{BASE}/"


def rewrite_links(h, src_rel):
    def repl(m):
        href = m.group(1)
        if href.startswith("/") and not href.startswith("//"):
            if BASE and not (href == BASE or href.startswith(BASE + "/")):
                return f'href="{BASE}{href}"'
            return m.group(0)
        if re.match(r"^(https?:|mailto:|#|//)", href):
            return m.group(0)
        path, _, frag = href.partition("#")
        target = posixpath.normpath(posixpath.join(posixpath.dirname(src_rel), path)) if path else src_rel
        new = None
        if target in DOC_PAGES:
            new = url_for(DOC_PAGES[target])
        elif target in ("README.md", "."):
            new = url_for("")
        elif target == "llms.txt":
            new = f"{BASE}/llms.txt"
        elif (ROOT / target).exists():
            new = f"{REPO}/blob/main/{target}"
        if new is None:
            return m.group(0)
        return f'href="{new}{"#" + frag if frag else ""}"'
    return re.sub(r'href="([^"]+)"', repl, h)


def strip_header_nav(text):
    """Remove the 'Back to README | ...' link line under the H1 (the site nav replaces it)."""
    lines = text.split("\n")
    out, seen_h1, dropped = [], False, False
    for ln in lines:
        if not seen_h1 and ln.startswith("# "):
            seen_h1 = True
            out.append(ln)
            continue
        if seen_h1 and not dropped and ln.startswith("[") and ("](" in ln) and ("Back to" in ln or ln.startswith("[README]")):
            dropped = True
            continue
        out.append(ln)
    return "\n".join(out)


def split_title(text):
    m = re.match(r"#\s+(.+)\n", text)
    return (m.group(1).strip(), text[m.end():]) if m else ("", text)


def parse_front(text):
    meta, body = {}, text
    if text.startswith("---\n"):
        end = text.index("\n---\n", 4)
        for ln in text[4:end].split("\n"):
            if ":" in ln:
                k, v = ln.split(":", 1)
                meta[k.strip()] = v.strip()
        body = text[end + 5:]
    return meta, body


# ---------------------------------------------------------------- template
def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def layout(title, desc, slug, body, extra_head="", og_type="website", home=False, active=None):
    tpl = (SITE / "templates" / "base.html").read_text()
    canon = f"{SITE_URL}/{slug}/" if slug else f"{SITE_URL}/"
    nav = "".join(f'<a href="{BASE}{p}"{" aria-current=\"page\"" if active == p else ""}>{n}</a>' for n, p in NAV)
    crumbs = ""
    if slug and not home:
        parts = slug.split("/")
        items = [{"@type": "ListItem", "position": 1, "name": NAME, "item": f"{SITE_URL}/"}]
        for i, _ in enumerate(parts):
            sub = "/".join(parts[: i + 1])
            label = META.get(sub, (parts[i].replace("-", " ").title(),))[0] if i < len(parts) - 1 else title
            label = label.split(":")[0] if i < len(parts) - 1 else label
            items.append({"@type": "ListItem", "position": i + 2, "name": label, "item": f"{SITE_URL}/{sub}/"})
        extra_head += jsonld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    rep = {
        "{{TITLE}}": html.escape(title), "{{DESC}}": html.escape(desc), "{{CANON}}": canon,
        "{{OGTYPE}}": og_type, "{{BASE}}": BASE, "{{SITE_URL}}": SITE_URL, "{{NAV}}": nav,
        "{{EXTRA_HEAD}}": extra_head, "{{BODY}}": body, "{{INVITE}}": INVITE, "{{SUPPORT}}": SUPPORT,
        "{{REPO}}": REPO, "{{YEAR}}": str(date.today().year),
    }
    for k, v in rep.items():
        tpl = tpl.replace(k, v)
    return tpl


def write(slug, content):
    p = DIST / slug / "index.html" if slug else DIST / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)


def sidebar(active):
    out = ['<aside class="side" aria-label="Documentation"><details class="side-toggle" open><summary>Browse docs</summary><nav>']
    for group, items in SIDE:
        out.append(f'<p class="side-h">{html.escape(group)}</p>')
        for label, slug in items:
            cur = ' aria-current="page"' if slug == active else ""
            hash_ = "" if label in ("Home", "Quick start") else '<i aria-hidden="true">#</i>'
            out.append(f'<a href="{url_for(slug)}"{cur}>{hash_}{html.escape(label)}</a>')
    out.append("</nav></details></aside>")
    return "".join(out)


def article(h1, inner, kicker="", active=None):
    k = f'<p class="kicker">{html.escape(kicker)}</p>' if kicker else ""
    return (f'<div class="shell">{sidebar(active)}<main id="main" class="doc"><article class="prose">{k}'
            f'<h1>{html.escape(h1)}</h1>{inner}{cta_box()}</article></main></div>')


def cta_box():
    return (f'<aside class="cta"><div><strong>Use Collex in your server</strong>'
            f'<p>Free Discord bot for Brawl Stars and Clash Royale modding.</p></div>'
            f'<div class="cta-actions"><a class="btn primary" href="{INVITE}" rel="noopener">Add to Discord</a>'
            f'<a class="btn" href="{SUPPORT}" rel="noopener">Support server</a></div></aside>')


# ---------------------------------------------------------------- pages
pages = []  # (slug, priority)


def build_docs():
    faq_items = []
    for rel, slug in DOC_PAGES.items():
        text = (ROOT / rel).read_text()
        h1, body = split_title(text)
        body = strip_header_nav(f"# {h1}\n" + body).split("\n", 1)[1]
        inner = render_md(body, rel)
        title, desc = META.get(slug, (None, None))
        if slug.startswith("guides/"):
            title = f"{h1} | {NAME} Guide"
            first = re.search(r"\n\n([^\n#*|`\[][^\n]+)\n", "\n" + body)
            desc = (first.group(1) if first else h1)[:155]
            desc = re.sub(r"[*`]", "", desc)
        extra = ""
        if slug == "faq":
            faq_items = parse_faq(body, rel)
            extra = jsonld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq_items})
        og = "article" if slug.startswith("guides/") else "website"
        if slug.startswith("guides/"):
            extra += jsonld({"@context": "https://schema.org", "@type": "HowTo", "name": h1, "description": desc,
                             "tool": [{"@type": "HowToTool", "name": "Collex Discord bot"}]})
        write(slug, layout(title, desc, slug, article(h1, inner, active=slug), extra, og, active=("/" + slug.split("/")[0] + "/")))
        pages.append((slug, 0.9 if slug in ("commands", "faq", "guides") else 0.6))


def parse_faq(body, rel):
    items = []
    for m in re.finditer(r"^### (.+?)\n(.*?)(?=^#{2,3} |\Z)", body, re.S | re.M):
        q = re.sub(r"[`]", "", m.group(1)).strip()
        a_html = render_md(m.group(2).strip(), rel)
        a_html = re.sub(r'href="(/[^"]*)"', lambda mm: f'href="{SITE_URL.split("/", 3)[0]}//{SITE_URL.split("/")[2]}{mm.group(1)}"', a_html)
        if a_html:
            items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a_html}})
    return items


def build_intent_pages():
    for p in sorted((SITE / "src" / "pages").glob("*.md")):
        meta, body = parse_front(p.read_text())
        slug = meta["slug"]
        inner = render_md(body, f"site/src/pages/{p.name}")
        extra = jsonld({"@context": "https://schema.org", "@type": "Article", "headline": meta["h1"],
                        "description": meta["description"], "dateModified": TODAY, "mainEntityOfPage": f"{SITE_URL}/{slug}/",
                        "author": {"@type": "Organization", "name": NAME}, "publisher": {"@type": "Organization", "name": NAME}})
        write(slug, layout(meta["title"], meta["description"], slug, article(meta["h1"], inner, meta.get("kicker", ""), active=slug), extra, "article"))
        pages.append((slug, 0.9))


def build_home():
    cmds = command_data()
    cats = []
    for c in cmds:
        if c["category"] not in cats:
            cats.append(c["category"])
    chips = '<button class="chip on" data-cat="">All</button>' + "".join(f'<button class="chip" data-cat="{html.escape(c)}">{html.escape(c)}</button>' for c in cats)
    data = json.dumps(cmds, ensure_ascii=False).replace("</", "<\\/")
    top_faq = [
        ("Is there a Brawl Stars modding bot?", f"Yes. Collex is a free Discord bot for Brawl Stars and Clash Royale modding. It finds and downloads game files, converts 3D models and textures, exports SC scenes and extracts character faces."),
        ("How do I get Brawl Stars 3D models?", "Run <code>!find shelly geo</code> to search, then <code>!send 1</code> to download the model. Use <code>!fixglb</code> to fix a flat GLB and <code>!glb2fbx</code> or <code>!glb2blend</code> to convert it."),
        ("Is Collex official or affiliated with Supercell?", "No. Collex is an independent community project and is not affiliated with, endorsed by or sponsored by Supercell."),
        ("Do I need to install anything?", "No. Collex is a hosted Discord bot. Invite it to a server and send commands in a channel where it has permission."),
        ("Is Collex free?", "Yes."),
    ]
    faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in top_faq)
    faq_ld = jsonld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in top_faq]})
    app_ld = jsonld({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": NAME,
        "alternateName": ["Collex Bot", "Collex Discord bot"], "applicationCategory": "UtilitiesApplication",
        "operatingSystem": "Discord", "url": f"{SITE_URL}/", "installUrl": INVITE,
        "description": "Free Discord bot for Brawl Stars and Clash Royale modding: asset search and download, 3D model conversion, texture conversion, SC scene export and faceraw extraction.",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "keywords": "Brawl Stars modding bot, Supercell modding, Brawl Stars 3D models, GLB to FBX, SC to PNG, SCTX converter, faceraw"})
    site_ld = jsonld({"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": f"{SITE_URL}/"})
    feats = [
        ("Find and download assets", "Fuzzy search Brawl Stars (Global and CN) and Clash Royale files by version, then download them in one command.", "/guides/find-and-download-assets/"),
        ("Convert 3D models", "GLB, FBX, OBJ, STL, DAE, BLEND and SCW conversion, plus GLB repair, UV fix and animation merging.", "/guides/convert-and-fix-3d-models/"),
        ("Convert textures", "SCTX, KTX and PVR to PNG and back, with a beta SCTX decoder.", "/commands/#texture-conversion-and-decoding"),
        ("Export SC scenes", "Inspect SC files and export PNGs, GIFs and individual frames, or compare two versions.", "/convert-sc-to-png/"),
        ("Extract faces", "Get transparent faceraw cutouts, including a workflow for CN faces.", "/guides/cn-faceraw/"),
        ("Compare versions", "See what changed between two game versions, filtered by file type.", "/commands/#version-comparison"),
    ]
    feat_html = "".join(f'<a class="card" href="{BASE}{u}"><h3>{t}</h3><p>{d}</p></a>' for t, d, u in feats)
    asks = [("Is there a Brawl Stars modding bot?", "/brawl-stars-modding-bot/"), ("How do I get Brawl Stars 3D models?", "/brawl-stars-3d-models/"),
            ("How do I convert GLB to FBX?", "/convert-glb-to-fbx/"), ("How do I convert an SC file to PNG?", "/convert-sc-to-png/"),
            ("How do I get a CN faceraw?", "/guides/cn-faceraw/"), ("What do all the modding terms mean?", "/glossary/")]
    asks_html = "".join(f'<li><a href="{BASE}{u}">{q}</a></li>' for q, u in asks)
    def ico(paths):
        return f'<span class="ico"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg></span>'
    I = {
        "search": ico('<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.35-4.35"/>'),
        "cube": ico('<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M12 22V12"/><path d="M3 7l9 5 9-5"/>'),
        "image": ico('<rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="M21 15l-5-5L5 21"/>'),
        "film": ico('<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M10 8l6 4-6 4z"/>'),
        "face": ico('<circle cx="12" cy="12" r="9"/><path d="M8 14s1.5 2 4 2 4-2 4-2"/><path d="M9 9h.01M15 9h.01"/>'),
        "swap": ico('<path d="M7 7h11l-3-3"/><path d="M17 17H6l3 3"/>'),
        "list": ico('<path d="M8 6h13M8 12h13M8 18h13"/><path d="M3 6h.01M3 12h.01M3 18h.01"/>'),
        "help": ico('<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 015 .5c0 1.7-2.5 2-2.5 3.5"/><path d="M12 17h.01"/>'),
        "book": ico('<path d="M4 4h12a4 4 0 014 4v12H8a4 4 0 01-4-4z"/><path d="M4 16a4 4 0 014-4h12"/>'),
    }
    n_cmds = f"{len(cmds) // 10 * 10}+"
    chip = lambda items: '<div class="chips-row">' + "".join(f'<span class="chip-s">{x}</span>' for x in items) + "</div>"
    body = f'''<main id="main">
<section class="hero"><div class="wrap">
<span class="pill"><i></i> Free Discord bot. No account needed</span>
<h1>The modding bot for Brawl Stars and Supercell games</h1>
<p class="lead">Find game assets, convert 3D models and textures, export SC scenes and extract faces, all with chat commands inside Discord.</p>
<div class="hero-actions"><a class="btn primary lg" href="{INVITE}" rel="noopener">Add Collex to Discord</a><a class="btn lg" href="{BASE}/guides/basic-usage/">Quick start</a></div>
<p class="trust">Brawl Stars &middot; Clash Royale &middot; Independent community project</p>
</div></section>

<div class="wrap"><div class="bento">
<section class="tile t7 tall demo-tile" aria-label="Live example">
<div class="dc" id="dc" role="img" aria-label="Animated example of a Discord chat: a user sends bot commands and Collex replies with search results and converted files.">
<div class="dc-rail" aria-hidden="true"><span class="srv on">C</span><span class="srv">M</span><span class="srv">+</span></div>
<div class="dc-chan" aria-hidden="true"><div class="dc-srv">Modding server</div><p>Text channels</p><span><i>#</i> general</span><span class="on"><i>#</i> modding</span><span><i>#</i> help</span></div>
<div class="dc-main"><div class="dc-head" aria-hidden="true"><i>#</i> modding</div>
<div class="dc-msgs" id="dc-msgs"></div>
<div class="dc-typing" id="dc-typing" aria-hidden="true"><span class="dots"><b></b><b></b><b></b></span> <em>Collex</em> is typing...</div>
<div class="dc-input" aria-hidden="true"><span class="plus">+</span><span id="dc-text" class="dc-text"></span><span class="caret"></span></div></div>
</div>
<div class="dc-tabs" role="tablist" aria-label="Example scenarios"><button role="tab" class="on" data-s="0">Find a model</button><button role="tab" data-s="1">Convert a model</button><button role="tab" data-s="2">Extract a face</button></div>
<p class="dc-note">Illustrative example. Replies and file names vary.</p>
</section>

<a class="tile t5 link" href="{BASE}/guides/find-and-download-assets/">{I["search"]}<h3>Find and download assets</h3><p>Fuzzy search Global, CN and Clash Royale files by version.</p>
<div class="mini"><span class="p">!find</span> shelly geo<br><span class="p">!send</span> 1</div></a>

<a class="tile t5 link" href="{BASE}/guides/convert-and-fix-3d-models/">{I["cube"]}<h3>Convert 3D models</h3><p>Fix flat GLBs and convert between formats in one command.</p>
{chip(["GLB","FBX","OBJ","STL","DAE","BLEND","SCW"])}</a>

<a class="tile t4 link" href="{BASE}/commands/#texture-conversion-and-decoding">{I["image"]}<h3>Textures</h3><p>Convert game textures to PNG and back.</p>{chip(["SCTX","KTX","PVR","PNG"])}</a>

<a class="tile t4 link" href="{BASE}/convert-sc-to-png/">{I["film"]}<h3>SC scenes</h3><p>Export scenes as images, GIFs or every frame.</p>{chip(["PNG","GIF","Frames"])}</a>

<a class="tile t4 link" href="{BASE}/guides/cn-faceraw/">{I["face"]}<h3>Faces</h3><p>Transparent faceraw cutouts, including CN faces.</p>
<div class="mini"><span class="p">!faceraw</span> colette</div></a>

<div class="stat-row t12" style="grid-column:span 12;display:contents">
<div class="tile t3 stat"><b>{n_cmds}</b><span>commands</span></div>
<div class="tile t3 stat"><b>10+</b><span>file formats</span></div>
<div class="tile t3 stat"><b>Free</b><span>no paid plans</span></div>
<div class="tile t3 stat"><b>No</b><span>sign-up or login</span></div>
</div>

<section class="tile t8" id="finder">{I["list"]}<h2>Command finder</h2><p>Search every command by name, alias or task. Click one to copy an example.</p>
<div style="margin-top:14px"><label class="sr" for="q">Search commands</label>
<input id="q" type="search" placeholder="Try: glb, texture, face, animation..." autocomplete="off">
<div class="chips" role="group" aria-label="Filter by category">{chips}</div>
<p id="count" class="muted" aria-live="polite" style="margin:0 0 8px;font-size:.85rem"></p>
<ul id="results" class="results"></ul>
<noscript><p>The command finder needs JavaScript. See the <a href="{BASE}/commands/">full command reference</a>.</p></noscript></div></section>

<section class="tile t4" style="align-self:start">{I["swap"]}<h2>Start in 3 steps</h2>
<ol class="steps">
<li><strong>Invite the bot.</strong> Pick a server where you can manage the server.</li>
<li><strong>Send a command.</strong> Try <code>!help</code> in any channel the bot can see.</li>
<li><strong>Reply with a file.</strong> Upload a model and reply <code>!glb2fbx</code>.</li>
</ol></section>

<section class="tile t6">{I["help"]}<h2>Quick answers</h2><div class="faq">{faq_html}</div><p style="margin-top:12px"><a href="{BASE}/faq/">Read the full FAQ</a></p></section>

<section class="tile t6">{I["book"]}<h2>Popular questions</h2><ul class="asks">{asks_html}</ul></section>

<section class="tile t12 cta-tile"><h2>Ready to mod faster?</h2><p>Add Collex to your server and run <code>!help</code>. Questions? The support server is open.</p>
<div class="hero-actions"><a class="btn primary lg" href="{INVITE}" rel="noopener">Add Collex to Discord</a><a class="btn lg" href="{SUPPORT}" rel="noopener">Join the support server</a></div></section>
</div></div>
</main>
<script type="application/json" id="cmd-data">{data}</script>'''
    title = "Collex: Brawl Stars Modding Bot for Discord (Free)"
    desc = "Collex is a free Discord bot for Brawl Stars and Clash Royale modding. Find and download game assets, convert 3D models and textures, export SC scenes and extract faces."
    write("", layout(title, desc, "", body, app_ld + site_ld + faq_ld, home=True))
    pages.append(("", 1.0))
    (DIST / "commands.json").write_text(json.dumps(cmds, ensure_ascii=False))


def build_misc():
    shutil.copytree(SITE / "static", DIST / "assets", dirs_exist_ok=True)
    if (ROOT / "llms.txt").exists():
        shutil.copy(ROOT / "llms.txt", DIST / "llms.txt")
    shutil.copy(SITE / "static" / "favicon.png", DIST / "favicon.png")
    urls = "".join(f"<url><loc>{SITE_URL}/{s + '/' if s else ''}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>" for s, p in pages)
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    body = f'<main id="main" class="wrap doc"><article class="prose"><h1>Page not found</h1><p>That page does not exist. Try the <a href="{BASE}/">home page</a>, the <a href="{BASE}/commands/">command reference</a> or the <a href="{BASE}/faq/">FAQ</a>.</p></article></main>'
    (DIST / "404.html").write_text(layout("Page not found | Collex", "Page not found.", "404", body).replace("<head>", '<head><meta name="robots" content="noindex">', 1))


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    build_docs()
    build_intent_pages()
    build_home()
    build_misc()
    print(f"Built {len(pages)} pages into {DIST} (base path '{BASE}')")


if __name__ == "__main__":
    sys.exit(main())
