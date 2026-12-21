# Landmark trials: how to run a scheduled update

This guide is read by each topic's scheduled update task. The task prompt gives the topic
(artifact URL, key, title and what to look for); everything else is here. Andres Ferber, MD
(hematology-oncology, teaches trainees) owns the content; write for an expert.

## 0. Setup
- Call the add_repo tool with owner "andresferber", repo "landmark-trials", access "push".
- `git clone --depth 1 https://github.com/andresferber/landmark-trials ~/landmark-trials`
- Read the artifact with the Artifact tool (action "read") and work from the saved full-page
  file it returns. If that file differs from `~/landmark-trials/source/<key>.html` in content,
  the artifact is the master; mention the difference in the summary.

## 1. Page structure (keep it; add or edit, never rewrite)
All data is in the main `<script>`:
- `T`: one entry per trial: `y` year, `n` name, `s` category, `ph` phase, `d` design,
  `ep` endpoint, `r` result, `N`, `hr`, `fu`, `c` citation, `p` PMID, optional `extra`
  [label, PMID], `b` builds on, `i` changed, `q` open questions, `cm` commentaries
  [[pmid, byline, title]], `reg` regulatory, `gl` guidelines, `acc` access.
  Optional `rel` related papers [[pmid, byline, one-line summary]] (Andres, Nov 1, 2026; flr pilot): non-trial
  studies (real-world series, indirect comparisons, regional subgroups) that Andres asked to include, linked on
  the card of the trial they inform and shown as "Related papers" in Reception; figures checked against the paper.
  On ndmm (Andres, Dec 1, 2026) the PERSEUS and CEPHEUS cards carry the sponsor PFS extrapolation (Sonneveld, J Clin Oncol 2026)
  as a related paper, labelled as a model, not observed data; the ndmm Perspective cites the IFM 2026 first-line recommendations.
  Also on rrmm (Andres, Dec 1, 2026): pooled, indirect-comparison and safety papers on MagnetisMM-3, MajesTEC-3,
  CARTITUDE-1 and CARTITUDE-4. Guideline rows on rrmm also cite the SITC myeloma immunotherapy guideline v2.0 (2026).
  (The MCL page keeps the same information in separate objects M, P, EXTRA, CITE, V, X, R.
  V and CITE are applied on top of T, and the card displays them: to change what a reader sees
  on the MCL page, edit V or CITE, not T. If a trial has both, keep them consistent.)
- Card rows: Endpoint, Result and Key toxicity (and Key data / Safety in New drugs to watch) carry the
  classes f-ep, f-res and f-tox, which give them the same subtle tint on every page. Keep those classes
  when editing the card template; tools/newdrugs/install_fieldtint.py adds them to a new page.
- Tabs: clicking an open tab (Trials to watch, New drugs to watch, Drug mechanisms) closes it and returns to
  the trial list; while one is open the tab bar stays pinned at the top (on the website, just below the
  pinned topic title). Build order for a new page: tools/newdrugs/install_tabs.py, install_fieldtint.py,
  tools/mechs/install_mechtab.py, then tools/newdrugs/install_tabpin.py (it fails if the tab handler is missing).
- Drug mechanisms tab: one entry per drug class tested on the page (MOA keys used in MOAMAP), with a
  plain description from tools/mechs/mech_master.json (shared by all pages), the mechanism review and
  the trials that used it. When a new trial brings a new MOA key, write its description in
  mech_master.json (two or three factual sentences, generic names, no promotional sources) and run
  `python3 tools/mechs/install_mechtab.py tools/mechs/mech_master.json source/<key>.html`, which also
  refreshes pages that already have the tab. A page whose MOAMAP uses a key with no description fails
  the script on purpose.
- Perspective bar: a light parchment tint with a gold left stripe (--rv-bg, --rv-stripe, --rv-ink) sets it
  apart from the tab bar; the open reading area stays white. tools/review/install_persptint.py adds it to
  a new page after build_persp.py.
- `REG`: name -> registry IDs (NCT, ISRCTN or EudraCT), from the PubMed DataBank list or abstract.
- `FT`: name -> `["pmc", PMCID]` (free full text, not embargoed), `["doi", DOI]` (publisher page),
  `["doi", DOI, "free"]` (free to read at the publisher, per Unpaywall) or
  `["doi", DOI, "repo", URL]` (legal free copy in a university repository, per Unpaywall; shown as an
  extra "Free copy (repository)" link). For every new `["doi", ...]` entry query
  `https://api.unpaywall.org/v2/<DOI>?email=andresferber@hotmail.com`: best_oa_location host_type
  "publisher" -> "free"; "repository" -> "repo" with url_for_pdf or url (skip URLs on the publisher's
  own domain or pubmed). If Unpaywall cannot be reached, keep `["doi", DOI]`.
- `PAGEKEY`, `PAGETITLE`: topic key and title, used by the per-trial share link and the
  "Report an error" mailto (andresferber@hotmail.com). Abbreviations live in `<details class="gloss">`
  before the footer: add any new abbreviation a new entry introduces.
- `MOA`: key -> one review on how a drug or drug class works and how resistance develops
  `{l label, a first author, j journal, y year, t title, p PMID, pmc PMCID or ""}`; `MOAMAP`: trial name ->
  MOA keys (the new agent the trial tested; a combination can have two). Shown as the "Drug mechanism"
  row. Trials of strategy, transplant, radiotherapy, observation or conventional chemotherapy have none.
  For a new entry, reuse an existing key when the class matches. Once a year (the first update run in
  October), search PubMed for each key (review[pt], last 3 years) and replace a review only when a newer
  one is clearly better. Andres prefers the most up-to-date, comprehensive, high-quality peer-reviewed review; who the authors are does not matter. Mechanism-focused, strong journal, not promotional; free full text preferred
  when quality is comparable. The master list is `tools/moa_master.json`; keep it in sync.
