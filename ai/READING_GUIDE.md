# READING_GUIDE — how to read this repository

*For an AI reader. Generated 11 December 2026. Read `CANON_DIGEST.md` first, then fetch files only when a topic goes deep. Folder-by-folder file list with sizes: `FILE_MAP.md`.*

## 1. Fetching files

- **Default branch:** `main`.
- **Raw file address:** `https://raw.githubusercontent.com/vikki-L99/hona-saga-public/main/<path>`
  - Example: `https://raw.githubusercontent.com/vikki-L99/hona-saga-public/main/canon/events/EV_road_to_saukai.md`
- **File paths have no spaces.**
- **Many files are large** (55 are over 100 KB; marked ⚠ in `FILE_MAP.md`). Every canon file opens with a long header (FILE, ROLE, CHANGELOG, CROSS_REFS, KEY_TERMS). The lore starts after the header's closing `---`.
  - If a fetch is cut off, ask the author for the section by its heading.
- **The biggest files** (better asked about by section than read whole):
  - `LR_vocab_cultural.md` (~670 KB)
  - `DIPLOMATIC.md` (~650 KB)
  - `REG_persons.md` (~630 KB)
  - `MIL_army_history.md` (~450 KB)
  - `INSTITUTIONS.md` (~390 KB)
  - `CHAR_hona.md` (~375 KB)
  - `EV_restoration.md` (~370 KB)
  - `DYN_kora.md` (~355 KB)
  - `EV_six_year_plan.md` (~290 KB)
- **Good small entry files:**
  - `TIMELINE_overview.md` (26 KB)
  - `spine/TIMELINE_spine_2.md` (23 KB)
  - `TEI_index.md` (34 KB)
  - each folder's `*_index.md`

## 2. What is canon and what is not

**Canon:** everything in `canon/` up to **07:40 Ruam, 10 December 1941**, the build horizon.

**Not canon, or to be treated as old:**
- **Anything dated after 10 Dec 1941.** It is `[old]` raw material. Post-1941 sections are "hooks only".
- **`canon/foundation/FR_WWII.md`, `canon/timeline/TIMELINE_wwii_pacific.md` and `canon/culture/CULT_wartime_civilian.md`:** hooks only. Their old narratives were parked outside this copy.
- **`MILITARY.md`'s "Era 2/3" armour model:** old.
- **Superseded files:**
  - `FR_19thC.md` is superseded for 1820–1900 by `FR_sataro.md`.
  - `FR_19thC.md` and `FR_modernEra.md` are superseded for 1900–1941 by `FR_reckoning.md` and the `EV_` files.
  - Superseded files are kept as raw material only.
- **`TIMELINE_overview.md` defers to `TIMELINE_eras.md`** on era names and dates.
- **`canon/scenes/SC_*.md`:** narrative scenes (status: draft). The lore files win on facts.
- **Admin, not lore:**
  - `canon/indices/MIGRATION_TRACKER.md`
  - `canon/indices/SAGA_index.md` (empty)
  - `canon/discipline/DISC_project_instructions.md` (historical)
  - the upload mechanics in `DISC_operational_protocols.md` §1–3
- **Every file's CHANGELOG** is edit history, not lore.
- **Lines marked ★, `[proposal]` or `[pending …]`** are undecided.
- **Inside canon, the deep-dive file wins:**
  - an event's `EV_` file wins over a summary line in an `FR_` file or the spine;
  - an `LR_` file wins over any summary of the language rules.

**There is no single status field.** Look for these markers in the text: `[old]`, ★, `[proposal]`, `[pending …]`, `[author go DATE]`, `~~struck~~`, "superseded", "hooks only". See `GLOSSARY.md`, "Author shorthand".

## 3. Hub files (most-cited by other canon files)

These are the files most of the canon leans on. Count = how many other canon files cite them.

| Cited by | File | Holds |
|---|---|---|
| 133 | `institutions/INSTITUTIONS.md` | the state: crown, parliament, ministries, courts, the 1935 frame |
| 116 | `institutions/DIPLOMATIC.md` | treaties, embassies, foreign relations |
| 115 | `foundation/FR_reckoning.md` | the spine of Age 9 (1900–41) |
| 112 | `language/LR_naming.md` | how people and things are named |
| 106 | `events/EV_six_year_plan.md` | the 1935–41 economy |
| 100 | `military/MILITARY.md` | military overview |
| 99 | `language/LR_glossary.md` | Hona ↔ English terms |
| 99 | `foundation/FR_sataro.md` | Age 8 (1820–1900) |
| 99 | `characters/CHAR_hona.md` | Hona's people |
| 90 | `military/MIL_army_history.md` | the army |
| 86 | `language/LR_vocab_geographic.md` | place names |
| 81 | `dynasties/DYN_kora.md` | Honara and Minara's house |
| 80 | `clans/CLANS_inventory.md` | every clan |
| 77 | `events/EV_road_to_saukai.md` | Japan's road to war |

