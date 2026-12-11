---
FILE: ATLAS_index.md
FOLDER: ATLAS/
ROLE: Sub-index for ATLAS — geographic-administrative spine, demographics + share tables, rivers, mountains, maritime spaces
LAST_UPDATED: 2026-11-12
COVERS_FILES: 6 (Phase 2e session 1 — all ATLAS migration targets COMPLETE; + ATLAS_gazetteer and its data folder, 2026-10-03)
CHANGELOG: |-
  - 2026-11-12 [CORPORATIONS K12 — THE MEMBER NATIONS — AUTHOR GO]: the industry tracker line: CORPS_master 43 → 280 companies (stale since K1; corporations K12).
  - 2026-10-15 [INFRA PHASE 1 — CORRECTIONS — AUTHOR GO]: counts current — ASSETS_master 95 → 115 sites (20 splits), PLACES_master 402 → 403 pins (M-P-137 Dogumori). Guardian fix (round 2 seat I2): the oil row puts Sumatra first and Borneo second.
  - 2026-10-14 [NAMES BATCH 2 — AUTHOR GO]: Sukowai Mira → Sukowā Mira; the Bashi Channel → the Basu Tora; the Bashi islands → Basu Kunai (real names kept in glosses and in a Japanese quote) (author rulings 2026-10-14; held doc names_batch2_held_2026-10-14).
  - 2026-10-11 [SWEEP BATCH 6 — GEOGRAPHY — author rulings 2026-10-11]: counts (L4-24): GRID_master 503 → 506 units (503 + 3 lost-lands), PLACES_master 391 → 402 places; the industry tracker (ASSETS_master, CORPS_master, the viewer) added to the file list; the maritime perimeter ~6% → the two provinces ~2.8% on the [old] share table, the Andamans now the Indian Ocean Naval Territories, Ho Nankun apart (L4-6, L4-24); the 'Tarakuna #18 share-table accounting note' row deleted (no such note exists); HK/Macau's WWII neutrality and post-Cold-War integration tagged a hook (L4-16).
  - 2026-10-11 [SWEEP BATCH 1 — LANGUAGE AUTHORITY — author rulings 2026-10-11]: Kharo Ronai → Kaharo Ronai (author pick).
  - 2026-10-09 [STEP 3 — MODERATE BUILD — AUTHOR GO] (mop-up): E11: the population term gives the empire proper (~136M) beside the ~145M with the member kingdoms. SPEC §D: the Battle of Enuko Sea (1944) locator tagged old (post-1941 hook).
  - 2026-10-09 [AGE 9 COLD READ — AUTHOR GO]: per-province population sum ~146.5M → ~147M
  - 2026-10-09 [SWEEP — AUTHOR RULINGS a–f — AUTHOR GO]: "Taiwan Strait" → "the Tungning Strait" (incl. the 1942 battle name; the real name kept as an atlas gloss).
  - 2026-10-03 [AGE 6 SITTING — AUTHOR GO]: registered **ATLAS_gazetteer.md** and its data folder `gazetteer/` (GRID_master, PLACES_master, col_1200/1450/1500/1550/1650/1750, maps) in the intro, the file list and the locked-terms table (DECISIONS_FINAL §D); COVERS_FILES 5 → 6; a CHANGELOG field added to the frontmatter.
---

# ATLAS — Sub-Index

Geographic and administrative reference. Splits geography by *kind*: spatial-administrative spine (governance + provincial territorial extents), demographic + economic profile (share tables, resource concentration), and three terrestrial/maritime kinds (rivers, mountains, maritime spaces). **Who held which ground at which date** lives in the territorial gazetteer (`ATLAS_gazetteer.md` + `gazetteer/`): borders as rosters of real ~1940 units, one column per Age.

## Files in this folder (all migrated)

