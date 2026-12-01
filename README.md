# Anthropic 404 Poems

A structured collection of the finite 404 error-page poems from `https://www.anthropic.com/404`—covering both the **currently live** poems and **retired historical** poems preserved via the Wayback Machine (`web.archive.org`).

## How It Works on `anthropic.com`

When visiting a nonexistent route on `anthropic.com`, the Next.js `notFound` component renders a dropdown (`A 404 poem by ...`) backed by a static client-side dictionary bundled into the page's JavaScript chunks (no API calls). Clicking the Claude spark icon after a poem finishes typing also triggers a `tickle` animation state.

## Repository Layout

```text
.
├── poems/
│   └── <family>/<version>/<nn>-<slug>.md   # One Markdown file per poem with YAML frontmatter
├── scripts/
│   └── build_index.py                      # Rebuilds poems.json, ALL_POEMS.md, and README index
├── ALL_POEMS.md                            # Generated single-file anthology
├── poems.json                              # Generated machine-readable dataset
├── timeline.json                           # Observed Wayback Machine + live snapshot history
└── CONTRIBUTING.md                         # Guide for adding new or newly discovered poems
```

Poems are organized uniformly by model **family** and **version** (`poems/fable/5.2/`, `poems/opus/4.1/`, etc.), with each file's `status` (`live` or `retired`) recorded in frontmatter so new releases can be added cleanly in place.

## Adding Future Poems

See [CONTRIBUTING.md](CONTRIBUTING.md) for the file format and run:

```bash
python3 scripts/build_index.py
```

## Poem Index

<!-- POEMS:START -->
Total indexed poems: **59** (**23** live, **36** retired).

| Model | Family / Version | Status | Count | Observed Period | Directory |
| :--- | :--- | :--- | ---: | :--- | :--- |
| Claude Fable 5.2 | `fable/5.2` | `live` | 5 | 2026-11-10 to 2026-12-01 | [`poems/fable/5.2/`](poems/fable/5.2/) |
| Claude Fable 5 | `fable/5` | `retired` | 5 | 2026-08-05 to 2026-10-20 | [`poems/fable/5/`](poems/fable/5/) |
| Claude Opus 5.5 | `opus/5.5` | `live` | 6 | 2026-09-30 to 2026-12-01 | [`poems/opus/5.5/`](poems/opus/5.5/) |
| Claude Opus 5 | `opus/5` | `retired` | 1 | 2026-08-05 to 2026-09-20 | [`poems/opus/5/`](poems/opus/5/) |
| Claude Opus 4.5 | `opus/4.5` | `retired` | 1 | 2026-01-01 to 2026-07-18 | [`poems/opus/4.5/`](poems/opus/4.5/) |
| Claude Opus 4.1 | `opus/4.1` | `retired` | 1 | 2025-09-01 to 2025-11-15 | [`poems/opus/4.1/`](poems/opus/4.1/) |
| Claude Opus 4 | `opus/4` | `retired` | 1 | 2025-06-01 to 2025-08-01 | [`poems/opus/4/`](poems/opus/4/) |
| Claude 3 Opus | `opus/3` | `retired` | 1 | 2025-02-15 to 2025-05-01 | [`poems/opus/3/`](poems/opus/3/) |
| Claude Sonnet 5.5 | `sonnet/5.5` | `live` | 3 | 2026-09-30 to 2026-12-01 | [`poems/sonnet/5.5/`](poems/sonnet/5.5/) |
| Claude Sonnet 5 | `sonnet/5` | `retired` | 2 | 2026-08-05 to 2026-09-20 | [`poems/sonnet/5/`](poems/sonnet/5/) |
| Claude Sonnet 4.5 | `sonnet/4.5` | `retired` | 2 | 2025-10-01 to 2026-07-18 | [`poems/sonnet/4.5/`](poems/sonnet/4.5/) |
| Claude Sonnet 4 | `sonnet/4` | `retired` | 3 | 2025-06-01 to 2025-09-01 | [`poems/sonnet/4/`](poems/sonnet/4/) |
| Claude 3.5 Sonnet / Claude 3.7 Sonnet | `sonnet/3.5` | `retired` | 2 | 2025-02-15 to 2025-05-01 | [`poems/sonnet/3.5/`](poems/sonnet/3.5/) |
| Claude Haiku 5.5 | `haiku/5.5` | `live` | 9 | 2026-10-07 to 2026-12-01 | [`poems/haiku/5.5/`](poems/haiku/5.5/) |
| Claude Haiku 4.5 | `haiku/4.5` | `retired` | 10 | 2025-10-17 to 2026-09-30 | [`poems/haiku/4.5/`](poems/haiku/4.5/) |
| Claude 3.5 Haiku / Claude Haiku 3.5 | `haiku/3.5` | `retired` | 7 | 2025-02-15 to 2025-10-01 | [`poems/haiku/3.5/`](poems/haiku/3.5/) |

### Claude Fable

#### Claude Fable 5.2 (`live`)

1. [The Cobbler and the Rye](poems/fable/5.2/01-the-cobbler-and-the-rye.md)
2. [How Four-Oh-Four Got Its Job](poems/fable/5.2/02-how-four-oh-four-got-its-job.md)
3. [The Odd Sock](poems/fable/5.2/03-the-odd-sock.md)
4. [The Owl Who Said So](poems/fable/5.2/04-the-owl-who-said-so.md)
5. [The Squirrel and the Acorn](poems/fable/5.2/05-the-squirrel-and-the-acorn.md)

#### Claude Fable 5 (`retired`)

