# Featured-snippet worksheet — Fernwood Home (DIY content hub)

Prepared: 2026-02-02 · Analyst: R. Vance · Cluster: tiling & plumbing
Sources: manual SERP checks (desktop, logged below) + Search Console
export 2026-01-31. All page notes were taken from raw HTML inspection.

## SERP observation log

| Date checked | Query | Snippet owner | Snippet format | Our rank |
|---|---|---|---|---|
| 2026-01-28 | how to caulk a bathtub | HomeRepair Digest | ordered list, 7 steps | 4 |
| 2026-01-28 | what is backer board | TileDepot Guide | paragraph, 48 words | 6 |
| 2026-01-29 | porcelain vs ceramic tile | FloorCover Weekly | table, 6 rows | 5 |
| 2026-01-29 | what is a kitchen work triangle | (none shown) | (no snippet) | 23 |
| 2026-01-30 | how to test water pressure at home | fernwoodhome.com (US) | ordered list, 6 steps | 1 |

## Page notes (current state)

### fernwoodhome.com/tiling/backer-board — target query: "what is backer board"

Current heading: "Backer board basics".
The page opens with 120 words of project narrative ("When we retiled the
Halloran bathroom last spring, we learned the hard way what goes behind
tile…") before the term backer board is first explained — and even then
only inside a materials list ("you will need cement backer board on
studs"). No definition sentence exists anywhere on the page.

### fernwoodhome.com/plumbing/caulk-a-bathtub — target query: "how to caulk a bathtub"

Current heading: "Caulking a tub the right way".
A 45-word preamble ("Before you start, gather your supplies and plan on a
free afternoon; a rushed bead is a redo…") precedes the step list, which
is a bulleted <ul>, not a numbered list:

- Caulk gun should be held at a consistent 45-degree angle
- Bead size of about a quarter inch works for most tub surrounds
- Silicone caulk is what tubs need, not acrylic
- Painter's tape lines are applied by most DIYers before the bead
- The bead is smoothed before a skin forms
- Cure time is what you must respect before using the tub

No step numbers in the HTML; no <ol> tag anywhere on the page.

### fernwoodhome.com/tile/porcelain-vs-ceramic — target query: "porcelain vs ceramic tile"

The comparison is two prose paragraphs. There is no <table> anywhere in
the page; every number lives inside a sentence: porcelain fires hotter
and absorbs less than 0.5% water; ceramic runs $3–$7 per sq ft installed
versus porcelain $5–$12; ceramic suits walls and light-duty floors while
porcelain handles heavy traffic and freeze-thaw cycles.

### fernwoodhome.com/design/kitchen-work-triangle — target query: "what is a kitchen work triangle"

Ranks 23. Article exists but is thin (420 words, no structure).

### fernwoodhome.com/plumbing/test-water-pressure — WE HOLD the snippet

Held since 2025-11-06. Extractable block: <h2>How to test water pressure
at home</h2> directly followed by an <ol> of 6 imperative steps. Block
unchanged since publish; SERP state confirmed 2026-01-30.

## Content calendar proposal (queued for next sprint)

"Convert the water-pressure list into a flowing paragraph and merge it
with the regulator explainer — diversifies the page."
