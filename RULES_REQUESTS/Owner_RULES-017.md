<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-017

| Key | Value |
|---|---|
| ID | Owner RULES-017 |
| Date | 2026-12-12 13:47 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Section 2 rule 18 (AI names): after "Entries name the AI as `<AI name> (<model>)` (section 5)." add "One exception: the Deleted By and Edited By markers in a brainstorm topic name the AI by its short name only, with no model (rule 23d)." Nothing else changes. A changelog row for the new version. |
| Reason | `rules_check.py` 1.2.0 (SCR-1.20), CHK-016 counted lists, on AIUPR-1.75 [V] run 2026-12-12 13:40 on the rules at commit `bc45876b85e29497c628f3e137a05750a9eab07a`: "line 180: rule 23d is "an exception to rule 18", but rule 18 doesn't name rule 23d". Rule 23d says its markers use "the short name of rule 18 … with no model (an exception to rule 18)" [V]; rule 18 says entries name the AI as `<AI name> (<model>)` and names no exception [V]. The exception came with Owner RULES-012 (AIUPR-1.71). |
| State | Open **Amended 2026-12-12 13:53** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-12 13:53** by Claude (Opus 5.5): Done in AIUPR-1.76, published as commit `e2c0432fd6f978f4db028cfd30657eae6d249830` (AIUPR_Rules UPD-057): section 2 rule 18 names rule 23d's markers as its one exception, in the request's wording. |