## 4. Reading lists by topic (read in this order)

| Topic | Read |
|---|---|
| **The whole timeline** | `TIMELINE_overview` → `TIMELINE_eras` → `spine/TIMELINE_spine` (Ages 1–8) / `spine/TIMELINE_spine_2` (Age 9) → the Age's `FR_` file |
| **Ages 1–7 (deep past)** | FR_tana · FR_sinicdawn · FR_mone · FR_sotowa (+ FR_coalition, FR_maritime) · FR_heruna (+ FR_interregnum) · FR_sakantatei + `DYN_*` · FR_kurama + EV_tonmira + EV_hanmei |
| **Age 8 (1820–1900)** | FR_sataro → EV_ranguru · EV_goho · EV_ehamori · EV_smoke_and_bone |
| **Age 9 politics (1900–41)** | spine_2 → FR_reckoning → EV_bombay → EV_coronation_eve → EV_ledger → EV_empty_seat + EV_tally → EV_restoration → EV_accession |
| **Road to Saukai** | spine_2 §4 ⑧ → EV_road_to_saukai (§0 first, then §4 the oil, §5 the decision ladder, §7 the plan) → FR_reckoning §10 → MIL_navy (Washington 1922, Henkowa, the horizon) → TEI_17_NaeogiKunaitei (Ruam, Saukai) → TEI_11_Tungning → CHAR_japan |
| **Rulers and court** | DYN_kura (to 1925) → DYN_kora → CHAR_hona → INSTITUTIONS (the crown, the Empress's guard) |
| **Government and law** | FR_governance → INSTITUTIONS → REG_laws → REG_offices |
| **Economy and firms** | EV_six_year_plan → INDUSTRY_index → INDUSTRY_apex / INDUSTRY_combines / INDUSTRY_finance → ATLAS_demographics → gazetteer `CORPS_master.tsv` |
| **Military** | MIL_index → MILITARY → MIL_structure → MIL_army_history / MIL_navy / MIL_air → REG_formations.tsv / REG_ships.tsv / REG_aircraft.tsv / REG_military_hq |
| **Geography** | TEI_index → ATLAS_index → ATLAS_structure → the province's `TEI_` file → gazetteer `PLACES_master.tsv` → `maps/map_1940.png` |
| **Clans and houses** | CLANS_index → CLANS_inventory → REG_houses → REG_house_web → the house's `DYN_` file |
| **Foreign powers** | DIPLOMATIC → FR_foreign_posture → CHAR_britain / CHAR_germany / CHAR_japan / CHAR_china / CHAR_bharat → INDUSTRY_world |
| **Spies and intelligence** | EV_spies → INSTITUTIONS (the IIA) |
| **Religion and culture** | FR_tokun_cosmology → CULT_index → CULT_tokun_legacy → FR_supremacism (the dark legacy) |
| **Language** | LR_index → LR_phonology → LR_coining_law → LR_glossary → LR_naming → LR_strata; check a word with `tools/sound_laws.py` |
| **People lookup** | REG_persons (one row per person, with cites) → the person's CHAR_ file |

## 5. Known open items (don't report these as new errors)

The author knows about these. They are listed in her project dashboard and waiting for her ruling.

- **Room 5's site:** a contradiction. INSTITUTIONS and REG_military_hq put the codebreakers at the Central Telegraph Office; CHAR_hona and TEI_05_Setatei put them at the Setatei hermitage.
- **REG_persons:** Duranesa is a given name in one place and a family name in another.
- **Old army totals:** "24 divisional commands", "36 war divisions", "~700,000" stand as history until new totals are ruled.
- **Unverified and old notes:**
  - the claim that the Kriegsakademie "reopened in Berlin in October 1935" is unverified;
  - FR_interregnum's crest "on every later warship and rifle" reads as Japanese;
  - a line in LR_vocab_military about Dec 10, 1941 is past the horizon.
- **Ruam's aircraft:** "~205" in one place, a summed ~203 in another.
- **Navy uniform colour:** MIL_air dresses navy men in "dark blue", while navy officers now wear a black tunic coat.
- **Broken cites:** some cites point to line numbers that have moved, or to private `work/` files not in this copy.
- **Undecided territory:** the specifics of Europe's brief holdings of small peripheral islands (except Timor).
- **Placeholders:** several names are marked ★, waiting for the author's ear.
- **July – 10 December 1941:** this half-year is built but held for the author's review, so it is not yet in canon. Until it lands, this copy covers 1941 only up to June in depth, plus the road-to-Saukai lines already in `EV_road_to_saukai.md`.

## 6. Ground rules for discussion

- **Answer from the files, and cite the file and heading.**
- **Never use `[old]` or post-1941 material** to overrule the author.
- **Real-world facts must be real.** Say so when you can't verify one.
- **Rule 1 (territory) and the language rules are absolute.** See `CLAUDE.md`.
- **The author decides.** Raise a concern once, then build what she chose.
