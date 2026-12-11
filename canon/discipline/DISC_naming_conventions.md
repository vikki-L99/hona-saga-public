---
FILE: DISC_naming_conventions.md
FOLDER: canon/discipline/
ROLE: Locked file-naming rules for the canon
LAST_UPDATED: 2026-10-11
CHANGELOG:
- 2026-10-11 [SWEEP BATCH 5 — TIMELINE AGES 1–8 — author rulings 2026-10-11]: the folder table gains `canon/timeline/spine/` (prefix TIMELINE: `TIMELINE_spine.md`, `TIMELINE_spine_2.md` — the spine split, ruling 19).
- 2026-10-11 [SWEEP BATCH 2 — CONTROL LAYER — author go]: matched to the folders on disk — the EV (canon/events/) and DYN (canon/dynasties/) prefixes added beside SC and REG; the clans prefix is CLANS (multi-clan files) and the per-clan CLAN_/HOUSE_ file pattern is retired (no such files exist); the folder table gives the lowercase on-disk paths; capitalization rule corrected (folders are lowercase on disk); FOLDER / CROSS_REFS / KEY_TERMS frontmatter added.
- 2026-10-09 [REGISTERS — AUTHOR GO]: NEW folder `canon/registers/` (prefix **REG**) added to the PREFIX list and the folder table — canon-only lookup tables (`REG_persons.md`, `REG_offices.md`, `REG_presence.md`); index `REG_index.md`.
- 2026-10-06 [AGE 9 — HONARA'S LIFE BACKFILL — AUTHOR GO]: NEW folder `canon/scenes/` (prefix **SC**) added to the PREFIX list and the folder table, with its file pattern `SC_aN_NN_topic.md` (e.g. `SC_a9_01_reception.md`) and its index `SC_index.md` — the narrative scenes layer created 2026-10-06.
- 2026-10-02 [ENGLISH SWEEP — CLAUDE.md §5e]: generic Hona words in the lore converted to English (Keta→Age, Henko/Henkowa→Emperor/Empress, Rankisam→the Roll, Niguko→the sword-nobility, Giko as a class→great clans, generic Tei→province, Honmadai→the Mandate-Seat, Eraho→the sparing custom, Mintai→sanctified dynasty, Kere→house annals, …); names unchanged; the bridge is canon/language/LR_glossary.md.
- 2026-06-25: Dropped the retired per-file `INST_` / `DIPL_` prefixes (institutions and diplomacy are now single files `INSTITUTIONS.md` / `DIPLOMATIC.md`, not prefixed series); added the `INDUSTRY` prefix to PREFIX list + folder table; strengthened the forbidden `__NEW_SAGA___` line (legacy monoliths retired to `_RETIRED_do_not_use/`, never created or regenerated).
CROSS_REFS:
- CLAUDE.md §10 (repo structure; the deep-dive rule for EV_ and DYN_ files)
- [[DISC_template_canonfile]] (the frontmatter each canon file carries)
- [[DISC_template_indexfile]] (index files)
- [[DISC_template_checkpoint]] (checkpoint files)
- [[INDEX_MASTER]] (the folder list these prefixes serve)
- [[SC_index]] (the scene file rules)
KEY_TERMS:
- PREFIX_topic.md filename pattern
- folder prefixes (FR, LR, TEI, CLANS, ATLAS, TIMELINE, EV, DYN, MIL, INDUSTRY, CULT, CHAR, SC, REG, CHK, DISC)
- single-file domains (INSTITUTIONS.md, DIPLOMATIC.md, MILITARY.md)
- province, scene, event, dynasty, index and checkpoint file patterns
- lowercase folders on disk
---

# Canon Naming Conventions

Locked rules for filenames in the canon hierarchy. Predictability over cleverness — I should be able to guess where a file is without checking.

## Filename pattern

`PREFIX_topic.md`

- **PREFIX** = uppercase, denotes folder (FR, LR, TEI, CLANS, ATLAS, TIMELINE, EV, DYN, MIL, INDUSTRY, CULT, CHAR, SC, REG, CHK, DISC; plus the cross-cutting index names INDEX_MASTER and SAGA_index)
- **separator** = underscore `_`
- **topic** = snake_case lowercase, descriptive, no abbreviations except established ones (e.g., `WWII`, `3rdUnification`)
- **extension** = `.md`

## Folder prefixes

| Folder (on disk) | Prefix |
|---|---|
| `canon/foundation/` | FR |
| `canon/language/` | LR |
| `canon/tei/` | TEI |
| `canon/clans/` | CLANS (multi-clan files; no per-clan files) |
| `canon/atlas/` | ATLAS |
| `canon/timeline/` | TIMELINE |
| `canon/timeline/spine/` | TIMELINE — the spine in parts: `TIMELINE_spine.md` (the frame and ERA 1–8), `TIMELINE_spine_2.md` (ERA 9 →) |
| `canon/events/` | EV |
| `canon/dynasties/` | DYN |
| `canon/military/` | MIL (+ `MILITARY.md`) |
| `canon/industry/` | INDUSTRY |
| `canon/culture/` | CULT |
| `canon/characters/` | CHAR |
| `canon/scenes/` | SC |
| `canon/registers/` | REG |
| `canon/institutions/` | none — `INSTITUTIONS.md`, `DIPLOMATIC.md` |
| `canon/indices/` | none — `INDEX_MASTER.md`, `SAGA_index.md` (the planned fiction layer; there is no SAGA folder), `MIGRATION_TRACKER.md` |
| `canon/discipline/` | DISC |
| `checkpoints/` (repo root) | CHK |

**Single-file domains (no per-file prefix series):** institutions and diplomacy are each a single standalone file — `INSTITUTIONS.md` and `DIPLOMATIC.md` (in `canon/institutions/`) — not prefixed `INST_*` / `DIPL_*` series. The old `INST_` / `DIPL_` per-file prefixes are retired. (`MILITARY/` likewise has a top-level `MILITARY.md` alongside its prefixed `MIL_*` files.)

## Provincial file pattern

`TEI_NN_TeiName.md` — NN is the province number (zero-padded to 2 digits), TeiName is the canon name.

Examples:
- `TEI_01_Hokutei.md`
- `TEI_11_Tungning.md`
- `TEI_12_Maratei.md`
- `TEI_17_NaeogiKunaitei.md`
- `TEI_19_HoNankun.md`

Special: `TEI_Taraguka.md` (no number — Imperial Capital District is not numbered).

## Scene file pattern

`SC_aN_NN_topic.md` — narrative scenes in `canon/scenes/`. `aN` is the Age (`a9` = Age 9), NN the scene's number within that Age (zero-padded to 2 digits, in story order), topic snake_case. The folder's index is `SC_index.md`.

Examples:
- `SC_a9_01_reception.md`
- `SC_a9_10_night_of_the_tally.md`
- `SC_index.md`

## Clan files — no per-clan files

The clans live in two multi-clan files, `CLANS_structure.md` and `CLANS_inventory.md`; each great clan's full profile lives in its province (`TEI_`) file. The old per-clan pattern (`CLAN_ClanName.md`, `HOUSE_HouseName.md`) is **retired** — no such file exists, and none is to be created.

## Event and dynasty file pattern

`EV_topic.md` in `canon/events/` and `DYN_housename.md` in `canon/dynasties/` — deep-dive files, created only when the event or house passes the deep-dive rule (2 of 4 tests, CLAUDE.md §10). Topic lowercase.

Examples:
- `EV_hanmei.md`, `EV_road_to_saukai.md`
- `DYN_kura.md`, `DYN_kamora.md`

## Register file pattern

`REG_topic.md` in `canon/registers/` — canon-only lookup tables (e.g. `REG_persons.md`, `REG_offices.md`, `REG_presence.md`); index `REG_index.md`.

## Index file pattern

`PREFIX_index.md` (always `_index` — no `_INDEX` or `_idx`).

## Checkpoint file pattern

`CHK_YYYY-MM-DD-N.md` — ISO date plus sequence-within-day.

Example: `CHK_2026-05-07-1.md`, `CHK_2026-05-07-2.md`

## Capitalization rules

- **Folder names**: lowercase on disk (`canon/discipline/`, `canon/foundation/`, `checkpoints/`). ALL-CAPS labels (DISCIPLINE/, FOUNDATION/) survive only in older `FOLDER:` frontmatter lines and in INDEX_MASTER's headings; they name the folder, not its spelling.
- **Filename PREFIX**: ALL CAPS
- **Filename topic**: snake_case lowercase OR CamelCase for proper nouns
- **Markdown headers within files**: standard sentence case for narrative; CamelCase preserved for proper nouns

## Forbidden patterns

- No spaces in filenames (use underscores)
- No version numbers in canon files (use CHANGELOG within file instead — version-suffixed files were the old pattern that we're moving away from)
- **No `__NEW_SAGA___` prefix — absolutely forbidden.** This is the retired legacy monolith format. Those source files (`__NEW_SAGA___CANON_DISCIPLINE_RULES.md`, the Foundation/Language/TEI/Atlas/Clans/Timeline monoliths) live only in `_RETIRED_do_not_use/` and must never be read as live canon, edited, recreated, or regenerated. New lore goes to the distributed domain files, never to a new monolith.
- No date prefixes/suffixes on canon files (only checkpoint files use dates)

---
