#!/usr/bin/env python3
"""
sound_laws.py — THE ONE COPY of the coining laws. Every generator reads this.

    coin.py · deploy_coinings.py · build_meaning_coiner.py (Meaning Coiner)
    build_name_generator.py (Name Generator)

WHY THIS EXISTS (2026-10-01). Before this file, each tool carried its own copy of
the rules, and they drifted: on 2026-09-30 the Meaning Coiner could still produce
`si` words, deploy_coinings.py would have filed them, three tools banned the legal
medial `ng`, and EVERY tool rejected coda+onset words (`Nankan`, `Henko`, `Monda`),
so medial codas were silently discarded and every batch came out open CV.CV.

> A new ruling is ONE edit here, then `tools/REBUILD.bat`. Never edit a copy.

These are COINING laws — stricter than validate_corpus.py, which checks the
existing corpus and carries the fossil/loan exemptions. Patterns are written in
the regex subset Python and JavaScript share (no inline flags, no lookbehind),
and run on a lowercased word with doubled vowels for length (`aa`, not `ā`).
"""

import os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULE3_FILE = os.path.join(ROOT, "tools", "rule3_blacklist.txt")

# (pattern, reason). Checked in order; the first hit is the reason shown.
LAWS = [
    (r"[lpqvfx]",                      "banned letter — /l/ banned, /p/ archaic, q v f x not in the inventory"),
    # Only the FINAL /ŋ/ died. Medial `ng` is coda -n + onset g- (Sēn·gi = Nan·kan): legal.
    (r"ng$|ng[^aeiou]",                "dead final -ng (medial n+g is legal)"),
    # `si` retired 2026-09-30: lenites to `hi`, or `i` where `hi` is taken. sa/se/so/su stand.
    (r"si",                            "the syllable `si` is retired — use `hi`, or `i` where `hi` is taken"),
    # /sh/ is DYING: fossils only, never coined with (author ruling 2026-09-30).
    (r"sh",                            "/sh/ is a dying sound — fossils only"),
    (r"^z",                            "word-initial z- is banned"),
    # Tier 3 -k/-t is hand-placed only (LR_phonology §2); the tools never generate one.
    (r"[kt]$",                         "no coined word ends in -k/-t (Tier 3 -k/-t is hand-placed; no name ever ends in one)"),
    # NO -nu ban: `Nu` is a WORD, not a suffix (Mu·nu, E·nu) — author ruling 2026-10-11, ledger #45.
    # Tara- freed by the author 2026-10-30 ("still banning Tara isn't what I want"): a sound, not a word; only a
    # word that echoes the capital (Tarakuna) or a state office is not chosen — check.py's neighbour test shows those.
    (r"^(kor|kur)",                    "naming rule, not a sound law (DISC_canon_rules § Naming sound-laws): no NEW Kor-/Kur- coinings — names that existed before 2026-06-25 are grandfathered"),
    (r"^(hoso|nigu|daiko|deiko)",      "rank word inside a name"),   # Deiko = Daiko re-formed (names batch 2, 2026-10-14)
    # 2026-10-02 [LANGUAGE CLEAN-UP PASS]: nn/mm are coda + onset (Hon·na, Bun·no, Tan·no, En·nam
    # are live canon; LR_phonology §9) and are legal. Only doubled STOPS are banned.
    (r"(kk|tt|dd|gg|bb)",              "doubled stop (geminate nasals nn/mm are legal)"),
    # A geminate nasal must sit between vowels: no `nnk`, `mmn`, `nmm`, no final `-nn`.
    (r"[^aeiou]{3}|(nn|mm)$",          "three consonants in a row, or a word-final geminate"),
    (r"(kh|th|ph|bh|dh|gh)",           "aspirate"),
    # A DOUBLED vowel is LENGTH, not a diphthong: `waa` = wā, `yuu` = yū — legal.
    (r"[yw](?!aa|ii|uu|ee|oo)[aeiou][aeiou]", "glide + diphthong"),
    # `ky` is NEVER illegal — it survives in archaic words (Kyo, Kyotai): author ruling 2026-10-11, ledger #46.
    (r"[bdgtsrmnhjzC][yw][aeiou]",     "consonant+glide cluster (mya/nwe) — banned 2026-09-29 (ky is exempt)"),
    # A LONG vowel + a vowel is legal hiatus (Dōi, Ēawa): a doubled vowel counts as one (author 2026-10-11).
    (r"([aeiou])(?!\1)([aeiou])(?!\2)[aeiou]", "three different vowels in a row"),
    # Only -n and -m (and hand-placed -k/-t) may end a word: no final -g/-b/-d/-s/-r/-h/-j/-z/-ch/-y/-w.
    # (Gap found 2026-10-11: `Maig` passed.)
    # No Hona word ends in -ie (author ruling 2026-10-11).
    (r"ie$",                           "no Hona word ends in -ie"),
    (r"[bdgsrhjzCyw]$",                 "a word may end only in a vowel, -n or -m"),
    # A pair of consonants is legal only as CODA + ONSET, and the living codas are
    # -n and -m (light -k/-t is Tier 3, ~3%, hand-placed only). `ch` counts as one
    # consonant, written C here. So Nan·kan, Hen·ko, Mon·da, Sam·ba, Sēn·gi are legal.
    (r"[bdgktsrhjzC][bdgktsrmnhjzC]",  "consonant cluster (only -n/-m may close a syllable)"),
]

