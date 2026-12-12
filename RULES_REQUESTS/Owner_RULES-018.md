<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-018

| Key | Value |
|---|---|
| ID | Owner RULES-018 |
| Date | 2026-12-12 16:18 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | When a reply names a rule (for example "section 2 rule 13k"), it writes that name as a Markdown link to the section's heading in the loaded rules file on GitHub (https://github.com/JoeIsAtWork/AUTOMATION_RULES/blob/<loaded commit>/UNIVERSAL_AI_PROJECT_RULES/UNIVERSAL_AI_PROJECT_RULES_UAPR.md#<section heading anchor>), followed by the one sentence of the rule it applies, word for word, in bold and in quotation marks. Rules loaded from an attached file get the quote but no link. |
| Reason | The owner's request of 2026-12-12 15:45 to 16:15 ET: a rule named in plain text is hard to find. GitHub gives each `##` heading an anchor (for example `#2-authority-and-security`) but none to a numbered rule, so the link reaches the section and the bold quote is what the owner searches for on that page. Only a format change: no line counting. Section 2 alone is about 63 KB in AIUPR-1.76 [V] byte count. Kept one sentence long so replies stay short. |
| State | Open **Amended 2026-12-12 16:37** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-12 16:37** by Claude (Opus 5.5): Done in AIUPR-1.77, published as commit `fd13f33b1744449238d4af2aa24f19f88d2ae783` (AIUPR_Rules UPD-058): new section 9 Replies rule 13. The first time a reply names a rule, it links the nearest heading (`###` where there is one) at the loaded commit and quotes the rule's sentence in bold; an attached file gets the quote only; never in the check line or in files (the owner's approval). |
