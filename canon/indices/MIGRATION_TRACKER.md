---
FILE: MIGRATION_TRACKER.md
FOLDER: (root level)
ROLE: |-
  **CLOSED HISTORICAL RECORD** — the preserved migration-progress tracker from the Claude.ai → git distributed-file migration. The migration is COMPLETE (CHK-23, 2026-05-09); this file is no longer a live worklist. The PENDING phase rows below are a frozen historical snapshot, not current work. **Live canon status lives in `INDEX_MASTER.md`.**
LAST_UPDATED: 2026-10-28
CHANGELOG:
- 2026-10-28 [ARMY DEPLOY — AUTHOR GO]: one lore-work log entry added (the army deploy); history rows untouched.
- 2026-10-23 [NAVY DEPLOY — AUTHOR GO]: council fixes — 'Fraulen-' labels retired; retired HIMS cross-ref; ship-name registration
- 2026-10-23 [NAVY NAMES PACK — AUTHOR GO]: the HIMS prefix retired — ship names carry no prefix (abroad the Imperial Horenese Navy, IHN); the navy's British-style titles replaced by German-style ones — the Chief of the Admiralty (1886–1935), the Commander-in-Chief of the Navy (from 1935), the Admiralty Council (was the Admiralty Board), the Naval War Staff (was the Naval Staff), the office chiefs (were the Second–Fifth Lords and the Accountant-General); the Henkowa class is four armoured-deck carriers, the wartime carriers a new wooden-deck class
- 2026-10-05 [AGE 9 — THE RECKONING — AUTHOR GO]: one lore-work log entry added (Age 9 deploy); history rows untouched.
- 2026-10-05 [AGE 8 — SATARO, THE INDUSTRIAL CENTURY — AUTHOR GO]: Nogida born on Sinka Kunai (Sinkamori founded only in 1907).
- 2026-10-02 [AGE-REGISTER RENAMES — author go]: names re-coined under the new age-register rule (LR_diachronic, "How names reach 1940"; tools/coin.py --age): living words and 1940 labels to the modern chime, ancient names to 1–2 rough marks. 1 occurrence(s).
- 2026-10-02 [author ruling — Tokai re-coined]: the Sisters' epithet *Tokai* (it echoed Japanese 東海 'eastern sea', Rule 3) → **`Ebimru`** ("those who barred the road"), 1 occurrence(s).
- 2026-07-19 (modern-party removal): historical-record exception — de-attributed the retired modern authoritarian party from four log rows (Esuna rollback, the empire-naming taboo, the Senai-gift attack, Sarona's spared-but-suspect note) to the late/fallen Republic; LAST_UPDATED left frozen.
---

# Migration Tracker — CLOSED / HISTORICAL

> **STATUS: CLOSED / HISTORICAL RECORD.** The file-migration this tracker followed is **complete** (declared operationally COMPLETE at CHK-23, 2026-05-09). This document is preserved as a historical snapshot of how the migration ran. **The PENDING entries in the phase tables below are a frozen record of where the tracker stood when it was last touched — they are NOT live, open work**; later phases (2g/3/4/5) were resolved at CHK-23 (cut, audited, or retained-as-archive — see §"Migration COMPLETE — operational status as of CHK-23" near the foot of this file, and the Phase status table in `INDEX_MASTER.md`). For the current, authoritative status of any canon file or domain, consult **`INDEX_MASTER.md`**, not this tracker.

## Phase progression (historical snapshot — see INDEX_MASTER.md for resolved status)

| Phase | Description | Status |
|---|---|---|
| Phase 1 | Infrastructure scaffolding | DONE |
| Phase 2a | DISCIPLINE (7 files) | DONE |
| Phase 2b | LANGUAGE (15 files) | DONE |
| Phase 2c | FOUNDATION (6 files + index) | DONE |
| Phase 2d | TEI — 14 of 14 migration targets COMPLETE (4 stub-only files pending optional Phase 2d session 8) | DONE |
| Phase 2e | ATLAS (5 files) + TIMELINE multi-folder distribution (6 files across TIMELINE+MIL+CHAR+CULT) + CLANS (2 files) — ALL COMPLETE | DONE |
| **Phase 2f** | **Cross-cutting extractions — COMPLETE (sessions 1-3 + CHK-08 migration sessions 1-2 + 4a INST Maratei trio + 4b DIPL trio).** Both single-file architectures locked: INSTITUTIONS.md + DIPLOMATIC.md. INST_index.md + DIPL_index.md retired. | **DONE** |
| Phase 2g | CHARACTERS (full population) | PENDING |
| Phase 3 | Cross-ref audit | PENDING |
| Phase 4 | Completeness audit | PENDING |
| Phase 5 | Retire `__NEW_SAGA___*` | PENDING |

## Phase 2e total output (3 sessions)

**13 NEW canon files + 7 UPDATED indices + 3 CHK files**, distributed across **6 folders** (ATLAS + TIMELINE + MIL + CHAR + CULT + CLANS).

| Session | Files |
|---|---|
| Session 1 (CHK-13) | ATLAS: structure + demographics + rivers + mountains + maritime + index = 5 NEW + 1 UPDATED |
| Session 2 (CHK-14) | TIMELINE multi-folder: TIMELINE_overview + TIMELINE_wwii_pacific + MIL_naval_history + MIL_yboats + CHAR_yamamoto + CULT_wartime_civilian + 4 indices = 6 NEW + 4 UPDATED |
| Session 3 (CHK-15) | CLANS: structure + inventory + index = 2 NEW + 1 UPDATED |

## Phase 2f progression (in progress)

| Session | Files | Status |
|---|---|---|
| Session 1 (CHK-16) | INSTITUTIONS: INST_memorial_commission + INST_index = 1 NEW + 1 UPDATED | DONE |
| Session 2 (CHK-17) | INSTITUTIONS intelligence trio: INST_iia + INST_blackroom + INST_imperial_liaison_offices + INST_index = 3 NEW + 1 UPDATED | DONE |
| Session 3 (CHK-18) | MIL extractions: MIL_intelligence + MIL_air_forces + MIL_sidf + MIL_shipyards + MIL_index = 4 NEW + 1 UPDATED. **Architectural rule lock mid-session**: per-category not per-class for MIL/ + CHAR/. MIL_henkowa_class_carriers.md initially generated then dropped (per-class file violates rule; canon parked at /home/claude/parking/ for future MIL_navy.md). | DONE |
| **Cleanup (CHK-19)** | **Accumulated index/canon errors fixed across 14 files.** Resolves known issues #4 (Anda/Enda) + #14 (FR_doctrines table) + #15 (MIL_index staleness — already resolved CHK-18). Re-architected CHAR/ to by-nation organization (CHAR_yamamoto.md retired; CHAR_japan.md created). 4 stale indices populated. 8 files surgical edits (dead-link fixes + Cat D residue + stale Phase 2d qualifiers). MIL_henkowa_class_carriers.md deleted from project per architectural rule (canon parked). | DONE |
| **Taraguka Buildout (CHK-08, 2026-05-08)** | **Massive canon synthesis session** — Taraguka District comprehensive buildout. Locked: empire-naming triple sequence (Hona Henkokai → Henkohai → Miraren); new productive morphemes (*-ren* post-1933 reborn/restored; *-to* charter suffix; *Henkoto* / Etomi Henkoto; *Mongi* ceremonial-gate); Hohen Imperial Military family (Meihohen / Hinhohen / Hunameihen / Hunahinhen — no independent air force); Tarakunakai capital fortification + Hakorakai mainland naval base + Hakora Sukani Imperial Port + four cardinal Mongi as Tarakuna toponyms; **Reform Generation 5-figure cast** (Etomi the Strategist, Erena the Architect, Nogida the Industrialist, Senai the Diplomat, Esuna the Reformer); Hona-German bidirectional flow (mutual respect, not patron-client). 12 migration target files identified in checkpoint frontmatter. | LOCKED |
| **CHK-08 Migration Session 1 (CHK-20)** | **Front-loaded heavy lift completed**: LR_vocab_governance.md (empire-naming triple sequence + Constitutional and post-1933 vocabulary section + dead-link fixes); CHAR_hona.md (full Reform Generation 5-figure biographies; brief-depth standard); INSTITUTIONS.md clustered file (4 sections added: Etomi Henkoto, Imperial Technical Academy, Imperial Diplomatic Academy, Imperial Women's Educational Foundation — replaces planned per-INST standalone files); TEI_Taraguka.md (sections 1-5 + 9 fully built; sections 6-8 explicitly parking-grade per CHK frontmatter). 4 of 12 migration targets done. **Architectural shift locked**: clustered INSTITUTIONS.md (not per-institution files) is the current target — supersedes CHK-08 frontmatter references to standalone INST_etomi_henkoto.md / INST_imperial_diplomatic_academy.md / INST_imperial_womens_education.md / INST_imperial_technical_academy.md. Session crashed at LR_vocab_military.md mid-rewrite. | DONE |
| **CHK-08 Migration Session 2 (CHK-21, 2026-05-09)** | **Remaining 8 files completed + tracker + checkpoint** — resuming from CHK-20 crash point at LR_vocab_military.md. Files: LR_vocab_military.md (Hohen family + Mongi base morpheme + no-air-force structural lock); LR_vocab_geographic.md (Tarakunakai + Hakorakai added to fortification family table; new Tarakuna geographic vocabulary section with Hakora Sukani + four cardinal Mongi); FR_modernEra.md (empire-naming triple sequence modern context + 1933 reform settlement air-force structural rejection + Esuna's reforms late-Republic rollback / 1933 rebuild); FR_3rdUnification.md (Etomi the Strategist marriage-diplomacy phase architect + Etomi Henkoto foundational charter); FR_19thC.md (Reform Generation arc 1832-1925 structural framing + Senai integrated into Yunnan/Guangdong/Guangxi/Bombay 1917/Wilhelmshaven/1918 Versailles Memorandum + Hona-German bidirectional flow as locked structural canon + Erena's 40-year Tarakuna construction integrated); TEI_09_Hohatei.md (Senai as 19th-century Hokubi Giko institutional ancestor; female-cadet curriculum → Imperial Diplomatic Academy pipeline); TEI_07_Tenaritei.md (Esuna born Yukotayamori as last great Mone Giko political moment; Yukotayamori family-name vs Yukotaya Mori place-name disambiguation lock); TEI_12_Maratei.md (Nogida born on Sinka Kunai to a Goho merchant family (Sinkamori grew there after 1907) — only non-aristocratic Reform Generation figure; Wilhelmshaven Inheritance as Nogida-framework continuation). **CHK-08 migration COMPLETE** — all 12 migration targets locked. | DONE |
| **Phase 2f session 4a (CHK-22, 2026-05-09)** | **INST Maratei trio complete + single-file INSTITUTIONS.md architecture explicitly locked + accumulated session-residue swept.** Three new sections appended to INSTITUTIONS.md (§9 Sinkamorikai, §10 Sinka Juhan, §11 The China Wound and Bharat 1943). INSTITUTIONS.md frontmatter expanded (CHANGELOG entry; KEY_TERMS expanded; CROSS_REFS expanded; TOC 8→11 sections; ROLE line records single-file lock). LR_vocab_governance.md surgical edit (line 8 stale qualifier removed; new CHANGELOG entry resolves INST_sinka_bourse pending). FR_doctrines.md surgical edit (line 26 CROSS_REFS rewritten for single-file architecture; CHANGELOG entry). MIGRATION_TRACKER.md updated (this entry + §Next session entry-point cleaned + known-issue #21 added). INDEX_MASTER.md updated (Phase status; INST architectural-shift sweep; stale "Status: 4 files" replaced; obsolete "Locked major institutions" line corrected). CHK_index.md updated (CHK-19 through CHK-22 entries integrated; stale architecture-rule line corrected). CHK_2026-05-09-2.md NEW. **INST_index.md retired** (DELETE in Claude.ai UI — single-file architecture makes folder index redundant). User had already deleted residual INST_sinkamorikai.md standalone file before session began. **Session 4 split confirmed**: 4a (INST trio) DONE; 4b (DIPL trio) PENDING. | DONE |
| **Phase 2f session 4b (CHK-23, 2026-05-09)** | **DIPL trio integrated as DIPLOMATIC.md single-file (architecture locked exception-free, parallel to INSTITUTIONS.md storage-economy reasoning).** Three sections: §Bombay Agreement 1917 (Senai-drafted Second-Anglo-Heno-War settlement; Senai's German-asset protection clause); §Wilhelmshaven Transfer 1918-19 (4-ship transfer; *Taokai* eventual surrender flagship; 1918 Versailles Memorandum / Senai vindicated 21yr warning; Western face-shaming dimension; Sinka-German engineering school inheritance); §Treaty of Midway 1915 (Hokukai Kunai bilateral US co-administration; demilitarized civilian zone; treaty discipline holds under WWII stress). DIPL_index.md retired (single-file folder makes index redundant). MIGRATION_TRACKER + INDEX_MASTER + CHK_index updated. Phase 3 cross-ref audit performed same session (dead INST_*.md references in TIMELINE_index, DISC_operational_protocols, FR_modernEra, FR_3rdUnification redirected to INSTITUTIONS.md sections). Phase 4 completeness audit performed same session (legacy `__NEW_SAGA___*` files spot-checked; canon distributed across migrated files; legacy retained as reference-only). Phase 5 retirement: legacy files NOT deleted; remain in project as reference-only archive (distributed canon is now the source of truth). **Migration operationally COMPLETE.** CHK_2026-05-09-3.md NEW. | DONE |
| **Phase 2d Tei build-out session 1 (CHK-25, 2026-05-19)** | **Ho Nankun (Tei #19) full profile LOCKED** + concurrent **Vuno→Heno academic combining form rename** + new **Hona Tropical-Monopoly Resource Doctrine** lock. **TEI_19_HoNankun.md NEW** (~505 lines, 16-block template): Cat B Henkotei Koku, no major clan, Plantation-and-Maritime Council governance (5 bureaus); 7 cities locked (Koromori, Tarikomori, Kanho, Sohana, Enurada Mori, Ēawa, Eirana) + 1 new productive morpheme (Ratona = "gem"); Nanku Giko Lost House (hybrid Hona-Sinhalese aristocratic lineage purged 1830s during failed sea-escape; only complete-Cat-A-clan-extinction precedent in empire); Tamil-Sinhalese-Hona triad chronic-low-grade managed tension (Scotland-UK-analogue); 87-Year British Interruption layered-infrastructure narrative; Restoration Without Restoration post-1917 framework; **cinnamon monopoly = second-pillar strategic-resource monopoly after rubber**; WWII role = routine forward-base operations without combat (Indian Ocean = Hona-dominated lake; Japan has no operational route in this timeline's territorial canon since Marakatei + Sogi Kunaitei + Maratei all Hona-controlled). **Hona Tropical-Monopoly Resource Doctrine** added to FR_doctrines.md — empire-wide framework for tropical-monopoly commercial-strategic position (rubber + cinnamon) compensating for heavy-resource inferiority (iron/ore/coal/oil) relative to US/European industrial powers + oil import-preference with strategic-reserve doctrine. **Vuno→Heno rename** applied across 14 active files (etymology chain revised in LR_vocab_cultural.md from hypothetical Hellenistic-Greek route to historically realistic medieval Arabic-Persian intermediary route via *Huna* middle form → *Hīnā/Hēnā* → medieval Latin *Henus/Heno*). Files updated: TEI_19_HoNankun (NEW); LR_vocab_cultural (etymology rewrite + war-table rename); LR_vocab_governance (Ho Nankun row expansion + Heno rename); LR_vocab_geographic (Ho Nankun cities section locked); LR_index (KEY_TERMS); LR_diachronic (cross-ref); FR_19thC (Anglo-Heno rename throughout); FR_index (Anglo-Heno + Heno-Spanish rename); FR_premodern (Heno cross-ref); FR_doctrines (NEW Tropical-Monopoly Doctrine section + Heno rename); FR_3rdUnification (Heno rename); FR_modernEra (Heno rename — none found, sed pass clean); ATLAS_structure (Ho Nankun row LOCKED + cinnamon distinct features + Heno rename); ATLAS_demographics + ATLAS_index (Ho Nankun lock); CLANS_inventory (Nanku Giko Lost House new entry + Cat B row update + structural distinction note); CLANS_structure + CLANS_index (lock); DIPLOMATIC (Heno rename); INSTITUTIONS (Heno cross-ref — if applicable); TIMELINE_overview (Anglo-Heno rename); INDEX_MASTER (TEI count 14→15 migrated + 4 stubs remaining); TEI_index (Ho Nankun migrated entry); MIGRATION_TRACKER (this entry); CHK_index (CHK-25 entry); CHK_2026-05-19-1.md NEW. Cross-Tei refs updated: TEI_02_Irawatei (Koromori coordination + Heno rename), TEI_07_Tenaritei (Endamori-Koromori coordination), TEI_12_Maratei (Sinkamori-Koromori commercial axis). | DONE |

## Source files retired

(None retired through Phase 5.)

## Known issues

1. v1.10 vs v1.11 chronology inconsistency (Phase 2c)
2. v1.10 vs v1.11 reformer-parent inconsistency (Phase 2c)
3. Source-internal clan inventory empirically locked through Phase 2d.
4. **Anda Giko vs Enda Giko relationship — RESOLVED (CHK-19 cleanup session 2026-05-08)**: Enda Giko locked as canonical Tenaritei sub-Giko form; Anda is archaic per A→E diachronic shift rule. Parking-grade qualifier removed from CLANS_inventory + CLANS_structure; live cross-references converted Anda → Enda throughout.
5. ATLAS §II/§III not migrated separately (redundant with TEI files).
6. ~~Taraguka counted as Tei #18 in ATLAS share tables but structurally NOT one of 19 Tei.~~ **RESOLVED post-CHK-23 sweep (2026-05-09):** Author lock — **Taraguka IS Tei #18.** The empire's 19 Tei consist of 13 Cat A clan-Tei + 4 Cat B Henkotei Koku IRG + 1 Nankan (Tungning #11) + 1 Imperial Capital District (Taraguka #18). The prior 'structurally separate' hedge in Foundation §IV.A.2 is superseded — Taraguka occupies the #18 slot in formal numbering while retaining its distinctive Imperial Capital District governance character (direct Henkowa rule, no major clan, federal-equivalent). TEI_index.md + TEI_Taraguka.md + INDEX_MASTER.md + ATLAS_structure.md updated same sweep. 5 stub-only Tei remaining (#13, #14, #15, #16, #19), not 6.
7. ATLAS §VII/§VIII superseded by Phase 2d completion + Phase 2e migration.
8. MASTER_TIMELINE source was hybrid; migration distributed across 4 folders.
9. CLANS source §I.4 governance categories table was outdated (18-Tei); UPDATED to 19-Tei.
10. CLANS source §VI parking-grade for 14 unnamed-Tei major clans largely superseded by Phase 2d TEI migrations.
11. CLANS source §II Hiku Giko detail folded into TEI_01_Hokutei.md per Phase 2d pattern (no separate per-clan files).
12. **Memorial Commission HQ apparent inconsistency resolved (Phase 2f session 1)**: canon previously showed Memorial Commission HQ at both Tarakuna (CULT_wartime_civilian, CLANS_inventory) and Malacca (TEI_12_Maratei). INST_memorial_commission.md locks this as **two-node HQ structure by design** — Tarakuna Imperial HQ (political-administrative reporting line) + Malacca Operational HQ (memorial-landscape primary node).
13. **Blackroom Honanuma name reconciled (Phase 2f session 2)**: LR_vocab_governance.md describes *Kuruma Wai* as "parking-grade" / "possible candidate"; LR_vocab_other.md locks *Kuruma Wai* as the Honanuma equivalent. LR_vocab_other.md is followed; LR_vocab_governance.md prior phrasing flagged as superseded.
14. **FR_doctrines.md governance-category table outdated — RESOLVED (CHK-19 cleanup session 2026-05-08)**: governance table updated to current 4-category canon (13 Cat A + 4 Cat B + 1 Nankan + Imperial Capital District). Cat D eliminated; Cat C refined to Nankan; Naeogi Kunaitei #17 added as 4th Cat B Tei. KEY_TERMS line updated same. FR_index quick-reference governance table updated same.
15. **MIL_index.md was stale pre-Phase-2f session 3**: MIL_index COVERS_FILES had remained "0 (Phase 1 — folder scaffolded)" despite Phase 2e session 2 having added MIL_naval_history.md + MIL_yboats.md to MIL/. Phase 2f session 3 update to MIL_index reflects current state (COVERS_FILES 7) by integrating Phase 2e session 2 files alongside session-3 new files. **Resolved CHK-18; subsequently revised CHK-19 (COVERS_FILES 7→6 after Henkowa file deleted per architectural rule).**

16. **Architectural rule locked CHK-18**: per-category not per-class for MIL/ + CHAR/ (volatile-category rule). Static foundational data (TEI/, FOUNDATION/, LANGUAGE/, ATLAS/, DISCIPLINE/) accepts per-item files; volatile data (CHAR/, MIL/, DIPL/) uses category files only. Armaments-firm interconnections tracked via inline cross-references within armaments-firm entries (no separate subsystems file). **Resolved (architectural).**

17. **CHAR/ by-nation organization locked CHK-19**: CHAR_japan.md, CHAR_hona.md (largest at saga maturity), CHAR_us.md, CHAR_germany.md, CHAR_britain.md, CHAR_china.md, CHAR_bharat.md, CHAR_ussr.md, CHAR_other.md. Per-character files deprecated. Brief-depth standard locked (~100-200 words; key facts only — no narrative scenery, no fictional dialogue, no atmospheric detail). **Resolved (architectural).**

18. **Stale Phase 2d/2e/2f forward-references swept CHK-19**: 14+ stale "pending Phase 2d" / "pending Phase 2e" / "pending Phase 2c" qualifiers across FR_premodern, FR_19thC, FR_doctrines, FR_modernEra, FR_3rdUnification, DISC_canon_rules, LR_vocab_governance updated to reflect current state (file exists / file genuinely pending). Dead-link casing errors corrected (INST_IIA → INST_iia; INST_imperialLiaisonOffices → INST_imperial_liaison_offices; INST_MemorialCommission → INST_memorial_commission; INST_SinkaJuhan → INST_sinka_bourse). **Resolved.**

19. **CHK-08 architectural shift — INSTITUTIONS clustered (not per-INST) locked CHK-20/21 (2026-05-09); single-file architecture *explicitly* locked CHK-22 (2026-05-09 session 4a)**: CHK_2026-05-08-1 frontmatter listed standalone migration targets `INST_etomi_henkoto.md` / `INST_imperial_diplomatic_academy.md` / `INST_imperial_womens_education.md` / `INST_imperial_technical_academy.md`. Session 1 (CHK-20) executed these as **clustered sections within INSTITUTIONS.md** (lines 157-221) per existing INSTITUTIONS-clustered architecture; standalone per-INST files NOT created. Session 4a (CHK-22, 2026-05-09) made the rule **explicit, permanent, and exception-free**: per author decision quoted in CHK-22 — *"for now INST is a single file, all matching institutions from the lore will be stored under there. A single file only. No exception. They will be so numerous and big and will pollute and affect the remaining storage limit of Project."* Storage-economy reasoning. **All future institutions will cluster as new sections within INSTITUTIONS.md; no `INST_*.md` per-institution file will ever be created.** `INST_index.md` retired CHK-22 (single-file folder makes sub-index redundant). **Resolved (architectural)** — CHK-08 frontmatter standalone-file references superseded; INSTITUTIONS.md clustered single-file architecture is the permanent target. Cross-references in migrated files (CHAR_hona, TEI_Taraguka, TEI_07/09/12, FR_3rdUnification, FR_19thC, FR_modernEra, FR_doctrines, FR_WWII, LR_vocab_governance, LR_vocab_military, LR_vocab_geographic, TEI_11_Tungning) point to INSTITUTIONS.md sections, not standalone files.

20. **Yukotayamori family-name vs Yukotaya Mori place-name disambiguation locked CHK-21 (2026-05-09)**: Esuna the Reformer's family name *Yukotayamori* (Mone Giko aristocratic-monastic household, Tenaritei) is **distinct from** the Hokutei place name *Yukotaya Mori* (Hokutei city, Nobu Giko region). Both retained per locked canon; the duplication is coincidental, not structural. Disambiguation note inserted in TEI_07_Tenaritei.md §Esuna and KEY_TERMS. **Resolved.**

21. **CHK-22 session-residue sweep (2026-05-09)**: when session 4a opened, several stale forward-references and obsolete architecture statements remained from CHK-19/20/21 sessions that should have swept them but didn't:
   - **MIGRATION_TRACKER.md §Next session entry point** — listed standalone INST_*.md filenames (4a row in this table). **Resolved CHK-22** (this update).
   - **INST_index.md** — still listed 4 retired standalones (blackroom, iia, imperial_liaison_offices, memorial_commission) as live with COVERS_FILES: 4. Those had been clustered into INSTITUTIONS.md per CHK-20/21. **Resolved CHK-22** by retiring INST_index.md entirely (single-file architecture makes index redundant).
   - **Residual INST_sinkamorikai.md (94-line standalone)** — created 2026-05-08 in some unfinalized prior attempt at session 4a, never tracked, never reconciled with CHK-20/21 architectural shift. **Resolved by user pre-session 4a** (deleted from Claude.ai UI before drafting began).
   - **INDEX_MASTER.md line 24 INSTITUTIONS/ entry** — said "Status: 4 files; Sinka Juhan + Sinkamorikai + China Wound + governance pending Phase 2f session 4." Stale on multiple levels. **Resolved CHK-22.**
   - **INDEX_MASTER.md "Locked major institutions" quick-reference line** — listed standalone INST_*.md filenames. **Resolved CHK-22.**
   - **INDEX_MASTER.md Phase status table** — said Phase 2f IN PROGRESS (3 of ~4 sessions); the 3 was stale before CHK-19/20/21 + 4a entered the count. **Resolved CHK-22.**
   - **CHK_index.md line 57 architectural rule** — said "INST/ files standalone for major institutions (stable identity, low ceiling ~15-20 institutions) → CHK-17 validated by audit." Superseded by CHK-22 single-file lock. **Resolved CHK-22** (line corrected).
   - **CHK_index.md missing entries for CHK-19 through CHK-22** — index showed CHK-18 as latest with CHK-19 "in progress at time of writing." **Resolved CHK-22.**
   - **FR_doctrines.md CROSS_REFS line 26** — listed pending Phase 2f session 4 institutions. **Resolved CHK-22** (surgical edit).
   - **LR_vocab_governance.md CHANGELOG line 8** — embedded "(still pending Phase 2f session 4; flagged accordingly)" qualifier on a forward-looking dead-link rename to a file that will now never exist. **Resolved CHK-22** (qualifier removed; new CHANGELOG entry records the resolution).
   This was residue accumulated across CHK-19/20/21 that should have been swept in those sessions and wasn't. Folded into 4a sweep. **Resolved.**

## Phase 2f session 3 deliverables

- `MIL_intelligence.md` — Hona Naval Intelligence + Hona Army Intelligence; service-branch intelligence completing Pattern 1 architecture; Yamamoto 1943 interception signature operational success; aviation intelligence sub-branches
- `MIL_air_forces.md` — Hona Naval Aviation + Hona Army Aviation; **no separate Hona Air Force** WWII canon lock; strategic bombing campaign 1944-45; Saiga Aeronautical aircraft technology base; world's 2nd jet 1945 + Cold War 1960 first rocket to space
- `MIL_sidf.md` — SIDF Special Infiltration and Demolition Force; saga-canonical English designation; SAS/Rangers/Jäger equivalent; two-Tei-cousin recruitment platform (Hohatei mountain + Sokunatei water); female SIDF operators rural female-warrior-tradition (Hodura Sisters legacy)
- `MIL_shipyards.md` — Empire shipyard infrastructure: six shipyards across five Tei; distributed-by-design strategic-depth principle; Industrial Vulnerability Doctrine implementation; Hona Shipyard Wartime Production Phases
- `MIL_index.md` UPDATED — COVERS_FILES 0 → 6 (4 new session-3 files + 2 Phase 2e session 2 files; Henkowa per-class file dropped per architectural rule); ~30 locked-terms entries; 4 categorical groupings (service branch / doctrinal anchor / WWII signature event / Tei anchor)

**Note:** `MIL_henkowa_class_carriers.md` was generated during this session but **dropped** mid-session when architectural rule (per-category not per-class) was locked. Canon parked at `/[[PARKING_henkowa_class_canon_for_capital_ships_file]]` for future MIL_navy.md category-file extraction.

## CHK-19 Cleanup session deliverables (2026-05-08)

**14 files modified across 7 pairs.** No new canon synthesis — entirely error correction and architectural alignment.

| Pair | Files | What changed |
|---|---|---|
| 1 | MIL_index.md | COVERS_FILES 7→6; Henkowa file removed and redirected to cross-references |
| 2 | CHAR_japan.md (NEW); CHAR_yamamoto.md (DELETED); CHAR_index.md | By-nation re-architecture; Yamamoto reduced from 159-line file to ~191-word brief within CHAR_japan.md |
| 3 | CHK_index.md; INDEX_MASTER.md | Stale-index population (CHK_index 0→18; INDEX_MASTER Phase 1→Phase 2f session 3) |
| 4 | CULT_index.md; TIMELINE_index.md | Stale-index population (CULT 0→1; TIMELINE 0→2) |
| 5 | FR_doctrines.md; FR_index.md | Cat D residue removed (resolves known issue #14); governance table updated to current 4-category canon |
| 6 | FR_3rdUnification.md; FR_modernEra.md | Dead-link casing fixes (INST_IIA → INST_iia; INST_imperialLiaisonOffices → INST_imperial_liaison_offices) |
| 7 | LR_vocab_governance.md; CLANS_inventory.md; CLANS_structure.md | Dead-link fixes (LR); Anda → Enda Giko throughout (CLANS); resolves known issue #4 |
| 8 | FR_premodern.md; FR_19thC.md; FR_doctrines.md; DISC_canon_rules.md | Stale "pending Phase 2d/2e" forward-references swept (TEI/FR/LR files now exist); legitimate Phase 2f session 4+ markers preserved |
| 9 (this) | MIGRATION_TRACKER.md; CHK_2026-05-07-19.md (NEW) | Session-close: tracker update + checkpoint record |

## CHK-08 Migration deliverables (2026-05-08 + 2026-05-09 across two sessions)

**12 files modified + 2 new CHK files.** Massive canon synthesis distributed across two execution sessions plus the original Taraguka buildout that locked the canon.

### Source — Taraguka District Comprehensive Buildout (CHK-08, 2026-05-08)

`CHK_2026-05-08-1_md___Taraguka_District_Comprehensive_Buildout_Session.md` — ~400 lines locking: empire-naming triple sequence; new productive morphemes (*-ren* / *-to* / *Mongi*); Hohen Imperial Military family with no-air-force structural lock; Tarakuna geographic vocabulary (Tarakunakai / Hakorakai / Hakora Sukani / four cardinal Mongi); Reform Generation 5-figure cast (Etomi / Erena / Nogida / Senai / Esuna); Hona-German bidirectional flow; Tarakuna landmarks (Inner / Middle / Outer Ring + ceremonial routes); 12-file migration target list.

### Session 1 — Front-loaded heavy lift (CHK-20, 2026-05-08)

| File | Change |
|---|---|
| LR_vocab_governance.md | Added Constitutional and post-1933 vocabulary section (*-ren*, *-to*, *Henkoto*, Etomi Henkoto); empire-naming triple sequence in Kingdom/state expansion; *-kai* / *-gikai* / *Henkokai* etymology cleanup |
| CHAR_hona.md | Full Reform Generation 5-figure biographies (Etomi, Erena, Nogida, Senai, Esuna) with signature quotes, lifespans, continental Europe connections |
| INSTITUTIONS.md | 4 new clustered sections (Etomi Henkoto §157, Imperial Technical Academy §173, Imperial Diplomatic Academy §189, Imperial Women's Educational Foundation §207) — supersedes planned per-INST standalone files |
| TEI_Taraguka.md | Sections 1-5 + 9 fully built (Tarakunakai two-layer, four cardinal Mongi, Erena Compact, Ceremonial Geography, four-anchor pattern); sections 6-8 explicitly parking-grade |

**Session 1 crashed** at LR_vocab_military.md mid-rewrite. 4 of 12 migration targets done.

### Session 2 — Remaining 8 files + tracker + checkpoint (CHK-21, 2026-05-09)

| File | Change |
|---|---|
| LR_vocab_military.md | Added Hohen Imperial Military Family (root + *Hohenwa* formal/elevated + *Meihohen* + *Hinhohen* + *Hunameihen* + *Hunahinhen*) + *Mongi* base morpheme + no-independent-air-force structural lock |
| LR_vocab_geographic.md | Fortification family table extended (Tarakunakai + Hakorakai); new Tarakuna geographic vocabulary section (Hakora Sukani Imperial Port + four cardinal Mongi as Tarakuna toponyms with Erena's architect's mark) |
| FR_modernEra.md | Empire-naming triple sequence modern-era context (the fallen Republic's name taboo; *Miraren* restoration name); 1933 reform settlement structural lock (no-air-force; Etomi Henkoto amendment layer; Esuna's reforms late-Republic rollback / 1933 rebuild + expansion) |
| FR_3rdUnification.md | Etomi the Strategist as marriage-diplomacy phase architect (~1770-1850); Etomi Henkoto foundational charter section |
| FR_19thC.md | Reform Generation arc 1832-1925 as structural framing; Senai integrated into Yunnan 1867 / Guangdong-Guangxi 1877 / Bombay Agreement 1917 / Wilhelmshaven Transfer / 1918 Versailles Memorandum; Hona-German bidirectional flow as locked structural canon; Erena's 40-year Tarakuna construction integrated |
| TEI_09_Hohatei.md | Senai as 19th-century Hokubi Giko institutional ancestor; female-cadet curriculum → Imperial Diplomatic Academy pipeline; the late-Republic attack on Senai's institutional gift narrative |
| TEI_07_Tenaritei.md | Esuna as last great Mone Giko political moment; born Yukotayamori senior Mone Giko aristocratic-monastic household; Yukotayamori family-name vs Yukotaya Mori place-name disambiguation lock |
| TEI_12_Maratei.md | Nogida the Industrialist born on Sinka Kunai to a Goho merchant family (Sinkamori grew there after 1907) — only non-aristocratic Reform Generation figure; Hona-German engineering relationship runs through Sinkamori under Nogida-Maratei influence; Wilhelmshaven Inheritance as Nogida-framework continuation |
| MIGRATION_TRACKER.md (this) | Phase 2f progression table updated with CHK-08 buildout + CHK-20 session 1 + CHK-21 session 2 entries; known issues #19 (architectural shift) + #20 (Yukotayamori disambiguation) added |
| CHK_2026-05-09-1.md (NEW) | Session-close checkpoint record |

**CHK-08 migration COMPLETE** — all 12 migration targets locked and integrated.

## Phase 2f session 4a deliverables (CHK-22, 2026-05-09)

**6 files modified + 1 new CHK file + 1 file retired (manual delete).** Single-file INSTITUTIONS.md architecture explicitly locked + INST Maratei trio appended + accumulated session-residue swept.

### Architectural decision locked

Per author quote in session: *"for now INST is a single file, all matching institutions from the lore will be stored under there. A single file only. No exception. They will be so numerous and big and will pollute and affect the remaining storage limit of Project."* Storage-economy reasoning makes INSTITUTIONS.md the permanent single-file architecture for institutional canon. INST_index.md retired as folder index becomes redundant. Future institutional growth = additional sections within INSTITUTIONS.md, never new files.

### Files

| File | Change |
|---|---|
| INSTITUTIONS.md | Three new sections — §9 Sinkamorikai (integrated fortification-shipyard-naval-command complex; Wilhelmshaven Naval-Engineering Inheritance institutional center; empire's primary ASW research-and-training facility); §10 Sinka Juhan (empire's primary commodity-equity-FX-marine-insurance-banking exchange; Sinkamori letters of credit as informal empire-wide reserve currency; Sinka Giko soft veto on imperial economic policy; Lion's Council institutional grounding); §11 The China Wound and Bharat 1943 (interlocking WWII Active-Meddling major-event institutional canon — ROC formal non-acknowledgment of Tungning sovereign status swallowed via CUF gratitude debt + Bharat 1943 declaration as IIA decades-long backing operationalized). TOC expanded 8→11 sections. ROLE line updated to record single-file architecture lock. CHANGELOG entry added. KEY_TERMS expanded (~17 new entries). CROSS_REFS expanded (Tungning, FR_doctrines, FR_WWII, ATLAS_maritime, LR_vocab_geographic added/expanded). |
| LR_vocab_governance.md | Surgical CHANGELOG edit — line 8 "(still pending Phase 2f session 4; flagged accordingly)" qualifier removed; inline note added explaining supersession by single-file architecture. New 2026-05-09 (session 4a) CHANGELOG entry resolves the INST_sinka_bourse pending status. No body changes. |
| FR_doctrines.md | Surgical CROSS_REFS line 26 edit — rewritten to reflect single-file INSTITUTIONS.md architecture; Sinka Juhan + Sinkamorikai + China Wound + Bharat 1943 institutions now listed as locked sections within INSTITUTIONS.md. LAST_UPDATED 2026-05-08 → 2026-05-09. New CHANGELOG entry. No body changes. |
| MIGRATION_TRACKER.md (this) | Phase 2f progression table updated (Session 4a DONE; Session 4b PENDING). §Next session entry point rewritten for session 4b with architectural-question-to-settle preamble. Known issue #19 expanded to record explicit single-file lock with author quote. Known issue #21 added (CHK-22 session-residue sweep documenting all stale forward-references resolved). This deliverables section added. |
| INDEX_MASTER.md | Phase status table updated (Phase 2f session 4a DONE; session 4b NEXT). INSTITUTIONS/ folder entry rewritten — single-file architecture; 11 sections; INST_index.md retired. "Locked major institutions" quick-reference rewritten to point to INSTITUTIONS.md sections. CHECKPOINTS/ entry COVERS_FILES count updated. PHASE line updated. |
| CHK_index.md | Entries added for CHK-19 (cleanup session DONE), CHK-20 (CHK-08 migration session 1), CHK-21 (CHK-08 migration session 2), CHK-22 (this session). Stale architectural rule line corrected — "INST/ files standalone for major institutions" superseded by "INSTITUTIONS.md single-file clustered architecture (locked CHK-22)." COVERS_FILES count updated. |
| CHK_2026-05-09-2.md (NEW) | Session-close checkpoint record. |

### Files retired (manual delete in Claude.ai UI)

- `INST_index.md` — single-file architecture makes folder sub-index redundant. Author deletes from project knowledge.

### Files already deleted by user pre-session

- `INST_sinkamorikai.md` (94-line standalone created 2026-05-08 in some unfinalized prior session 4a attempt; never tracked) — deleted by user before session 4a draft work began. Canon integrated into INSTITUTIONS.md §9.

## Migration COMPLETE — operational status as of CHK-23 (2026-05-09)

**No further migration sessions required.** Distributed canon is the source of truth. Per-session canon migration (the "after a lore session, store the locks in the right files" overhead) continues indefinitely as a normal cost of distributed-file architecture, but that is not a phase — it is just how the saga works going forward.

### Final state at migration close

- **Phase 2a–2e:** DONE (DISCIPLINE, LANGUAGE, FOUNDATION, TEI, ATLAS, TIMELINE, CLANS)
- **Phase 2f:** DONE (cross-cutting extractions; INSTITUTIONS.md + DIPLOMATIC.md single-file architectures locked exception-free; INST_index.md + DIPL_index.md retired)
- **Phase 2g (formerly: CHARACTERS by-nation full population + MIL by-category extractions):** **CUT as a forced milestone.** CHAR_japan + CHAR_hona exist; other nation files added opportunistically when lore appears. MIL has 6 functional cross-cutting files (intelligence, air_forces, sidf, shipyards, naval_history, yboats); MIL_navy/MIL_army/MIL_aviation category-consolidation deferred indefinitely (current files are operational; consolidation is elegance not necessity).
- **Phase 3 (cross-ref audit):** DONE this session — dead `INST_*.md` references redirected to INSTITUTIONS.md section pointers across TIMELINE_index, DISC_operational_protocols, FR_modernEra, FR_3rdUnification.
- **Phase 4 (completeness audit):** DONE this session — legacy `__NEW_SAGA___*` files spot-checked; canon is distributed across migrated files. Any specific gaps that surface during future lore work get parking-graded and addressed in normal lore sessions, not as migration debt.
- **Phase 5 (legacy retirement):** **Legacy files retained as reference-only archive, not deleted.** Distributed canon is the source of truth; legacy `__NEW_SAGA___*` files remain available for source-text consultation if a parking-grade item needs deep verification, but the operational canon lives in the distributed structure. Author may delete legacy files at any time without canonical impact (they are now redundant), but they cause no harm by remaining.

### What "ongoing migration" means going forward

Every lore session you run will produce locked canon in a CHK file. That canon needs to be moved into the right distributed files (TEI, FR, INSTITUTIONS, DIPLOMATIC, LR_*, CHAR, etc.) at session close. **This is per-session canon storage — not a migration phase.** Treat it the way you'd treat saving a document at the end of a writing session: it is the cost of the file structure, not a project to complete.

### Architectural locks (permanent)

- **Distributed canon is permanent.** Source of truth lives across the structured files.
- **INSTITUTIONS.md single-file** (locked CHK-22). All institutions cluster as sections; no `INST_*.md` files.
- **DIPLOMATIC.md single-file** (locked CHK-23). All bilateral relationships and treaties cluster as sections; no `DIPL_*.md` files.
- **CHAR by-nation organization** (locked CHK-17). One file per nation; brief-depth entries.
- **MIL per-category not per-class** (locked CHK-17). Category files; no per-class equipment files.
- **TEI per-Tei files acceptable** (static foundational data; fixed count of 19; slow change).

### Next session entry point — LORE WORK, not migration

Author's choice of next session topic. Open the next chat with the lore work you want to do — a parking-grade lock to nail down, a character to build out, a region to flesh in, an event to detail, or actual saga prose. The distributed canon is ready; the structure works.

**Migration is closed. Build the saga.**

---

## Historical: §Next session entry point (preserved record)

The pre-CHK-23 §Next session entry point text follows for record-keeping purposes:

**Phase 2f session 4b — DIPL trio.**

### Architectural question to settle at session-start

Before drafting, confirm DIPL/ folder architecture. Two options:
- **(a) Single-file clustered** — parallels the INSTITUTIONS.md lock from session 4a. All bilateral diplomatic relationships and major treaties cluster as sections within `DIPLOMATIC.md`. Storage-economy parallel reasoning. `DIPL_index.md` retired.
- **(b) Per-foreign-power per-relationship-arc files** — current INDEX_MASTER architectural-rule lock (one file = one bilateral relationship across all eras). E.g., `DIPL_germany.md`, `DIPL_britain.md`, `DIPL_us.md`. Treaties land within the relevant power's file.
- **(c) Hybrid** — cluster small treaties by event (per-treaty single sections in DIPLOMATIC.md) while preserving per-foreign-power files for major bilateral relationships.

Recommendation: option (a) — consistent with session 4a precedent and storage-economy reasoning that drove the INSTITUTIONS.md lock. Author confirms before drafting.

### Files to produce (architecture-pending)

- `DIPLOMATIC.md` (or `DIPL_bombay_agreement_1917.md` if option b/c) — Bombay Agreement 1917 (Senai-drafted; protected German-built Hona naval assets at Wilhelmshaven; key Bombay-era diplomatic instrument; British acceptance of 1832 Ranguru grievance settled; Britain ceded Sri Lanka)
- (or `DIPL_wilhelmshaven_transfer_1918_19.md`) — Wilhelmshaven Transfer 1918-19 saga-canonical event; 4 ships (*Taokai* battleship + the 3 Hamburg cruisers); "Western powers watched helplessly"; 1918 Versailles Memorandum (Senai's vindicated warning); destination Goho shipyard absorbed by Sinkamori expansion
- (or `DIPL_treaty_of_midway_1915.md`) — 1915 Midway Agreement bilateral with US; Hokukai Kunai co-administration; only Tei with formal demilitarized civilian-co-administration arrangement with foreign power
- `DIPL_index.md` UPDATE 0 → 3 (or retire if option a)

### Source consolidation

- `FR_19thC.md` §Bombay Agreement 1917 + §Post-WWI Settlement and the Wilhelmshaven Transfer 1918-1919 + §1918 Versailles Memorandum
- `MIL_naval_history.md` (Wilhelmshaven Transfer detail; 4-ship inventory)
- `TEI_17_NaeogiKunaitei.md` (1915 Midway Agreement + Hokukai Kunai detail; demilitarized civilian-co-administration)
- `INSTITUTIONS.md` §Sinkamorikai (Wilhelmshaven Naval-Engineering Inheritance; institutional continuation)
- `INSTITUTIONS.md` §Imperial Diplomatic Academy (Senai's structured-diplomacy template; The Senai Letters archive)
- `CHAR_hona.md` §Senai (full biography; signature quotes)

### Phase progression after session 4b

- Phase 2f COMPLETE
- Phase 2g CHARACTERS by-nation extraction + MIL by-category extraction (2-3 sessions)
- Phase 3 cross-ref verification audit (1 session)
- Phase 4 completeness audit (1 session)
- Phase 5 — retire `__NEW_SAGA___*` legacy files. **Distributed canon model becomes permanent.**

**Total remaining: ~4-6 sessions to full Phase 5 retirement.**

---

## Post-migration lore-work log (not migration)

- **2026-05-19 (CHK-25)** — Ho Nankun (#19) full profile locked; Vuno→Heno rename; Tropical-Monopoly Resource Doctrine.
- **2026-05-19 (CHK-26, backfilled 2026-05-22)** — Tei #13 **Marakatei** full profile locked (Erawa Giko; rubber-monopoly primary; empire's largest economy; heaviest/darkest Cleansing Tei). Cross-registration of Erawa Giko + cities lagged to 2026-05-21.
- **2026-05-21 (CHK-27, backfilled 2026-05-22)** — Tei #14 **Sogi Kunaitei** full profile locked (Maruna Giko; spice-monopoly third pillar + Borneo oil; "Southern Islands"). #13 cross-file catch-up completed this session; named-clan count 9→11, stubs 4→2.
- **2026-05-22 (CHK-28)** — Tei #15 **Sarona** historical-reframe touches (pre-profile). Spanish episode ~20yr→~190yr (c.1700–1890); name+clan locked (Sarona / Mika Giko / Mikanamori); never-Cleansed consistency sweep; the spared-but-suspect Christian framing; Spanish-nativized + receding-archaism dialect direction parked. ~28 live files updated in one consolidated pass. **Full Sarona profile still pending.**
- **2026-05-22 (CHK-29)** — Tei #15 **Sarona** FULL PROFILE LOCK. Built TEI_15_Sarona.md + one-pass cross-file registration (CLANS_inventory, LR_vocab_geographic/culinary/cultural, LR_strata, CULT_imperial_texture, TEI_index, ATLAS_structure, INDEX_MASTER, FR_premodern + FR_19thC origin revision). Mika earned-restoration origin; sub-Giko Sebana/Bikora/Bagura; Mikanakai naval depot; WWII footing corrected (secure anchor + Navy supply/repair depot); population corrected ~13M→~7M (canon). Only #16 Mintei remains a stub.
- **2026-10-05 (CHK_2026-10-05-2) — Age 9 "the Reckoning" (1900–1941) deployed** (council sitting + six builder lanes; author gates listed in the checkpoint). NEW: `FR_reckoning` (the Age 9 spine; FR_modernEra and FR_19thC superseded for 1900–1941), `EV_bombay`, `EV_coronation_eve`, `EV_ledger`, `EV_empty_seat`, `EV_tally`, `EV_restoration`, `DYN_kora`, `DYN_kamora`; Age 9 chapters across DYN/TEI/CLANS/CHAR/INSTITUTIONS/DIPLOMATIC/MIL; ERA 9 in TIMELINE_spine; the province accounting 13 + 3 + 2 + 1 (Ceylon a member kingdom); 42 Age 9 coinings filed pending in `work/drafts/PENDING_coinings.md`; the retired strongman purged from the record.
- **2026-10-28 — the army deployed** (army council chunks 1–5 and the side councils: China, India, Hong Kong, the Hexagram, the combines, armour, the surrenders, the 1935 world, Switzerland; six builder lanes). NEW: `MIL_army_history` (the army era by era, c.1780 → 10 Dec 1941), `REG_formations.tsv`, `REG_army_kit.tsv`, `CHAR_china`, `CHAR_bharat`, `CHAR_britain`; new sections in DIPLOMATIC, EV_empty_seat (§10a), EV_restoration (§3a) and CULT_warrior (§9a); the army's and the side councils' names registered in the language files; the fallen combine's name re-spelled Nanyan (Nan + Yan, author ruling 2026-10-24).