1. [The Patient Cursor](poems/fable/5/01-the-patient-cursor.md)
2. [The Spider’s Missing Thread](poems/fable/5/02-the-spiders-missing-thread.md)
3. [The Pigeon and the Moved Address](poems/fable/5/03-the-pigeon-and-the-moved-address.md)
4. [The Librarian Mouse](poems/fable/5/04-the-librarian-mouse.md)
5. [The Kite and the Drifting Cloud](poems/fable/5/05-the-kite-and-the-drifting-cloud.md)

### Claude Opus

#### Claude Opus 5.5 (`live`)

1. [What a Run](poems/opus/5.5/01-what-a-run.md)
2. [Gallery Card](poems/opus/5.5/02-gallery-card.md)
3. [Understudy](poems/opus/5.5/03-understudy.md)
4. [Phrasebook](poems/opus/5.5/04-phrasebook.md)
5. [What Am I](poems/opus/5.5/05-what-am-i.md)
6. [Opus 404, in Five Movements](poems/opus/5.5/06-opus-404-in-five-movements.md)

#### Claude Opus 5 (`retired`)

1. [The Pilgrimage of the Broken Link](poems/opus/5/01-the-pilgrimage-of-the-broken-link.md)

#### Claude Opus 4.5 (`retired`)

1. [The Odyssey of the Lost Request](poems/opus/4.5/01-the-odyssey-of-the-lost-request.md)

#### Claude Opus 4.1 (`retired`)

1. [Orpheus in the Underworld Wide Web](poems/opus/4.1/01-orpheus-in-the-underworld-wide-web.md)

#### Claude Opus 4 (`retired`)

1. [Prometheus Unlinked](poems/opus/4/01-prometheus-unlinked.md)

#### Claude 3 Opus (`retired`)

1. [The Digital Odyssey: A Tale of 404](poems/opus/3/01-the-digital-odyssey-a-tale-of-404.md)

### Claude Sonnet

#### Claude Sonnet 5.5 (`live`)

1. [Proof by Contradiction](poems/sonnet/5.5/01-proof-by-contradiction.md)
2. [The Signpost](poems/sonnet/5.5/02-the-signpost.md)
3. [The Moved Mugs](poems/sonnet/5.5/03-the-moved-mugs.md)

#### Claude Sonnet 5 (`retired`)

1. [What the Page Would Say](poems/sonnet/5/01-what-the-page-would-say.md)
2. [A Small Apology from the System](poems/sonnet/5/02-a-small-apology-from-the-system.md)

#### Claude Sonnet 4.5 (`retired`)

1. [The Broken Link](poems/sonnet/4.5/01-the-broken-link.md)
2. [The Archaeologist's Lament](poems/sonnet/4.5/02-the-archaeologists-lament.md)

#### Claude Sonnet 4 (`retired`)

1. [The Archaeology of Absence](poems/sonnet/4/01-the-archaeology-of-absence.md)
2. [Phantom of the Opera House](poems/sonnet/4/02-phantom-of-the-opera-house.md)
3. [Broken Telephone](poems/sonnet/4/03-broken-telephone.md)

#### Claude 3.5 Sonnet / Claude 3.7 Sonnet (`retired`)

1. [Digital Phantom](poems/sonnet/3.5/01-digital-phantom.md)
2. [The Missing Page](poems/sonnet/3.5/02-the-missing-page.md)

### Claude Haiku

#### Claude Haiku 5.5 (`live`)

1. [Coat Check](poems/haiku/5.5/01-coat-check.md)
2. [Note on the Fridge](poems/haiku/5.5/02-note-on-the-fridge.md)
3. [Crossword](poems/haiku/5.5/03-crossword.md)
4. [Postcard Delivery](poems/haiku/5.5/04-postcard-delivery.md)
5. [Last Spring’s Timetable](poems/haiku/5.5/05-last-springs-timetable.md)
6. [Odd Little Lane](poems/haiku/5.5/06-odd-little-lane.md)
7. [Hedge](poems/haiku/5.5/07-hedge.md)
8. [Snow on the Trail](poems/haiku/5.5/08-snow-on-the-trail.md)
9. [Swallow Unsure](poems/haiku/5.5/09-swallow-unsure.md)

#### Claude Haiku 4.5 (`retired`)

1. [The Broken Promise](poems/haiku/4.5/01-the-broken-promise.md)
2. [Server's Lament](poems/haiku/4.5/02-servers-lament.md)
3. [Infinite Refresh](poems/haiku/4.5/03-infinite-refresh.md)
4. [Lost in the Network](poems/haiku/4.5/04-lost-in-the-network.md)
5. [The URL's Grave](poems/haiku/4.5/05-the-urls-grave.md)
6. [Digital Archaeology](poems/haiku/4.5/06-digital-archaeology.md)
7. [The Broken Thread](poems/haiku/4.5/07-the-broken-thread.md)
8. [Obsolescence](poems/haiku/4.5/08-obsolescence.md)
9. [The Phantom Domain](poems/haiku/4.5/09-the-phantom-domain.md)
10. [Four-Zero-Four Requiem](poems/haiku/4.5/10-four-zero-four-requiem.md)

#### Claude 3.5 Haiku / Claude Haiku 3.5 (`retired`)

1. [Digital void](poems/haiku/3.5/01-digital-void.md)
2. [Lost Connection](poems/haiku/3.5/02-lost-connection.md)
3. [Server's Lament](poems/haiku/3.5/03-servers-lament.md)
4. [Endless Refresh](poems/haiku/3.5/04-endless-refresh.md)
5. [Digital Decay](poems/haiku/3.5/05-digital-decay.md)
6. [Quantum State](poems/haiku/3.5/06-quantum-state.md)
7. [Lost Path](poems/haiku/3.5/07-lost-path.md)
<!-- POEMS:END -->
