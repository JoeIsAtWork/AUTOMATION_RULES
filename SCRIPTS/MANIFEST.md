| Key | Value |
|---|---|
| Manifest version | SCR-1.6 |
| Date | 2026-12-04 15:42 |
| Made by | Claude (Opus 5.5) |
| Rules versions | AIUPR-1.39 and later |
| Python | 3.11 |

| Script | Version | Size | SHA-256 | Runs at | Reads | Writes | Does |
|---|---|---|---|---|---|---|---|
| `record_core.py` | 2.1.0 | 135122 | `d253c883ddc4719fb2234f759ab602845f5b12df0e0a77ec861b69c951edd9d8` | Imported by `record_check.py`, `contents_build.py` and `checkpoint_check.py`; never run on its own | The files the script that imports it reads | none | Shared parser and the format checks of Record format rule 14, used by the three scripts below; no display code (md-Project_Reader REQ-001); keeps the private names md-Project Reader uses (md-Project_Reader REQ-002); Record format rule 8a warnings and 8c checks for AIUPR-1.41 (Rotary_Table REQ-001) |
| `record_check.py` | 1.2.0 | 14876 | `3651f9dabece1401f2a04524cf79defde032730e59e57376389621c148e557f2` | `AIUPR - SAVE`, `AIUPR - CHECKPOINT` and `AIUPR - SAVE AIUPR` (with a project open), before the save; `AIUPR - RESUME` step 4 | `PROJECT_<Project>.md` and its archive (`PROJECT_<Project>_ARCHIVE.md` beside it, or `--archive`); the files listed in Current versions, beside the record | none | Record check of Record format rule 14 (a to i), with rule 15's exceptions; one Test record row when `--when` and `--by` are given; `--summary` for short output, `--lines` and `--ids` to report only given rows; one warning line per amendment that may not hold its cell's complete value (rule 8a; Rotary_Table REQ-001) |
| `contents_build.py` | 1.1.1 | 14519 | `6a4a10e59d7cd95d9476727806bbee1807feabfba48cdae1d9043a5ea3ca19fa` | Every `AIUPR - SAVE`, `AIUPR - CHECKPOINT` and `AIUPR - SAVE AIUPR` of a record that needs Contents (Record format rule 18) | `PROJECT_<Project>.md` and its archive | One new file named by `--out`, holding only the `## Contents` table | Builds the Contents table: one row per `##` section and one for the archive |
| `checkpoint_check.py` | 1.1.0 | 12926 | `df86aa0a51b7e3d2b525ef569ff5ece967cd95595bb96a9b9a6f2c54da8eef63` | `AIUPR - CHECKPOINT`, after packing (section 10, checkpoint .zip rule 4); `AIUPR - RESUME` step 3 | A checkpoint .zip (read in memory, never unpacked) or its unpacked folder | none | Checks every file against the handoff's file table (size, SHA-256, missing, extra, twice), the handoff's own row, the .zip's one folder, and that no rules file is inside; `--summary` lists only the files that don't match |
