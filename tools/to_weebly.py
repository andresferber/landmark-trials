#!/usr/bin/env python3
"""Convert a Landmark-trials artifact page into a Weebly-safe embed.
Usage: python3 to_weebly.py <page.html> <key> <out.html>
Works on the authored file or on the full page returned by an artifact read."""
import re, sys

def block_end(css, j):
    depth = 0; k = j
    while True:
        if css[k] == "{": depth += 1
        elif css[k] == "}":
            depth -= 1
            if depth == 0: return k
        k += 1

def strip_blocks(css, pat):
    out = []; i = 0
    while True:
        m = re.search(pat, css[i:])
        if not m: out.append(css[i:]); return "".join(out)
        s = i + m.start(); out.append(css[i:s])
        i = block_end(css, css.index("{", s)) + 1

def prefix_sel(sel):
    sel = sel.strip()
    if sel in (":root", "body"): return ".ltw"
    sel = re.sub(r"^footer\b", ".lt-foot", sel)
    sel = re.sub(r"^header\b", ".lt-head", sel)
    return ".ltw " + sel

def prefix_rules(css):
    out = []
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        sels, body = m.group(1), m.group(2)
        if "body::before" in sels or not sels.strip(): continue
        out.append(", ".join(prefix_sel(s) for s in sels.split(",")) + " {" + body + "}")
    return "\n".join(out)

def convert_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = strip_blocks(css, r"@media \(prefers-color-scheme: dark\)")
    css = strip_blocks(css, r':root\[data-theme="dark"\]')
    medias = []; rest = []; i = 0
    while True:
        m = re.search(r"@media[^{]+\{", css[i:])
        if not m: rest.append(css[i:]); break
        s = i + m.start(); rest.append(css[i:s])
        j = css.index("{", s); k = block_end(css, j)
        medias.append((css[s:j].strip(), css[j + 1:k])); i = k + 1
    out = prefix_rules("".join(rest))
    for head, inner in medias:
        out += "\n" + head + " {\n" + prefix_rules(inner) + "\n}"
    return out.replace("position: sticky;", "position: static;")

