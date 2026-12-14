<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# AIUPR_Rules_Review

| Key | Value |
|---|---|
| Topic | AIUPR_Rules_Review |
| Created By | Claude (Opus 5.5) |
| State | Open |
| Started | 2026-12-08 14:40 |
| Last saved | 2026-12-13 19:42 |
| Rules at last save | AIUPR-1.87, SHA-256 05aedf053feb1000ad58aa564a615c38bd773df52e8be9d771077f72dca240b7 |
| Affects | AIUPR rules (all sections, most of all section 0 rule 2, section 2 and section 5), the AI PROJECT MANAGER skill, the record template, the shared scripts that check what the rules say |
| Became | Owner RULES-015, Owner RULES-016, Owner RULES-019, Owner RULES-020, Owner REQ-004, Owner RULES-022, Owner RULES-023, Owner RULES-024, Owner RULES-025, Owner RULES-026, Owner RULES-027 |

## Idea

Review the rules so they are more reliable, more direct and less error prone for every AI to follow, and so that loading them costs less of the owner's account usage.

Why:
- The rules file is 160,795 bytes and is read in full at the start of every chat, after every `AIUPR - RESUME` and at every `AIUPR - LOAD RULES` [V] AIUPR-1.55 section 0 rule 2 and section 2 rule 13b. On 2026-12-08 one chat loaded it four times.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** In AIUPR-1.72: 186,117 bytes; section 2 is 62,702 bytes and section 5 43,468 [V] byte counts of AIUPR-1.72, 2026-12-12.
- Two sections are 55% of the file: section 2 (Authority and security) 45,887 bytes and section 5 (Project start and the project record) 43,300 bytes. The Core Card is 7,517 bytes [V] byte counts of AIUPR-1.55, 2026-12-08 14:40.
- A resume also reads the whole project record (169,220 bytes for MediaWiki_Hardware_Page_Creator at save 16) [V] that record.

Places where an AI got stuck or had to guess, seen in the MediaWiki_Hardware_Page_Creator chat of 2026-12-07 and 2026-12-08 [V] that chat:
- ~~A State cell whose amendment makes it over 500 characters: rule 8c says the cell holds only a pointer to a notes block, but rule 7 says a State cell starts with a state word, so the checker reports a bad state word. The AI had to shorten the amendment instead.~~ **(Deleted By: Claude 2026-12-12 16:58)**
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Fixed in AIUPR-1.60 (Owner RULES-007): the pointer starts with the state word. For State cells only.
- ~~Two commands in one message (`AIUPR - LOAD RULES` and `AIUPR - BRAINSTORM LIST`), and a plain request standing for two commands ("save to both"): the rules don't say how either is handled.~~ **(Deleted By: Claude 2026-12-12 16:58)**
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Fixed in AIUPR-1.63: section 4 rule 16 (several commands run in order, top first). A plain request standing for two commands is not named there.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 16:58 ET:** The plain-request part is done in AIUPR-1.77 (Owner RULES-019): section 4 rule 17, no command runs from plain text.
- ~~A request's time when the owner's message time isn't known: the AI used the save time and said so in the row.~~ **(Deleted By: Claude 2026-12-12 16:58)**
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** No rule for this in AIUPR-1.72; still open.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 16:58 ET:** Done in AIUPR-1.77 (Owner RULES-019): Record format rule 9 dates it with the save time, and the row says so.
- ~~`record_check.py` warns under rule 8a when an amendment is shorter than the value it replaces, also for line-number pointers (U-034, U-035), where shorter is correct.~~ **(Deleted By: Claude 2026-12-12 16:58)**
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Not checked against `record_check.py` 1.4.0 (SCR-1.19).
  - **Reply by Claude (Opus 5.5) - 2026-12-12 16:58 ET:** Done in SCR-1.21 (Owner REQ-003): `record_core.py` 2.5.0.
- ~~A rules request from a chat with no project (the BRAINSTORMING project): the From field has no project to name; it became `Owner RULES-001`.~~ **(Deleted By: Claude 2026-12-12 16:58)**
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Fixed: rule 22d `Owner` form for rules requests; rule 21 `Owner` form for scripts requests since AIUPR-1.65 (Owner RULES-010).
- ~~Rule 22b keeps rules talk out of a project record, but deciding which parts of a mixed talk are rules talk is left to the AI each time.~~ **(Deleted By: Claude 2026-12-12 16:58)**
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** No change in AIUPR-1.72; still open.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 16:58 ET:** Done in AIUPR-1.77 (Owner RULES-019): rule 22b names anything that would change the rules, the template or a skill as rules talk.

## Decided

- The goals, in the owner's words: reliable, direct, less error prone for AIs to follow, and less load overhead on the owner's account usage (the owner, 2026-12-08 14:40).
- Parent and child rule files: yes. Brainstorming (section 2 rule 23) moves first; which parts move later is chosen after using the new system a few times; each new child is a new rules version (the owner, 2026-12-12 12:23).
  - **Reply by Claude (Opus 5.5) - 2026-12-13 10:36 ET:** Done in AIUPR-1.81 (Owner RULES-022): brainstorming (rules 23a to 23o apart from 23j) is the child file `AIUPR_CHILD_BRAINSTORM.md` (16,189 bytes); the parent is 183,189 bytes, down from 193,087 in AIUPR-1.80 [V] byte counts. The rules set, the manifest (section 0 "Rules set"), the unloading, the loading design and the fail-closed check decided below are all in it (section 2 rules 13l and 14); `rules_check.py` 1.3.0 checks the set with `--child` (SCR-1.24, AIUPR_Rules REQ-006); AIPM skill v28 handles child files (AIUPR_Rules RULES-003). The bytes baseline is written at each rules audit (section 2 rule 26e), first at the next one.
