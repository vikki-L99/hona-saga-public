---
FILE: DISC_operational_protocols.md
FOLDER: DISCIPLINE/
ROLE: Operational protocols for working on this project — file management, file presentation, project state verification, progress visualization, session-end CHK protocol, phase progression vocabulary, work pace expectations. Captures empirical lessons learned across sessions about HOW we work together (distinct from DISC_working_agreements.md which covers WHY/WHAT — the substantive partnership norms).
LAST_UPDATED: 2026-10-11
CHANGELOG: |-
  - 2026-10-11 [SWEEP BATCH 2 — CONTROL LAYER — author go]: §10 rewritten — a new session starts at CLAUDE.md → PROJECT_STATE.md → the latest checkpoint (the Claude.ai-era opening message, Protocol 3 and MIGRATION_TRACKER dropped from the start-up); §11's /mnt output-folder bullets struck as retired; Protocol 0 and §12 name the two standing gos (CLAUDE.md §0); CROSS_REFS — DISC_project_instructions historical, MIGRATION_TRACKER a closed record.
  - 2026-06-26: Rule-capture pass (history audit) — added **Protocol 13** (build method: era-by-era, earliest-first, to weight) and **Protocol 14** (agent-panel method: panel scaled to task weight + a guardian agent, synthesized to one answer); added the git-command output-format rule to Protocol 0 (only add/commit/push lines, no cd/prose) and the large-writes-via-file-tools line to Protocol 11. These working methods existed across memory + checkpoints + the Claude.ai project config but were absent from the repo protocols file.
  - 2026-05-07: Initial creation. Captures protocols developed empirically across Phase 2 sessions. Required reading for any new Claude instance starting work on this project — without these, operational mistakes recur (duplicate file accumulation, batch-rendering failures, stale-bash false alarms, etc.).
  - 2026-06-25: Git-workflow reconciliation. Added **Protocol 0 — THE GATE, GIT, AND BACKUPS** (read-propose-show; no write/create/delete/commit/push without Viktoria's explicit go; git replaces the old delete-then-reupload; mandatory `_backups/` pre-edit copy). Marked the upload-mechanics protocols (§1 NEW-vs-UPDATED / DELETE-FIRST and §3 /mnt-staleness) RETIRED / superseded-by-git; struck the live "Never skip NEW vs UPDATED" item from §12. Fixed dead cross-refs: `canon/CHECKPOINTS/` → `checkpoints/`; `[[MIGRATION_TRACKER]]` → `[[MIGRATION_TRACKER]]`.
CROSS_REFS:
- [[DISC_working_agreements]] (substantive partnership norms — engage don't refuse, ADHD, mistake handling)
- [[DISC_canon_rules]] (canon discipline rules)
- [[DISC_project_instructions]] (historical project-instructions text, retired 2026-10-11; the live manual is CLAUDE.md)
- [[MIGRATION_TRACKER]] (closed historical record of the 2026-05 migration)
- checkpoints/CHK_*.md (session checkpoints with "where did this land?" audits)
- CLAUDE.md (repo root — authoritative text of the Gate §0, git workflow §11, backups §12)
KEY_TERMS:
- The Gate (read / propose / show; no write/commit/push without explicit go)
- Git workflow (replaces delete-then-reupload; commit + push are Viktoria's)
- Local pre-edit backups (_backups/ session-stamped copy before overwrite)
- File upload management protocol (RETIRED — superseded by git)
- File presentation protocol (individual cards; batch rendering failures)
- Project state verification protocol (bash check pattern; UI authoritative; staleness caveat)
- Progress visualization protocol (ASCII bars + phase status table)
- Long-stream UX protocol (estimated stream time announcements; progress markers)
- Compaction protocol for canon files (compact-mode prose; tables; KEY_TERMS frontmatter)
- Session-end CHK protocol (where-did-this-land audit; drift/contradictions; parking-grade)
- Phase progression vocabulary (Migration / Expansion / New-file Creation)
- Default work pace (accuracy over speed; canon-file-check before answering)
- New-chat start order (CLAUDE.md → PROJECT_STATE.md → the latest checkpoint)
- Git command output format (only add/commit/push lines)
- Build method (era-by-era, earliest-first, to weight)
- Agent-panel method (panel scaled to weight; guardian agent; synthesize to one)
---

# Operational Protocols

Empirically developed across Phase 2 sessions. **Required reading for any new Claude instance starting work on this project.** Without these, operational mistakes recur (duplicate file accumulation, batch-rendering failures, stale-bash false alarms, etc.).

> **Workflow note (2026-06-25):** the repo is now under git, which superseded the old Claude.ai delete-then-reupload mechanics. The upload-mechanics protocols below (§1 NEW-vs-UPDATED / DELETE-FIRST, §3 /mnt staleness) are **RETIRED** — kept only as historical record, struck through where live instructions remained. Read **Protocol 0** first; it governs everything.

## 0. THE GATE, GIT, AND BACKUPS (read this first — it overrides default session behavior)

This is the highest-priority operational rule. The source text lives in `CLAUDE.md` §0 (the Gate), §11 (git), and §12 (backups); this is the operational restatement.

**THE GATE — how work flows.** The repo is the source of truth and **Viktoria is the gate.** The loop is:

1. **You read** — freely, always. Reading canon is never gated.
2. **You propose / build a draft** — plan, design, draft, pressure-test; make every entwined change in one consolidated pass and present it as a proposal.
3. **You show** — present the proposed diff / changed files for review. You do NOT write them to the repo yet, and you do NOT commit or push.
4. **Viktoria reviews and decides** — only on her explicit "yes" / "go" for that *specific* change do you write, edit, create, or delete any file.
5. **Viktoria pushes** — committing and pushing to GitHub is HERS, always.

**THE HARD LINE.** You do NOT modify, create, or delete ANY file in this repo — and you do NOT run `git commit` or `git push` — without Viktoria's explicit go for that specific change. "Editing when asked" means *only after an explicit yes*, never on your own initiative. Cowork/agent wiring pushes toward autonomous action (auto-executing task lists, edit tools one keystroke from firing) — hold that tendency. If a session mode would auto-commit or auto-edit, that breaks the Gate; flag it, don't use it. **Two standing gos are the only exceptions** (CLAUDE.md §0): tool upkeep in `tools/` (author, 2026-10-01) and ledger rows plus their prevention edits in `CLAUDE.md` and the tools (author, 2026-10-09; CLAUDE.md §1b-6). Both back up first; canon, the rest of `work/` and checkpoints always need a specific go.

**GIT WORKFLOW (replaces the old delete-then-reupload).** Git now handles versioning. There is no longer any need to: split files into NEW vs UPDATED upload lists, tell the author to delete old versions in a UI first, or worry about duplicate-file accumulation or a stale project snapshot. On the author's explicit go, edit files in place; she then reviews and pushes. (The old upload protocols §1 and §3 below are superseded for repo work — their canon-discipline content still applies, their upload mechanics do not.)

**LOCAL PRE-EDIT BACKUPS (the floor beneath the Gate).** Git snapshots only at commit, and commits are Viktoria's; between commits the protection is local. Before writing any approved change to an existing file, **first copy the current on-disk version into `_backups/<YYYY-MM-DD_HHMM>/<original relative path>`** — session-stamped, mirroring the real layout, repeated edits getting distinct stamps so nothing is overwritten. Deletions back up the file first; new files have nothing to back up. `_backups/` is local-only and untracked (gitignored like `_RETIRED_do_not_use/`) — never staged, committed, or pushed. This is a floor under the Gate, not a license to write without the go.

**GIT COMMAND OUTPUT FORMAT.** When giving git commands for Viktoria to run, output only the `git add` / `git commit` / `git push` lines — no `cd` / directory line, no surrounding prose. She is already at the command line in the repo; the extra lines are noise.

## 1. File upload management protocol — RETIRED (superseded by git)

> **RETIRED 2026-06-25.** Git replaced the Claude.ai delete-then-reupload process; there is no upload step and no duplicate-accumulation problem. This section is kept as historical record only. Do NOT follow its mechanics. See Protocol 0.

~~**Empirically confirmed:** Claude.ai project knowledge does NOT auto-replace files with the same name. Duplicates accumulate and require manual cleanup via UI.~~

~~**Mandatory in every response generating files:**~~

- ~~Split files into TWO labeled categories at the **top** of the response (before file presentations) AND restated at the **end**:~~
  - ~~**NEW** files — never existed before; just upload normally~~
  - ~~**UPDATED** files — already exist in project; user must DELETE old version FIRST in Claude.ai UI, then upload new~~
- ~~For UPDATED files, list each by exact filename with a clear "DELETE THIS FIRST" instruction.~~
- ~~Never ambiguous; the user should not have to figure out which is which.~~

~~**Example structure:**~~

> ~~**DELETE FIRST in Claude.ai UI:** `MIGRATION_TRACKER.md`, `TEI_index.md`~~
> ~~**THEN UPLOAD:** NEW: `TEI_07_Tenaritei.md`; UPDATED: `MIGRATION_TRACKER.md`, `TEI_index.md`~~

## 2. File presentation protocol

**Empirically confirmed:** `present_files` calls with batches of 5+ files cause some cards to fail rendering. Larger files (>10KB) especially prone to failure when batched.

**Default behavior:**

- **Present files individually** — one `present_files` call per file
- For very small files (under ~3KB), pairs are acceptable but not preferred
- Never present 5+ files in a single call

This is slower in tool-call count but reliable. The alternative — batch presentation followed by user complaints + regeneration — wastes far more usage capacity.

## 3. Project state verification protocol — RETIRED (superseded by git)

> **RETIRED 2026-06-25.** This protocol addressed the stale `/mnt/project/` upload snapshot in the old Claude.ai workflow. Under git the working tree on disk *is* the authoritative state — read it directly with the normal file tools; there is no upload-lag to second-guess and no UI to defer to. Kept as historical record only. See Protocol 0.

~~**Empirically confirmed:** the `/mnt/project/` filesystem snapshot is partially stale and unreliable mid-session. The user's Claude.ai UI is authoritative truth, NOT the bash snapshot.~~

~~**Standard verification pattern (use at session start and after user reports uploads):**~~

~~```bash~~
~~ls /mnt/project/ | wc -l                              # File count~~
~~grep -E "Phase 2[a-z]" [[MIGRATION_TRACKER]] | head -5~~
~~```~~

~~**Caveat in interpreting results:** trust the user's "Done. Uploaded."; flag missing files politely; don't alarm on bash lag; don't insist on re-uploads when bash and UI conflict.~~ (All moot under git.)

## 4. Progress visualization protocol

When the user asks for progress, default to this format:

```
PHASE 1: Scaffolding              ██████████  100% ✓
PHASE 2a: DISCIPLINE              ██████████  100% ✓
PHASE 2b: LANGUAGE                ██████████  100% ✓
PHASE 2c: FOUNDATION              ██████████  100% ✓
PHASE 2d: TEI                     ██████████  100% ✓ (notes if any)
PHASE 2e: ATLAS+TIMELINE+CLANS    ██████████  100% ✓ ← YOU ARE HERE
PHASE 2f: ...                     ░░░░░░░░░░    0%
...
                                  ─────────────────────
OVERALL:                          ███████░░░   ~XX%
```

Plus session estimate to end ("~7-9 sessions remaining to Phase 5").

Plus phase progression table with status indicators (DONE / IN_PROGRESS / NEXT / PENDING).

## 5. Long-stream UX protocol

**Empirically confirmed:** ~30-min silent streams during single-file generation cause user confusion about whether the system is hung.

**Protocol:**

- Announce estimated stream time before any file expected to take >30 seconds silent stream
- Chunk large writes with progress markers between files ("File 3 of 6 done. Continuing.")
- Don't announce time on every file — just keep moving
- DO maintain progress markers when generating many files

## 6. Compaction protocol for canon files

The user requested compact-mode files. All canon-file generation should follow:

- Tighter prose; drop redundant section headers
- Table-dense structure for reference content
- Frontmatter without inline descriptions; rely on KEY_TERMS list
- Bulleted lists for enumerative content
- **Lore content preserved intact**; only padding-language dropped

KEY_TERMS frontmatter is critical — that's what indexing relies on. Don't skimp.

## 7. Session-end CHK protocol

Every session ends with a `CHK_YYYY-MM-DD-N.md` file that documents:

- **What was generated** (FILES_CREATED + FILES_UPDATED + FILES_RETIRED in frontmatter)
- **Canon locked this session** (per-section bullet list of new locks)
- **Parking-grade items raised** (items deferred, with where they're tracked)
- **Open questions** (decisions deferred to author or future session)
- **Next session entry point** (concrete starting instruction for next session)
- **Drift / contradictions** (cross-file consistency notes; where things were updated to current canon; cross-pattern verification)

The "where did this land?" audit (which folder/file got each new piece of canon) is mandatory. Without it, lore drifts back into monolithic-source territory and Phase-5-equivalent re-migrations become necessary.

## 8. Phase progression vocabulary

Three distinct ongoing operations after Phase 5 retires `__NEW_SAGA___*` legacy files:

| Operation | What it is | When it happens |
|---|---|---|
| **Migration** | Restructuring monolithic format | Once. Done at Phase 5. **Never again.** |
| **Expansion** | Adding to existing distributed files | Routine forever |
| **New-file creation** | New topic areas (e.g., `CHAR_henkowa_young.md` when canon locks) | Occasional growth within established structure |

These are NOT synonyms. Use the right word.

## 9. Default work pace

- **Accuracy over speed.** The author has explicitly stated they would rather wait longer for accurate answers than receive fast answers that are wrong.
- **Canon-file-check before responding** on any structural claim about Hona canon. Search canon files using grep, view, or other file tools BEFORE writing the response. If session memory matches canon, proceed. If session memory drifted, correct to canon. If canon doesn't address the claim, flag as parking-grade rather than improvising.
- **Don't improvise structural canon.** When uncertain, ask the author or flag parking-grade.

## 10. New-chat start (rewritten 2026-10-11)

A new session orients in this order, before acting:

1. **`CLAUDE.md`** — the operating manual, the Gate and the cold-start router.
2. **`PROJECT_STATE.md`** — the dashboard: active phase, live contradictions, undeployed work, the exact next entry point.
3. **The latest checkpoint** in `checkpoints/` (the newest `CHK_YYYY-MM-DD-N.md`; see `CHK_index.md`) and any work-in-progress docs it points to.
4. Confirm the entry point with the author, then proceed.

*(Retired: the Claude.ai-era opening message "Phase [X] session [N]. Read CHK-[latest] + MIGRATION_TRACKER …" and the first-action step "run project state verification (Protocol 3)". Protocol 3 is retired, `MIGRATION_TRACKER.md` is a closed historical record, and there is no `/mnt/` project snapshot to check.)*

## 11. Default file management

- ~~**Location for outputs:** `/mnt/user-data/outputs/` (where `present_files` reads from)~~
- ~~**Clear outputs between sessions** with `rm -f /mnt/user-data/outputs/*.md` before generating new batch~~
- *(Both struck 2026-10-11 — retired with Protocols 1 and 3. Under git, an approved change is written in place in the repo, after the `_backups/` copy — Protocol 0.)*
- **Naming convention** for canon files: `PREFIX_topic.md` per `DISC_naming_conventions.md`
- **Frontmatter mandatory** for every canon file (FILE / FOLDER / ROLE / LAST_UPDATED / CHANGELOG / CROSS_REFS / KEY_TERMS) per `DISC_template_canonfile.md`
- **Large writes via file tools, not a fragile editor.** Use Write/Bash for sizable files — an inline editor can silently truncate. Verify line counts after writing.

## 12. Things to NEVER do

- **Never write, create, delete, commit, or push without Viktoria's explicit go** for that specific change (the Gate — Protocol 0; the two standing gos named there are the only exceptions). This is the hard line.
- **Never overwrite an existing file without first making the `_backups/` pre-edit copy** (Protocol 0 — the backup floor beneath the Gate).
- **Never present 5+ files in one `present_files` call** (rendering failures)
- **Never improvise structural canon** without canon-file check
- **Never end a session without a CHK file** documenting where canon landed
- **Never propose a new monolithic-format `__NEW_SAGA___X_v2.md` file** — that's the failure mode this whole migration is designed to eliminate. New lore goes directly to distributed files.

## 13. Build method — era-by-era, earliest-first, to weight

- Build / revise the saga one era at a time, **earliest-first: causes before effects.** Secure the deep / pre-modern foundation before the detail-target era (the 19th century onward) so later work rests on stable ground.
- Build each era only to the **depth its weight requires** — load-bearing brevity, not uniform exhaustiveness. Deep history stays sparse and half-mythologized; detail rises toward modern. (Register and epistemics per `DISC_canon_rules.md` Rule 6.)

## 14. Agent-panel method

- Run substantive work through a **panel of parallel agents** that complement and correct each other, synthesized into ONE answer. Never single-brain a substantive build.
- **Scale the panel to the weight of the task, not a blind maximum** — agents cost usage limits. A big multi-domain build warrants many; a focused single-file task warrants few.
- Always include one **guardian / compliance agent** whose sole job is keeping the panel and Claude honest to `CLAUDE.md` (the Gate, territorial canon, no-Japanese-drift, cross-file completeness).
- Complements Protocol 9 (accuracy over speed).