GUARD = """
.ltw { display: block; text-align: left; border-radius: 6px; }
.ltw, .ltw * { box-sizing: border-box; }
.ltw .lt-head h1 { color: var(--fg) !important; font-family: var(--font-display) !important; text-transform: none !important; background: none !important; }
.ltw h2.name { color: var(--fg) !important; font-family: var(--font-display) !important; text-transform: none !important; letter-spacing: normal !important; }
.ltw .eyebrow { color: var(--accent) !important; }
.ltw p, .ltw dd, .ltw li, .ltw span, .ltw div { font-family: var(--font-body); }
.ltw .lt-head p, .ltw .lt-foot, .ltw .credit { color: var(--muted) !important; }
.ltw .subnote { color: var(--muted) !important; font-size: 12.5px !important; margin: 8px 0 0 !important; }
.ltw .design, .ltw dd { color: var(--fg) !important; }
.ltw dd.qs { color: var(--accent) !important; }
.ltw dt, .ltw .yr, .ltw .phase, .ltw .count, .ltw .stats b, .ltw .rec .rk { color: var(--muted) !important; }
.ltw a { color: var(--accent) !important; }
.ltw ol.list, .ltw ol.list > li { list-style: none !important; margin-left: 0 !important; padding-left: 0 !important; background: none !important; }
.ltw .rec ul { list-style: disc !important; padding-left: 16px !important; }
.ltw button.chip { color: var(--fg) !important; background: var(--surface) !important; text-transform: none !important; box-shadow: none !important; height: auto !important; }
.ltw button.chip[aria-pressed="true"] { color: var(--bg) !important; background: var(--fg) !important; }
.ltw input[type="search"], .ltw select { color: var(--fg) !important; background: var(--surface) !important; height: auto !important; box-shadow: none !important; }
.ltw button.printbtn { color: var(--fg) !important; background: var(--surface) !important; text-transform: none !important; box-shadow: none !important; height: auto !important; }
.ltw .watch ul, .ltw .watch li { list-style: none !important; margin-left: 0 !important; padding-left: 0 !important; background: none !important; }
.ltw button.share { background: none !important; box-shadow: none !important; color: var(--muted) !important; height: auto !important; padding: 4px 6px !important; text-transform: none !important; min-width: 0 !important; }
.ltw .gloss dt { color: var(--fg) !important; text-transform: none !important; }
.ltw dt.f-ep, .ltw dd.f-ep { background: var(--f-ep-bg) !important; }
.ltw dt.f-res, .ltw dd.f-res { background: var(--f-res-bg) !important; }
.ltw dt.f-tox, .ltw dd.f-tox { background: var(--f-tox-bg) !important; }
.ltw .gloss summary { color: var(--fg) !important; list-style: revert !important; }
.ltw a.report { color: var(--muted) !important; font-size: 12px !important; }
.ltw .reportall { margin: 12px 0 0; }
.ltw .moafree { color: var(--s-young) !important; }
.ltw .moa b { color: var(--fg) !important; }
.ltw .review .rv-title, .ltw .review h3 { color: var(--fg) !important; font-family: var(--font-display) !important; text-transform: none !important; letter-spacing: normal !important; }
.ltw .review > summary { list-style: none !important; }
.ltw .review > summary { background: var(--rv-bg) !important; }
.ltw .review { border-left: 4px solid var(--rv-stripe) !important; }
.ltw .review .rv-kicker { color: var(--rv-ink) !important; }
.ltw .review .rv-open { background: var(--surface) !important; border-color: var(--rv-stripe) !important; color: var(--rv-ink) !important; }
.ltw .review { scroll-margin-top: 170px; }
.ltw .review .rv-close { background: var(--bg) !important; color: var(--fg) !important; box-shadow: none !important; text-transform: none !important; letter-spacing: normal !important; height: auto !important; min-width: 0 !important; border: 1px solid var(--rule) !important; border-radius: 999px !important; padding: 9px 16px !important; font: 500 13px/1 var(--font-body) !important; }
.ltw .review .rv-body ul { list-style: disc !important; padding-left: 20px !important; }
.ltw .review .rv-refs { list-style: decimal !important; padding-left: 22px !important; }
.ltw .rv-tl ol, .ltw .rv-tl li { list-style: none !important; background: none !important; }
.ltw .review sup a { text-decoration: none !important; }
.ltw .sitedisc { color: var(--muted) !important; }
.ltw .review .rv-disc { color: var(--fg) !important; }
.ltw ol.list li.grp h3 { color: var(--fg) !important; font-family: var(--font-display) !important; text-transform: none !important; letter-spacing: normal !important; background: none !important; }
.ltw ol.list li.grp { border-bottom: 2px solid var(--fg) !important; }
.ltw .rv-tl li { list-style: none !important; }
.ltw .tabs { background: #dbe3f1 !important; background: color-mix(in srgb, var(--accent) 16%, var(--surface)) !important; }
.ltw .tabs button { background: none !important; box-shadow: none !important; color: var(--muted) !important; text-transform: none !important; height: auto !important; min-width: 0 !important; border-radius: 8px 8px 0 0 !important; }
.ltw .tabs button:hover { background: var(--surface) !important; }
.ltw .tabs button[aria-selected="true"] { color: var(--fg) !important; background: var(--surface) !important; border-bottom: 3px solid var(--accent) !important; }
.ltw .tabs .tabmail { color: var(--accent) !important; }
.ltw .newdrugs .nd-name, .ltw .newdrugs h3 { color: var(--fg) !important; font-family: var(--font-display) !important; text-transform: none !important; letter-spacing: normal !important; }
.ltw .newdrugs .nd-log { list-style: disc !important; padding-left: 20px !important; }
.ltw .mechs .mx-name { color: var(--fg) !important; font-family: var(--font-display) !important; text-transform: none !important; letter-spacing: normal !important; font-size: 1.08rem !important; }
.ltw .mechs a { color: var(--accent) !important; }
.ltw .mechs a.mt { color: var(--fg) !important; text-decoration: none !important; background: var(--surface) !important; border: 1px solid var(--rule) !important; border-radius: 999px !important; padding: 3px 10px !important; }
.ltw .mechs .mx-k, .ltw .mechs .mt-y { color: var(--muted) !important; }
.ltw .pback { background: var(--fg) !important; }
.ltw .pback button { background: none !important; color: var(--bg) !important; box-shadow: none !important; text-transform: none !important; letter-spacing: normal !important; height: auto !important; min-width: 0 !important; border: 0 !important; border-radius: 999px !important; }
.ltw .watch h2 { color: var(--fg) !important; font-family: var(--font-display) !important; text-transform: none !important; }
.ltw .prog h2.pg-h, .ltw .prog .pg-name { color: var(--fg) !important; font-family: var(--font-display) !important; text-transform: none !important; letter-spacing: normal !important; }
.ltw .prog .pg-name { font-size: 1.08rem !important; }
.ltw .prog h3.pg-grp { color: var(--fg) !important; font-family: var(--font-mono) !important; font-size: 12px !important; text-transform: uppercase !important; letter-spacing: .08em !important; }
.ltw .prog a, .ltw a.pchip:hover { color: var(--accent) !important; }
.ltw a.pchip { color: var(--fg) !important; text-decoration: none !important; background: var(--surface) !important; border: 1px solid var(--rule) !important; border-radius: 999px !important; padding: 3px 10px !important; }
.ltw .pchip-y, .ltw .prog .pg-k, .ltw .ptype { color: var(--muted) !important; }
.ltw .prog details.mw-log ul { list-style: disc !important; padding-left: 20px !important; }
.ltw .meets h2.mt-h, .ltw .meets h3.mt-name { color: var(--fg) !important; font-family: var(--font-display) !important; text-transform: none !important; letter-spacing: normal !important; }
.ltw .meets h3.mt-name { font-size: 1.08rem !important; margin: 0 !important; }
.ltw .meets h3:not(.mt-name) { color: var(--fg) !important; font: 600 12px/1 var(--font-mono) !important; text-transform: uppercase !important; letter-spacing: .08em !important; }
.ltw .meets a { color: var(--accent) !important; }
.ltw .meets ul.mt-sim { list-style: disc !important; padding-left: 18px !important; }
.ltw .meets dt, .ltw .meets .mt-when { color: var(--muted) !important; }
.ltw .evmap .ev-h { color: var(--accent) !important; font: 500 11px/1.4 var(--font-mono) !important; letter-spacing: .08em !important; text-transform: uppercase !important; margin: 0 0 4px !important; }
.ltw .evmap .ev-cell { background: #e3ecec !important; background: color-mix(in srgb, var(--accent) 12%, var(--surface)) !important; color: var(--accent) !important; box-shadow: none !important; height: auto !important; min-width: 30px !important; border: 0 !important; border-radius: 6px !important; padding: 4px 6px !important; font: 600 13px/1 var(--font-mono) !important; }
.ltw .evmap .ev-cell:hover, .ltw .evmap .ev-cell[aria-pressed="true"] { background: var(--accent) !important; color: var(--surface) !important; }
.ltw .evmap .ev-reset { background: none !important; color: var(--fg) !important; box-shadow: none !important; text-transform: none !important; letter-spacing: normal !important; height: auto !important; min-width: 0 !important; border: 1px solid var(--rule) !important; border-radius: 999px !important; padding: 5px 10px !important; font: 500 12.5px/1 var(--font-body) !important; }
.ltw .evmap table { width: 100% !important; border-collapse: collapse !important; margin: 0 !important; }
.ltw .evmap th, .ltw .evmap td { border: 1px solid var(--rule) !important; padding: 5px 6px !important; background: none !important; color: var(--fg) !important; }
.ltw .evmap thead th { color: var(--muted) !important; font-weight: 500 !important; }
.ltw .evmap .ev-unk ul { list-style: disc !important; padding-left: 18px !important; }
"""

