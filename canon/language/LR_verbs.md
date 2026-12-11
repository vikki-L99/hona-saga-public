---
FILE: LR_verbs.md
FOLDER: LANGUAGE/
ROLE: Hona verb system — core verb lexicon, the complete gendered TAM table, the six fusion patterns, the irregular verbs, and the imperative/hortative system.
LAST_UPDATED: 2026-10-11
CHANGELOG: |-
  - 2026-10-11 [SWEEP BATCH 1 — LANGUAGE AUTHORITY — author rulings 2026-10-11]: iki 'live' → Hokī, iku 'die' → Tomuro (author picks; Rule 3 — the 'false friend' defence withdrawn, both now on the blacklist); paradigms re-derived (Hokī Pattern 1, Tomuro Pattern 2).
  - 2026-10-02 [LANGUAGE CLEAN-UP PASS]: `reiso`'s paradigm still showed the retired `khiku` forms (khikutae / khikue / khikude / khikudo) in §3, §4 Pattern 6 and §5 — re-derived as reisotae / reisoe / reisode / reisodo (Pattern 6, like `moki`/`iki`). The "one aspirated fossil" notes in §5, KEY_TERMS and CROSS_REFS struck: Honanuma has no aspirate fossils.
  - 2026-09-30 [`Kikumo` → **`Senē`**]: it carried `kiku` (菊 / 聞く) and was the partner of the retired `khiku`. **`reiso` / `Senē` is now a clean AGE doublet** — archaic-formal beside modern-everyday. Also struck the stale claim that `reiso` is *"the language's single aspirated fossil"* — that described `khiku`, which is gone: **Honanuma has no aspirate fossils.**
  - 2026-09-30 [**RULE 3 SWEEP — the first this file has ever had**]: the table's reversed columns made it invisible to every tool, so nothing had checked it. **`miru`→`moki`** (見る = "to see" — a real Japanese verb with its real meaning), **`kiu`→`kuhu`** (聞く), **`kyue`→`kuhue`** (banned `ky-` glide), **`khiku`→`reiso`** (banned `kh` aspirate). **`waa` and `yuu` were false positives and were NOT changed** — they are `wā`/`yū`, long vowels; `coin.py`'s diphthong test was fixed instead. **`iki`/`iku` kept as deliberate false friends.** **`Senē` flagged for the author.** Parser fixed in `build_meaning_coiner.py`.
  - 2026-09-29 [`pai` → **`Omi`**, author-chosen]: the verb "to give" carried the banned `/p/`. **Both regular escapes were blocked** — `hai` is the locked people-suffix and `bai` was taken — so it needed a fresh root. Author: *"something unusual yet still soft… we rarely use O initials."* **`Omi`** is Tier-1 clean: two syllables, both open, no coda, and vowel-initial in a slot the corpus barely uses. Full paradigm re-derived: omi / omitae / omite / omite / omito.
  - 2026-07-03 (LANGUAGE REVAMP — locked, NEW FILE in this layout): three-way gendered TAM (neutral written -Tae/-Mae/-Kae…, male spoken -te/-me/-ke…, female spoken -to/-mo/-ko…); the Ha- Tier-4 honorific; the six fusion patterns; five irregulars (wata, tade, kuhu, reiso, moki). **Fixes folded:** retired *soka* → **Sauna** (wait) and *rokai* → **Koena** (of course); added **Senē** (modern/common "to love") beside **reiso** (archaic/romantic, the one aspirated fossil); corrected the negation example pronoun *Ō-ka* → **Kakoi-ka**.
CROSS_REFS:
  - [[LR_phonology]] (sound laws; no aspirates, no aspirate fossils)
  - [[LR_grammar]] (TAM overview, voice, negation)
  - [[LR_registers]] (gendered "I"; the four tiers)
KEY_TERMS: |-
  - gendered TAM: -te/-to (realis), -me/-mo (future), -ke/-ko (past), -nate/-nato (prog), -bure/-buro & -buke/-buko (exper.)
  - neutral written TAM: Tae/Mae/Kae/Natae/Bure/Buke; Ha- honorific
  - fusion patterns (T-dissolution, T-lenition, vowel-merger, haplology, palatalisation, T+vowel-blend)
  - irregular verbs: wata, tade, kuhu, reiso, moki
  - reiso (archaic "love") vs Senē (modern "love") — an age doublet
  - Sauna (wait), Koena (of course); imperative (bare root); hortative -sore
---

# Hona Verbs & Fusion Rules

