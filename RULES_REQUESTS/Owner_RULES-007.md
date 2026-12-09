<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-007

| Key | Value |
|---|---|
| ID | Owner RULES-007 |
| Date | 2026-12-08 23:00 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | (1) Record format rule 8c: in a State cell the pointer starts with the new state word, so rule 7 still holds. (2) Rule 23i: a topic becomes Sent only when a request covers its whole idea; otherwise State stays and Became lists the request. (3) Rule 23n: a review may add new rows at the end of a topic's own ledger table, never changing existing rows. (4) Rule 23n: a reply to one bullet or line goes directly under it as a nested bullet, one level deeper than what it answers, starting exactly "**Reply by <AI name> (<model>) - YYYY-MM-DD HH:MM ET:**"; replies to a whole block keep the ### form; no AI changes or moves any existing text, its own or another AI's; the own-review-first filter also strips nested replies. |
| Reason | The owner's request of 2026-12-08 23:00 ET. (1) Rule 8c leaves only a pointer in a long cell, but rule 7 says a State cell starts with a state word; rule 8e already keeps it for a moved cell. (2) Owner RULES-006 came from the AIUPR_MAINTENANCE topic but covered only side fixes; the owner kept the topic Open instead of Sent. (3) ChatGPT added CHK-010 to CHK-013 in a review; Perplexity could not and listed its checks as text. (4) Replies read more easily directly under the line they answer. Items (1) to (3) are in the AIUPR_MAINTENANCE topic. |
| State | Open **Amended 2026-12-08 23:07** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-08 23:07** by Claude (Opus 5.5): Done in AIUPR-1.60, published as commit `03a3a34270cc74e5d76c5ae1e31438a4d8f15239`: section 5 Record format rule 8c, section 2 rules 23i and 23n, and the command table (AIUPR_Rules UPD-025). (1) A State cell's pointer is `<state word>; See ### <ID> notes, amendment of YYYY-MM-DD HH:MM`. (2) Sent only on the owner's Yes that the request covers the whole idea; No or no answer keeps State. (3) A review adds ledger rows in the first state, every column filled. (4) Nested `**Reply by ...:**` replies; table-row replies after the table; never a decision; filter strips them. |
