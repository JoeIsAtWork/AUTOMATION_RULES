<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner REQ-004

| Key | Value |
|---|---|
| ID | Owner REQ-004 |
| Date | 2026-12-12 17:40 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Scripts | `topic_check.py` (new) |
| Request | New topic_check.py for brainstorm topics: given the old and new topic file, check by script the mechanical parts of section 2 rules 23b (keys and order, sections and order, ET times, References columns), 23d (no text deleted or changed except the allowed keys; strikes with bold Deleted By or Edited By markers; struck text never removed; History only grows), 23e (Rules at last save) and 23n (a review only adds; the nested reply form; no heading deeper than ###; ledger rows only added at the end, in their first state, every column filled); plus a filter mode for rule 23n "Own review first" that removes the AI Reviews section, every ### <AI> (<model>) - … ET block and every nested reply, so every AI reads the same text. |
| Reason | Topic saves and reviews are checked only by reading today: no script in SCR-1.21 reads `BRAINSTORM/` topics [V] `SCRIPTS/MANIFEST.md`, Runs at and Reads columns. Rule 23n "Own review first" says an AI with tools removes other AIs' parts before its first reading, for example with a filter command, but no shared filter exists, so each AI writes its own and may leave out different text [V] AIUPR-1.79 section 2 rule 23n. The owner decided this script should be requested in the AIUPR_Rules_Review topic [V] commit `511a03ca7bffcd8e1508c7c32c6f66531e52b5c9`, Decided. |
| Project ref | none (no project open; the owner's request of 2026-12-12 17:40 ET) |
| State | Open **Amended 2026-12-12 17:45** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-081 **Amended 2026-12-12 18:00** by Claude (Opus 5.5): Done: SCR-1.22, commit `200f1cecb174c2227eea1c183d9cbceb21af5b24`; new `topic_check.py` 1.0.0: the checks of rules 23b, 23d, 23e and 23n (`--old`, `--review`) and `--filter` for Own review first; On request only until a rule step names it |
| Answer | none |
