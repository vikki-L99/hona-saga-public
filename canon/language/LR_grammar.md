---
FILE: LR_grammar.md
FOLDER: LANGUAGE/
ROLE: Honanuma grammatical architecture — the head-final SOV skeleton, case particles, TAM, predicate structure, negation, voice, modality, questions, plural, demonstratives, comparison, relative clauses, commands, word-formation, and court address.
LAST_UPDATED: 2026-10-15
CHANGELOG: |-
  - 2026-10-15 [NAMES BATCH 3 — THE PLACES OF THE 1940 WORKS — AUTHOR GO]: the Emphatic Wo example now uses Hekimu ("truth"); the old example used the blacklisted Toko (names batch 3)
  - 2026-10-14 [NAMES BATCH 2 — AUTHOR GO]: Daiko → Deiko and its compounds (TeiDeiko, TeiDeikowa, MoriDeiko, Nankandeiko/Nankandeikowa, Nigudeiko, Tamahora Deiko, Toru Deiko); Mudan (the levy's plural) → Mudoi; the real 1874 Mudan expedition untouched (author rulings 2026-10-14; held doc names_batch2_held_2026-10-14).
  - 2026-10-11 [SWEEP BATCH 1 — LANGUAGE AUTHORITY — author rulings 2026-10-11]: the two pointers that sent pronouns to the "four-tier register" now name LR_registers' three axes and mark the four-tier pronoun set as historical record (superseded 2026-09-28).
  - 2026-10-02 [LANGUAGE CLEAN-UP PASS]: locked-feature #9 corrected from three tones (Low/Mid/High) to the two-level pitch system (`Soft` + rare `Medium`, since 2026-09-30); particles are `Soft`, not "Mid-toned".
  - 2026-09-30 [NO SOURCE LANGUAGE — author ruling]: Burmese-descent etymologies removed. Honanuma has **no source language**; affected words are **native roots** kept because they are legal and sound right (`CLAUDE.md` §5c). **Contact loans (Sinic, Pali, Sanskrit, Arabic/Persian, German, Iberian), toponym nativizations and Rule 2 names are UNCHANGED.** No spelling changed; only etymologies died.
  - 2026-08-29 (sound revamp — tonal flip): locked-feature #9 flipped **Non-tonal → Tonal** (3 level pure-pitch tones; marked in the script, not romanization; particles typically Mid-toned; see LR_phonology §1). Case-particle header re-labeled "one syllable each" (mora-timing retired). Grammar structure otherwise unchanged — the systematic-grammar trim is a separate later pass.
  - 2026-07-03 (LANGUAGE REVAMP — locked): replaced the outdated Vietnamese-template grammar with the Burmese/Tibeto-Burman skeleton. SOV, verb-final, postpositional, head-final; invariable roots + particles; no copula (Sare/Mateda retired — Subject-ka + Predicate + TAM is universal); circumfix negation; -yoka yes/no; WH in situ; Ha- honorific. Gendered TAM + fusion + verb lexicon live in LR_verbs.md. **Gap-fills integrated** (salvaged/coined 2026-07-03): passive **-han**, causative **-sei**, modality **Nana** (can) / **Yakaei** (must, pre-verb) / **Sakaei** (should, post-verb), universal plural **-mo**, "we" **Kakomo** (excl) / **Amamo** (incl), demonstratives **Di/Ho/Dima/Homa**, comparison **Samo**, relative clause **-re** (context-disambiguated), quotative **-tei**, verb→noun **-mu**, WH **Edore** (which) / **Ēsamo** (how-many, provisional). Court address (Komomoru/Komoderu), the no-pronoun rule, and the Henkowa Takomori rally preserved from the old system.
CROSS_REFS:
  - [[LR_verbs]] (gendered TAM table, verb lexicon, fusion rules)
  - [[LR_registers]] (the three register axes; the four-tier frame and its pronoun set are historical record there)
  - [[LR_phonology]] (sound-laws)
  - [[LR_vocab_core]] (conjunctions, numbers, classifiers, WH-words)
  - [[LR_vocab_governance]] (Henko/Henkowa; Komomoru/Komoderu; the thin-court lore)
KEY_TERMS: |-
  - SOV, verb-final, postpositional, head-final; invariable roots + particles
  - case particles: -ka -go -do -re -ma -he -gana -nae/-nomoe
  - TAM Tae/Mae/Kae/Natae/Bure/Buke; Ha- honorific; no copula (Subject-ka + Predicate + TAM)
  - passive -han; causative -sei; negation ma-…-bako / ma-…-habako
  - modality Nana (can) / Yakaei (must, pre-verb) / Sakaei (should, post-verb)
  - plural -mo (universal); we Kakomo (excl) / Amamo (incl); military Mudai→Mudoi
  - demonstratives Di/Ho/Dima/Homa; comparison Samo; relative clause -re; quotative -tei; verb→noun -mu
  - questions -yoka; tag -de; WH Eude/Are/Eumare/Atore/Eroe/Ēsare + Edore/Ēsamo
  - imperative (bare root); hortative -sore; emphatic Wo; Noun-Numeral-Classifier
  - court no-pronoun rule; Komomoru/Komoderu; Henkowa Takomori
---

# Hona Grammar — Skeleton and Particles

## 1. Architecture

Honanuma is **head-final SOV** — verb-final, postpositional, modifiers before the head. *(Author-layer: we modelled this architecture on Burmese. That is how we built it, not where the language comes from — Honanuma descends from nothing real.)* The verb root never changes; all tense, aspect, mood, voice, and negation ride on separate particles that may fuse phonetically in casual speech (LR_verbs.md).

**Locked features:**
1. **SOV, verb-final.** 2. **Postpositional** (role-markers follow the noun). 3. **Head-final** (modifiers precede the noun). 4. **Agglutinating particles, light inflection.** 5. **No separate copula** (adjectives are stative verbs; nominal predication uses the same particle frame). 6. **Circumfix negation.** 7. **Classifiers** in Noun–Numeral–Classifier order. 8. **Topic-comment** overlay on top of SOV. 9. **Lightly tonal** — two level pitches, `Soft` (default, unmarked) and a rare `Medium` (an acute `á` in romanization, and only where two words would otherwise be spelled alike; see LR_phonology §1); grammatical particles are `Soft`. Real-language irregularity is welcome (irregular verbs, the irregular plural Mudai→Mudoi).

---

## 2. Case Particles (one syllable each)

| Particle | Role | | Particle | Role |
|---|---|---|---|---|
| **-ka** | subject (doer) | | **-he** | direction (to/towards) |
| **-go** | object (target) | | **-gana** | source (from) |
| **-do** | topic ("as for…") | | **-nae** | with (informal) |
| **-re** | possessive (of/'s) *(also relative clause, §12)* | | **-nomoe** | with (formal) |
| **-ma** | location (at/in) | | | |

Subject **-ka**, object **-go**, genitive **-re** drop in casual speech (Burmese-style).

---

## 3. TAM (overview)

Base written (Tier-3 neutral) forms. The spoken language marks **speaker gender** (male -e / female -o) and casual **fusion** — the full three-way table + rules are in **LR_verbs.md**.

| Function | Neutral | Honorific (Tier 3–4) |
|---|---|---|
| Realis/Present | **Tae** | Hatae |
| Future | **Mae** | Hamae |
| Past/Completive | **Kae** | Hakae |
| Progressive | **Natae** | Hanate |
| Experiential (stmt / q) | **Bure / Buke** | Buhare / Buhara |

The honorific prefix **Ha-** elevates any TAM particle.

---

## 4. Predicate — Universal (no copula)

**Subject-ka + Predicate + TAM particle.**
- "The mountain is big" = **Tona-ka kī Tae.**
- "She is the Henkowa" = **Matare-ka Henkowa Hatae.**
- "I have rice" = **Kakoi-ka arasu-go Tae.** (lit. "I rice is")

The old **Sare** / **Mateda** are retired.

---

## 5. Voice — Passive & Causative

- **Passive -han** (native root "undergo"): attaches to the verb **before** the TAM. The workhorse of the persecution/dark register.
  - *Saukai-ka taiku-han-kae.* — "Saukai was attacked." *(Yatada-gana* "by the enemy" optional, ablative/source.)*
- **Causative -sei** ("make/let someone do"): verb + **-sei** + TAM. *Deiko-ka mudai-go waa-sei-kae.* — "The lord made the soldier go."

---

## 6. Negation

Circumfix: **ma-[verb]-bako** (casual) / **ma-[verb]-habako** (formal absolute). A negated verb takes no TAM particle. Negated modality stacks (*ma-…-Nana-bako* "cannot").

---

## 7. Modality

- **Can** = **Nana** (verb + Nana + TAM): *Kakoi-ka waa-Nana-tae.* "I can go."
- **Must** = **Yakaei**, a separate word **before** the verb: *Kakoi-ka Yakaei waa-tae.* "I must go."
- **Should** = **Sakaei**, a separate word **after** the verb: *Kakoi-ka waa Sakaei-tae.* "I should go."
- **Want** = the verb **oka** (§ verb lexicon), not a modal.

---

## 8. Questions

- Yes/no: sentence-final **-yoka** (casual **-yukai / -yokai / -yuai**). Past-question = **-yoka** on a past (Kae) verb — no separate particle.
- Tag: **-de**.
- **WH-words stand in place** (no special particle): who **Eude** · what **Are** · where **Eumare** · when **Atore** · why **Eroe** · how **Ēsare** · which **Edore** · how-many **Ēsamo**.

---

## 9. Pronouns, Plural & "We"

Personal pronouns live in **LR_registers.md** (its four-tier set is historical record, superseded 2026-09-28 by part4 §8A; the register system is now the three axes). Grammar-level notes:

- **Plural = -mo** (universal, replaces the old -te/-mo split). Noun-slot; distinct from the verb-slot female-future -mo and the round-classifier -mo.
- **We (exclusive)** = **Kakomo** (Kakoi + -mo). **We (inclusive)** = **Amamo** (native root + -mo).
- **Military plural by vowel change:** **Mudai** (a soldier) → **Mudoi** (soldiers), like English *man* → *men* (names batch 2, author 2026-10-14).
- **Court no-pronoun rule (locked):** when addressing any national figure (TeiDeiko up to Henkowa), no pronoun is used — the title carries the reference (Komomoru / Komoderu, §16).

---

## 10. Demonstratives

this **Di** · that **Ho** · here **Dima** · there **Homa**. (Prenominal: *Di Tei* "this province.")

---

## 11. Comparison

"than" = **Samo** (postposed to the standard): *Mori-ka Mandara Samo kī Tae.* "The city is bigger than Mandara."

---

## 12. Relative Clauses & Quotative

- **Relative clause = -re** (the same particle as the possessive; context disambiguates): *[Hona-go moki-re] Henkowa* "the Empress who beholds the sky."
- **Quotative = -tei** ("say/think that…"): *[…-tei] wata-tae.*

---

## 13. Commands & Suggestions

Bare verb root = imperative (Tier 1, rude unless intimate): **Saa!** "Eat!" Polite suggestion/hortative = root + **-sore** ("let's …"): **Saa-sore!** Prohibitive = **ma-…-na**.

---

## 14. Word-Formation

Compound = **modifier + HEAD** (head last). Verb→noun = **-mu**. Agent = **-ko** (high office) / **-da** (ordinary person). Adjectives are stative verbs (take TAM directly). Adverbs = reduplicate the stative stem.

---

## 15. Number & Classifiers

Counting = **Noun – Numeral – Classifier** (numbers and the classifier set in LR_vocab_core.md). "A / some" = numeral **Asa** (one) + classifier.

---

## 16. Court Address, Rally & Emphasis

- **Komomoru** — "Your Majesty," the reigning Emperor/Empress **only**. **Komoderu** — the rest of the imperial family. Under the no-pronoun rule (§9) these replace the pronoun entirely when addressing the throne.
- **Henko** (Emperor) / **Henkowa** (Empress) — job-titles, not names (the -wa female suffix; LR_vocab_governance).
- **The imperial rally — `Henkowa Takomori!`** ("Long live the Empress!"; *Takomori* = eternal-living). Warrior register, chanted in threes, clipped to **`Takomori!`** in the charge. *(Loyalist/imperial cry; the republican forces do not raise it.)*
- **Emphatic Wo** ("really/indeed"): *Hekimu Wo* "truly" (truth + the emphatic).

---

## 17. Sample Sentences

1. **Henkowa-ka Botaru Hatae.** — "The Empress is holy." (stative + honorific realis)
2. **Kora Giko-ka Tei-go otoka-tae.** — "The Kora clan rules the province."
3. **Saukai-ka Yatada-gana taiku-han-kae.** — "Saukai was attacked by the enemy." (passive)
4. **Kakoi-ka Henkowa-he Are-go wata Sakaei-tae?** — "What should I say to the Empress?"
5. **Kakomo-ka Hanrakai-he waa-Nana-mae — Dabae Tare-ka ma-narakai-bako.** — "We can go to the citadel — but he will not fight."
