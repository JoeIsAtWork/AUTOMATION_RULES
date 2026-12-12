<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# AIUPR_Rules REQ-005

| Key | Value |
|---|---|
| ID | AIUPR_Rules REQ-005 |
| Date | 2026-12-12 18:34 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Scripts | `MANIFEST.md` (the `topic_check.py` row only) |
| Request | In SCRIPTS/MANIFEST.md, change the Runs at cell of topic_check.py from "On request only; no rules step runs it yet" to "Every brainstorm save, before the change is shown: by SAVE, REVIEW (with --review, and --first-state where a ledger table starts in another state), CLOSE and UNLOAD's Save (AIUPR-1.80 section 2 rules 23e and 23n)". No script code changes. |
| Reason | AIUPR-1.80 (Owner RULES-021, commit `22ec5415cf4ff96e4a0c961ad8b56d180e7aa61d`) makes rule 23e run it [V] that commit, section 2 rules 23e and 23n. The manifest row still says no rules step runs it [V] `SCRIPTS/MANIFEST.md` at SCR-1.22, commit `200f1cecb174c2227eea1c183d9cbceb21af5b24`. |
| Project ref | R-134 |
| State | Open **Amended 2026-12-12 18:37** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-082 **Amended 2026-12-12 18:42** by Claude (Opus 5.5): Done: SCR-1.23, commit `3d37c1a1e01d515bc2c4db62ec90f73a7e1222ee`; `MANIFEST.md` only, the `topic_check.py` Runs at cell as asked; no script changed |
| Answer | none |
