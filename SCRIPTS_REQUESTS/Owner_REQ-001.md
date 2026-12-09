<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner REQ-001

| Key | Value |
|---|---|
| ID | Owner REQ-001 |
| Date | 2026-12-09 15:06 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Scripts | `rules_check.py` |
| Request | Two additions to `rules_check.py` for `AIUPR - RULES AUDIT`. (1) CHK-003 per section: when `--audit` gives a `RULES_AUDIT.md` that holds the audited SHA-256 and section sizes (Owner RULES-010), report each section's growth since that audit in bytes and percent, and name sections that are new or gone; the output also gives the current SHA-256 and every section's size in the exact form `RULES_AUDIT.md` stores, so the AI copies them into the new file word for word. An older `RULES_AUDIT.md` without section sizes gives the whole-file growth as today and says per-section growth isn't available. (2) CHK-011: a new argument for the record template `AIUPR_PROJECT_TEMPLATE.md`; check that its header keys and its `##` sections, in order, match those section 5 ("Record format") defines; report each key or section that is missing, extra or out of order. Without the argument, CHK-011 is reported as not run. |
| Reason | The owner's decisions of 2026-12-09 14:54 to 15:05 ET. CHK-003 asks for growth per section, but `rules_check.py` 1.0.0 compares only the whole file [V] lines 339 to 365 and 579 to 594; CHK-011 is to be Adopted (Owner RULES-010 item 3) and is a Script check, which only this script may run (rule 26d). Build after Owner RULES-010 is in the rules, so the `RULES_AUDIT.md` form and the template read are settled. Posted as an `Owner` request with no project open, by the owner's decision, ahead of RULES-010 item 4, since rule 21 has no such form yet. |
| Project ref | none (no project open; the owner's request of 2026-12-09 15:05 ET) |
| State | Open **Amended 2026-12-09 15:22** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-078 **Amended 2026-12-09 15:31** by Claude (Opus 5.5): Done: SCR-1.19, commit `3546652a00ee6d5516090706f804eb36be5729bd`; `rules_check.py` 1.1.0, per-section growth in CHK-003 and CHK-011 with `--template` |
| Answer | none |
