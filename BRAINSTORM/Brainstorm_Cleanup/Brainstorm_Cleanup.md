<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Brainstorm_Cleanup

| Key | Value |
|---|---|
| Topic | Brainstorm_Cleanup |
| Created By | Claude (Opus 5.5) |
| State | Open |
| Started | 2026-12-10 15:15 |
| Last saved | 2026-12-10 15:27 |
| Rules at last save | AIUPR-1.69, SHA-256 41f63cf3ee4e3225272eb2b63264d1b831e7241b78d7f3d207d2c324a83cafae |
| Affects | AIUPR rules (section 2 rule 23: the topic file's sections (23b) and reviews (23n); section 2 rule 10: standing approvals for pushes), possibly a new shared script, a scheduled task |
| Became | none |

## Idea

A clean-up job for brainstorm topics that runs on its own, with no interaction from the owner (the owner, 2026-12-10 15:15). For each topic it:
- gathers the same idea from different AIs' reviews into one place, with a note of which AIs agree (for example "Perplexity 4, ChatGPT 3, Grok 1 agree: …"), and whether the owner has already answered it;
- checks for mistakes: something Decided that a later change, another idea or the current rules contradict.

Why, from Hardware_Tables on 2026-12-09 and 2026-12-10 [V] `BRAINSTORM/Hardware_Tables/Hardware_Tables.md` at commit `00d798d3c68a04cb9d4d7b95311540aed5a60802`:
- Four reviews made the same Status point in different words (Perplexity 4, ChatGPT 3, Grok 1, and the owner's answer).
- Claude's review finding 3 (R9 and RT2 merge) was later contradicted and needed a reply.
- A second chat saved the topic at 12:12 while this chat held an older loaded copy.

## Decided

- The summary is its own section in each topic file, below Open and above `## AI Reviews - Recommendations (not an owner decision)` (the owner, 2026-12-10 15:27). Heading name [A]: `## Reviews summary`.
- It groups the same idea from every AI's review, names the AIs that agree, and shows whether the owner has answered it, pointing to the Decided line that answers it.
- Nothing is copied into Decided. Decided holds only the owner's decisions; agreement among AIs is a recommendation (rule 23; Core Card rule 1) (the owner, 2026-12-10 15:27).
- It runs with no interaction from the owner (the owner, 2026-12-10 15:15).

## Open

1. **Conflicts in Decided: newest wins, or flag only?** The owner suggested using commit dates and keeping the most recent as the correct Decided. Claude's view: the newest is usually right, but wrong when the later save was an AI's mistake; so the job lists each conflict with both dates and who wrote each side, and the owner answers only those. Not yet decided.
2. **What it checks.** Suggested: a Decided line that contradicts a later History line, Open, another topic or the current rules; an Open item already answered in Decided; a topic saved by two chats from different loaded copies; a Became request that is already Done.
3. **Writing without asking.** Writing the summary into each topic file and pushing it with no interaction needs a standing approval in rule 10 (as Owner RULES-011 adds one for hardware lookups). Which files it may write: only the new section of each topic, and a History line? A report file as well?
4. **How it runs.** A scheduled task (which AI, how often), a shared script for the grouping and checks (AIUPR_Scripts), or both.
5. **How it tells "the same idea".** Grouping reviews by meaning is a judgement; a script can't do it alone. The AI groups, and the summary links each grouped finding to its review so the owner can check.

## Next step

Settle Open 1 to 5 with the owner, then make the rules request (sections, standing approval) and, if a script is used, the scripts request.

## References

None.

## History

- 2026-12-10 15:27 by Claude (Opus 5.5): Started from the talk in the Hardware_Tables chat, 2026-12-10 15:15 to 15:27.
