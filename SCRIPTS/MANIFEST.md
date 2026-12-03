| Key | Value |
|---|---|
| Manifest version | SCR-1.1 |
| Date | 2026-12-03 15:21 |
| Made by | Claude (Opus 5.5) |
| Rules versions | AIUPR-1.39 and later |
| Python | 3.8 |

| Script | Version | Size | SHA-256 | Runs at | Reads | Writes | Does |
|---|---|---|---|---|---|---|---|
| `record_core.py` | 1.0.0 | 146650 | `d8879a475dfdb3e890876f7c437c01533796ff16661293cdd9e02825076befd8` | Imported by `record_check.py`, `contents_build.py` and `checkpoint_check.py`; never run on its own | The files the script that imports it reads | none | Shared parser and the format checks of Record format rule 14, used by the three scripts below |
| `record_check.py` | 1.0.1 | 8538 | `b74953add73b30362bda8319b4a8d099c0f8717c11ae8a97f65af42c38b44e6c` | `AIUPR - SAVE`, `AIUPR - CHECKPOINT` and `AIUPR - SAVE AIUPR` (with a project open), before the save; `AIUPR - RESUME` step 4 | `PROJECT_<Project>.md` and its archive (`PROJECT_<Project>_ARCHIVE.md` beside it, or `--archive`); the files listed in Current versions, beside the record | none | Record check of Record format rule 14 (a to i), with rule 15's exceptions; one Test record row when `--when` and `--by` are given |
| `contents_build.py` | 1.1.1 | 14519 | `6a4a10e59d7cd95d9476727806bbee1807feabfba48cdae1d9043a5ea3ca19fa` | Every `AIUPR - SAVE`, `AIUPR - CHECKPOINT` and `AIUPR - SAVE AIUPR` of a record that needs Contents (Record format rule 18) | `PROJECT_<Project>.md` and its archive | One new file named by `--out`, holding only the `## Contents` table | Builds the Contents table: one row per `##` section and one for the archive |
| `checkpoint_check.py` | 1.0.1 | 12278 | `a94ddca90dd69713ece34b93cebe05cb48164b48016df5bb26b6d9920741be83` | `AIUPR - CHECKPOINT`, after packing (section 10, checkpoint .zip rule 4); `AIUPR - RESUME` step 3 | A checkpoint .zip (read in memory, never unpacked) or its unpacked folder | none | Checks every file against the handoff's file table (size, SHA-256, missing, extra, twice), the handoff's own row, the .zip's one folder, and that no rules file is inside |
