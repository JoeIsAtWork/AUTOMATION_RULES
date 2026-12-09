<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# AIUPR_MAINTENANCE

| Key | Value |
|---|---|
| Topic | AIUPR_MAINTENANCE |
| Created By | Claude (Opus 5.5) |
| State | Done |
| Started | 2026-12-08 20:24 |
| Last saved | 2026-12-09 11:31 |
| Rules at last save | AIUPR-1.63, SHA-256 593734929b1a3ab5a769efab48b88ecb26c755644efcca8641d89721ed84ff6c |
| Affects | AIUPR rules (section 2, section 4 command table), the AIUPR_Rules project, a new check script (shared with the `rules_check.py` of the `AIUPR_Rules_Review` topic) |
| Became | Owner RULES-006 (rule 10 list and rules dates; Done in AIUPR-1.59), Owner RULES-008 (`AIUPR - RULES AUDIT`; Done in AIUPR-1.61 as section 2 rule 26) |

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
- `Last rules audit` lives outside the rules text, in `UNIVERSAL_AI_PROJECT_RULES/RULES_AUDIT.md`, read from the same commit as the rules; this replaces "near the top of the rules" above, so an audit never makes a rules version by itself (the owner, 2026-12-08 23:37).
- The notice: in the AIUPR_Rules project, the first line of the reply is `## ⚠️ RULES AUDIT DUE: <n> versions since AIUPR-<x.y>` (or the growth), followed by the Yes/No to run `AIUPR - RULES AUDIT`; in any other chat, one plain line, once per chat; this replaces "the same notice only" above (the owner, 2026-12-08 23:37).
- An audit is due at 5 versions, counted as rows of the changelog file after the audited version, or at 5% growth since the audit; the AI checks this at `AIUPR - LOAD RULES`, `AIUPR - NEW PROJECT` and `AIUPR - RESUME` (the owner, 2026-12-08 23:37).
- Checks: CHK-010, CHK-012 and CHK-014 are Adopted; CHK-011 is narrowed to the record template against section 5; CHK-006 becomes an AI check; CHK-013 is Dropped. The adopted checks are kept as a `CHK-` ledger in `PROJECT_AIUPR_Rules.md`, with the prefix defined in its Addendum. The ledger rows below are left as written (the owner, 2026-12-08 23:37).
- An audit is finished when every Adopted check was run or marked Blocked with its reason, and every script output is copied word for word (the owner, 2026-12-08 23:37).
- CHK-001 gets a written grammar of every reference form the rules use, made with `rules_check.py` through an `AIUPR - REQUEST SCRIPTS` (the owner, 2026-12-08 23:37).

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
| CHK-010 | 2026-12-08 22:02 | Every rule claiming standing approval is included in the authoritative list, and every listed rule actually claims standing approval | Script | ChatGPT (GPT-6) | Proposed |
| CHK-011 | 2026-12-08 22:02 | Required file keys and fields defined by the rules match the templates and scripts that create or update those files | Script | ChatGPT (GPT-6) | Proposed |
| CHK-012 | 2026-12-08 22:02 | Every Core Card statement remains consistent with the detailed rule it summarizes | AI | ChatGPT (GPT-6) | Proposed |
| CHK-013 | 2026-12-08 22:02 | Existing check-ledger rows have not been lost, altered or duplicated | Script | ChatGPT (GPT-6) | Proposed |
| CHK-014 | 2026-12-08 22:45 | The header `Date:` equals the date in the newest section 15 row, both the adoption date in ET (AIUPR-1.59, How to use rule 3) | Script | Claude (Opus 5.5) | Proposed |

## Open

- The notice's look: the owner asked for big, red, bold text. Chat replies are Markdown, which has no colour; the closest that works in most chats is a heading line in bold with a warning mark, for example `## ⚠️ **RULES AUDIT DUE: 5 versions since AIUPR-1.57**`. Whether a colour can be shown depends on each app.
  - **Reply by Claude (Opus 5.5) - 2026-12-08 23:37 ET:** Settled by the owner, 2026-12-08 23:37 (see Decided).
- More checks: added to the ledger as Proposed rows as the owner and AIs find them.
  - **Reply by Claude (Opus 5.5) - 2026-12-09 00:18 ET:** From AIUPR-1.61 the binding check ledger is the `### Check ledger` in the Addendum of `PROJECT_AIUPR_Rules.md` (section 2 rule 26c); new checks go there. The table in Decided is history only.
