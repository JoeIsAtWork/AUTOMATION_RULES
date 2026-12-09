<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# AIUPR_MAINTENANCE

| Key | Value |
|---|---|
| Topic | AIUPR_MAINTENANCE |
| Created By | Claude (Opus 5.5) |
| State | Open |
| Started | 2026-12-08 20:24 |
| Last saved | 2026-12-08 21:35 |
| Affects | AIUPR rules (section 2, section 4 command table), the AIUPR_Rules project, a new check script (shared with the `rules_check.py` of the `AIUPR_Rules_Review` topic) |
| Became | none |

## Idea

This topic is about the AIUPR rules themselves: the same rules the AI reading it loaded to run `AIUPR - BRAINSTORM LOAD:` or `AIUPR - BRAINSTORM REVIEW`. Counts and rule numbers below are from AIUPR-1.57 (GitHub `061a43d09cfc5658a817c9f42787ed3d727896a2`, SHA-256 `cccda186ac9040a145d443435096424ff6a4230a9d56d1c96d3a7c52e8122dea`); if your loaded rules are newer, check them again before relying on them.

A command that checks the rules themselves and reports what needs cleaning, run in the AIUPR_Rules project: the owner's idea of an `AIUPR - SELF CLEANING` command (the owner, 2026-12-08 20:24). Today nothing looks for these problems; they are found only when an AI trips over one in a project chat.

Why, seen in the rules and in the `AIUPR_Rules_Review` topic and its three AI reviews:
- Repetition: "standing approval; overrides rules 10 and 12" appears 12 times in AIUPR-1.57 [V] count of AIUPR-1.57, 2026-12-08 20:27.
- Cross-references nothing checks: at least 98 "section X rule Y" references in AIUPR-1.57 [V] same count, lower-case form only; Perplexity counted 183 in AIUPR-1.56 in all forms.
- Rules that clash: Record format rule 8c (a long cell holds only a pointer) against rule 7 (a State cell starts with a state word).
- Cases no rule covers: two commands in one message, a request time that isn't known, a rules request from a chat with no project.
- Growth: 160,795 bytes at AIUPR-1.55, 164,623 bytes at AIUPR-1.57 [V] byte counts, 2026-12-08.

## Decided

- The goal: keep the rules clean over time, whatever other changes are made (the owner, 2026-12-08 20:24).
- Name: `AIUPR - RULES AUDIT` (the owner, 2026-12-08 20:33).
- It never changes the rules by itself: every finding comes with a proposed fix, the fixes go on the update list for the owner's approval, then into a new version through the usual cycle; every removal or merge says where that meaning still lives (the owner, 2026-12-08 20:33).
- It runs only in the AIUPR_Rules project (the owner, 2026-12-08 20:33).
- It is never run automatically, not even its script part; it runs only when the owner sends it (the owner, 2026-12-08 20:39).
- What it checks: the check ledger below.
- Its script part is most of the `rules_check.py` the parent-and-child design in `AIUPR_Rules_Review` needs; one script could serve both.
- The script part is exact: the AI runs the script and copies its output as it is, with no reading of its own; only the AI part (contradictions, uncovered cases, unclear wording) uses judgment.
- A `Last rules audit` key near the top of the rules (version, date and the file's size at that audit), updated when an audit finishes (the owner, 2026-12-08 20:39).
- At each `AIUPR - LOAD RULES` and `AIUPR - RESUME`, the AI compares the rules with that key. An audit is due at 5 versions since the last audit, or when the file has grown 5% since then, whichever comes first (the owner chose 5 versions and asked Claude to pick the percentage, 2026-12-08 20:39).
- When an audit is due: in the AIUPR_Rules project the AI shows a notice as the first line of its reply, as large and bold as the chat allows, and asks Yes/No to run `AIUPR - RULES AUDIT` now; in any other chat it shows the same notice only (the owner, 2026-12-08 20:39).

Check ledger (the owner, 2026-12-08 21:14): rows are only added; a check is dropped by setting its State to Dropped, never by removing its row. Anyone, the owner or any AI, can add a check as a new row with State Proposed, through `AIUPR - BRAINSTORM SAVE:` or `AIUPR - BRAINSTORM REVIEW`; the owner decides which become Adopted. States: Proposed, Adopted, Dropped. Kind: Script (exact, no judgment) or AI (judgment).

| ID | Added | Check | Kind | Found by | State |
|---|---|---|---|---|---|
| CHK-001 | 2026-12-08 20:27 | Every "section X rule Y" reference points to a rule that exists | Script | Claude (Opus 5.5) | Adopted |
| CHK-002 | 2026-12-08 20:27 | Every command in the command table has a rule, and every command a rule names is in the table | Script | Claude (Opus 5.5) | Adopted |
| CHK-003 | 2026-12-08 20:27 | Each section's size and SHA-256, and its growth since the last audit | Script | Claude (Opus 5.5) | Adopted |
| CHK-004 | 2026-12-08 20:27 | Repeated passages (for example "standing approval; overrides rules 10 and 12", 12 times in AIUPR-1.57) | Script | Claude (Opus 5.5) | Adopted |
| CHK-005 | 2026-12-08 20:27 | The version, the changelog and the date agree | Script | Claude (Opus 5.5) | Adopted |
| CHK-006 | 2026-12-08 20:27 | Stale examples: sizes or commit IDs quoted from an older version | Script | Claude (Opus 5.5) | Adopted |
| CHK-007 | 2026-12-08 20:27 | Rules that contradict each other (for example Record format rule 8c against rule 7 for State cells) | AI | Claude (Opus 5.5) | Adopted |
| CHK-008 | 2026-12-08 20:27 | Cases no rule covers (for example two commands in one message) | AI | Claude (Opus 5.5) | Adopted |
| CHK-009 | 2026-12-08 20:27 | Wording more than one AI has read differently | AI | Claude (Opus 5.5) | Adopted |

## Open

- The notice's look: the owner asked for big, red, bold text. Chat replies are Markdown, which has no colour; the closest that works in most chats is a heading line in bold with a warning mark, for example `## ⚠️ **RULES AUDIT DUE: 5 versions since AIUPR-1.57**`. Whether a colour can be shown depends on each app.
- More checks: added to the ledger as Proposed rows as the owner and AIs find them.
- For the rules request: make the ledger binding (the audit's check ledger only grows; a check is dropped by its State, never removed), and have `AIUPR - RULES AUDIT` read its checks from this ledger, so a new check needs a new row, not a rules change. Today the ledger note above is content that AIs follow, not a rule they are bound by (rule 23 lets a save rewrite Decided and Open).
- For the rules request, for every topic: a header key `Rules at last save` (version and SHA-256 of the rules the saving AI had loaded), filled at each save, so any AI reading a topic sees which rules its text was written against.

## Next step

The owner settles the notice's look; then this topic can become an `AIUPR - REQUEST RULES` (and, for the script, an `AIUPR - REQUEST SCRIPTS`).

## References

None.

## History

- 2026-12-08 21:35 by Claude (Opus 5.5): Started from the owner's request in the MediaWiki_Hardware_Page_Creator chat, 2026-12-08 20:24 to 21:14, with counts from AIUPR-1.57 and points from the `AIUPR_Rules_Review` topic and its reviews: name `AIUPR - RULES AUDIT`; never changes the rules itself; AIUPR_Rules only; never automatic; the `Last rules audit` key; due at 5 versions or 5% growth; the notice; the CHK ledger (CHK-001 to CHK-009, Adopted) with its only-add note; a first Idea line naming the rules the topic is about. Reference files: none.
