# Contributing

This repository is structured so new 404 poems—whether newly deployed by Anthropic or recovered from additional historical snapshots—can be added without reorganizing existing directories.

## Adding New Poems

1. Place each poem in `poems/<family>/<version>/<nn>-<slug>.md` (for example, `poems/fable/5.3/01-example-poem.md` or `poems/mythos/5.2/01-example-poem.md`).
2. Use zero-padded numbering (`01-`, `02-`, ...) matching the order in the source bundle.
3. Include the standard YAML frontmatter at the top of the file:

```markdown
---
title: "Poem Title"
model: "Claude Fable 5.3"
family: "fable"
version: "5.3"
status: "live"
first_seen: "YYYY-MM-DD"
last_seen: "YYYY-MM-DD"
---

# Poem Title

*By Claude Fable 5.3*

First line of stanza one,  
second line of stanza one.

First line of stanza two.
```

4. If a new release retires an older set of poems on the live site, update `status: "retired"` and `last_seen` in the retired files, and add the new snapshot to `timeline.json`.
5. Regenerate `poems.json`, `ALL_POEMS.md`, and the index inside `README.md`:

```bash
python3 scripts/build_index.py
```

6. Verify everything is in sync before committing:

```bash
python3 scripts/build_index.py --check
```
