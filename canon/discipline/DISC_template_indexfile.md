---
FILE: DISC_template_indexfile.md
ROLE: Locked template for sub-index files
LAST_UPDATED: 2026-05-07
---

# Index File Template

Every sub-index in `FOUNDATION/`, `LANGUAGE/`, `TEI/`, `CLANS/`, `ATLAS/`, `TIMELINE/`, `MILITARY/`, `INSTITUTIONS/`, `DIPLOMATIC/`, `CULTURE/`, `CHARACTERS/`, `SAGA/`, `CHECKPOINTS/` follows this structure.

## Template

```
---
FILE: PREFIX_index.md
FOLDER: TARGET_FOLDER/
ROLE: Sub-index for TARGET_FOLDER — every locked term/concept/file
LAST_UPDATED: YYYY-MM-DD
COVERS_FILES: N (count of files indexed)
---

# FOLDER_NAME — Sub-Index

## Files in this folder

- `PREFIX_topicA.md` — one-line description
- `PREFIX_topicB.md` — one-line description

## Locked terms (alphabetical)

- **TermA** → `PREFIX_topicX.md` §section
  Cross-refs: `path/to/other_file.md`
- **TermB** → `PREFIX_topicY.md` §section
- **TermC** → `PREFIX_topicZ.md` §section

## Categories (optional, for folders with thematic groupings)

### Category 1
- TermA, TermB, TermC

### Category 2
- TermD, TermE
```

## Field rules

- **COVERS_FILES**: integer count of files this index references; updated whenever a file is added/removed
- Locked terms: alphabetized; one per line; format `**Term** → \`file.md\` §section`
- Optional cross-refs sub-line below each term when the term spans multiple files
- Categories optional — used only when terms group naturally (e.g., LR_index by stratum, TEI_index by Cat A/B/C/member-nation)

## Compactness rules

- One entry per line where possible
- Avoid prose; this is a lookup table, not narrative
- No tables (bullets are more compact for term-lookup)

---