_COMPILED = [(re.compile(p), why) for p, why in LAWS]


def normalize(word):
    """lowercase, macrons → doubled vowels, `ch` → C, letters only."""
    w = word.strip().lower()
    # n̄ = the author's LONG n (ledger #42/#43): checked exactly as n.
    w = w.replace("n\u0304", "n").replace("\u0144", "n")
    for a, b in (("ā", "aa"), ("ī", "ii"), ("ū", "uu"),
                 ("ē", "ee"), ("ō", "oo")):
        w = w.replace(a, b)
    w = re.sub(r"[́áéíóú]", lambda m: {"á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u"}.get(m.group(0), ""), w)
    w = re.sub(r"[^a-z]", "", w)
    return w.replace("ch", "C")


def load_rule3():
    out = set()
    if os.path.isfile(RULE3_FILE):
        for ln in open(RULE3_FILE, encoding="utf-8"):
            t = ln.split("#")[0].strip().lower()
            if t:
                out.add(re.sub(r"[^a-z]", "", t))
    return out


RULE3 = load_rule3()


# Author-ruled COMPOUNDS OF WHOLE WORDS (2026-10-11): the laws apply inside each word, not across the joins.
# Naeogi = Na·e·o·gi, four words (not a three-vowel cluster).
# A COMPOUND is judged at its Hona WORD BOUNDARIES, never by letters across a join (CLAUDE.md §4; ledger #51, #79):
# each part must be legal on its own; the join itself is not tested. Add a name here, with its parts, BEFORE
# flagging it to her as illegal.
COMPOUND_PARTS = {
    "naeogi": ("na", "e", "o", "gi"),
    "nanyan": ("nan", "yan"),   # Nan + Yan — author ruling 2026-10-24 23:55 (the Nanyang re-coin; final -g dropped)
}
WORD_COMPOUNDS = set(COMPOUND_PARTS)
# Author-ruled SURVIVING words that keep an otherwise-banned shape (2026-10-11): the laws bind NEW coinings.
SURVIVORS = {"hanayui", "yuikai"}


def illegal(word, rule3=None):
    """Return the reason a NEW coining is illegal, or None."""
    w = normalize(word)
    if w in SURVIVORS:
        return None
    if w in COMPOUND_PARTS:                         # judge each word of the compound on its own (ledger #79)
        for part in COMPOUND_PARTS[w]:
            why = illegal(part, rule3)
            if why:
                return f"compound part '{part}': {why}"
        return None
    plain = w.replace("C", "ch")
    short = re.sub(r"([aeiou])\1", r"\1", plain)   # Inū must still hit `inu` (ledger #53)
    r3 = RULE3 if rule3 is None else rule3
    if plain in r3 or short in r3:
        return "RULE 3 — real Japanese word (tools/rule3_blacklist.txt)"
    for rx, why in _COMPILED:
        if rx.search(w):
            return why
    return None



