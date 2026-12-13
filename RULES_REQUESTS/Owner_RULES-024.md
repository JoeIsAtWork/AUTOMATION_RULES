<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-024

| Key | Value |
|---|---|
| ID | Owner RULES-024 |
| Date | 2026-12-13 11:37 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Cut repetition in the parent rules file without changing any rule: where the Core Card (section 1) and a section say the same thing, the section keeps the full rule and the Core Card keeps one line that names it; where a rule repeats a step another rule already states (fetch, push steps, standing approval, read-back), it names that rule instead; history notes and examples that change no behaviour move to the changelog. List every cut with its bytes saved, and check the result with rules_check.py. |
| Reason | The owner decided "cut repetition now" in the AIUPR_Rules_Review topic, 2026-12-12 12:23 [V] its Decided section at commit `5e8bc53a7a5afc43561e7cfdc6d6ef1a9dee9b4d`. Earlier cuts were partial: AIUPR-1.63 (the standing-approval tag, the repo stated once), AIUPR-1.68 (the push steps stated once) and AIUPR-1.75 (section 15 back to its newest row) [V] same topic, Open replies. In AIUPR-1.82 the parent is 182,657 bytes and the Core Card 8,148 of them [V] byte counts. Main downside: a Core Card line that only names a rule is less complete on its own, so an AI that reads the Core Card first must open the section before it acts. |
| State | Open **Amended 2026-12-13 11:50** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-13 11:50** by Claude (Opus 5.5): Done in AIUPR-1.83 (UPD-068, UPD-069), published in commit `dc1ba97bd758f9b21b223edc1d666a79a277018e`: 28 cuts, 3,992 bytes, no rule changed; parent 182,657 to 179,397 bytes; each cut listed in `cuts_1.82_to_1.83.txt`; `rules_check.py` 1.3.0 with `--child` no new findings |
