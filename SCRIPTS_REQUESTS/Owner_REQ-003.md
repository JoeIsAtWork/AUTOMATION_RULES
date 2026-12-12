<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner REQ-003

| Key | Value |
|---|---|
| ID | Owner REQ-003 |
| Date | 2026-12-12 16:20 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Scripts | `record_core.py`, `record_check.py` |
| Request | record_core.py / record_check.py: no Record format rule 8a warning when the new value is only a pointer (for example "See line 120" or "See ### <ID> notes"), even when it is much shorter than the value it replaces; PARTIAL_SHORTER is marked "[A] … not measured" in record_core.py. |
| Reason | `record_core.py` 2.4.0 (SCR-1.20) warns when a new value is under `PARTIAL_SHORTER = 0.5` of the old one's length, skipping only State, Status and Result columns [V] its `_partial_reason` and `PARTIAL_SKIP_COLUMNS`. A line-number pointer is rightly shorter, so it gets a false warning (seen as U-034 and U-035 in the MediaWiki_Hardware_Page_Creator record; listed in the AIUPR_Rules_Review topic). The 4 rule 8a warnings `record_check.py` 1.4.0 gave on `PROJECT_Rotary_Table.md` on 2026-12-09 were not checked for this cause. |
| Project ref | none (no project open; the owner's request of 2026-12-12 16:20 ET) |
| State | Open **Amended 2026-12-12 16:43** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-080, with a clearer warning: an amendment starting `See ###` stays skipped; an amendment that is only a line pointer (`See line N`) gets its own rule 8a warning, that it is a pointer and not the complete value **Amended 2026-12-12 16:54** by Claude (Opus 5.5): Done: SCR-1.21, commit `4dcb94647dc1387792d457b7030113dabfd363c5`; `record_core.py` 2.5.0, line pointer warning; `record_check.py` unchanged at 1.4.0 |
| Answer | none |
