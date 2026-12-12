<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-019

| Key | Value |
|---|---|
| ID | Owner RULES-019 |
| Date | 2026-12-12 16:19 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | (1) Section 2 rule 7: add reading the clock (date and time) to what an AI may run, as Record format rule 9 already requires; section 7 "Shared scripts" rule 6: a script may use the clock only where a rule says it sets the time (as Record format rule 4i says for hardware_add.py). (2) A request whose message time isn't known uses the save time and says so in the row. (3) No command runs from plain text: a plain sentence that stands for commands ("save to both") gets the exact commands the AI thinks the owner means, in a copy box, and the AI waits for the owner to send them. (4) Rule 22b: anything that would change these rules, the template or a skill is rules talk. |
| Reason | From the AIUPR_Rules_Review topic (its Idea and the other AIs' reviews), checked against AIUPR-1.76 [V] GitHub `43ef1ec`. (1) Record format rule 9 takes times "from a clock command", but section 2 rule 7's list doesn't name it; section 7 rule 6 says scripts never use the clock, while rule 4i says `hardware_add.py` sets Date from "its own clock". (2) No rule covers it; AIs used the save time and said so. (3) Section 4 rule 16 covers only commands on their own lines. (4) Rule 22b leaves the line between rules talk and project talk to each AI. |
| State | Open **Amended 2026-12-12 16:37** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-12 16:37** by Claude (Opus 5.5): Done in AIUPR-1.77, published as commit `fd13f33b1744449238d4af2aa24f19f88d2ae783` (AIUPR_Rules UPD-059): (1) section 2 rule 7 and section 7 "Shared scripts" rule 6; (2) section 5 Record format rule 9; (3) new section 4 rule 17, with section 4 rule 9's ID requests kept as the one exception (the owner's approval); (4) section 2 rule 22b. |
