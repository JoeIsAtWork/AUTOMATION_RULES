<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-010

| Key | Value |
|---|---|
| ID | Owner RULES-010 |
| Date | 2026-12-09 15:06 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | (1) Section 2 rule 26e: `RULES_AUDIT.md` also keeps the audited rules file's full SHA-256, so it shows which exact bytes were audited. (2) Rule 26e: it also keeps each section's size in bytes at that audit (the top part and each `##` section, as `rules_check.py` measures them for CHK-003), so CHK-003 can report growth per section, not only for the whole file. (3) In the AIUPR_Rules project's Check ledger, CHK-011 becomes Adopted, narrowed to: the record template `AIUPR_PROJECT_TEMPLATE.md` matches section 5's record header keys and `##` sections; rule 26 lets the audit read the template from the same commit as the rules, without asking, named in rule 10's list. (4) Section 2 rule 21: add an `Owner` form for a scripts request made with no project open, as rule 22d has for rules requests: file `Owner_REQ-<NNN>.md`, ID `Owner REQ-<NNN>`, Project ref `none`, and no Request ledger row. |
| Reason | The owner's decisions of 2026-12-09 14:54 to 15:05 ET, after comparing the AIUPR_MAINTENANCE topic with rule 26 in AIUPR-1.64. (1) ChatGPT's review of that topic (2026-12-08 22:02 ET) asked for the hash; it was never decided, so `RULES_AUDIT.md` holds only version, date and size [V] `RULES_AUDIT.md` at commit `d576c47`. (2) CHK-003 reads "each section's size and SHA-256, and its growth since the last audit", but `rules_check.py` 1.0.0 compares only the whole file, because no per-section baseline is kept [V] `rules_check.py` lines 339 to 365 and 579 to 594. (3) CHK-011 was narrowed by the owner on 2026-12-08 23:37 but never adopted; the template can drift from section 5 as the rules change. Today only `AIUPR - NEW PROJECT` reads the template (rule 19a). (4) Rule 21 names a request after its project and puts it in that project's Request ledger (21b, 21e); with no project open there is no form. The script half of (2) and (3) is Owner REQ-001 in `SCRIPTS_REQUESTS/`. |
| State | Open **Amended 2026-12-09 15:17** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-09 15:17** by Claude (Opus 5.5): Done in AIUPR-1.65, published as commit `655d5bb29a9f25c71fc00bed794938b06f39331a`: section 2 rules 26e, 26d, 21b and 21e, rule 10's list and Core Card rule 17 (AIUPR_Rules UPD-035 to UPD-037). (1) and (2) `RULES_AUDIT.md` gets the key `Rules SHA-256` and a `| Section | Bytes |` table from `rules_check.py`, or a not-available line until it can. (3) The audit reads the template from the rules commit without asking; CHK-011 is Adopted in the Check ledger. (4) The `Owner` form for scripts requests. |