def main(src, key, dst):
    s = open(src, encoding="utf-8").read()
    fonts = re.search(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]+>', s).group(0)
    styles = re.findall(r"<style>(.*?)</style>", s, flags=re.S)
    css = next(c for c in styles if "--font-display" in c)
    scripts = re.findall(r"<script>(.*?)</script>", s, flags=re.S)
    js = next(x for x in scripts if "const T" in x and "function render" in x)
    start = s.index('<div class="wrap">')
    html = s[start:s.index("<script>", start)].replace("</style>", "")
    # Blocks marked as pilots stay off the website until Andres approves them.
    html = re.sub(r"<!--pilot-start-->.*?<!--pilot-end-->\n?", "", html, flags=re.S)
    # A review still marked as a pilot draft stays off the website until Andres approves it.
    if "Pilot draft, pending review" in html:
        html = re.sub(r'  <details class="review".*?</details>\n', "", html, flags=re.S)
    html = html.replace("<header>", '<div class="lt-head">').replace("</header>", "</div>")
    html = html.replace("<footer>", '<div class="lt-foot">').replace("</footer>", "</div>")
    for el in ["chips", "q", "sort", "count", "list"]:
        html = html.replace(f'id="{el}"', f'id="{key}-{el}"')
        js = js.replace(f'getElementById("{el}")', f'getElementById("{key}-{el}")')
    js = js.replace('"chip-"', f'"{key}-chip-"')
    out = (f"<!-- Landmark trials embed: {key}. Paste into a Weebly Embed Code element. -->\n"
           f'<link rel="preconnect" href="https://fonts.googleapis.com">\n{fonts}\n'
           f"<style>\n{convert_css(css)}\n{GUARD}\n</style>\n"
           f'<div class="ltw" id="lt-{key}">\n{html.strip()}\n</div>\n'
           f"<script>\n(function(){{\n{js}\n}})();\n</script>\n")
    open(dst, "w", encoding="utf-8").write(out)

if __name__ == "__main__":
    main(*sys.argv[1:4])
