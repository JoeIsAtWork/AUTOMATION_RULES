<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-021

| Key | Value |
|---|---|
| ID | Owner RULES-021 |
| Date | 2026-12-12 18:23 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Brainstorm saves are checked by `topic_check.py` before the owner is asked. Draft wording: (1) Section 2 rule 23e (Saving), after "shows the change": "Before showing the change, the AI runs `topic_check.py` (where it is loaded, section 2 rule 20) with `--old` set to the topic file as it is on `main` and the new file as the topic file, and fixes every finding; the reply that shows the change gives the result in one line (`topic_check.py --old: no findings`, or each finding it could not fix, by line). A new topic is checked without `--old`. An AI that can't run scripts says so in that line." (2) The same check for every other save of a topic: by REVIEW (rule 23n, with `--review`, and `--first-state` where a ledger table is added), by CLOSE (rule 23h) and by UNLOAD's Save (rule 23m). (3) A finding that comes only from text written before the current rules, which rule 23d lets stay as written, is named in the line and not fixed. (4) A changelog row for the new version. |
| Reason | The owner's decision of 2026-12-12 18:22 ET. `topic_check.py` 1.0.0 is in `SCRIPTS/MANIFEST.md` (SCR-1.22, Owner REQ-004) [V] commit `7b1aebacb7ed4d69a2f8f8cf16dfd789f73042f4`, but AIUPR-1.79 doesn't name it [V]. Run afterwards on the `BRAINSTORM/Hardware_Tables` saves of 2026-12-12, it found a rule 23d mistake in the 12:13 save (text added inside an old line without a strike, line 117) that was pushed before anyone saw it [V] commit `36ab5c00dfd01e56cf86d8a9467829bff010cb1c`; the 15:16, 16:59 and 17:15 saves had no findings [V]. Run before the owner's Yes/No, it would have caught the mistake. |
| State | Open **Amended 2026-12-12 18:32** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-12 18:32** by Claude (Opus 5.5): Done in AIUPR-1.80 (UPD-063, UPD-064), published as commit `22ec5415cf4ff96e4a0c961ad8b56d180e7aa61d`: section 2 rule 23e runs `topic_check.py` before every brainstorm save is shown (SAVE, REVIEW, CLOSE, UNLOAD's Save); rule 23n names `--review` and `--first-state`; rule 7 lets shared scripts run on topic files |
