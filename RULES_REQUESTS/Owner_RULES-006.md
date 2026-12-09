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
| State | Open **Amended 2026-12-08 22:30** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-08 22:30** by Claude (Opus 5.5): Done in AIUPR-1.59, published as commit `f69699bd36729ab6084add15c2c74f3eb7d6bf48`: section 2 rule 10, How to use rule 3, the header and section 15 (AIUPR_Rules UPD-024). Rule 10 now lists rules 13, 14, 16, 19a, 20, 21, 22, 23e, 23g and 24a, and a rule that gives standing approval is named there. The header Date and the new version's changelog row carry the same date, the adoption date in ET; a draft adopted on a later ET day is rebuilt first. The UTC-dated rows of 1.51, 1.52, 1.53, 1.57 and 1.58 stay as written and are noted in the 1.59 row. |
