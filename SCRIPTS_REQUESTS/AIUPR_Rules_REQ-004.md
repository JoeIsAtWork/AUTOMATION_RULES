<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# AIUPR_Rules REQ-004

| Key | Value |
|---|---|
| ID | AIUPR_Rules REQ-004 |
| Date | 2026-12-09 00:08 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Scripts | `MANIFEST.md` (all scripts) |
| Request | Raise the lowest Python version in `SCRIPTS/MANIFEST.md` from 3.11 to 3.12 (the Python key, section 2 rule 20d), and test new script releases on Python 3.12 and later only, no longer on 3.11. No script needs to change for this; scripts may use 3.12 features from then on. |
| Reason | The owner's oldest Python is 3.12.3, and testing every scripts release on 3.11 as well makes each update take longer for a version nobody runs. The manifest says Python 3.11 at SCR-1.17 (commit `6c3e920ce1720636459683e5b5c5fbad317b5b6d`). |
| Project ref | R-059 |
| State | Open **Amended 2026-12-09 00:10** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-077 **Amended 2026-12-09 00:14** by Claude (Opus 5.5): Done: SCR-1.18, commit `37f766bef983093593bb242b823d43e4908cc546`; manifest Python 3.12, tests on 3.12 and 3.13 (run_tests.py 1.11.0) |
| Answer | none |