def illegal_all(word, rule3=None):
    """Every law a NEW coining breaks (not only the first) — so a report to her names them all (Swiss guardian, 2026-10-24)."""
    w = normalize(word)
    if w in SURVIVORS:
        return []
    if w in COMPOUND_PARTS:
        out = []
        for part in COMPOUND_PARTS[w]:
            out += [f"compound part '{part}': {r}" for r in illegal_all(part, rule3)]
        return out
    plain = w.replace("C", "ch")
    short = re.sub(r"([aeiou])\1", r"\1", plain)
    r3 = RULE3 if rule3 is None else rule3
    out = []
    if plain in r3 or short in r3:
        out.append("RULE 3 — real Japanese word (tools/rule3_blacklist.txt)")
    out += [why for rx, why in _COMPILED if rx.search(w)]
    return out

def style_warnings(word):
    """Soft-name STYLE checks for NEW names (author ruling 2026-10-09, CLAUDE.md §1a "New names end soft").
    Not a sound law: existing canon names are never flagged by validate_corpus. Returns a list of reasons."""
    w = normalize(word).lower()
    out = []
    import re as _re
    # -m is LEGAL and NOT banned (author 2026-10-11, ledger #44): only OVERUSE across a batch is a fault,
    # so it is reported per batch by m_overuse(), never per word.
    if "wai" in w:
        out.append("the -wai element is banned — sounds too Chinese (author 2026-08-01, re-ruled 2026-10-09)")
    if "bi" in _re.sub(r"bii?$", "", w):
        out.append("the syllable bi is avoided at the front or in the middle of a new name — sounds too Indian; a final -bi is fine (author 2026-10-30, ledger #90; canon names that carry it stand)")
    return out


def m_overuse(words, limit=0.25):
    """Batch report (ledger #44): the share of NEW names with a syllable-closing -m. Returns a note or ''."""
    ws = [normalize(w) for w in words if w]
    if not ws:
        return ""
    n = sum(1 for w in ws if re.search(r"m(?![aeiou])", w))
    share = n / len(ws)
    return (f"-m overuse: {n}/{len(ws)} names close a syllable on -m — keep it sparing (author 2026-10-11)"
            if share > limit else "")


def js_function(name="lawReason"):
    """The same laws as a JavaScript function for the browser tools.
    Returns the reason string, or "" if legal. Expects RULE3 (object) in scope."""
    rows = ",".join("[/%s/,%s]" % (p, json.dumps(why, ensure_ascii=False)) for p, why in LAWS)
    return ("var LAWS=[%s];\n"
            "function %s(s){\n"
            "  s=s.toLowerCase().replace(/\\u0101/g,'aa').replace(/\\u012b/g,'ii').replace(/\\u016b/g,'uu')"
            ".replace(/\\u0113/g,'ee').replace(/\\u014d/g,'oo').replace(/[^a-z]/g,'');\n"
            "  if(RULE3[s])return 'RULE 3 \\u2014 real Japanese word';\n"
            "  var c=s.replace(/ch/g,'C');\n"
            "  for(var i=0;i<LAWS.length;i++){if(LAWS[i][0].test(c))return LAWS[i][1];}\n"
            "  return '';\n"
            "}\n") % (rows, name)


def js_rule3():
    return "var RULE3=" + json.dumps({w: 1 for w in sorted(RULE3)}) + ";\n"


if __name__ == "__main__":
    import sys
    for w in sys.argv[1:] or ["Nankan", "Henko", "Sengi", "Monda", "Gurong", "Sika", "Yuu", "Kya", "Ikeson", "Modau"]:
        print(f"  {w:12s} {illegal(w) or 'legal'}")
