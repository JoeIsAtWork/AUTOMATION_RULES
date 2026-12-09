<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-005

| Key | Value |
|---|---|
| ID | Owner RULES-005 |
| Date | 2026-12-08 21:27 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Change AIUPR - BRAINSTORM REVIEW (section 2 rule 23n) so each review is fresh and independent. (1) The review always reads the topic file and its refs/ fresh from main at review time, as LOAD does, even when the topic is already loaded; never from memory, an earlier load or a summary. (2) It first reads the topic without other AIs' reviews and comments: it skips the AI Reviews section and every "### <AI name> (<model>) - ... ET" addition or reply in other sections, and writes its own review from that reading only. (3) Only after its own review is written does it read the skipped parts and reply to other AIs; it never changes its own review afterwards, a changed view goes in a reply. (4) If the other reviews were already shown in this chat, it says its review can't be independent and asks Yes (review anyway, heading adds "(not independent)") or No (stop; review in a new chat). (5) Rename the "## AI Reviews" section to "## AI Reviews - Recommendations (not an owner decision)" in rules 23b and 23n; a topic with the old heading gets the new one at its next save or review, and that History line says so. (6) Update the BRAINSTORM REVIEW row in the section 4 command table to match. |
| Reason | The owner's request of 2026-12-08 21:27 ET, in the AIUPR - BRAINSTORM project chat: a reviewing AI must review the topic as it is on main, not from memory, and must not be influenced by other AIs' reviews before writing its own; the heading should say reviews are recommendations, not owner decisions. Only BRAINSTORM/AIUPR_Rules_Review uses the old heading today [V] GitHub main 061a43d. |
| State | Open **Amended 2026-12-08 21:36** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-08 21:36** by Claude (Opus 5.5): Done in AIUPR-1.58, published as commit `d277c1864216ecbcbc94503db850a1c4c5ddfe4d`: section 2 rules 23b and 23n and the command table (AIUPR_Rules UPD-023). A review names unsaved changes and asks Save, Drop or Stop; reads the topic and refs/ fresh from `main`; writes its own review from a first reading without other AIs' parts (removed by a filter where the AI has tools) and only then reads and replies to them, never changing its own review; asks Yes/No and marks "(not independent)" when those parts were already shown. The section is now "## AI Reviews - Recommendations (not an owner decision)"; old headings are renamed at the next save or review. |