> ### ⚠ THIS FILE WAS INVISIBLE TO EVERY TOOL UNTIL 2026-09-30
>
> Its table runs **| English | Root |** — reversed from every `LR_vocab_*` file — and the root was not
> bolded, so the parser (which looks for `| **word** |`) matched **zero rows here.** For months the Meaning
> Coiner, the collision checker and `validate_corpus.py` could not see **a single Hona verb**. That is why a
> gap-audit reported *see, hear, give, take, come, know, think* as missing when they were all sitting in §3,
> and why nothing ever flagged the Rule 3 hits below. **Fixed in `build_meaning_coiner.py` with an explicit
> `VERB_ROW` pattern — do not "tidy" that special case away without changing this table first.**
>
> ### ✅ FOUR REPAIRS, 2026-09-30
>
> | was | now | why |
> |---|---|---|
> | **`miru`** (see) | **`moki`** | **見る *miru* is Japanese for "to see."** A real Japanese word with its real Japanese meaning, on one of the twenty most-spoken words in the language — the exact case Rule 3 exists to stop. |
> | **`kiu`** (hear) | **`kuhu`** | 聞く *kiku* "to hear" — same meaning, one sound apart. |
> | **`kyue`** (hear, casual) | **`kuhue`** | `ky-` is a banned glide cluster (author ruling 2026-09-29). |
> | **`khiku`** (love, archaic) | **`reiso`** | `kh` is a banned aspirate. |
>
> **`waa` (go) and `yuu` (take) were flagged and are CORRECT** — they are `wā` and `yū`, a consonant plus a
> **long vowel**, not a glide plus a diphthong. The tool's rule could not tell the two apart; **the tool was
> fixed, not the words.**
>
> **⚠ STILL OPEN — `Senē` (love, modern):** legal, but it contains `kiku` (Japanese 菊 *chrysanthemum* /
> 聞く *to hear*). It was the pair-partner of the retired `khiku`. **Author's call — flagged, not touched.**
>
> **✅ `iki` (live) → `Hokī`, `iku` (die) → `Tomuro` (author picks, 2026-10-11).** The old note kept them as
> "false friends"; that defence was wrong — 生き(る) *iki(ru)* "live" and 逝く *iku* "die" are real Japanese
> words with the **same** meanings, the exact `miru` case above (Rule 3). `iki` and `iku` are now on
> `tools/rule3_blacklist.txt`.

## 1. Verb Structure

Every verb in a full sentence = **invariable root** (dictionary form = Tier-1 imperative) + **TAM particle** (+ **Ha-** honorific prefix in Tier 4). The bare root alone is the **command** (Tier 1) — intimate with close friends, rude otherwise. A polite statement requires the TAM particle.

---

## 2. The Complete TAM Table

Three-way in the spoken language: **Neutral** (written / formal / literary / gender concealed), **Male** (spoken, -e), **Female** (spoken, -o).

| Function | Neutral | Male | Female |
|----------|---------|------|--------|
| Realis / Present | **-Tae** | **-te** | **-to** |
| Future | **-Mae** | **-me** | **-mo** |
| Past / Completive | **-Kae** | **-ke** | **-ko** |
| Progressive | **-Natae** | **-nate** | **-nato** |
| Experiential (statement) | **-Bure** | **-bure** | **-buro** |
| Experiential (question) | **-Buke** | **-buke** | **-buko** |

**Tier 4 (Honorific):** prefix **Ha-** — Neutral -Hatae/-Hamae/-Hakae…, Male -hate/-hame/-hake…, Female -hato/-hamo/-hako…

---

## 3. Core Verb Lexicon

Root (Tier-1 / dictionary) · Tier-3 written neutral · casual spoken (all three genders). Where two spoken forms are shown, the shorter is faster/more casual.

