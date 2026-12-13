<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# AIUPR_Rules REQ-007

| Key | Value |
|---|---|
| ID | AIUPR_Rules REQ-007 |
| Date | 2026-12-13 10:52 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Scripts | `MANIFEST.md` (the `topic_check.py` row only) |
| Request | In SCRIPTS/MANIFEST.md, change the Runs at cell of topic_check.py so it also names the first reading of AIUPR - BRAINSTORM REVIEW: "with --filter --out, the first reading for section 2 rule 23n Own review first (AIUPR-1.82 child AIUPR_CHILD_BRAINSTORM.md), the output in a new, empty working folder". The rest of the row stays as it is. |
| Reason | AIUPR-1.82 (Owner RULES-023, commit `f988defb5a96c352031d2227b672d4de5bc12c19`) makes the rule 23n Own review first reading with `topic_check.py --filter --out <file>`, the file in a new, empty working folder [V] that commit, `AIUPR_CHILD_BRAINSTORM.md` section 2 rule 23n. The manifest row's Runs at cell names only brainstorm saves [V] `SCRIPTS/MANIFEST.md` at SCR-1.24, `main` commit `210a8fa4aed09379be202704769c5d951e74c149`. |
| Project ref | UPD-067 |
| State | Open **Amended 2026-12-13 11:29** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-084 **Amended 2026-12-13 11:33** by Claude (Opus 5.5): Done: SCR-1.25, commit `e11642da961c5d3ba5f914d76e22b9e73a211424`; `MANIFEST.md` only, the `topic_check.py` Runs at cell names the --filter --out first reading as asked; no script changed |
| Answer | none |