- `ATLAS_structure.md` — 19-province structure, governance categories (Cat A/B/member-nation/Imperial Capital District), map color-to-province lookup, per-province territorial extents (HOI4 region scaffolding + boundaries), special imperial territories, Gugeden excluded
- `ATLAS_demographics.md` — per-province area/population/industrial intensity (1941); empire-wide share breakdown (economy/industry/agriculture %); Big Four; strategic high-value-low-share provinces; resource concentration; maritime perimeter; frontier-character provinces
- `ATLAS_rivers.md` — Mira morpheme + 8 Tier 1 rivers (Mekona, Hakora, Irawa, Sukowā, Hoha, Brahmaputra/Esura, Gigan, Susu); Esura Mira psychological-warfare naming lore; productive Susu applications
- `ATLAS_mountains.md` — Tuna/Tunai/Ronai vocabulary; 12 Tier 1+2 mountains; Takowahona Ronai 2001 stone village mystery (canonical historical mystery)
- `ATLAS_maritime.md` — Hin/Hinrekai/Sukani/Tora vocabulary; 8 Tier 1 maritime features; Eogi Hin major canon note (South China Sea name doesn't exist in this timeline); strategic chokepoint pattern
- `ATLAS_gazetteer.md` — **the territorial gazetteer** (2026-10-03): borders as ordered rosters of real ~1940 administrative units (the author's 2026-09-29 method); the grid never changes; one holder column per Age snapshot (1200 · 1450 · 1500 · 1550 · 1650 · 1750); the status vocabulary (core/sworn/tributary/march/contested/unregistered/kin/foreign); tiering province → district → town; real names are reference keys only (CLAUDE.md §5d); HimaTei's Bengal edge = the 1947 Radcliffe line; unit counts by 1940 province; the chair-calls; canon-vs-geography conflicts; open items
  - data in `gazetteer/`: `GRID_master.tsv` (506 units: 503 in the 1940 frame + 3 lost-lands units) · `PLACES_master.tsv` (403 historic places) · `col_1200/1450/1500/1550/1650/1750.tsv` · `maps/map_*.png` (renders, not canon)
  - the industry tracker in `gazetteer/` (ATLAS_gazetteer §2b): `ASSETS_master.tsv` (115 sites) · `CORPS_master.tsv` (280 companies) · the viewer `tools/industry-atlas.html`

## Locked terms (alphabetical)

| Term | File |
|---|---|
| Enoma Ronai | ATLAS_mountains |
| Aru-Susu (Aru pearls) | ATLAS_rivers |
| Eruka Tunai (Arakan Mountains) | ATLAS_mountains |
| Esura Mira (official) / Brahmaputra (folk) | ATLAS_rivers |
| Esura Mira psychological-warfare naming | ATLAS_rivers |
| Basu Tora (Bashi Channel) | ATLAS_maritime |
| "Big Four" 60% of empire economy | ATLAS_demographics |
| Biruka Ronai (Bilauktaung) | ATLAS_mountains |
| Cat A / Cat B Imperial Regional Government / member-nation / Imperial Capital District | ATLAS_structure |
| Cat C eliminated; Cat D eliminated | ATLAS_structure |
| East China Sea (Tungning N boundary) | ATLAS_maritime |
| Eogi Hin ("Eastern Sea"; South China Sea name doesn't exist) | ATLAS_maritime |
| Eonan Hin / Hakobi Hin (Philippine Sea dual-name) | ATLAS_maritime |
| Enuko (Battle of Enuko Sea 1944 locator — old, post-1941 hook) | ATLAS_maritime |
| Frontier-character provinces | ATLAS_demographics |
| Gakona Hin (Java Sea) | ATLAS_maritime |
| Gazetteer (borders = rosters of real ~1940 units; GRID_master 506 units; PLACES_master 403 pins; col_YEAR snapshot columns; status vocabulary) | ATLAS_gazetteer |
| Industry tracker (ASSETS_master 115 sites; CORPS_master 43 companies; tracker status words) | ATLAS_gazetteer |
| Gigan Mira (Ganges) | ATLAS_rivers |
| Girosa Ronai (Mt. Kinabalu / Crocker Range) | ATLAS_mountains |
| Gugeden (Papua/New Guinea — excluded territory) | ATLAS_structure |
| Hakora Hinrekai (ancient) / Tarakuna Hinrekai (modern) | ATLAS_maritime |
| Hakora Mira (Chao Phraya) | ATLAS_rivers |
| Hengai Hinrekai (Bay of Bengal) | ATLAS_maritime |
| Hima Ronai (Himalayas) | ATLAS_mountains |
| Hin / Hinrekai / Sukani / Tora morphemes | ATLAS_maritime |
| HK British + Macau Portuguese (main era to 1941; WWII neutrality and post-Cold-War integration a hook, past the 1941 horizon) | ATLAS_structure |
| Hoha Mira (Red River) | ATLAS_rivers |
| HOI4 region nomenclature scaffolding | ATLAS_structure |
| Industrial intensity scale (90-100% Heavy industrial → 10-20% Frontier) | ATLAS_demographics |
| Irawa Mira (Irrawaddy) | ATLAS_rivers |
| Kanda Tunai (Cardamom Mountains) | ATLAS_mountains |
| Kaharo Ronai (Khorat Plateau) | ATLAS_mountains |
| Kikona Ronai (Java volcanic chain) | ATLAS_mountains |
| Maritime perimeter (4 territories W to E — Ho Nankun, Maratei, the Indian Ocean Naval Territories, Naeogi Kunaitei; the two provinces ~2.8% on the [old] share table) | ATLAS_demographics |
| Mekona Mira (Mekong; longest empire river) | ATLAS_rivers |
| Mikowa Tora (Strait of Malacca; strategic chokepoint) | ATLAS_maritime |
| Mira morpheme | ATLAS_rivers |
| Nandam Hin (Andaman Sea) | ATLAS_maritime |
| Nogi Nuorai (Shan Plateau "Northern Plateau") | ATLAS_mountains |
| Hakowa Ronai (Petchabun Range) | ATLAS_mountains |
| Per-province area/population/industrial intensity | ATLAS_demographics |
| Provinces_of_Miaren.png (provincial map) | ATLAS_structure |
| Resource concentration (oil/tin/tea/gems/coal/spices/phosphate) | ATLAS_demographics |
| Ruwosa Ronai (Barisan, Sumatra) | ATLAS_mountains |
| Sinka Tora (Singapore Strait) | ATLAS_maritime |
| Soda Tora (Sunda Strait) | ATLAS_maritime |
| Strategic high-value-low-share provinces | ATLAS_demographics |
| Sukowā Mira (Salween) | ATLAS_rivers |
| Susu Mira (Pearl River); Susu = Hona "pearl" | ATLAS_rivers |
| Susu Hin (Pearl Sea); Susu Mori (Pearl City epithet for Kowamori) | ATLAS_rivers |
| Tungning Strait (Tungning W boundary) | ATLAS_maritime |
| Takowahona Ronai (Mt. Everest "Eternal Sky Mountain") | ATLAS_mountains |
| Takowahona Ronai 2001 stone village mystery | ATLAS_mountains |
| Tei #13 Marakatei (LOCKED full profile; Erawa Giko; Sumatra+Java+Sundas+P.Timor) | ATLAS_structure |
| Tei #14 Sogi Kunaitei (LOCKED full profile; Maruna Giko; Borneo+Sulawesi+Moluccas+Aru) | ATLAS_structure |
| Tei #15 Sarona (LOCKED full profile; Mika Giko; N Philippines) | ATLAS_structure |
| Tei #16 Monatei (LOCKED full profile; S Philippines + Saha/N Borneo) | TEI_16_Monatei + ATLAS_structure |
| Total Hona population **~145M** with the member kingdoms — **the empire proper ~136M** (E11, 2026-10-09) (1940; war-suppressed sawtooth — 2026-07-15 correction restoring ~145M, superseding the ~170M lock; per-province sums to ~147M) | ATLAS_demographics |
| Tuna / Tunai / Ronai morphemes | ATLAS_mountains |
| Tunara Ronai (Titiwangsa Range; parking-grade name) | ATLAS_mountains |
| 19-province structure breakdown | ATLAS_structure |

## Strategic chokepoint cross-pattern

| Chokepoint | Province | Strategic role |
|---|---|---|
| Mikowa Tora (Strait of Malacca) | Tei #12 Maratei | Empire's western maritime gate |
| Sinka Tora (Singapore Strait) | Tei #12 Maratei | Southern strait |
| Tarakuna Hinrekai approaches (Gulf of Thailand) | Tei #18 Taraguka | Empire's most heavily-fortified |
| Soda Tora (Sunda Strait) | Tei #13 Marakatei | Sumatra/Java between |
| Basu Tora (Bashi Channel) | Tei #11 Tungning / Tei #15 | Pacific approach |
| Tungning Strait | Tei #11 Tungning / Tei #8 Rinantei | Inter-province waterway; Dec 1941 invasion route |

## Maritime perimeter cross-pattern

| Position | Province / territory | Strategic role | Economy share (`[old]` share table, to rebuild) |
|---|---|---|---:|
| Western anchor | Tei #19 Ho Nankun | Indian Ocean western projection | apart (a member kingdom; ~$23bn ≈ 2.5% of the empire proper's output) |
| Mikowa Tora chokepoint | Tei #12 Maratei | Strait of Malacca control | 2.8% |
| Bay of Bengal | the Indian Ocean Naval Territories (the Andamans) | Southern Bay coverage | — (the [old] table counted the Andamans inside Tenaritei's 0.6%) |
| Eastern projection | Tei #17 Naeogi Kunaitei | Pacific eastern flank | 0.04% |
| **Combined** | | | **~2.8%** (the two provinces; Ho Nankun apart) |

## Resource concentration cross-pattern

| Resource | Concentrated in |
|---|---|
| Oil | Sumatra (#13 Aceh/Palembang, the first source) + Borneo (#14, the second) + Burma (#2 Yenangyaung) |
| Tin | Yunnan (#4) + Shan (#6) + Malaya (#12 — world-significant) + Tenasserim (#7) |
| Tea (4 empire tea-provinces) | Assam (#3) + Pu'er (#4) + Taiwan (#11 high-mountain oolong) + Sri Lanka (#19 Ceylon-equivalent) |
| Gems | Burma (#2 jade Hpakant) + Burma (#6 rubies/sapphires Mogok) + Sri Lanka (#19 sapphires) |
| Coal | Tonkin (#9 Quang Ninh) |
| Spices | Moluccas (#14) |
| Phosphate | Nauru (#17) |

---