| English | Root | Tier-3 Written | Neutral | Male | Female |
|---|---|---|---|---|---|
| eat | **saa** | saatae | saae | saade | saado |
| drink | **tau** | tautae | taue | taude | taudo |
| go | **waa** | waatae | waae | waade | waado |
| come | **tō** | tōtae | tōe | tōde | tōdo |
| see | **moki** | mokitae | mokiae / mokie | mokide / mokie | mokido / mokio |
| hear | **kuhu** | kuhutae | kuhue | kuhue | kuhuo |
| give | **omi** | omitae | omite | omite | omito |
| take | **yuu** | yuutae | yuue | yuude | yuudo |
| live | **Hokī** | Hokītae | Hokīe | Hokīde | Hokīdo |
| die | **Tomuro** | Tomurotae | Tomuroe | Tomurode | Tomurodo |
| know | **hise** | hisetae | hisē | hisede | hisedo |
| think | **eyo** | eyotae | eyoe | eyode | eyodo |
| want | **oka** | okatae | okae | okade | okado |
| say / talk | **wata** | watatae → watae | watae | watae | watao |
| ask | **sayu** | sayutae | sayue | sayude | sayudo |
| answer | **yusa** | yusatae | yusae | yusade | yusado |
| understand | **nara** | naratae | narae | narade | narado |
| forget | **mu** | mutae | mue | mude | mudo |
| remember | **tade** | tadetae | tadē | tadē | tadō |
| love (archaic/romantic) | **reiso** | reisotae | reisoe | reisode | reisodo |
| love (modern/common) | **Senē** | Senētae | Senēe | Senēde | Senēdo |
| happen | **kite** | kitetae | kite | kitede | kitedo |
| maybe | **kikoi** | kikoitae | kikoe | kikoide | kikoido |
| of course | **Koena** | Koenatae | Koenae | Koenade | Koenado |
| wait | **Sauna** | Saunatae | Saunae | Saunade | Saunado |
| apologise | **tobanka** | tobankatae | tobankae | tobankade | tobankado |

**Incomplete verbs** (**kikoi**, **Koena**, **Sauna**, **tobanka**) require a TAM particle in full sentences; the bare root suffices as a standalone interjection.

**On "love":** **reiso** is the older, romantic, formal word. *(It was `khiku` until 2026-09-30; the `kh` aspirate is banned, and the "single aspirated fossil" note that stood here died with it — **Honanuma has no aspirate fossils at all.**)* **Senē** is the modern, common, everyday word. reiso is the poet's; Senē is the people's.

---

## 4. Spoken Fusion Rules

When a verb root ending in a vowel meets a t-initial TAM particle, the intervocalic /t/ may lenite (→/d/) or drop; outcome depends on speed and root. Rules below describe **normal casual speech** (neutral -Tae / male -te shown; female -to behaves identically).

**Pattern 1 — T dissolves between open vowels** (root ends in long vowel/diphthong): saa+Tae → *saae* (fast) / *saade* (moderate); waa → waae/waade; tō → tōe/tōde; yuu → yuue/yuude; tau → taue/taude; Hokī → Hokīe/Hokīde.

**Pattern 2 — T lenites but holds** (consonant-anchored or short-vowel root): omi+Tae → **omite** (the vowel-initial root is light; /t/ holds); eyode; sayude; yusade; narade; mude; kitede; kikoide; Koenade; Saunade; tobankade; Tomurode.

**Pattern 3 — Merger into a long vowel** (root ends phonetically close to -Tae): tade+Tae → **tadē**; tade+te → **tadē**; tade+to → **tadō**.

**Pattern 4 — Haplology** (root ends in the particle's syllable): wata+Tae → **watae**; wata+te → **watae**; wata+to → **watao**.

**Pattern 5 — Palatalisation** (root ends in high vowel gliding into the consonant): kuhu+Tae → **kuhue**; kuhu+to → **kuhuo**.

**Pattern 6 — T + vowel blend, no drop** (two-syllable root, short final vowel): moki → mokide/mokie; hise → hisede/hisē; reiso → reisode/reisoe.

---

## 5. Irregular Verbs

Memorised; not fully predictable from §4.

- **wata** (say): neutral & male both → **watae**; female → **watao**. *(Gender lost in the male form — context supplies it.)*
- **tade** (remember): neutral & male → **tadē**; female → **tadō**.
- **kuhu** (hear): neutral & male → **kuhue** (hu + e fuse into one reshaped syllable; the old glide form *kyue* is retired — CGV banned 2026-09-29); female → **kuhuo**.
- **reiso** (love, archaic): now regular under Pattern 6 (reisoe / reisode, female reisodo). It is listed here only because its predecessor `khiku` kept a breathy `kh-` in every form — gone with the aspirate ban (2026-09-30).
- **moki** (see): two accepted neutral variants **mokiae / mokie**; the short **mokie** coincides with the male form.

---

## 6. Imperative & Hortative

- **Bare root** = Tier-1 command (intimate or rude): **Saa!** "Eat!"
- **Root + -sore** = polite suggestion / hortative ("let's …"): **Saa-sore!**
- Politeness in commands otherwise comes from Tier-3/4 TAM particles. Prohibitive = **ma-…-na** (LR_grammar §13).

---

## 7. Negation (recap; full in LR_grammar §6)

Circumfix **ma-[verb]-bako** (casual) / **ma-[verb]-habako** (formal absolute); the negated root takes no TAM.
- **Kakoi-ka ma-saa-bako.** — "I do not eat." (casual)
- **Kakoru-ka ma-saa-habako.** — "I, your servant, have never eaten." (formal absolute)