- Pharma-bias rule (Andres): keep the content free of promotional influence. Never use or link
  company-produced educational material for physicians, drug advertising (media, social media or
  journal ads), or company press releases as sources; use generic drug names rather than trade names
  wherever possible (including the glossary and regulatory notes). Allowed: papers with industry
  authors, trial names that come from the sponsor, company code names for drugs (e.g. when there is no
  generic name yet), links to sponsored protocols or registry records, and FDA prescribing information.
  When unsure, ask Andres.
- Default sort is "category, newest first" with category subtitles in the list; keep it. Exception
  (Andres, Nov 11, 2026): on dlbu and dlbr the default is "newest first" across all categories
  (sortMode "desc", first option in the sort menu, storage key "lt-sort-v2"), so those pages show one
  chronological list with no category subtitles; the category chips and the tag on each card still work.
  Keep that default on those two pages.
- Every page footer carries the "For education only" disclaimer (class sitedisc). Keep it.
- Independence: this is Andres's independent project, done on his own time and funds. No links or
  references to his employer (Jefferson Health) and no preference for its publications; cite them
  when they are the best fit, like any other source. The only contact address is
  andresferber@hotmail.com, used for "Report an error" and the footer "send a comment" link.
- Perspective (Andres's chosen name for the narrative; `<details class="review">` under the header,
  labelled "Perspective", pilot on rrmm): must open with the disclaimer box (personal perspective, for
  education only, not a guideline or medical advice; care should follow the literature, guidelines,
  prescribing information and the individual patient). Built by
  tools/review/build_persp.py <key> <page> from tools/review/persp_<key>.py (rrmm uses rrmm_review.py), where every number comes from a trial entry and [[Trial name]]
  becomes a numbered reference to that trial's card. When an entry changes, update only the
  affected sentences and the "Last updated" date. Small factual edits go live automatically and are
  listed in the summary; rewrites of a section (for example after a new practice-changing trial)
  wait for Andres's approval. While the block says "Pilot draft, pending review", to_weebly.py
  keeps it off the website.
- Tabs: every page has Landmark trials | Trials to watch | New drugs to watch, plus a "Send a comment"
  mailto link (tools/newdrugs/install_tabs.py installs them). The myeloma topics also have From the meetings (section 16).
- New drugs to watch (`NEWD`): one list per disease, shared by its topics (myeloma: smm, ndmm, rrmm;
  follicular lymphoma: flu, flr; diffuse large B-cell lymphoma: dlbu, dlbr, master copy tools/newdrugs/dlbcl.json; chronic lymphocytic leukemia: cllu, cllr, master copy tools/newdrugs/cll.json; Richter transformation: richter only, master copy tools/newdrugs/richter.json; mcl). Keep the copies identical when editing. Agents
  with a new mechanism, target or modality not yet approved for the disease (examples Andres gave:
  RNA vaccines, new targets such as menin inhibitors, XPO1 inhibition, BTK degraders), including
  phase 1 when the approach is new and repurposed drugs with credible clinical data. No biosimilars,
  no preclinical-only agents. Each entry: target, modality, evidence label (peer-reviewed phase N, or
  meeting data not yet peer-reviewed), why it matters, key data, safety, next step (phase 3 NCT),
  sources. Lifecycle: when phase 3 results are published, move it to "Moved on to phase 3 results"
  and propose the trial for the landmark list; when development stops or a pivotal trial fails, move
  it to "Discontinued" with reason and date, and remove it after 2 years; review entries with no new
  data for 24 months. Refresh at each scheduled update and in an extra pass after ASH, ASCO, EHA,
  AACR, ESMO and IMS.
- `TOX`: name -> one line of key toxicity from the abstract (or full paper, marked "(full paper)").
- `CORE`: names of core teaching trials. Andres chooses these: never add or remove names yourself.
  If a new trial looks core-worthy, suggest it in the summary.
