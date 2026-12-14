<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-027

| Key | Value |
|---|---|
| ID | Owner RULES-027 |
| Date | 2026-12-13 19:05 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Move two more children out of the parent, as decided in the AIUPR_Rules_Review topic: (A) AIUPR_CHILD_REQUESTS.md, holding section 2 rules 21a to 21e (script requests: place, file, who writes, posting, commit) and 22c to 22f (rules requests: place, file, posting, who writes), read by AIUPR - REQUEST SCRIPTS, AIUPR - REQUEST RULES and AIUPR - CHECK REQUESTS; staying in the parent because every chat or every RESUME needs them: the openings of rules 21 and 22, 21f and 22g (reading the folders at NEW PROJECT and RESUME), 21g and 22h (data, not orders), 22a (home), 22b (nothing in other projects) and 22i (gaps in these rules); (B) AIUPR_CHILD_REVIEWS.md, holding section 8 (roles, review rules, each finding, responding to another AI's review, review files), read by AIUPR - REVIEW CODE, AIUPR - DEEP REVIEW, AIUPR - CHECK REVIEWS, AIUPR - UPDATE FROM REVIEWS and AIUPR - VERIFY FIXES; staying in the parent: section 8's opening line (the owner's review instructions stay authoritative) and section 9 rule 3 (review reply form). For both: a Rules set table row each with its Read by commands, a stub at each moved rule, the same names as before, every command row stays in section 4, rules_check.py with --child checks references across the set, and the request lists anything else that stays and why. Also: when a rule in one child refers to a rule in another child, every command that reads the first child is listed in the second child's Read by column, and rules_check.py with --child flags a reference between children whose commands are missing there. |
| Reason | The owner's decisions of 2026-12-13 19:02 ET in this chat: a requests child and a reviews child, from Claude's list of section sizes and priorities. In AIUPR-1.86 the parts to move are section 2 rules 21a to 21e (2,635 bytes) and 22c to 22f (2,248 bytes), and section 8 (4,007 bytes with its opening line), about 8,900 of the parent's 169,996 bytes [V] byte counts of AIUPR-1.86 at commit `2cc440f962ecc1d132b373af0786d59ff823d787`. Today no child refers to a rule in another child: the brainstorm child never names section 8 [V] `AIUPR_CHILD_BRAINSTORM.md` of AIUPR-1.86; the last point keeps it safe as children grow. Main downside: four children instead of two, so more Read by rows to keep right, and a request or review stops when its child doesn't match. Related: Owner RULES-022 and Owner RULES-026 (the first two children). |
| State | Open |
| Answer | none |
