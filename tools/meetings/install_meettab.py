#!/usr/bin/env python3
"""From the meetings tab (Andres, approved Dec 21, 2026): install a "From the meetings" tab (after Drug mechanisms) into a topic page.
Usage: install_meettab.py <meet_data.json> <page.html> [out.html] (default: edit the page in place)
Data: {"note":..., "meetings":[{"m","when","where","items":[...]}], "simul":[...]}.
Rerunnable: replaces MEET data and the tab block if present. Data: tools/meetings/<key>.json. See tools/UPDATE_GUIDE.md section 16."""
import json, re, sys

data, src = sys.argv[1:3]
out = sys.argv[3] if len(sys.argv) > 3 else src
MEET = json.load(open(data))
s = open(src, encoding="utf-8").read()

CSS = """/* MEETTAB-CSS (Dec 21, 2026): From the meetings tab */
.meets { margin-top: 14px; }
.meets a { color: var(--accent); text-decoration: underline; text-underline-offset: 2px; }
.meets .mt-note { font-size: 14px; color: var(--muted); margin: 0 0 10px; max-width: 74ch; }
.meets .mt-warn { display: inline-block; font: 500 11px/1 var(--font-mono); letter-spacing: .05em; text-transform: uppercase; padding: 5px 8px; border-radius: 4px; color: #8a4b00; background: #fdf0dc; margin: 0 0 12px; }
.meets h2.mt-h { font-family: var(--font-display); font-weight: 650; font-size: 1.3rem; margin: 18px 0 2px; }
.meets .mt-when { font: 500 12px var(--font-mono); color: var(--muted); margin: 0 0 4px; padding-bottom: 8px; border-bottom: 2px solid var(--fg); }
.meets .mt-item { padding: 14px 0; border-bottom: 1px solid var(--rule); }
.meets .mt-top { display: flex; flex-wrap: wrap; gap: 8px; align-items: baseline; margin-bottom: 6px; }
.meets h3.mt-name { font-family: var(--font-display); font-weight: 650; font-size: 1.08rem; margin: 0; text-transform: none; letter-spacing: normal; }
.meets .mt-ph { font: 500 11px/1 var(--font-mono); letter-spacing: .05em; text-transform: uppercase; padding: 4px 7px; border-radius: 4px; color: var(--s-p2); background: var(--s-p2-bg); }
.meets .mt-st { font: 500 11px/1 var(--font-mono); letter-spacing: .05em; text-transform: uppercase; padding: 4px 7px; border-radius: 4px; color: #8a4b00; background: #fdf0dc; }
.meets .mt-st.pub { color: #1f6b3a; background: #e3f3e8; }
.meets dl { display: grid; grid-template-columns: 118px minmax(0,1fr); gap: 4px 12px; margin: 0; font-size: 14px; }
.meets dt { font: 500 11px/1.9 var(--font-mono); letter-spacing: .06em; text-transform: uppercase; color: var(--muted); }
.meets dd { margin: 0; max-width: 78ch; line-height: 1.5; }
.meets h3 { font: 600 12px/1 var(--font-mono); letter-spacing: .08em; text-transform: uppercase; margin: 22px 0 6px; }
.meets ul.mt-sim { margin: 0; padding-left: 18px; font-size: 14px; }
.meets ul.mt-sim li { margin: 4px 0; }
.meets .mt-rules { font-size: 13px; color: var(--muted); margin-top: 18px; max-width: 78ch; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .meets .mt-warn, :root:not([data-theme="light"]) .meets .mt-st { color: #f3c68a; background: #3a2a12; } :root:not([data-theme="light"]) .meets .mt-st.pub { color: #9fdcb2; background: #17301f; } }
:root[data-theme="dark"] .meets .mt-warn, :root[data-theme="dark"] .meets .mt-st { color: #f3c68a; background: #3a2a12; }
:root[data-theme="dark"] .meets .mt-st.pub { color: #9fdcb2; background: #17301f; }
.tabs button .tnp { font: 500 10px/1 var(--font-mono); letter-spacing: .04em; text-transform: uppercase; color: #8a4b00; margin-left: 6px; }
@media (max-width: 560px) { .meets dl { grid-template-columns: 1fr; } .meets dt { margin-top: 4px; } .tabs button .tnp { display: none; } }
@media print { .meets { display: none; } }
/* /MEETTAB-CSS */
"""

