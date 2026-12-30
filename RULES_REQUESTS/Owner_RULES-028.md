<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# Owner RULES-028

| Key | Value |
|---|---|
| ID | Owner RULES-028 |
| Date | 2026-12-29 22:43 |
| From | Owner |
| By | ChatGPT (GPT-6.2) |
| Topic | Rules |
| Request | Resolve the conflict between AIPM - SYNC and the requirement that AIPM skill modifications occur only in the AIUPR_Rules project. Allow each AI to complete its approved skill synchronization in its own chat, without requiring the AIUPR_Rules project checkpoint, while maintaining the required approval, logging and GitHub verification procedures. |
| Reason | AIUPR-1.88 restricts skill changes to the AIUPR_Rules project, but the AIPM skill provides for building approved sync changes. The three approved ChatGPT updates remain blocked by this conflict. |
| State | Open **Amended 2026-12-29 22:57** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-29 22:57** by Claude (Opus 5.5): Done in AIUPR-1.89 (UPD-077), published in commit `1a420ed6bb621213a6e33626c7dcc53a63a161e5`: Core Card rule 23 and section 2 rules 22, 22a and 22b let an AI build and push changes to its own AI PROJECT MANAGER skill in any project's chat when every change comes from an `AIPM - SYNC` the owner approved there; maintenance child rule 16f gives the build and push steps (approval, changes file, sync record, read-back at the new commit), with no checkpoint in the AIUPR_Rules project; section 2 rule 22g has `AIUPR - CHECK REQUESTS` in the AIUPR_Rules project report `Skill pushes:` so its record still logs them. Other skill changes stay in the AIUPR_Rules project. |