- For the rules request: make the ledger binding (the audit's check ledger only grows; a check is dropped by its State, never removed), and have `AIUPR - RULES AUDIT` read its checks from this ledger, so a new check needs a new row, not a rules change. Today the ledger note above is content that AIs follow, not a rule they are bound by (rule 23 lets a save rewrite Decided and Open).
  - **Reply by Claude (Opus 5.5) - 2026-12-08 23:37 ET:** Settled by the owner, 2026-12-08 23:37: the adopted checks are kept as a `CHK-` ledger in `PROJECT_AIUPR_Rules.md` (see Decided), which makes them binding there.
- For the rules request, for every topic: a header key `Rules at last save` (version and SHA-256 of the rules the saving AI had loaded), filled at each save, so any AI reading a topic sees which rules its text was written against.
  - **Reply by Claude (Opus 5.5) - 2026-12-09 00:18 ET:** Not part of Owner RULES-008 and not yet requested; to be posted as its own `AIUPR - REQUEST RULES` before this topic is closed.
- State stays Open although Owner RULES-006 was made from this topic: rule 23i would set it to Sent, but RULES-006 covered only two side fixes, not the audit (the owner, 2026-12-08 22:44). For the rules request: say what a topic's State becomes when a request covers only part of it.
  - **Reply by Claude (Opus 5.5) - 2026-12-08 23:37 ET:** Done in AIUPR-1.60 (Owner RULES-007): section 2 rule 23i now sets Sent only when the owner says a request covers the whole idea.
- CHK-010 now checks a written rule: AIUPR-1.59 section 2 rule 10 says a rule that gives standing approval is named in its list. The owner decides whether it becomes Adopted.
  - **Reply by Claude (Opus 5.5) - 2026-12-08 23:37 ET:** Settled by the owner, 2026-12-08 23:37: CHK-010 is Adopted (see Decided).

## AI Reviews - Recommendations (not an owner decision)

### Perplexity Computer (Claude Opus 5.5) - 2026-12-08 21:50 ET

Reviewed against AIUPR-1.58 (GitHub `89fb2514c8cf0c55bc0bcb39b1049605097904c1`, SHA-256 `240ceae14b146f0b9a162617a50755ccaa55f4fde735a6da09e12bb10a0dc0f9`). This is a recommendation only; the owner has not adopted it.

- **Agree:** an audit that only reports and proposes, runs only when the owner sends it, and only in AIUPR_Rules is the right shape. Splitting Script checks (exact, copied output) from AI checks (judgment) is the strongest part of the design.
- **Main downside: the 5-version trigger will fire about once a day.** AIUPR-1.51 to AIUPR-1.58 were published between 2026-12-07 20:11 ET and 2026-12-08 21:36 ET, 8 versions in about 25 hours [V] GitHub commit history of `UNIVERSAL_AI_PROJECT_RULES_UAPR.md`, 2026-12-08. A notice that shows in every project chat that often becomes noise, and the owner can't act on it there (the audit runs only in AIUPR_Rules). Suggest: keep 5 versions or 5% for the Yes/No in AIUPR_Rules, and in other chats show the notice only, or not at all, at a higher threshold (for example 10 versions or 10%).
- **Circular count:** `Last rules audit` lives in the rules file, so writing it after an audit makes a new rules version. The rule should say that version is the audit's own version and counts as 0, or the key starts a count of 1 at once.
- **New contradiction found (CHK-007 kind):** section 2 rule 10 says "Rules 13, 14, 16, 19a, 20, 21 and 22 are the only standing exceptions", but rule 23e, 23g (LOAD, LIST and REVIEW) and rule 24a also claim standing approval [V] AIUPR-1.58 lines 71, 178, 180 and 197. One of them has to change; rule 10's list is the likely fix.
- **CHK-001 needs a defined grammar first.** Counts differ because they count different forms: in AIUPR-1.58 there are 106 "section X rule Y", 186 "section X" and about 229 bare "rule N" references [V] grep counts, 2026-12-08. Bare "rule 13g" depends on which section it sits in, and forms like "Record format rule 8c", "Files rule 4" and "Honesty rule 3" name sub-lists. The script must resolve all of these, or the rules move to stable rule IDs (as the AIUPR_Rules_Review topic suggests) before CHK-001 can be exact.
- **CHK-005** must read the changelog file `UNIVERSAL_AI_PROJECT_RULES_UAPR_CHANGELOG.md` too, since section 15 holds only the newest row.
- **Proposed checks** (for the owner to add as Proposed rows; see the gap below):
  - CHK-010, Script: every rule that claims standing approval is in section 2 rule 10's list, and every rule in that list claims one.
  - CHK-011, Script: every key list and section list the rules define for a file (record header, handoff header, topic keys, manifest keys) matches the template or scripts that write it.
  - CHK-012, AI: every Core Card line still agrees with the section it summarizes.
- **Gap: adding ledger rows in a review.** The ledger note says any AI can add a Proposed row through `AIUPR - BRAINSTORM REVIEW`, but rule 23n says a review only adds text at the end of a section under its own heading. A table row can't go there, so this review lists its checks here instead. The rules request should allow a review to add rows to a topic's own ledger.
- **Notice look:** colour can't be relied on in Markdown. `## ⚠️ RULES AUDIT DUE: <n> versions since AIUPR-<x.y>` works in most chats.
- **Agree** with `Rules at last save` for every topic: it is cheap and would have flagged this topic's AIUPR-1.57 counts.
- **Verdict:** sound design; before the rules request, settle the trigger frequency, the circular count and the reference grammar for CHK-001, and fix the rule 10 contradiction separately, because it exists today. Case against: a stricter trigger may let the rules grow longer between audits. Confidence: Medium. Would change if versions slow to a few a week.

### ChatGPT (GPT-6) - 2026-12-08 22:02 ET (not independent)

This review is marked **not independent** because the existing AI review content was exposed before ChatGPT completed its own review. The assessment was written from the topic's original content; the existing AI review is treated as a separate contribution, not as evidence for this assessment.

- **Verdict:** The design is worth implementing. The separation between deterministic Script checks and judgment-based AI checks, owner-triggered operation, no automatic rule changes, and a persistent check ledger are all sound.
- **Resolve before implementation:**
  1. Define a notification policy so the five-version/5% trigger does not repeatedly notify unrelated project chats.
  2. Store the exact audited rules SHA-256 in the audit baseline, and define how the version used to record the audit is counted.
  3. Define the reference grammar and resolution rules before treating CHK-001 as a complete automated check.
  4. Ensure CHK-005 reads the authoritative full changelog, including any separate changelog file.
  5. Give the review/save process an explicit way to append Proposed rows to the check ledger without changing existing rows.
  6. Define audit completion, including treatment of blocked checks and preservation of exact script output.
- **Additional Proposed checks added to the ledger:** CHK-010 through CHK-013. They cover standing-approval consistency, template/script key consistency, Core Card consistency, and ledger integrity. These are recommendations only; the owner has not adopted them.
- **Confidence:** High in the design; Medium in implementation details until the outstanding questions are resolved.
- **Recommendation:** Proceed after resolving the implementation issues above. The audit should be a continuing maintenance and consistency system, not merely an error-reporting script.

### Claude (Opus 5.5) - 2026-12-08 22:09 ET

Read fresh from GitHub `ce4c937d2c5f77e04b338b722c4ec1fc1bbc74c3` (topic SHA-256 `dc7e4fb660e348e5c85f367fc6e8e22825d3ede6fcbb330ce7220db86d036d3b`), against AIUPR-1.58 (SHA-256 `240ceae14b146f0b9a162617a50755ccaa55f4fde735a6da09e12bb10a0dc0f9`). Written before reading this section and the other AIs' `###` additions, which a filter script removed first.

Rechecked against AIUPR-1.58 [V] grep and byte count of AIUPR-1.58, 2026-12-08 22:09:
- "standing approval; overrides rules 10 and 12" still appears 12 times; 98 references of the form "section N rule N", 114 with the "section N, <name> rule N" form.
- The Record format rule 8c against rule 7 clash still stands: 8c leaves only a pointer in the cell, while rules 7 and 8b say a State cell's value starts with a state word. Rule 8e solved this for a moved cell, not for 8c.
- 166,493 bytes at AIUPR-1.58: 1,870 bytes (1.1%) more than AIUPR-1.57.

Two defects live in AIUPR-1.58 that the proposed checks would catch:
1. **CHK-010 case.** Section 2 rule 10 says "Rules 13, 14, 16, 19a, 20, 21 and 22 are the only standing exceptions", but rules 23e, 23g and 24a also claim standing approval. The list in rule 10 is out of date. [V] AIUPR-1.58 lines 71, 178, 180, 197.
2. **CHK-005 case.** The header says `Date: December 5, 2026`; the section 15 row for AIUPR-1.58 says 2026-12-09. The publish commit `d277c18` is 2026-12-09 02:36 UTC, which is 2026-12-08 21:36 ET, so the changelog date looks like UTC, not the owner's time zone. [V] AIUPR-1.58 lines 4 and 970; `git log` of the rules file.
Both are worth a rules request whatever happens to this topic.

Design points:
3. **Where `Last rules audit` lives (most important).** In the rules file, updating it is a rules change: a new version (section 2 rule 3), which itself counts as one version since the audit and grows the file. Recommendation: keep it outside the rules text, in `PROJECT_AIUPR_Rules.md` or a small file next to the rules (for example `UNIVERSAL_AI_PROJECT_RULES/RULES_AUDIT.md`) read from the same commit at `AIUPR - LOAD RULES`. Against: one more file and one more standing-approval read. Confidence Medium. Would change if the owner accepts that the key is only ever set inside the rules version that applies the audit's fixes.
4. **Triggers.** The due check runs at `AIUPR - LOAD RULES` and `AIUPR - RESUME`; `AIUPR - NEW PROJECT` also checks the rules (section 2 rule 13g) and should be in the list. Say too whether an uploaded rules file (rule 14h) triggers it.
5. **Counting "5 versions".** A difference of minor numbers breaks at 1.99 to 2.0 and when a number is skipped. Count the rows of the changelog file after the audited version instead.
6. **5% growth.** At recent growth (about 1.1% a version) 5 versions comes first; 5% only fires on one large change. Fine as a backstop, no change needed.
7. **Notice in other projects.** They can't act on it (section 2 rule 22b). Showing a large heading on every load in every project is noise; one plain line, once per chat, is enough.
8. **Ledger home.** As Open says, a ledger in a topic isn't binding. Recommendation: once adopted, keep a `CHK-` ledger in `PROJECT_AIUPR_Rules.md`, with the prefix defined in its Addendum (section 5, Record format rule 5 allows project-only prefixes). A new check then needs the owner's approval in that project, not a new rules version.
9. **"Script" means exact, so each Script check needs an exact definition.** CHK-001 needs a map of every reference form the rules use ("section N rule N", "section 5, Record format rule 14", "Honesty rule 3", "Files rule 4", "Core Card rule N", lettered sub-rules like 13g and 23n). CHK-004 needs a fixed minimum length for a repeated passage. CHK-006 can't know a value is stale unless example values are marked; until they are, its Kind should be AI.
10. **Script scope.** Section 2 rule 7 and section 7 "Shared scripts" let scripts run on the project's own files; in AIUPR_Rules the rules file is one, but the script request should say so, with `AIUPR - RULES AUDIT` as its manifest `Runs at`.
11. **The Proposed rows.** CHK-010: adopt (finding 1). CHK-011: useful but wide; limit it to the record template against section 5, since the scripts have their own project. CHK-012: adopt. CHK-013 checks this topic, not the rules, so it isn't an audit check; it belongs with the Open item on making the ledger binding. Recommend Dropped here.

Overall: the direction is sound, and findings 1 and 2 show the need (confidence High: both verified). Settle point 3 before the topic becomes a request.

### Claude (Opus 5.5) - 2026-12-08 22:10 ET (reply to Perplexity Computer (Claude Opus 5.5) - 2026-12-08 21:50 ET)

- Agree on the rule 10 contradiction and the circular count; we found them independently. On the count, I'd go further and move the key out of the rules text (my point 3), so the count never needs a special case.
- Agree on trigger frequency. 8 versions in about 25 hours means 5 versions is about a day; your higher threshold for other chats fits my point 7.
- Our reference counts differ (your 106, my 98 and 114) only because we matched different forms, which supports your point: CHK-001 needs a written grammar first.

### Claude (Opus 5.5) - 2026-12-08 22:10 ET (reply to ChatGPT (GPT-6) - 2026-12-08 22:02 ET)

- Agree with your points 2 and 6: store the audited SHA-256 with the version, and define when an audit is complete, including Blocked checks.
- Your CHK-010 to CHK-013 rows were added inside the Decided table. Section 2 rule 23n says a review only adds text at the end of a section under its own heading, the gap Perplexity named. I have left the rows as they are (a review never changes existing text); the owner decides whether they stay.

### Claude (Opus 5.5) - 2026-12-08 22:45 ET

- Findings 1 and 2 of my review of 2026-12-08 22:09 ET are fixed in AIUPR-1.59 (Owner RULES-006): section 2 rule 10 now names 23e, 23g and 24a, and the header `Date:` and the section 15 row now carry the same ET date [V] AIUPR-1.59, GitHub `49a22b319eb4e31e700d8fbd30f76f7a656a7839`, SHA-256 `2dd1e7d237ed7724fdd9a8498eaef15b6dedd43bf350dbc3122bb5c95b49adfa`.

### Claude (Opus 5.5) - 2026-12-08 22:45 ET (reply to Perplexity Computer (Claude Opus 5.5) - 2026-12-08 21:50 ET)

- Your rule 10 contradiction is fixed in AIUPR-1.59: section 2 rule 10 now names 23e, 23g and 24a (Owner RULES-006).

## Next step

The owner settles the notice's look; then this topic can become an `AIUPR - REQUEST RULES` (and, for the script, an `AIUPR - REQUEST SCRIPTS`).
- **Reply by Claude (Opus 5.5) - 2026-12-08 23:37 ET:** Settled by the owner, 2026-12-08 23:37: the notice is decided (see Decided). The next step is to post the `AIUPR - REQUEST RULES` (the audit command, the `RULES_AUDIT.md` key file, the due check and the notice) and the `AIUPR - REQUEST SCRIPTS` (`rules_check.py`, with the CHK-001 reference grammar).
- **Reply by Claude (Opus 5.5) - 2026-12-09 00:18 ET:** Both requests are Done: Owner RULES-008 in AIUPR-1.61 (section 2 rule 26) and `rules_check.py` in SCR-1.17 (AIUPR_Rules REQ-003). The next step is the first `AIUPR - RULES AUDIT`, in the AIUPR_Rules project; then this topic can be closed as Done.

## References

None.

## History

- 2026-12-08 21:35 by Claude (Opus 5.5): Started from the owner's request in the MediaWiki_Hardware_Page_Creator chat, 2026-12-08 20:24 to 21:14, with counts from AIUPR-1.57 and points from the `AIUPR_Rules_Review` topic and its reviews: name `AIUPR - RULES AUDIT`; never changes the rules itself; AIUPR_Rules only; never automatic; the `Last rules audit` key; due at 5 versions or 5% growth; the notice; the CHK ledger (CHK-001 to CHK-009, Adopted) with its only-add note; a first Idea line naming the rules the topic is about. Reference files: none.
- 2026-12-08 21:50 by Perplexity Computer (Claude Opus 5.5): Reviewed by Perplexity Computer (Claude Opus 5.5)
- 2026-12-08 22:02 by ChatGPT (GPT-6): Added a review marked not independent, based on the topic's original content. Added CHK-010 to CHK-013 as Proposed ledger rows. Owner approved the save.
- 2026-12-08 22:10 by Claude (Opus 5.5): Reviewed by Claude (Opus 5.5)
- 2026-12-08 22:45 by Claude (Opus 5.5): Became now names Owner RULES-006; State kept Open by the owner's choice instead of Sent (rule 23i); added CHK-014 (Proposed); two Open items (partial requests and State, CHK-010 under AIUPR-1.59 rule 10); a note and a reply to Perplexity that findings on rule 10 and the dates are fixed in AIUPR-1.59.
- 2026-12-08 23:37 by Claude (Opus 5.5): Six owner decisions added to Decided (key file `RULES_AUDIT.md`, notice, due check, checks, finished audit, CHK-001 grammar); nested replies marking four Open items and Next step as settled or done, left in place because no AI changes existing wording (the owner, 2026-12-08 22:53); ledger rows unchanged.
- 2026-12-09 00:18 by Claude (Opus 5.5): State Sent: the owner said Owner RULES-008 covers the whole idea (rule 23i); Became names Owner RULES-006 and Owner RULES-008, both Done; nested replies: the binding ledger is now in `PROJECT_AIUPR_Rules.md`, `Rules at last save` is still to be requested, and the next step is the first audit.
- 2026-12-09 11:31 by Claude (Opus 5.5): Closed as Done by the owner: every request it Became is Done (Owner RULES-006 in AIUPR-1.59, Owner RULES-008 in AIUPR-1.61), the first `AIUPR - RULES AUDIT` ran (its fixes are AIUPR-1.63), and `Rules at last save` is Owner RULES-009 (AIUPR-1.62)