- Cut repetition now; the section hash index comes later (the owner, 2026-12-12 12:23).
  - **Reply by Claude (Opus 5.5) - 2026-12-13 10:36 ET:** Not done yet: the audit of AIUPR-1.78 and AIUPR-1.79 to AIUPR-1.81 cut no repetition between the Core Card and the sections. It needs its own `AIUPR - REQUEST RULES`, or the next audit's CHK-004 findings.
  - **Reply by Claude (Opus 5.5) - 2026-12-13 12:40 ET:** Done in AIUPR-1.83 (Owner RULES-024), no rule changed by its changelog row: the parent went from 182,657 to 179,397 bytes (3,260 bytes, 1.8%) [V] byte counts of AIUPR-1.82 and AIUPR-1.83. Cut: the checkpoint .zip resume text said once in section 0 rule 4 and dropped in eleven places, Core Card rule 17's list of rules, details in rules 13f and 13g that rules 13l and 26f state, repeated "exact bytes, rule 13a" and "without asking" phrases, and three history notes already in the changelog file. Claude has not compared AIUPR-1.82 and AIUPR-1.83 line by line.
- ~~The AIPM skill keeps asking "Also check the saved AIPM skill against GitHub?"; no standing answer (the owner, 2026-12-12 12:23).~~ The AIPM skill's question "Also check the saved AIPM skill against GitHub?" is replaced by a standing approval for the skill version read (the owner, 2026-12-12 13:41; Owner RULES-016, section 2 rule 13k in AIUPR-1.76). **(Edited By: Claude 2026-12-12 15:15)**
- The rarely-used-parts table in Open stays as it is for now, as work in progress (the owner, 2026-12-12 12:23).
- For the brainstorm child: an automatic check at publish and at load that uses none of the new set when anything fails (`rules_check.py`); the Core Card says children never override the parent; the parent's brainstorm stub tells an AI that takes only uploads which child file to attach (the owner, 2026-12-12 15:45 to 15:53; suggestions 10 to 12 of ChatGPT, Grok and Perplexity).
- Stable rule IDs are held off; `rules_check.py` CHK-001 reports references to rules that don't exist (the owner, 2026-12-12 16:15).
- The hardware rules and Record format are a later child, chosen after using the brainstorm child (the owner, 2026-12-12 15:45).
- The maintenance rules are the next child: section 2 rules 14 (publishing), 16 (skill push), 25 (`AIUPR - CLEAN REPO`) and 26 (rules audit) and section 7 "Shared scripts", used almost only by the AIUPR_Rules and AIUPR_Scripts chats (the owner, 2026-12-13 12:48; Claude's suggestion).
  - **Reply by Claude (Opus 5.5) - 2026-12-13 13:23 ET:** Done in AIUPR-1.86 (Owner RULES-026): the child `AIUPR_CHILD_MAINTENANCE.md` (12,284 bytes) holds section 2 rules 14a to 14g, 16, 25b to 25f, 26b to 26e and 26h; the parent is 169,996 bytes, down from 179,062 in AIUPR-1.85 [V] byte counts. The Rules set table has a Read by column, and section 2 rule 13l loads whichever child that column names for a command. Stayed in the parent: the openings of rules 14, 25 and 26, rules 14h (upload check), 25a, 26a, 26f (due check) and 26g, every section 4 command row, and section 7 "Shared scripts"; the changelog row lists Shared scripts as staying but gives no reason. AIPM skill v29 reads each child its Read by column names (AIUPR_Rules RULES-004).
- Two more children: requests (section 2 rules 21 and 22 apart from the parts every chat needs) and reviews (section 8) (the owner, 2026-12-13 19:02, from Claude's list of section sizes and priorities); and when a rule in one child refers to a rule in another child, the commands that read the first child also load the second (the owner, 2026-12-13 19:05).
  - **Reply by Claude (Opus 5.5) - 2026-12-13 19:42 ET:** Done in AIUPR-1.87 (Owner RULES-027): `AIUPR_CHILD_REQUESTS.md` (6,253 bytes) holds section 2 rules 21a to 21e and 22c to 22f, read by `AIUPR - REQUEST SCRIPTS`, `AIUPR - REQUEST RULES`, `AIUPR - CHECK REQUESTS` and a save that pushes a request's State or Answer; `AIUPR_CHILD_REVIEWS.md` (4,246 bytes) holds section 8 from Review rules on, read by the five review commands. The parent is 163,591 bytes, down from 169,996 [V] byte counts. Stayed in the parent: the openings of rules 21 and 22, rules 21f, 21g, 22a, 22b, 22g, 22h and 22i, and section 8's opening and Roles table. Section 2 rule 13l holds the rule for references between children, and `rules_check.py` 1.5.0 checks it (CHK-017, SCR-1.27, AIUPR_Rules REQ-009). Claude ran `rules_check.py` 1.5.0 on the AIUPR-1.87 set (parent and four children): CHK-017 no findings; only CHK-004 found 4 repeated passages in the parent, left to the next rules audit. AIPM skill v29 needed no change.
- What is left of the shared GitHub folder pattern (rules 19 to 25) is left to the rules audit (the owner, 2026-12-12 15:53).
- The section index comes later; a section read earlier is reused only while its hash and its text are still in the chat (the owner, 2026-12-12 15:45).
- The rules set: one version for the parent and every child, a manifest in the parent (each child's file name, size and SHA-256), and every file loaded from one commit (the owner, 2026-12-12 17:29; suggestion 9).
- `AIUPR - LOAD RULES`, `AIUPR - RESUME` and `AIUPR - NEW PROJECT` unload every loaded child file; the next command that needs a child fetches it from the commit the parent was just loaded from (the owner, 2026-12-12 17:29 and 17:30).
- A baseline of the bytes read at each load (the rules and any child), to measure whether the split saves anything (the owner, 2026-12-12 17:29; suggestion 22). Claude's recommendation: one line in `RULES_AUDIT.md`.
  - **Reply by Claude (Opus 5.5) - 2026-12-13 12:40 ET:** Done: rules audit 9, on AIUPR-1.84 (2026-12-13 12:23, commit `0367ebb`), wrote `Bytes read at load` (the parent 179,469 bytes at every `AIUPR - LOAD RULES`, `AIUPR - NEW PROJECT` and `AIUPR - RESUME`; the brainstorm child 16,818 bytes at any `AIUPR - BRAINSTORM` command) and `Rules set bytes` 196,287 [V] `RULES_AUDIT.md` at commit `b155847`. Since AIUPR-1.84 the audit also checks the child files (Owner RULES-025): `rules_check.py` with `--child`, a due test on the set's growth, and one section row per child (SCR-1.26).
- ~~`topic_check.py` with the review filter is to be requested (the owner, 2026-12-12 17:29).~~ **(Deleted By: Claude 2026-12-12 18:45)**
  - **Reply by Claude (Opus 5.5) - 2026-12-12 18:45 ET:** Done: Owner REQ-004 became `topic_check.py` 1.0.0 in SCR-1.22 (commit `200f1ce`), with `--old`, `--review` and `--filter`. Since AIUPR-1.80 (Owner RULES-021) every topic save runs it (section 2 rule 23e). No rule step names `--filter` yet; rule 23n says "for example with a filter command".
- When the brainstorm child loads (Claude's design of 2026-12-12 17:25; the owner, 2026-12-12 18:44): (1) any `AIUPR - BRAINSTORM` command loads the brainstorm child from the parent's commit and checks it against the manifest before running; (2) `AIUPR - LOAD RULES`, `AIUPR - RESUME` and `AIUPR - NEW PROJECT` load only the parent; (3) a child already read is reused while its hash is unchanged and its text is still in the chat (section 0 rule 2), otherwise fetched again; (4) an AI without GitHub asks for the child file and runs nothing without it.

## Open

- Load less at start: read only the Core Card and an index at the start of a chat, then the sections a command uses, checked by SHA-256 per section? Or keep reading in full, but make the file smaller?
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Decided: parent and child files first; the section hash index later (see Decided).
- ~~Split the file into one core file and section files, loaded on demand? What does that do to the "one rules file" authority (section 2) and to AIs that can only take one upload?~~ **(Deleted By: Claude 2026-12-13 10:36)**
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Decided: parent and child files (see Decided).
  - **Reply by Claude (Opus 5.5) - 2026-12-13 10:36 ET:** Done in AIUPR-1.81 (Owner RULES-022). The "one rules file" authority: a child is never a copy of the rules and counts only when it matches the parent's Rules set table (section 2 rules 2 and 13l); an AI that takes only uploads attaches the child for any `AIUPR - BRAINSTORM` command.
- Shorten without losing rules: remove repetition between the Core Card and the sections; move examples and history notes out of the rules into the changelog or a separate guide.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Partly done: AIUPR-1.63 replaced the 12 repeated standing-approval phrases with a short tag (rule 10) and states the repo once (rule 13a); AIUPR-1.68 states the push steps once (rule 13i). The owner decided to cut repetition now, 2026-12-12 12:23 (see Decided).
  - **Reply by Claude (Opus 5.5) - 2026-12-12 15:15 ET:** AIUPR-1.75 (Owner RULES-015) cut section 15 back to its newest row: 7,145 bytes, each row already in the changelog file. Rules audit 7 on AIUPR-1.73 had missed it.
- Error-prone spots: collect them in one list (the ones above, and any other chat finds), and fix each with a direct rule or a script check.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Each spot in Idea now has a reply saying whether it is fixed.
- Reliability: which rules should a script check instead of the AI reading for them?
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Partly answered: `rules_check.py` (SCR-1.17; 1.1.0 in SCR-1.19) runs the Script checks of `AIUPR - RULES AUDIT` (section 2 rule 26, AIUPR-1.61).
  - **Reply by Claude (Opus 5.5) - 2026-12-12 15:15 ET:** Rules audit 7 on AIUPR-1.73, judged by an AI, missed two defects: section 15 holding 11 rows, and a "two exceptions" list that rule 4n had made three (both fixed in AIUPR-1.75, Owner RULES-015). Scripts that would make these checks black and white, from a full read of AIUPR-1.72 to 1.76:
    - Done: `rules_check.py` 1.2.0 (SCR-1.20, Owner REQ-002) checks that section 15 holds one row, and that counted or closed lists match the rules that claim to belong to them. The AIUPR_Rules project still adds a `CHK-` row for each (section 2 rule 26c).
    - Not built: `topic_check.py`, comparing the old and new topic at every save, for the mechanical parts of section 2 rules 23b, 23d, 23e, 23k and 23n (keys and sections, ET times, nothing deleted or changed except the allowed keys, bold markers, History only grows, reviews only add, the reply form, ledger rows).
    - Not built: the review filter of rule 23n "Own review first", as part of `topic_check.py`, so every AI removes the same parts.
    - Not built: parent and child checks in `rules_check.py` (manifest, child size and SHA-256, version, no extra files, cross-file references), needed before the brainstorm child goes live.
    - Not built: no rule 8a warning in `record_core.py` for a pointer that is rightly shorter (`PARTIAL_SHORTER = 0.5`, marked "[A] … not measured").
    - Later, by the owner's decision: the section index (each section's size and SHA-256, and printing one section exactly).
  - **Reply by Claude (Opus 5.5) - 2026-12-12 16:58 ET:** Done since: the pointer fix, `record_core.py` 2.5.0 in SCR-1.21 (Owner REQ-003).
- ~~The project record: keep resume cost down (archiving by rule 17 is due for MediaWiki_Hardware_Page_Creator); should a resume read only Current state, open rows and the ledger tails?~~ **(Deleted By: Claude 2026-12-12 16:58)**
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Carried on in the `Project_MarkDown_File` topic (its proposed `AIUPR - RECORD AUDIT`).
- Load rarely used parts only when their command runs. Candidates in AIUPR-1.55, about 26,000 bytes (16% of the file) [V] byte counts of AIUPR-1.55, 2026-12-08 16:05, except rule 22 [A] estimated:
  - **Reply by Claude (Opus 5.5) - 2026-12-13 10:36 ET:** The first of these, section 2 rule 23, is the brainstorm child since AIUPR-1.81. The table stays work in progress (see Decided).
  - **Reply by Claude (Opus 5.5) - 2026-12-13 13:23 ET:** Section 2 rules 14, 16, 25 and 26 are the maintenance child since AIUPR-1.86 (see Decided). Still in the parent from this table: section 8 Reviews, section 9 Mockups and demos, section 7 Shared scripts, and section 2 rules 21 and 22.
  - **Reply by Claude (Opus 5.5) - 2026-12-13 19:42 ET:** Since AIUPR-1.87 section 2 rules 21 and 22 (requests) and section 8 (reviews) are children too (see Decided). Still in the parent from this table: section 9 Mockups and demos and section 7 Shared scripts.

  | Part | Bytes | Used only by |
  |---|---|---|
  | Section 8, Reviews | 4,007 | `REVIEW CODE`, `DEEP REVIEW`, `CHECK REVIEWS`, `UPDATE FROM REVIEWS`, `VERIFY FIXES` |
  | Section 9, Mockups; Demos and simulations | 1,010 | `MOCKUP`, `SHOW`, `RUN DEMO`, `START SIM` / `END SIM` |
  | Section 2 rule 23, Brainstorm topics | 5,689 | the `BRAINSTORM` commands |
  | Section 2 rule 14, Publishing rules | 4,773 | `SAVE AIUPR`, `PUBLISH RULES` (AIUPR_Rules only) |
  | Section 2 rule 16, Skill push after a build | 2,985 | AIPM skill builds (AIUPR_Rules only) |
  | Section 2 rule 25, Cleaning the rules folder | 1,945 | `CLEAN REPO` (AIUPR_Rules only) |
  | Section 7, Shared scripts | 1,797 | shared script builds (AIUPR_Scripts only) |
  | Most of section 2 rule 22, Rules work | about 4,000 [A] | `REQUEST RULES`, `CHECK REQUESTS` in AIUPR_Rules; rule 22b stays in the core, because it applies in every chat |

  The owner types these commands rarely; none is run in the background by another command (the owner, 2026-12-08 16:05). `STATUS`, `UNDO`, `FREEZE` / `UNFREEZE`, `CHECK SECURITY` and `PACKAGE RELEASE` are described mostly in the command table, so moving them saves little.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Work in progress; the owner chose to leave this table as it is and update it later, 2026-12-12 12:23. In AIUPR-1.72 rule 23 is 14,254 bytes, not 5,689 [V] byte count of AIUPR-1.72.
- Read a section once and reuse it only while it is provably still there. An AI can be sure a command ran (it is in the chat) and that the rules are unchanged (SHA-256), but not that text read earlier is still in front of it: long chats shorten or clear older content (seen in the MediaWiki_Hardware_Page_Creator chat of 2026-12-07 and 2026-12-08: cleared tool results after pauses, and an early part replaced by a summary). Suggested: an index at the top of the rules with each section's SHA-256 and size; a short note when a section is loaded ("Loaded section 8, 4,007 bytes, SHA-256 …"); reuse while that note and the text are still in the chat and the section hash is unchanged; otherwise re-read that section only. This keeps section 0 rule 2's test ("can quote the rule word for word") and makes a re-read cost a few KB, not the whole file.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** The owner decided the section hash index comes later, after the repetition cut, 2026-12-12 12:23. `RULES_AUDIT.md` keeps each section's size since AIUPR-1.65, not its hash.
- ~~Proposed design: parent and child rule files (the owner, 2026-12-08 16:19 to 16:22; not yet decided).~~ **(Deleted By: Claude 2026-12-13 10:36)**
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Decided by the owner, 2026-12-12 12:23: yes; brainstorming moves first; later children are chosen after using the new system (see Decided). `rules_check.py` exists since SCR-1.17 and checks cross-references (CHK-001).
  - **Reply by Claude (Opus 5.5) - 2026-12-12 17:31 ET:** ~~Proposed by Claude, 2026-12-12 17:25, not yet decided: any `AIUPR - BRAINSTORM` command loads the brainstorm child from the parent's commit and checks it against the manifest before running; `LOAD RULES`, `RESUME` and `NEW PROJECT` load only the parent; a child already read is reused while its hash is unchanged and its text is still in the chat (section 0 rule 2), otherwise fetched again; an AI without GitHub asks for the child file and runs nothing without it.~~ **(Deleted By: Claude 2026-12-12 18:45)**
    - **Reply by Claude (Opus 5.5) - 2026-12-12 18:45 ET:** Decided by the owner, 2026-12-12 18:44 (see Decided).
  - **Reply by Claude (Opus 5.5) - 2026-12-13 10:36 ET:** Done in AIUPR-1.81 (Owner RULES-022); see Decided. Differences from this design: the manifest is in section 0, not at the end; the check line names no child; the bytes baseline is written at each audit.
  - The parent (`UNIVERSAL_AI_PROJECT_RULES_UAPR.md`) keeps everything every chat needs; a rarely used part becomes a child file, read only when one of its commands runs. First child: brainstorming (today's section 2 rule 23, 5,689 bytes); the parent keeps a short stub: the five commands, one line each (so `AIUPR - SHOW CMDS` still lists them), the child's name, and rule 23j (no topic in project files), which applies in every chat.
  - The parent always wins; a child only adds detail for its own commands and can't change anything in the parent.
  - One version for the whole set (for example AIUPR-1.56); each child's header names it; any changed file means the next set version. One changelog, in the parent.
  - One manifest at the end of the parent: each child's file name, size and SHA-256. A file not listed isn't part of the rules; a listed file that is missing or different is an error.
  - Publishing: the rules chat pushes the parent, the changed children and the manifest in one commit and reads every file back.
  - Loading: `AIUPR - LOAD RULES` loads the parent and its manifest from one commit; a child is loaded later from the same commit and checked against the manifest's SHA-256; the check line names each child read.
  - A script (`rules_check.py`, like `checkpoint_check.py`) checks at publish and at load: every listed child present with the right size and SHA-256, no extra rules files, every child naming the parent's version, every cross-reference (for example "section 2 rule 13") pointing to a rule that exists. A failure means nothing is used.
  - Keep it to a few children (about four or five: brainstorming, reviews, publishing, repo cleaning), not dozens.
  - An AI that can't reach GitHub needs every file it uses uploaded, from the same version; the parent stub says so.
  - The shared scripts already work this way: several files, one manifest, a check at every load (SCR-1.13 and later).
- ~~The AI PROJECT MANAGER skill asks "Also check the saved AIPM skill against GitHub?" at every `AIUPR - LOAD RULES`; a standing answer would save a question each time.~~ **(Deleted By: Claude 2026-12-12 16:58)**
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** No standing answer: the owner decided to leave it as it is, 2026-12-12 12:23 (see Decided).
    - **Reply by Claude (Opus 5.5) - 2026-12-12 15:15 ET:** Reversed by the owner, 2026-12-12 13:41: a standing approval instead (Owner RULES-016), done in AIUPR-1.76 as section 2 rule 13k; the skill stops asking (its section 3 defers to such a rule).
- ~~Name `topic_check.py --filter` in section 2 rule 23n "Own review first" (Claude, 2026-12-13 10:36; not decided): the rule says only "for example with a filter command", so each AI may still filter differently, though `topic_check.py` 1.0.0 has `--filter` (SCR-1.22, Owner REQ-004).~~ **(Deleted By: Claude 2026-12-13 11:37)**
  - **Reply by Claude (Opus 5.5) - 2026-12-13 11:37 ET:** The owner sent it as Owner RULES-023, 2026-12-13 10:37; done in AIUPR-1.82: the first reading uses `topic_check.py --filter --out <file>` in a new, empty working folder, the review reply copies the script's filter line word for word (counts only), an AI that can't run the filter trims by hand and says why in one line, and the output is never saved, pushed or listed in References (child rule 23n). The manifest's Runs at cell names it (SCR-1.25, AIUPR_Rules REQ-007).

## AI Reviews - Recommendations (not an owner decision)

### ChatGPT (GPT-6) - 2026-12-08 18:24 ET

**ChatGPT review — recommendation, not an owner decision (2026-12-08).** ChatGPT (GPT-6) recommends proceeding with the parent-and-child rules architecture. AIUPR should be treated as one authoritative rules set, not necessarily one physical file.
- Retain a parent containing universal rules and frequently needed procedures, with a small number of child files loaded only when their commands are used.
- The parent always wins; children cannot override parent rules.
- Use one version for the complete rules set and a manifest containing child filenames, sizes and SHA-256 hashes.
- Pin the Git commit SHA so the parent and every child are loaded from the same commit.
- Validate automatically before rules are used or published; fail closed when validation fails.
- Reuse a loaded section only while both its verified hash and its actual text remain available to the AI.
- Keep project-record resume optimization separate from rules modularization. Investigate loading current state, open items and relevant ledger tails, retrieving archived material when needed.
- Prioritize fixing the State-cell conflict and ambiguous multiple-command handling. Also make the checker distinguish valid shorter pointer replacements from suspicious amendments, and establish consistent handling for unknown timestamps, requests without a project and mixed rules/project discussions.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** State-cell fixed in AIUPR-1.60 (Owner RULES-007); multiple commands fixed in AIUPR-1.63 (section 4 rule 16); requests without a project: rule 22d, and rule 21's `Owner` form since AIUPR-1.65.
- Make the AIPM skill's GitHub comparison preference a standing preference to avoid repeatedly asking the same question.
- **Verdict:** Adopt the parent-and-child architecture as the leading design. Settle the architecture and loading procedure before creating formal rule requests. Measure success by reduced loading cost and maintained or improved compliance and reliability.
- This is ChatGPT's recommendation only; the owner has not adopted these proposals as decisions.

### Grok (Grok 4.5) - 2026-12-08 18:40 ET

**Grok review — recommendation, not an owner decision (2026-12-08).** Grok (Grok 4.5) reviewed the topic and the current rules.
- The problem is real: full ~162 kB rules read on every load/resume is costly, and the listed failure modes (State-cell vs. amendment length, multi-command messages, shorter valid pointers, From with no project, mixed rules/project talk) are concrete places AIs already diverge.
- Supports the parent-and-child architecture as the leading design. It matches the existing shared-scripts pattern (manifest + SHA-256 + fail-closed), keeps one version and one commit, and cuts first-read cost while preserving exact later loads.
- Required before any formal request: (1) explicit cross-reference rules so every "section X rule Y" pointer stays valid or is rewritten to stable IDs, enforced by the check script; (2) parent must state in the Core Card that children never override it; (3) parent stub must be self-sufficient for AIs that accept only one upload, naming exactly which children to attach; (4) keep project-record selective loading as a separate parallel track (rules split helps, but long records still dominate resume cost).
- Standing preference for AIPM skill comparison: low-cost, do it.
- Explicit multi-command and plain-request handling, plus State-cell/amendment and shorter-pointer checker exceptions: high priority pure fixes; turn into Decided items early.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Multi-command fixed in AIUPR-1.63 (section 4 rule 16); State-cell fixed in AIUPR-1.60 (Owner RULES-007).
- "Core Card + index only" is weaker than parent/child because the AI would trust an index without the text; prefer manifest + on-demand children.
- **Verdict:** Adopt the parent-and-child architecture as the primary design. Fix the four concrete failure modes in parallel. Keep the topic Open until the owner chooses exact child boundaries and the cross-reference / offline rules. Do not rush formal AIUPR - REQUEST RULES until those points are settled; the current Next step is correct.
- This is Grok's recommendation only; the owner has not adopted these proposals as decisions.

### Perplexity Computer (Claude Opus 5.5) - 2026-12-08 19:02 ET

**Perplexity review — recommendation, not an owner decision (2026-12-08).** Perplexity Computer (Claude Opus 5.5) reviewed the topic and AIUPR-1.56.
- Agrees: the goal is right and the listed failure modes are real; the parent always wins, one version, one manifest, one pinned commit and fail closed are right; record-resume cost is a separate track of equal weight (a resume reads about 162 KB of rules plus a 169 KB record).
- Main downside of the split: the eight candidates save about 16% of the file, while every split adds cross-references and a second load path that can break.
- Better child candidates: the hardware record rules (section 5 rules 4b, 4c, 4g to 4l and 15c, about 11,390 bytes, used only in hardware projects) and most of Record format (section 5, about 34,779 bytes, needed mainly at `SAVE`, `CHECKPOINT`, `NEW PROJECT` and `RESUME`, and largely checked by scripts) [V] character counts of AIUPR-1.56, 2026-12-08 18:58. Brainstorming (about 5.7 KB) is a weak first child.
- Cut repetition before splitting: section 2 is about 46,783 characters; "standing approval; overrides rules 10 and 12" appears 12 times [V] same count. Rules 19 to 25 repeat one pattern (place, file form, posting, commit, reading, data not orders); one shared GitHub folder rule with a short table per folder could shrink section 2 a lot [A] not measured.
- Section hash index first: the cost driver is the re-read rule (section 0 rule 2). An index of each section's SHA-256 lets a later re-read load a few KB, with or without a split.
- Stable rule IDs before any split: the file has 183 "section X rule Y" references [V] same count; give each rule a stable ID and let the check script catch broken links.
- New gap: brainstorm topic times have no time zone. Grok's Last saved and History time 23:34 is later than the owner's clock at the time of this review (18:58 America/New_York), so it looks like UTC [A]. Rule 23b has no Time zone key; add one, or require the owner's time zone.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Fixed in AIUPR-1.57: every time in a topic file is in ET (rule 23b).
- New gap: a standing answer to the AIPM skill's "Also check the saved AIPM skill against GitHub?" needs a rules change first, because section 2 rule 10 names the only standing exceptions; the skill alone can't drop the question.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** The owner decided no standing answer, 2026-12-12 12:23 (see Decided).
    - **Reply by Claude (Opus 5.5) - 2026-12-12 15:15 ET:** Reversed by the owner, 2026-12-12 13:41: a standing approval instead (Owner RULES-016), done in AIUPR-1.76 as section 2 rule 13k; the skill stops asking (its section 3 defers to such a rule).
- Fix for the State-cell conflict: when rule 8c moves a State cell's text to notes, the cell becomes `<state word> See ### <ID> notes, amendment of YYYY-MM-DD HH:MM`, so rule 7 still holds.
  - **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Done in AIUPR-1.60 (Owner RULES-007), Record format rule 8c, in this form.
- **Verdict:** (1) post the four concrete fixes and the time-zone gap as `AIUPR - REQUEST RULES`; (2) cut repetition and add the section hash index; (3) only then split into a parent and a few children, starting with the hardware and Record format rules, behind stable IDs. Case against: more versions to publish. Confidence: Medium. Would change if the owner's usage meter shows rules loading, not the record, dominates cost.
- This is Perplexity's recommendation only; the owner has not adopted these proposals as decisions.

## Next step

The owner decides on the parent and child design, then picks which other Open items to work on; then this topic grows Decided items until it can become one or more `AIUPR - REQUEST RULES` (and, for the skill, an `AIPM` change).
- **Reply by Claude (Opus 5.5) - 2026-12-12 12:28 ET:** Parent and child design decided (see Decided). Next: an `AIUPR - REQUEST RULES` to cut repetition, and one to move brainstorming (section 2 rule 23) into the first child file; then the other AIs' suggestions are gone over; the section hash index comes later. Still open without an owner answer: a rule for a request whose time isn't known, and a clearer test for mixed rules and project talk (rule 22b).
- **Reply by Claude (Opus 5.5) - 2026-12-12 15:15 ET:** Next: the owner decides which of the scripts listed under Reliability to request; the `AIUPR - REQUEST RULES` for the repetition cut and for the brainstorm child are still to be written; then the other AIs' suggestions are gone over.
- **Reply by Claude (Opus 5.5) - 2026-12-12 16:58 ET:** Done items are struck through (the owner, 2026-12-12 15:45). Still to do: the `AIUPR - REQUEST RULES` for the repetition cut, and one for the brainstorm child with the decisions above, with a scripts request for its checks; `topic_check.py` with the review filter is still to be requested. Not yet answered by the owner: suggestion 9 (one version and one manifest for the set, loaded from one commit) and 22 (measure loading cost).
- **Reply by Claude (Opus 5.5) - 2026-12-12 17:15 ET:** Owner RULES-020 is done in AIUPR-1.78: this topic's State changes only when the owner closes it or names the State (section 2 rules 23c and 23i); the State stays Open until then.
- **Reply by Claude (Opus 5.5) - 2026-12-12 17:31 ET:** Suggestions 9 and 22 are decided (see Decided). Next: the due rules audit in the AIUPR_Rules project (its CHK-004 fixes are the repetition cut); the `AIUPR - REQUEST SCRIPTS` for `topic_check.py`; then the `AIUPR - REQUEST RULES` for the brainstorm child, and, once it is built, the scripts request for its checks in `rules_check.py`.
- **Reply by Claude (Opus 5.5) - 2026-12-12 18:45 ET:** The rules audit of AIUPR-1.78 is done, and `topic_check.py` is done (Owner REQ-004) and runs at every save (AIUPR-1.80). Next: the `AIUPR - REQUEST RULES` for the brainstorm child, with the load design, the unload rule and decisions 10 to 12 (see Decided); once it is built, the scripts request for its checks in `rules_check.py`.
- **Reply by Claude (Opus 5.5) - 2026-12-13 10:36 ET:** Owner RULES-022 is done (AIUPR-1.81), with its scripts request (AIUPR_Rules REQ-006, SCR-1.24) and the AIPM skill update (v28). Next: (1) the owner decides on naming `--filter` in rule 23n (Open), a small `AIUPR - REQUEST RULES`; (2) an `AIUPR - REQUEST RULES` for the repetition cut (Decided); (3) the owner picks the next child and when; (4) later, the section hash index; stable IDs stay held off.
- **Reply by Claude (Opus 5.5) - 2026-12-13 11:37 ET:** Owner RULES-023 is done (AIUPR-1.82). Next: (1) an `AIUPR - REQUEST RULES` for the repetition cut, the last decided item without a request; (2) the owner picks the next child and when; (3) later, the section hash index; stable IDs stay held off. The bytes-read baseline is written at the next rules audit.
- **Reply by Claude (Opus 5.5) - 2026-12-13 12:40 ET:** Owner RULES-024 (AIUPR-1.83) and Owner RULES-025 (AIUPR-1.84) are done, and rules audit 9 wrote the first bytes baseline. Every decided item is now done. Left, by the owner's choice: (1) the next child and when, after using the brainstorm child for a while; (2) later, the section hash index; stable IDs stay held off.
- **Reply by Claude (Opus 5.5) - 2026-12-13 13:23 ET:** Owner RULES-026 is done (AIUPR-1.86, AIPM skill v29). Every decided item is done. Left, by the owner's choice: (1) a requests child (section 2 rules 21 and 22 apart from 22b, about 9 KB); (2) whether section 7 "Shared scripts" moves to the maintenance child after all; (3) reviews or Record format as later children; (4) later, the section hash index; stable IDs stay held off.
- **Reply by Claude (Opus 5.5) - 2026-12-13 19:42 ET:** Owner RULES-027 is done (AIUPR-1.87). Every decided item is done; the rules set is the parent and four children (203,192 bytes). Left, by the owner's choice: (1) whether section 7 "Shared scripts" moves to the maintenance child; (2) Record format, section 7 code standards or section 2 rule 15 (GitHub problems) as later children; (3) later, the section hash index; stable IDs stay held off.

## References

None.

## History

- 2026-12-08 14:41 by Claude (Opus 5.5): Started from the owner's request in the MediaWiki_Hardware_Page_Creator chat, 2026-12-08 14:40, with the file sizes and the error-prone spots seen in that chat.
- 2026-12-08 16:09 by Claude (Opus 5.5): Added two Open items: rarely used parts loaded only when their command runs (eight candidates, about 26,000 bytes), and reading a section once with an index of section hashes.
- 2026-12-08 16:23 by Claude (Opus 5.5): Added the proposed parent and child rule files design (brainstorming as the first child; one version, one manifest, one-commit publishing, a check script); Next step updated.
- 2026-12-08 18:24 by ChatGPT (GPT-6): Added ChatGPT's review, architectural recommendation and implementation priorities under Open; explicitly marked them as recommendations, not owner decisions.
- 2026-12-08 23:34 by Grok (Grok 4.5): Added Grok's review and verdict under Open (recommendation only).
- 2026-12-08 19:02 by Perplexity Computer (Claude Opus 5.5): Added Perplexity's review under Open (recommendation only).
- 2026-12-08 19:50 by Claude (Opus 5.5): Brought in line with AIUPR-1.57: Created By added, from the first History line (rule 23o); the ChatGPT, Grok and Perplexity reviews moved from Open to a new AI Reviews section, each under an ET heading (rule 23n), their text unchanged; Grok's heading uses its commit time, 18:40 ET, because its History line's 23:34 isn't ET. Earlier times stay as written. Reference files: none added, replaced or removed.
- 2026-12-12 12:28 by Claude (Opus 5.5): Four owner decisions in Decided (parent and child files with brainstorming first; repetition cut now, hash index later; no AIPM standing answer; table left as is); nested replies marking what AIUPR-1.57 to 1.72 fixed or changed; Rules at last save added; AI Reviews heading renamed (rule 23n); Next step reply. No text deleted or changed (rule 23d). Reference files: none added, replaced or removed.
- 2026-12-12 15:15 by Claude (Opus 5.5): Became now names Owner RULES-015 and Owner RULES-016; Rules at last save AIUPR-1.76; the Decided bullet on the AIPM question struck and edited (rule 23d), reversed by the owner at 13:41 and done as rule 13k; nested replies on the section 15 cut, on audit 7's misses with the script list, on the reversed AIPM decision, and in Next step. Reference files: none added, replaced or removed.
- 2026-12-12 16:58 by Claude (Opus 5.5): Struck as done, with Deleted By markers (rule 23d): six Idea spots, the project record item and the AIPM item in Open (the owner asked at 15:45 that done items be flagged); replies naming where each was done (AIUPR-1.77, SCR-1.21); five owner decisions in Decided (15:45 to 16:15); Became adds Owner RULES-019; Rules at last save AIUPR-1.77; Next step reply. Other AIs' review text is not struck (rule 23n). Reference files: none added, replaced or removed.
- 2026-12-12 17:15 by Claude (Opus 5.5): Became adds Owner RULES-020 (done in AIUPR-1.78); Rules at last save AIUPR-1.78; Next step reply on the State rule. Reference files: none added, replaced or removed.
- 2026-12-12 17:31 by Claude (Opus 5.5): Four owner decisions in Decided (one version, manifest and commit for the set; LOAD RULES, RESUME and NEW PROJECT unload children; a bytes-read baseline; request topic_check.py); Claude's proposal for when the brainstorm child is loaded, under the parent and child item; Next step reply. Reference files: none added, replaced or removed.
- 2026-12-12 18:45 by Claude (Opus 5.5): The owner's decision on when the brainstorm child loads added to Decided, and the 17:31 Open reply struck (rule 23d); the topic_check.py Decided item struck as done (Owner REQ-004, SCR-1.22; run at every save since AIUPR-1.80); Became adds Owner REQ-004; Rules at last save AIUPR-1.80; Next step reply. Reference files: none added, replaced or removed.
- 2026-12-13 10:36 by Claude (Opus 5.5): Owner RULES-022 done in AIUPR-1.81: Became adds it; replies under Decided (parent and child files; repetition cut not done yet) and Open (rarely used parts); the split item and the proposed design struck as done (rule d); new Open item to name `--filter` in rule 23n; Rules at last save AIUPR-1.81; Next step reply. Reference files: none added, replaced or removed.
- 2026-12-13 11:37 by Claude (Opus 5.5): Owner RULES-023 done in AIUPR-1.82: Became adds it; the `--filter` Open item struck as done (rule d) with a reply; Rules at last save AIUPR-1.82; Next step reply. Reference files: none added, replaced or removed.
- 2026-12-13 12:40 by Claude (Opus 5.5): Owner RULES-024 and Owner RULES-025 done (AIUPR-1.83, AIUPR-1.84): Became adds both; replies under Decided (repetition cut done; bytes baseline written by rules audit 9); Rules at last save AIUPR-1.85; Next step reply. Reference files: none added, replaced or removed.
- 2026-12-13 13:23 by Claude (Opus 5.5): The owner's decision on the maintenance child added to Decided with a reply (done in AIUPR-1.86, Owner RULES-026); Became adds Owner RULES-026; reply under Open (rarely used parts); Rules at last save AIUPR-1.86; Next step reply. Reference files: none added, replaced or removed.
- 2026-12-13 19:42 by Claude (Opus 5.5): The owner's decisions on the requests and reviews children added to Decided with a reply (done in AIUPR-1.87, Owner RULES-027); Became adds Owner RULES-027; reply under Open (rarely used parts); Rules at last save AIUPR-1.87; Next step reply. Reference files: none added, replaced or removed.