- `WATCH`: `{note, items:[{n, nct, ph, d, ep, st, pcd, note}]}`: ongoing trials to watch.
- Prognosis tab (Andres, Oct 31, 2026 on ndmm; extended to smm and rrmm on Nov 10, 2026, and to al (AL amyloidosis) on Nov 15, 2026, with his approval). On smm
  the Established section is the existing Definition & risk entries (no extra category); on rrmm it is the
  "Risk & response" category, which tools/prognosis/rrmm_entries.py also sets up. Two sections:
  - Established: every `T` entry with a `PROG` record (category "risk"). `PROG`: name ->
    `{pt: "model"|"bio"|"resp", pk: kind, val: validation, sh: short chip label}`. Kind is one of
    Prognostic, Predictive, Prognostic and predictive, Surrogate endpoint, Prognostic; surrogate
    candidate, Consensus definition: state it measuredly, never upgrade it. Inclusion: externally
    validated, or adopted in an IMWG or IMS consensus, a guideline or a regulatory decision. Shown
    oldest first within each group, with group headings. Single-center series and unvalidated
    signatures go under "Worth a look (not added)".
  - `PROGMAP`: trial name -> `[[prognostic entry name, how it was used]]`, only for design-level use
    (endpoint, eligibility, stratification, treatment assignment) confirmed from the abstract or the
    card's verified endpoint; never for "outcomes were also reported by". Shown as chips both ways.
  - Markers to watch (`NEWM`, shared per disease; myeloma: tools/prognosis/myeloma_markers.json).
    Peer-reviewed only (meeting data may update an entry, labelled as such), tested in more than one
    cohort or a clearly new approach. Each entry: n, kind, type, ev (one of "Validated, not yet
    practical", "Independent validation", "Discovery only"), pub, last (YYYY-MM of newest evidence),
    why, cohort, data, adj (adjusted for R-ISS/R2-ISS/cytogenetics?), missing, status, next, src,
    optional hist, and cites {pmid, total, recent}. Ordered by ev, then newest evidence.
  - Each update: for each marker, count citing papers (elink pubmed_pubmed_citedin; total and last
    24 months) and screen the new ones for validation studies (independent cohort, adjusted for
    established factors); update the entry and `last`. Lifecycle: graduates to Established when
    validated and recognized in a consensus or guideline, or measurable with standard tests (propose
    it in the summary; Andres decides); moves to `failed` (with reason and date; removed after 2
    years) when an independent study fails to confirm it; when no new validation study has appeared
    for 24 months, propose removal in the summary. Andres decided on Dec 1, 2026 to keep the PCL-like transcriptomic classifier and
    the smoldering myeloma genomic predictors despite no new validation for over 24 months: do not propose them for removal again
    unless he asks; keep updating their citation counts. Removed markers go to `retired`
    `[{n, pmid, removed}]` (not shown); in the first update run each October, re-run the
    citing-paper check on `retired` and list any revival under "Worth a look (not added)".
  - Build: after tools/mechs/install_mechtab.py, run tools/prognosis/<key>_entries.py (topic data)
    and `python3 tools/prognosis/install_progtab.py tools/prognosis/myeloma_markers.json
    source/<key>.html` (rerunnable; also refreshes `NEWM`). When editing markers, edit the JSON and
    rerun the installer on every page that has the tab (smm, ndmm, rrmm; al has its own list:
    `python3 tools/prognosis/install_progtab.py tools/prognosis/al_markers.json source/al.html`). The installer's FOOTDATES
    holds each page's footer dates, and CONS the consensus bodies named in a page's inclusion rule (default IMWG or IMS). Do not extend the tab to other topics (lymphoma) without
    Andres's approval.
- Values marked "full paper" were checked against the full publication: keep them unless a newer
  paper supersedes them. The evidence tag ("✓ abstract" / "✓ abstract + full paper") is computed
  automatically from those markers.
- Keep the design, the methods footer (update its "Last checked" date) and the small credit line
  under the footer: "Created by Andres Ferber, MD, with the assistance of Claude (Anthropic)."

## 2. What to look for (window: since the topic's last update date in topics.json)
- New PubMed papers: phase 3 trials, phase 2 trials that meet the phase 2 bar below, and the named
  trials in the task prompt.
- Phase 2 bar (Andres, Oct 30, 2026). Add the primary report of a phase 2 or phase 1/2 trial on the
  topic when (a) it is published in N Engl J Med or Nat Med; or (b) it is published in Blood or
  J Clin Oncol and led to an FDA or EMA approval, changed a guideline, or defined a regimen still in use;
  or (c) in any journal, it was the basis of an approval or is otherwise practice-changing. Phase 1
  dose-escalation reports, secondary or correlative analyses and long-term follow-up do not qualify as
  new entries (follow-up updates the existing card). Search: the topic terms AND
  ("N Engl J Med"[ta] OR "Nat Med"[ta] OR "Blood"[ta] OR "J Clin Oncol"[ta] OR "Lancet"[ta] OR
  "Lancet Oncol"[ta] OR "Lancet Haematol"[ta] OR "JAMA Oncol"[ta]) AND ("Clinical Trial, Phase II"[pt]
  OR "phase 2"[ti] OR "phase II"[ti] OR "phase 1/2"[ti] OR "phase I/II"[ti]), in the window. In the
  summary, list each phase 2 paper considered and why it was added or skipped. On the MCL page, a new
  entry also needs a `V` entry {r, N, fu} (that is what shows "✓ abstract"); tools/review/add_entries.py
  does this and the other objects for a list of entries.
- Follow-up of every trial already on the page: search PubMed for papers in the window by each
  registry ID in `REG` (the ID itself as the search term) and by trial name or acronym with first
  author. Long-term follow-up, final OS and important secondary analyses update the existing entry
  (new numbers with their follow-up time; the new paper as `extra`) instead of a new entry.
- New editorials, comments or correspondence on entries (efetch XML CommentsCorrections
  RefType="CommentIn", or editorial/comment publication types). Add to `cm`.
- FDA/EMA actions; NCCN version changes; major meetings (ASH, ASCO, EHA, ESMO, IMS, ICML, AACR) held in
  the window, via WebSearch of the meeting's abstracts and reports. Meeting-only results are not new `T`
  entries: they can update the watch lists (WATCH status, NEWD key data, labeled "meeting data, not yet
  peer-reviewed"), or go under "Worth a look (not added)" in the summary; the card is added when the full
  paper appears.
- Trials to watch: for each `WATCH` item, query ClinicalTrials.gov
  (`https://clinicaltrials.gov/api/v2/studies/<NCT>?fields=NCTId,BriefTitle,Acronym,OverallStatus,PrimaryCompletionDate,Phases`)
  and update `st` (status) and `pcd` (primary completion, with "(estimated)" when the registry says
  so). When a watched trial publishes its primary results, remove it from `WATCH` and, if it is
  landmark-level, add it to `T`. Add newly started phase 3 trials that could change practice for the
  topic (search `https://clinicaltrials.gov/api/v2/studies?query.cond=<condition>&filter.overallStatus=RECRUITING,ACTIVE_NOT_RECRUITING&query.term=AREA[Phase]PHASE3`).
  Also list up to 3 ongoing phase 2 trials designed to support an approval (registrational: single-arm
  or randomized, efficacy primary endpoint such as ORR by independent review, usually industry-sponsored
  with about 80 or more patients, not phase 1/2 dose finding), with `ph` "Phase 2 (registrational)"
  (search the same way with `AREA[Phase]PHASE2 AND AREA[LeadSponsorClass]INDUSTRY`, then judge each).
  When such a trial publishes its primary results, it leaves `WATCH` and is added to `T` if it meets the
  phase 2 bar. Keep the list to about 6-12 items. Update `WATCH.note` with the check date.
  If ClinicalTrials.gov cannot be reached, leave `WATCH` unchanged and say so.

- AL amyloidosis (Andres, Dec 5, 2026): the Diagnosis category holds the ISA Nomenclature Committee report ("ISA amyloid
  nomenclature (Buxbaum)", Amyloid 2026), cited in the Perspective's typing paragraph. A new version appears every two years
  (December issue of Amyloid, after the ISA meeting; next expected 2028): replace the card's citation, PMID and figures with the
  new report (one card, not a second one) and update the Perspective sentence.

How to search PubMed: curl to `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/`
(esearch.fcgi, efetch.fcgi, esummary.fcgi, elink.fcgi; about 0.4 s between calls).
efetch XML includes CommentsCorrections and DataBank registry numbers; esummary articleids give DOI
and PMCID. Full text: `elink.fcgi?dbfrom=pubmed&db=pmc&id=<PMID>` then `efetch.fcgi?db=pmc&id=<PMCID>`;
use it when available. If PubMed cannot be reached, use WebSearch and say so in the summary.

## 3. Verification rules
- Every new number checked against the PubMed abstract or PubMed Central full text.
- Every new reference: PMID confirmed by journal, volume, pages and first author.
- "not reported in abstract" instead of guessing. Unconfirmed regulatory items: "verify".
  When you confirm one, replace "verify" with the fact and its date. Guideline placements that cannot be
  confirmed because NCCN needs a login are marked "(NCCN not checked)"; never enter a password.
- New entries get `REG` (if any), `FT` and a `TOX` line.
- Interpretive fields (b, i, q, guideline placement) are measured, never overstated.
- Never invent insurance approval rates.
- PDFs needed: if a new or updated paper is not in PubMed Central and an important detail is missing
  from its abstract (OS, key subgroups, toxicity, follow-up), keep "not reported in abstract" and add
  the paper to a "PDFs needed" list with what is missing.

## 4. Publish (only if something changed, including WATCH)
- Update the page, `node --check` the script, and republish to the same artifact URL (pass `url`).
- `python3 ~/landmark-trials/tools/to_weebly.py <page> <key> ~/landmark-trials/topics/<key>.html`;
  check it contains `id="lt-<key>"` and its `<script>` passes `node --check`.
- Copy the page to `~/landmark-trials/source/<key>.html`.
- In `topics.json`, for this key only: set `updated` (YYYY-MM-DD) and `count` (keep its word).
- `cd ~/landmark-trials && node tools/build_index.js` (rebuilds the site-wide search).
- In `news.json`, add one item at the top only for a content change a reader would care about
  (a new trial, a major result update, a new drug on the watch lists), or for a major new feature such as a
  new section or a new disease. Never for cosmetic changes (colours, fonts, spacing) or tooling, which would
  make the box less relevant.
  The "What's new" box shows only the newest 2 items. Format:
  `{"date": "YYYY-MM-DD", "key": "<key>", "slug": "<trial slug, optional>", "text": "<one short sentence>"}`.
  The slug is the trial name lowercased with runs of non-alphanumerics replaced by "-".
  Keep at most 6 items in the file.
- Commit as `Claude <noreply@anthropic.com>` ("Update <key>: <what changed>"), then
  `git fetch origin main && git rebase origin/main && git push origin HEAD:main`. Other topics push
  to the same repository around the same time: if the push is rejected, fetch, rebase and push again
  (up to 3 tries; on a news.json or index.json conflict, take theirs, then re-add your news item and
  rerun build_index.js).
- If you cannot push for another reason, say so and attach `topics/<key>.html` with SendUserFile
  (display "attach").

## 5. Tell Andres (always)
SendUserMessage with a short summary: what was added or changed (trial, source), or
"No new <topic> trials, commentaries, regulatory changes or trial-status changes since <date>."
If the website was updated, add: "The Landmark Trials page on andresferber.org now shows this update."
Mention suggested core trials if any.
Add a "Worth a look (not added)" section whenever you found papers or trials that do not meet the rules
(the phase 2 bar, the WATCH criteria, the NEWD criteria) but may interest Andres: for example a notable
phase 2 trial in another journal, a large secondary analysis, an influential single-center series or a
strong meeting abstract. For each give the citation with its PubMed (or registry) link, one line on why
it is interesting, and which rule it misses, and say he can reply "include <name>" to add it. Do not add
these yourself. (Andres confirmed Dec 1, 2026: he wants to review them first; add them only after he replies.) If none, leave the section out. List sources as markdown links. If "PDFs needed" is not empty,
end with that section (short citation, PubMed link, what is missing) and say he can attach the PDFs in
a reply to this message.

## 6. If Andres replies "include <name>"
Add the trial as a normal entry (verified as in section 3), republish and push as in section 4, and
reply with one line saying it is live.

## 7. If Andres replies with PDFs
Read them, fill in the missing details (mark each value "(full paper)"), then publish as in step 4
and confirm what changed.

## 8. Applying a proofread report
A quarterly scheduled proofread (15th of Jan, Apr, Jul, Oct) runs in a fresh session, reports only,
and sends Andres a findings list. When he brings that list to a session to fix:
- Verify each finding against its source before changing anything; the proofreader can be wrong.
  Say which findings you rejected and why.
- Edit the layer the card actually displays (see section 1), in source/<key>.html, then copy it to
  the working page that is published to the artifact.
- Perspective text lives in tools/review/persp_<key>.py (tools/review/rrmm_review.py for RRMM).
  Edit there and rebuild with build_persp.py (or rrmm_review.py); never hand-edit the rendered
  <details class="review"> block, which the next rebuild overwrites.
- Render every changed page in a headless browser, confirm each corrected text appears and the old
  text is gone, with no script errors. Then publish as in step 4.
- Do not apply fixes on the 1st or 2nd of a month, when the topic updates and health check run.

## 9. Primary bone lymphoma (key `pbl`): what is different
Andres asked for this niche topic on Nov 11, 2026. It is an evidence map, not a list of trials.
- Scope: adults; true primary bone lymphoma only (no secondary bone involvement, no pediatric series, no primary
  bone marrow lymphoma). Two context studies of any skeletal involvement (DSHNHL, Held 2013; Ghione 2024) are
  labelled as context on their cards; do not add more of these without asking Andres.
- Edit `tools/pbl/pbl_data.py` (entries `T`, `REG`, `CORE`, `UNKNOWN`) and `tools/pbl/ft.json` (PMID -> full-text
  link, same format as `FT`), then rebuild; never hand-edit the page:
  `python3 tools/pbl/build_pbl.py <page>`; `cd tools && python3 review/build_persp.py pbl <page> &&
  python3 review/install_persptint.py <page>`. The builder derives the page from `source/flr.html`, so run it from
  a current clone. Update `CHECKED` in build_pbl.py on each run that changes the page.
- Entry fields: `ph` is the study-design label (one of DESIGNS), `hist` is DLBCL | Mixed | Non-DLBCL, `df` the
  definition of primary bone lymphoma the study used ("Not stated in abstract." when so), `pf` prognostic factors,
  `q` limitations, `ov` cohort overlap (IELSG-14 papers share one 499-patient database; all SEER papers overlap).
- Inclusion: published since 2000, about 20 or more adults with primary bone lymphoma; smaller series or a case
  report only where nothing larger exists (circulating tumor DNA, non-DLBCL histologies, PET). Always look for
  anything on circulating tumor DNA, unifocal versus multifocal disease, and radiotherapy after rituximab-based
  chemoimmunotherapy. Reviews and single case reports otherwise go under "Worth a look (not added)".
- Search: the PubMed query is in the page's methods footer; in the window since the last update add
  `AND <from>:<to>[edat]`. Check `CommentIn` for every entry.
- Trials to watch, New drugs to watch and Drug mechanisms: Andres chose to leave them off. The tabs are in the
  page but hidden while `WATCH.items`, `NEWD.items` and `MOAMAP` are empty; they appear by themselves if an entry
  is added. At each update search ClinicalTrials.gov for "primary bone lymphoma", "lymphoma of bone" and
  "osteolymphoma"; add a dedicated ongoing trial to `WATCH` in build_pbl.py if one appears, and tell Andres.
- Perspective: tools/review/persp_pbl.py (no timeline). Andres's position: consolidative radiotherapy after
  chemoimmunotherapy is the standard approach, with Rezazadeh 2024 and its editorial as the challenge to it.
  Keep that framing unless he changes it. He approved the Perspective on Nov 11, 2026 and it is live on the website:
  the usual Perspective rules apply (small factual edits go live; rewriting a section needs his approval).
- Core studies: Andres decided on Nov 11, 2026 that this topic has none. `CORE` stays `[]`, the "★ Core" filter
  chip is removed by build_pbl.py, and updates should not suggest core studies.
- topics.json count word is "studies". The loader gives the group "Lymphoma: rare presentations" its own colour.

## 10. Richter transformation (key richter): what is different
- Scope (Andres, Nov 12, 2026): initial management and relapse are one topic, because results at relapse are poor with every
  approach and no standard exists at either point. Do not split it.
- Inclusion rule. There are no randomized trials, so the phase 2 bar of section 2 does not apply here. Add: prospective trials
  with a Richter transformation cohort of about 9 or more patients, whatever the journal; retrospective, registry or genomic
  studies that are large for this disease (about 50 or more patients, or smaller only when nothing larger exists on that question)
  or that change prognosis or practice; consensus statements and guidelines. Meeting-only results are not cards. The first
  randomized trial to report (PIRAMID, CLLRT2, STELLAR) is added whatever the journal.
- Categories: bio (risk, biology & diagnosis), chemo (chemoimmunotherapy & transplantation), target (BTK, BCL2 & checkpoint
  inhibitors), cell (bispecific antibodies & CAR T cells), hod (Hodgkin variant). Results that mix CLL and Richter patients must
  say which numbers are for Richter transformation.
- Regulatory: no drug has an approval specific to Richter transformation. Cards say "not approved for Richter transformation";
  if an agency approves one, replace that note with the fact, date and supporting trial, and add a news item.
- Guidelines: statements come from the EHA 2026 guidelines (Hemasphere 2026, full text in PubMed Central; a new edition is planned
  every year: update the "EHA guidelines" card and the gl rows when it appears) and the ERIC 2025 consensus. NCCN is "not checked".
- Trials to watch: only one phase 3 trial exists, so the list also holds randomized and single-arm phase 2 trials of regimens that
  could change practice (about 6-10 items); the note on the tab says so.
- New drugs to watch: its own list, tools/newdrugs/richter.json, not shared with cllu/cllr. Only agents or regimens without a
  peer-reviewed report in Richter transformation; when one is published, it becomes a card and moves to "grad".
- Perspective (tools/review/persp_richter.py): approved by Andres on Nov 12, 2026 and live on the website. The usual Perspective rules apply
  (small factual edits go live and are listed in the summary; rewriting a section needs his approval).
- CORE chosen by Andres on Nov 15, 2026 (see the page); never add or remove names yourself. topics.json count word is "studies".
- Drug mechanisms: Andres approved the PD-1/PD-L1 (pd1) and blinatumomab (cd19tce) descriptions on Nov 12, 2026.
- Papers Andres supplied (Nov 12, 2026): the BRUIN, MOLTO and EPCORE CLL-1 cards were completed from the full papers; GIVeRS
  (Tadmor, Haematologica 2026, ahead of print: update the citation when it gets volume and pages; its registry record is
  NCT04939363, although the paper's front matter prints the MOLTO number) and copanlisib-nivolumab (Shouse, Haematologica 2026)
  were added as cards; the DESCAR-T registry letter (Bensaber, Br J Haematol 2025; 15 patients) is a related paper (`rel`) on
  the international CAR T-cell card, since it is below the size rule for a card of its own.

## 11. Waldenström macroglobulinemia / lymphoplasmacytic lymphoma (key wm): what is different
- Scope (first build, Nov 14, 2026; Andres has not yet reviewed it): untreated and relapsed disease are one topic, because most trials
  enrolled both. IgM MGUS and the IgM-related disorders (neuropathy, cold agglutinin disease, cryoglobulinemia, AL amyloidosis) are not covered.
- Inclusion rule. Only a few randomized trials exist, so the phase 2 bar of section 2 is replaced by: every phase 3 or randomized trial
  with a full report; phase 2 trials that were the basis of an FDA or EMA approval or that defined a regimen in current use or named in
  the International Workshop (IWWM) consensus, whatever the journal; and the consensus definition, response criteria, prognostic models
  and genomic studies on which trials and practice rest. Meeting-only results are not cards. Other phase 2 trials go under
  "Worth a look (not added)".
- Categories: btk (BTK inhibitors & venetoclax), chemo (rituximab, chemoimmunotherapy & transplantation), pi (proteasome inhibitor
  combinations), risk (definition, risk & biology). Default sort is category, newest first, in that order.
- Regulatory: only ibrutinib (with or without rituximab) and zanubrutinib are approved for this disease in the US. Cards of other drugs
  say "not approved for Waldenström macroglobulinemia"; if an agency approves one (pirtobrutinib, sonrotoclax, iopofosine I 131,
  venetoclax), replace the note with the fact, date and supporting trial, and add a news item.
- Guidelines: rows cite the IWWM-11 (Semin Hematol 2023) and IWWM-12 (Semin Hematol 2025) consensus reports, from their abstracts.
  NCCN is "not checked". When a new workshop report or an ESMO or EHA guideline appears, update the rows and the consensus card.
- Trials to watch: only two phase 3 trials are registered, so the list also holds randomized and single-arm phase 2 trials of regimens
  that could change practice (about 6-10 items); the note on the tab says so. Names come from the registry (S2005 is a secondary ID).
- New drugs to watch: its own list, tools/newdrugs/wm.json. Two entries (sonrotoclax, loncastuximab tesirine) had no figures verified
  from a primary source at the first build: fill them in when the abstract or paper can be read.
- Perspective (tools/review/persp_wm.py): approved by Andres (Nov 14, 2026); the usual Perspective rules apply.
- Added at Andres's request (Nov 14, 2026), outside the inclusion rule: ibrutinib-venetoclax (Castillo 2024, final report 2026),
  tirabrutinib, orelabrutinib, zanubrutinib phase 1/2 (Trotman), ibrutinib in Bing-Neel syndrome, ZID (Xiong 2025) and the
  pooled ibrutinib-rituximab vs ibrutinib analysis (Guijosa 2025) (data: tools/wm/wm_entries_2026_11b.py). He declined
  everolimus (Ghobrial 2010) and transformed WM (Durot 2017): do not add them.
- MAINTAIN (StiL NHL7-2008) is the one card from a meeting abstract (ASH 2019, Blood 2019;134 Suppl 1:343), added at Andres's
  request: it has p:0, murl (the abstract's DOI link) and meet:1, which show the source link to the abstract and the tag
  "✓ meeting abstract" (tools/wm/patch_meeting.py adds the support). Skip p:0 when collecting PMIDs. When a full paper appears
  in PubMed, replace c, p and the result with the paper's, remove murl and meet, and add a news item.
- CORE chosen by Andres on Nov 15, 2026 (see the page); never add or remove names yourself. topics.json count word is "studies".
- Open items: the EU approval date of ibrutinib, the regulatory status of pirtobrutinib and the Chinese approval status of
  orelabrutinib for this disease are marked "verify". The StiL NHL 1-2003 subgroup and the DRC final analysis were completed
  from the full papers (Nov 14, 2026).

## 12. Marginal zone lymphomas (key mzl): what is different
- Scope (first build, Nov 14, 2026, at Andres's request; he has not yet reviewed it): one topic, with gastric MALT lymphoma, non-gastric MALT lymphoma,
  nodal and splenic marginal zone lymphoma kept apart. Primary cutaneous and pediatric nodal marginal zone lymphoma are not covered.
- Categories and overlap. Many trials, above all the older ones and all the recent drug trials, enrolled more than one subtype. Categories: gastric,
  ngmalt, malt (MALT lymphoma, gastric and non-gastric together), nodal, splenic, mixed (trials across subtypes). Put a study in a subtype category only
  when it enrolled that subtype alone (or almost alone); otherwise use malt or mixed. Every entry needs `sub`: the subtypes enrolled, with the number of
  patients of each when the abstract or full paper gives it ("not reported in abstract" otherwise). Entries in malt and mixed, and subtype entries that
  also enrolled another subtype, need `also`: the list of subtype keys (gastric, ngmalt, nodal, splenic) enrolled; "extranodal" without detail counts as
  gastric and ngmalt. A subtype filter shows entries whose `s` or `also` matches. Do not use "all" as a category key (it is the key of the All filter).
  Results of trials that mix follicular and marginal zone lymphoma must say which numbers are for marginal zone lymphoma.
- Inclusion rule. Few randomized trials exist, so the phase 2 bar of section 2 is replaced by: every phase 3 or randomized trial with a full report that
  enrolled marginal zone lymphoma; phase 2 trials that were the basis of an FDA or EMA approval or that defined a regimen or drug class in current use,
  whatever the journal; the cohort studies of antibiotic, antiviral and radiation treatment on which practice rests; consensus statements, prognostic
  scores and genomic studies of each subtype. Meeting-only results are not cards. Other papers go under "Worth a look (not added)".
- Regulatory (US, confirmed Nov 14, 2026): zanubrutinib (accelerated, September 14, 2021), lenalidomide with rituximab (May 28, 2019) and lisocabtagene
  maraleucel (December 4, 2025) are approved for relapsed marginal zone lymphoma; ibrutinib (accelerated January 18, 2017; withdrawn December 18, 2023)
  and umbralisib (accelerated February 5, 2021; withdrawn June 1, 2022) are not. Cards of other drugs say "not approved for marginal zone lymphoma".
  EU statements and the copanlisib withdrawal are marked "verify".
- Guidelines: rows refer to the ESMO 2020 guideline (Zucca, Ann Oncol 2020) and its corrigendum, checked against the full text Andres supplied
  (Nov 14, 2026), with ESMO levels of evidence in brackets; NCCN is "not checked". When a new ESMO, EHA or BSH guideline appears, recheck the rows.
- Trials to watch: phase 3 trials plus up to three randomized or large phase 2 trials. New drugs to watch: its own list, tools/newdrugs/mzl.json; the
  BTK degrader and sonrotoclax entries had no figures verified from a primary source at the first build.
- Perspective (tools/review/persp_mzl.py): approved by Andres (Nov 14, 2026) and live on the website; the usual Perspective rules apply.
- Added at Andres's request (Nov 14, 2026), outside the inclusion rule: AGMT MALT-2 (lenalidomide-rituximab in MALT lymphoma, Kiesewetter, Blood 2017,
  a letter without an abstract: its figures come from the ASH 2015 final results, abstract 3973, and the ClinicalTrials.gov results record NCT01611259;
  checked against the letter itself on Nov 15, 2026 and marked "full paper"), CITADEL-204 (parsaclisib), orelabrutinib ICP-CL-00104 (Deng) and the
  rituximab series in splenic disease of Tsimberidou (Cancer 2006) and Else (Br J Haematol 2012) (data: tools/mzl/mzl_entries_2026_11b.py, applied by
  tools/mzl/add_mzl_entries.py). The Chinese approval of orelabrutinib (April 20, 2023) is from published reports and marked "verify".
- CORE chosen by Andres on Nov 15, 2026 (see the page); never add or remove names yourself. topics.json count word is "studies". Default sort is category, newest first, in the order above.
- Full papers Andres supplied (Nov 14, 2026; values marked "full paper", applied by tools/mzl/mzl_fullpaper_2026_11.py): MALT2008-01 long-term
  letter, Kalpadakis Blood 2018 letter, IELSG-19 final report (site proportions), the marginal zone subgroups of StiL NHL 1-2003, BRIGHT, FoRT
  (long-term report) and CHRONOS-3, and the ESMO 2020 guideline: keep these values unless a newer paper supersedes them. On Nov 15, 2026 he also supplied the
  GELA grading letter (Copie-Bergman, Gut 2003, PMID 14570741) and the AGMT MALT-2 letter (Kiesewetter, Blood 2017, PMID 27879257); their cards are completed from the letters
  (tools/mzl/mzl_fullpaper_2026_11c.py) and no PDFs are outstanding for this topic. The marginal
  zone cohort of inMIND had no report: add it when published.

## 13. AL amyloidosis (key al): what is different
- Scope (first build, Nov 15, 2026, at Andres's request): systemic immunoglobulin light chain amyloidosis, grouped with the
  myeloma topics on the website. Andres asked for emphasis on diagnosis, prognostic markers, cardiac staging and management, and in particular on the
  diagnostic studies that distinguish AL from other types of amyloidosis. Localized AL amyloidosis, IgM-related AL amyloidosis and supportive care have no
  cards of their own; ATTR treatment is not covered (ATTR appears only as the main differential diagnosis).
- Categories: diag (diagnosis & amyloid typing), risk (staging, prognosis & response criteria), front (newly diagnosed: plasma cell-directed therapy &
  transplantation), rel (relapsed disease), fib (fibril-directed therapy). Default sort is category, newest first, in that order.
- Inclusion rule. Few randomized trials exist, so the phase 2 bar of section 2 is replaced by: every phase 3 or randomized trial with a full report;
  phase 2 trials that defined a regimen in current use or were the basis of an approval or guideline recommendation, whatever the journal; large
  multicentre cohort studies that defined a regimen or the outcome of a high-risk group (for example stage IIIb); and the diagnostic, typing, staging and
  response studies on which trials and practice rest (validated in more than one cohort, or adopted by ISA, EHA-ISA or ESC documents). Meeting-only
  results are not cards. Other papers go under "Worth a look (not added)".
- Regulatory (US, confirmed Nov 15, 2026): daratumumab-hyaluronidase with bortezomib, cyclophosphamide and dexamethasone is the only approved therapy
  (accelerated approval January 15, 2021; traditional approval November 19, 2025, on MOD-PFS and OS; not recommended for NYHA IIIB/IV or Mayo stage
  IIIB outside trials; European Commission approval June 2021). Cards of other drugs say "not approved for AL amyloidosis"; if an agency approves one,
  replace the note with the fact, date and supporting trial, and add a news item. Birtamimab: AFFIRM-AL missed its primary end point (sponsor report,
  May 2025; HR 0.915) and development stopped; add the peer-reviewed report to the VITAL card when it appears. Anselamimab: regulatory status after CARES
  is marked "verify".
- Guidelines: treatment rows cite the EHA-ISA 2023 non-transplant guideline (Wechalekar, Amyloid 2023, open access; checked against the full text,
  Nov 15, 2026), transplant rows the EHA-ISA 2022 transplant guideline (abstract only), diagnostic rows the ESC 2021 position statement (its algorithm
  checked against published summaries; the full text could not be opened). NCCN is "not checked". When a new EHA-ISA, ISA or IMWG document appears,
  recheck the rows.
- Trials to watch: phase 3 trials plus up to three phase 2 trials designed to support an approval (search ClinicalTrials.gov with query.cond "AL
  amyloidosis" and "light chain amyloidosis"). New drugs to watch: its own list, tools/newdrugs/al.json (BCMA CAR T cells, BCMA×CD3 bispecific
  antibodies, belantamab mafodotin); agents approved in myeloma count as new here. When a BCMA-directed trial in AL amyloidosis publishes a phase 2 or 3
  report that meets the rule, it becomes a card and moves to "grad".
- Drug mechanisms: new class `fibril` (fibril-directed antibodies and doxycycline; review Wang, Blood Rev 2024), approved by Andres (Nov 15, 2026).
- Perspective (tools/review/persp_al.py): approved by Andres (Nov 15, 2026) and live; the usual Perspective rules apply (small factual edits go live and
  are listed in the summary; rewriting a section needs his approval).
- CORE chosen by Andres on Nov 15, 2026 (see the page); never add or remove names yourself. topics.json count word is "studies".
- Prognosis tab (added Nov 15, 2026 at Andres's request; data tools/prognosis/al_entries.py). Established: the 13 entries of the risk category, each with a
  PROG record; the inclusion wording names ISA, EHA-ISA or ESC consensus. PROGMAP (design-level use confirmed from the abstracts): ANDROMEDA (response
  criteria as primary end point; stage IIIb excluded), BMDex vs MDex (Mayo 2004 stratification; IIIb excluded), EMN22 (IIIb only), CARES (stage IIIa or IIIb)
  and the doxycycline trial (Mayo 2004 stage II-III). VITAL's stage IV finding was post hoc and is not linked. Markers to watch: its own list,
  tools/prognosis/al_markers.json (light chain N-glycosylation on MASS-FIX; FLC mass spectrometry negativity). Light chain glycosylation had no new clinical
  validation study after 2022 at the first build: apply the 24-month rule at the first update. Worth a look (not added): GDF-15 (Kastritis, Blood 2018;
  Athens and Pavia cohorts, no later validation found) and clonal circulating plasma cells (Sidana, Leukemia 2018; one Mayo cohort).
- Values at the first build were checked against abstracts only; values not in an abstract say "not reported in abstract". Andres supplied the PDFs of
  Jaccard (N Engl J Med 2007), the CyBorD European study (Palladini, Blood 2015) and the doxycycline trial (Shen, Circulation 2022) on Nov 15, 2026; their
  hazard ratio, follow-up and toxicity values are marked "(full paper)". No PDFs outstanding.
- Open items: the European Commission approval date of daratumumab (given as June 2021) and anselamimab's regulatory status are marked "verify";
  Andres is checking them.

## 14. Papers Andres supplied as PDFs on Nov 15, 2026
Values marked "(full paper)" and applied by tools/review/fullpaper_2026_11_15.py (rerunnable): untreated DLBCL (ECOG 4494, MInT, FLYER,
Alizadeh, Hans, R-IPI), relapsed DLBCL (CORAL) and Waldenström (ASPEN primary report, WM1, ECWM-1). Keep these values unless a newer paper supersedes
them. Where a paper reports no hazard ratio, the card says so rather than "not reported in abstract". Also supplied the same day: the two marginal zone
letters (section 12).

## 15. Papers Andres supplied as PDFs on Nov 15, 2026 (second batch)
Values marked "(full paper)" and applied by tools/review/fullpaper_2026_11_16.py (rerunnable): relapsed DLBCL (BELINDA), AL amyloidosis (VITAL, CARES)
and Waldenström (Treon, ibrutinib in previously treated disease). Keep these values unless a newer paper supersedes them. Treon 2015 and CARES report no
median follow-up (the cards give treatment duration and the analysis timing instead). No PDFs outstanding for these four.

## 16. From the meetings (myeloma topics smm, ndmm, rrmm; Andres approved Dec 21, 2026)
A tab after Drug mechanisms, labelled "not yet peer-reviewed", listing selected abstracts from major meetings. Data: `tools/meetings/<key>.json`
(one file per topic); installer: `python3 tools/meetings/install_meettab.py tools/meetings/<key>.json source/<key>.html` (rerunnable; it also adds the
CSS, the tab button, the panel, the renderer and one methods-footer sentence). Do not extend it to other topics without Andres's approval.
- When: an extra pass after each ASH (December), ASCO (late May/June), EHA (June), IMS (September) and ESMO (October) meeting, and at the first
  scheduled update after a meeting if no extra pass ran. The first run was ASH 2026 (pilot Dec 17, approved Dec 21).
- Shortlist per topic: 3-8 abstracts that matter for the topic, chosen from signals of the meeting itself: plenary and late-breaking abstracts; oral
  presentations in the topic's sessions; phase 3 or registrational phase 2 results; new results of trials already on the page (its `T` list and
  `WATCH`, including overall survival or longer follow-up); the meeting's official highlights. Fewer than 3 is fine when nothing else qualifies (say so).
- Sources: the meeting's own abstract pages and program (ASH: onlineprogram.hematology.org and the Blood supplement; ASCO, EHA, IMS, ESMO: their abstract
  sites) and the society's own press releases. Never company press releases, investor news or company "medical connect" pages. News sites may be used only
  to find abstracts, never as the source of a number. When a figure could only be taken from the society's press release, say so in the item.
- Item fields: `n` trial name (from the abstract or registry) with first author, `abs` abstract number and session type, `url` abstract page, `doi` (fill
  in when the abstract is indexed in the journal supplement; ASH 2026 DOIs were not yet indexed on Dec 21, 2026), `ph`, `d` (NCT, design, N, follow-up),
  `r` key result as stated in the abstract, `tox` safety, `why` one line, `st` status ("Awaiting full publication"), optional `card` [slug, label] for
  the trial's card or a closely related card on the page. Numbers follow the verification rules of section 3 against the abstract.
- Published simultaneously: an abstract published as a full paper at the meeting is not an item; list it under `simul` (name, abstract, one line, PubMed
  link) and handle the paper through the normal update as a card (new entry, or an update of the existing card).
- Lifecycle, at every scheduled update: when a full paper of an item appears, add or update its card as usual, then set the item's `st` to "Published",
  `card_new` to true and `card` to the new card; remove items 24 months after the meeting if no paper has appeared, and drop "Published" items at the next
  meeting pass after their card is live. Remove a meeting's heading when it has no items left. Keep `simul` only for the newest meeting.
- After editing: run the installer on each changed page, then publish as in section 4 (republish to the artifact, `tools/to_weebly.py`, copy to
  `source/`, `topics.json`, `build_index.js`). A news item only for a meeting whose items include a phase 3 result.
- Tell Andres: the shortlist per topic with links, the simultaneous publications, and anything left out with the reason ("Worth a look (not added)").
