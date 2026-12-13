<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-026

| Key | Value |
|---|---|
| ID | Owner RULES-026 |
| Date | 2026-12-13 12:48 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Move a second child out of the parent, AIUPR_CHILD_MAINTENANCE.md, holding section 2 rules 14 (publishing), 16 (skill push), 25 (CLEAN REPO) and 26 (rules audit) and section 7 "Shared scripts", used almost only by the AIUPR_Rules and AIUPR_Scripts chats: (1) the Rules set table gets a column naming the commands and work that read each child; (2) section 2 rule 13l becomes general: a command or work the table names for a child first loads and checks that child, failing closed, with the same reuse and no-GitHub rules as the brainstorm child; (3) the parent keeps a stub at each moved rule naming the child, and every command row stays in section 4; (4) the rules a child holds keep their names (for example "section 2 rule 26e"), and rules_check.py with --child checks references across the set; (5) anything every chat needs stays in the parent, for example the upload check (section 2 rule 14h) and the due check at LOAD RULES (section 2 rule 26f), and the request lists what stays and why. |
| Reason | The owner's decision of 2026-12-13 12:48 ET: the maintenance rules are the next child, after the brainstorm child (Owner RULES-022, AIUPR-1.81) worked through four topic saves and two rules versions with no failed check. In AIUPR-1.85 these parts are 17,054 of the parent's 179,062 bytes: section 2 rules 14, 16, 25 and 26 together 15,164, section 7 "Shared scripts" 1,890 [V] byte counts of AIUPR-1.85 at commit `2a8e8bc3a2baf4449994b027ef83f7fb05c38c05`. Rule 13l names only the brainstorm child today [V] same commit. Main downside: rules that run in the AIUPR_Rules chat (publishing, audit) then need the child loaded, so a missing or mismatched child stops `AIUPR - SAVE AIUPR` and `AIUPR - RULES AUDIT` until it is fixed. Related: the AIUPR_Rules_Review topic (records the decision at its next save). |
| State | Open **Amended 2026-12-13 12:58** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-13 12:58** by Claude (Opus 5.5): Done in AIUPR-1.86 (UPD-073), published in commit `0e659879a2951c301cb96a39c36af1c6bd1aabee`: new child `AIUPR_CHILD_MAINTENANCE.md` holds section 2 rules 14a to 14g, 16, 25b to 25f, and 26b to 26e and 26h, word for word under the same names, with a stub at each in the parent; the Rules set table has a last column Read by; rule 13l is general. Kept in the parent: the opening of rules 14, 25 and 26, rules 14h, 25a, 26a, 26f and 26g, every section 4 command row, and section 7 "Shared scripts" (every project's `AIUPR - SAVE` and `AIUPR - RESUME` run scripts under it; the owner approved this change to the request). The AI PROJECT MANAGER skill part was offered to the owner as a rules request text |
