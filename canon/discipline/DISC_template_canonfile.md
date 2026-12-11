---
FILE: DISC_template_canonfile.md
ROLE: Locked template for all canon files
LAST_UPDATED: 2026-10-11
CHANGELOG:
- 2026-10-11 [SWEEP BATCH 2 — CONTROL LAYER — author go]: the scope line names the lowercase folders on disk under canon/ (was the old ALL-CAPS list with INSTITUTIONS/, DIPLOMATIC/ and SAGA/ as folders).
---

# Canon File Template

Every canon file in `canon/` (foundation, language, tei, clans, atlas, timeline, military, institutions, culture, characters, industry, events, dynasties, scenes, registers, indices, discipline) follows this structure.

## Template

```
---
FILE: PREFIX_topic.md
FOLDER: TARGET_FOLDER/
ROLE: One-line description of what this file holds
LAST_UPDATED: YYYY-MM-DD
CHANGELOG:
- YYYY-MM-DD: Initial migration from SOURCE_FILE §SECTION
- YYYY-MM-DD: (later edit) — what changed
CROSS_REFS:
- path/to/related_file.md (reason for cross-ref)
- path/to/another_file.md (reason)
KEY_TERMS:
- TermA
- TermB
- TermC
---

# Document Title

## Major Section 1

(narrative content in compact Markdown — bullets over tables when both work, concise prose, no decorative whitespace)

## Major Section 2

(...)
```

## Field rules

- **FILE**: must match actual filename
- **FOLDER**: target folder path (canonical)
- **ROLE**: one line, ≤120 chars, describes purpose
- **LAST_UPDATED**: ISO date of most recent edit
- **CHANGELOG**: append-only log; oldest entry first; every meaningful edit gets an entry
- **CROSS_REFS**: every file whose canon should stay consistent with this one. Format: `path/to/file.md (reason)`. Following cross-refs and verifying consistency is required on every edit.
- **KEY_TERMS**: bullet list of canon terms locked in this file (used by sub-index for fast lookup)

## Body rules

- Headers use `## Major Section`, `### Sub-section`, `#### Detail` — keep depth ≤4
- Headers should be unique-greppable strings (avoid generic "Overview" repeated across files)
- Prefer bullet lists over tables for short data
- Tables only when comparing 3+ items across 3+ attributes
- No decorative `---` rules in body (frontmatter delimiter is the only allowed ---)
- Concise prose; no boilerplate; no meta-commentary

---
