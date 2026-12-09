<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-006

| Key | Value |
|---|---|
| ID | Owner RULES-006 |
| Date | 2026-12-08 22:21 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | (1) Section 2 rule 10 says "Rules 13, 14, 16, 19a, 20, 21 and 22 are the only standing exceptions", but rules 23e, 23g and 24a also claim standing approval. Add rules 23 and 24 to that list (or narrow it to 23e, 23g and 24a), and check that every rule claiming standing approval is in the list. (2) The AIUPR-1.58 header says `Date: December 5, 2026`, but its section 15 row says 2026-12-09. Make the header Date and the changelog date agree, written in the owner's time zone (America/New_York). |
| Reason | (1) An AI following rule 10 asks before brainstorm reads and pushes and before reading `DATA/`; one following rules 23 and 24 does not [V] AIUPR-1.58 lines 71, 178, 180, 197. (2) The publish commit `d277c18` is 2026-12-09 02:36 UTC, which is 2026-12-08 21:36 ET, so the changelog date looks like UTC [V] AIUPR-1.58 lines 4 and 970; `git log`. Found in the AIUPR_MAINTENANCE topic (Claude review 2026-12-08 22:09 ET; (1) also Perplexity review 2026-12-08 21:50 ET). |
| State | Open |
| Answer | none |
