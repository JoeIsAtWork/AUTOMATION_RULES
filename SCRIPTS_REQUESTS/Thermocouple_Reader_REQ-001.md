<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# Thermocouple_Reader REQ-001

| Key | Value |
|---|---|
| ID | Thermocouple_Reader REQ-001 |
| Date | 2026-12-19 02:33 |
| From | Thermocouple_Reader |
| By | Claude (Opus 5.5) |
| Scripts | `hardware_add.py` (1.1.1, SCR-1.31); `record_core.py` (2.6.0, SCR-1.31), `split_maker_part` |
| Request | Two fixes to `hardware_add.py convert` and `write`. (1) ID order: convert gives each board its HI- ID before its own parts (boards HI-001 and HI-009, parts in between), but write inserts all board rows first and then the parts. New HI- rows must be written in ascending ID order, whatever order they were drafted in. (2) Maker split: convert cuts every old Maker / part number cell at its last space (`record_core.py` `split_maker_part`), a rule meant only for rows written under AIUPR-1.48 or 1.49. For a row older than AIUPR-1.48 (no code span, not in the 1.48 form), the whole old value should go to one column with the other none, or the form should ask; the header should say which. Acceptance: convert, form and write on the Thermocouple_Reader save-11 record (SHA-256 `92d25911a1e8a7d649bff00a523ebb5b9abea1b4779a3e77444d17ded397e6d1`) with its two board .fzz files write all rows with no format finding (after Contents is added), HI- rows in ID order, and no pre-1.48 maker cell cut mid-phrase; the same outputs as 1.1.1 on the existing test suite otherwise. |
| Reason | Converting Thermocouple_Reader on 2026-12-19: `write` stopped with `not written: record: the rows add a finding: ID order: HI-N comes after a row with a higher or equal number`, with the owner's answers and with all-none answers alike [V] run in the AI workspace. A copy with the check turned off (workspace only, discarded) wrote HI-001, HI-009, HI-002 to HI-008, HI-010 onward. The draft's form showed Part Brand Name / Part MFR Number "Hosyond (blue and" / "yellow)" (HW-004, old value "Hosyond (blue and yellow)"), "not" / "recorded" (HW-005, HW-008, HW-009, HW-013, old value "not recorded") and "Adafruit, product ID" / "6000" (HW-001). The same write also gave `size: ## Contents is missing`; that one is the project's to fix by adding Contents before the draft. |
| Project ref | R-051 |
| State | Open **Amended 2026-12-19 02:36** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-089 **Amended 2026-12-19 02:46** by Claude (Opus 5.5): Done: SCR-1.32, commit `b258c146e3e059e175a79bd6ac0358ff6a679755`; hardware_add.py 1.1.2 (ID order at write; only AIUPR-1.48 maker cells split); the acceptance run on the save-11 record is the project's |
| Answer | none |
