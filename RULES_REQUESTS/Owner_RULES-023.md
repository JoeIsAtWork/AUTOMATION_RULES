<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-023

| Key | Value |
|---|---|
| ID | Owner RULES-023 |
| Date | 2026-12-13 10:37 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | In the brainstorm child, section 2 rule 23n "Own review first": an AI that can run scripts makes its first reading with `topic_check.py --filter` (where it is loaded, section 2 rule 20) instead of a filter of its own, so every AI reads the same text; an AI that can't run scripts removes the same parts by hand and says so in one line. |
| Reason | Rule 23n says only that an AI with tools removes other AIs' parts "for example with a filter command" [V] `AIUPR_CHILD_BRAINSTORM.md` of AIUPR-1.81, rule 23n, so each AI may write its own filter and leave out different text. `topic_check.py` 1.0.0 has a `--filter` mode for this reading (SCR-1.22, Owner REQ-004) [V] `SCRIPTS/MANIFEST.md` at commit `5418cf73bf6ae96e4517ef77883557d415bbd85d`. Recorded as an Open item in the AIUPR_Rules_Review topic at that commit. Rule 23n was made by Owner RULES-005. |
| State | Open **Amended 2026-12-13 10:46** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-13 10:46** by Claude (Opus 5.5): Done in AIUPR-1.82 (UPD-067), published in commit `f988defb5a96c352031d2227b672d4de5bc12c19`: child `AIUPR_CHILD_BRAINSTORM.md` rule 23n, first reading with `topic_check.py --filter --out` into a new, empty working folder, the script's filter line copied word for word, by hand only when scripts or the filter can't run, said in one line |