JS = """// MEETTAB-JS (Dec 21, 2026): From the meetings
(function meetTab(){
  const listEl = document.getElementById("list"); if (!listEl) return;
  const root = listEl.parentNode, tabs = root.querySelector(".tabs"), panel = root.querySelector(".meets");
  if (!tabs || !panel || typeof MEET === "undefined") return;
  const n = MEET.meetings.reduce((a, m) => a + m.items.length, 0);
  const c = tabs.querySelector('[data-tab="meet"] .tcount'); if (c) c.textContent = n;
  const A = (l) => '<a href="' + esc(l[1]) + '" target="_blank" rel="noopener">' + esc(l[0]) + ' ↗</a>';
  const card = (slug, label) => '<a href="#t-' + PAGEKEY + '-' + esc(slug) + '" class="mt-card" data-slug="' + esc(slug) + '">' + esc(label) + '</a>';
  panel.innerHTML = '<span class="mt-warn">Meeting data · not yet peer-reviewed</span>' +
    '<p class="mt-note">' + esc(MEET.note) + '</p>' +
    MEET.meetings.map(m => '<h2 class="mt-h">' + esc(m.m) + '</h2><p class="mt-when">' + esc(m.when) + '</p>' +
      m.items.map(i => '<div class="mt-item"><div class="mt-top"><h3 class="mt-name">' + esc(i.n) + '</h3>' +
        '<span class="mt-ph">' + esc(i.ph) + '</span><span class="mt-st' + (i.card_new ? ' pub' : '') + '">' + esc(i.st) + '</span></div>' +
        '<dl><dt>Abstract</dt><dd>' + A([i.abs, i.url]) + (i.doi ? ' · DOI ' + esc(i.doi) : '') + '</dd>' +
        '<dt>Design</dt><dd>' + esc(i.d) + '</dd>' +
        '<dt class="f-res">Key result</dt><dd class="f-res">' + esc(i.r) + '</dd>' +
        (i.tox ? '<dt class="f-tox">Safety</dt><dd class="f-tox">' + esc(i.tox) + '</dd>' : '') +
        '<dt>Why it matters</dt><dd>' + esc(i.why) + '</dd>' +
        (i.card ? '<dt>On this page</dt><dd>' + card(i.card[0], i.card[1]) + '</dd>' : '') +
        '</dl></div>').join("")).join("") +
    (MEET.simul && MEET.simul.length ? '<h3>Published at the same time (handled as trial cards)</h3><ul class="mt-sim">' +
      MEET.simul.map(x => '<li><b>' + esc(x.n) + '</b> (' + esc(x.abs) + '): ' + esc(x.txt) + ' ' + A(x.src) + '</li>').join("") + '</ul>' : '') +
    '<p class="mt-rules">' + esc(MEET.rules) + '</p>';
  panel.addEventListener("click", e => {
    const a = e.target.closest("a.mt-card"); if (!a) return;
    e.preventDefault();
    tabs.querySelector('button[data-tab="trials"]').click();
    if (typeof jumpTo === "function") jumpTo(a.getAttribute("data-slug"));
  });
})();
// /MEETTAB-JS
"""

# 1. CSS
s = re.sub(r"/\* MEETTAB-CSS.*?/\* /MEETTAB-CSS \*/\n", "", s, flags=re.S)
s = s.replace("/* PROGTAB-CSS", CSS + "/* PROGTAB-CSS", 1)
# 2. tab button after Drug mechanisms, and its section
btn = '<button type="button" role="tab" aria-selected="false" data-tab="meet" title="Meeting abstracts, not yet peer-reviewed. Click again to return to the trial list">From the meetings<span class="tnp">not yet peer-reviewed</span><span class="tcount"></span></button>'
if 'data-tab="meet"' not in s:
    s = re.sub(r'(<button[^>]*data-tab="mech"[^>]*>.*?</button>)', r'\1\n    ' + btn, s, count=1)
    s = s.replace('<section class="mechs" hidden aria-label="Drug mechanisms"></section>',
                  '<section class="mechs" hidden aria-label="Drug mechanisms"></section>\n  <section class="meets" hidden aria-label="From the meetings"></section>', 1)
# 3. show(): hide/show the panel
hook = '    if (ppanel) ppanel.hidden = which !== "prog";'
if "MEETTAB-SHOW" not in s:
    s = s.replace(hook, hook + '\n    { const mt = root.querySelector(".meets"); if (mt) mt.hidden = which !== "meet"; if (watch && which === "meet") watch.style.display = "none"; } // MEETTAB-SHOW', 1)
# 4. data + renderer
s = re.sub(r"const MEET = .*?;\n", "", s)
s = s.replace('const PAGEKEY = ', 'const MEET = ' + json.dumps(MEET, ensure_ascii=False) + ';\nconst PAGEKEY = ', 1)
s = re.sub(r"// MEETTAB-JS.*?// /MEETTAB-JS\n", "", s, flags=re.S)
s = s.replace("(function pinTabs(){", JS + "(function pinTabs(){", 1)
# 5. methods footer sentence (once)
FOOT = ' "From the meetings" lists selected meeting abstracts that are not yet peer-reviewed, chosen from the meeting\'s own abstracts and program (never company press releases) and kept apart from the trial list until a full paper appears (since December 21, 2026).'
if "From the meetings\" lists" not in s:
    i = s.find(" Last checked:")
    assert i > 0, "methods footer"
    s = s[:i] + FOOT + s[i:]
for k in ("MEETTAB-CSS", 'data-tab="meet"', "MEETTAB-SHOW", "const MEET =", "MEETTAB-JS"):
    assert k in s, k
open(out, "w", encoding="utf-8").write(s)
print("ok", out)
