# The Hona Saga — reading copy

An alternate-history world of the 1930s–40s, by **Viktoria** (the author and creative director).

In this world, a great Southeast Asian empire, **Hona** (also called the Miraren Empire, capital Tarakuna), was never colonized. By 1940 it is an industrial peer of the United States. It covers what in our world is Burma, Thailand, Laos, Cambodia, Vietnam, Malaysia, Indonesia (except New Guinea), the southern Philippines, eastern Bengal, Assam, Yunnan, Guangdong and Guangxi. Tungning (Taiwan) and Ceylon are member nations. The story runs toward Japan's surprise attack on Hona's Pacific base at Saukai (Guam) on 10 December 1941.

This repository is a **read-only copy of the saga's canon**, published so that other readers and AI assistants can discuss it with the author. The working repository (drafts, councils, notes) is private.

---

## For an AI assistant reading this

**Start with the `ai/` folder:** `ai/CANON_DIGEST.md` (the whole saga in one read), `ai/READING_GUIDE.md` (how to fetch, what is canon, reading lists by topic, known open items), `ai/GLOSSARY.md` (names and marks) and `ai/FILE_MAP.md` (every file, its size and what it holds).

- **The files are the source of truth.** Answer from them, not from memory, and point to the file (and line, if you can) you used.
- **Where the canon stands:** everything up to **10 December 1941** has been revised and is settled canon. Anything dated after that is **old, unrevised lore**: treat it as raw material, not as fact.
- **The author decides.** Suggest, question and add depth freely, but do not treat your own suggestions as canon.
- **The rules of the world** are in `CLAUDE.md` (the operating manual) and `canon/discipline/DISC_canon_rules.md`. The most important ones:
  - **Territory.** No Western power ever ruled Hona's core lands. There was no British Burma, no French Indochina, no Dutch East Indies and no US Philippines. Foreign powers could win wars, impose treaties and blockade, but never hold Hona ground.
  - **Real names stay real.** Britain, Japan, the Royal Navy and so on keep their real names. Only Hona's own people, places and institutions have Hona names.
  - **Lore is written in English.** Hona-language words (titles, laws, everyday words) live only in `canon/language/`. Names of people and places stay in Hona.
  - **The language has strict sound rules:** no "l", no "p" (except a few old fossils), no "sh" in new words, no syllable "si". It must not drift toward Japanese. See `canon/language/LR_phonology.md`; `tools/sound_laws.py` checks a word: `python -c "import sys; sys.path.insert(0,'tools'); import sound_laws as s; print(s.illegal('Haihonmori'))"`.
  - **Real people keep their real character.** They can have plausible private links with Hona's people, but nothing their real record rules out.

## Where to start

| If you want… | read |
|---|---|
| the whole story in short | `canon/timeline/spine/TIMELINE_spine.md` (Ages 1–8) and `TIMELINE_spine_2.md` (Age 9) |
| the modern era (1900–1941) | `canon/foundation/FR_reckoning.md`, then the `canon/events/EV_*.md` deep dives |
| the road to war with Japan | `canon/events/EV_road_to_saukai.md` |
| the rulers: Empress Honara (d. 1940) and Empress Minara | `canon/dynasties/DYN_kora.md`, `canon/events/EV_accession.md`, `canon/characters/CHAR_hona.md` |
| government, law and diplomacy | `canon/institutions/INSTITUTIONS.md`, `canon/institutions/DIPLOMATIC.md`, `canon/registers/REG_laws.md` |
| the armed forces | `canon/military/` (start with `MILITARY.md`) and `canon/registers/REG_military_hq.md` |
| the economy and firms | `canon/industry/` (start with `INDUSTRY_index.md`) |
| the provinces | `canon/tei/` (one file per province) |
| people | `canon/characters/CHAR_*.md`, `canon/registers/REG_persons.md` |
| the language | `canon/language/` (start with `LR_index.md` and `LR_glossary.md`) |
| everything, indexed | `canon/indices/INDEX_MASTER.md` |

## Labels you will see in the files

- `[canon revised — FILE:LINE]`: a statement backed by another canon line.
- `[real — verified: URL]`: a real-world fact, checked.
- `[attested]` / `[semi-attested]` / `[legendary]` / `[propaganda]`: how sure the in-world historians are about an older event.
- `[author go DATE]`: the author approved this on that date.

*This copy is refreshed from the private repository from time to time.*

---

© 2026 Viktoria. All rights reserved. This copy is published for reading and discussion only. Do not copy, adapt or reuse the world, its names or its language without permission.
