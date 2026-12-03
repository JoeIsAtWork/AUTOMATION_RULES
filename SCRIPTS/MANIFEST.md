| Key | Value |
|---|---|
| Manifest version | SCR-1.0 |
| Date | 2026-12-03 14:52 |
| Made by | Claude (Opus 5.5) |
| Rules versions | AIUPR-1.39 and later |
| Python | 3.8 |

| Script | Version | Size | SHA-256 | Runs at | Reads | Writes | Does |
|---|---|---|---|---|---|---|---|
| `record_core.py` | 1.0.0 | 146650 | `d8879a475dfdb3e890876f7c437c01533796ff16661293cdd9e02825076befd8` | Imported by `record_check.py`, `contents_build.py` and `checkpoint_check.py`; never run on its own | The files the script that imports it reads | none | Shared parser and the format checks of Record format rule 14, used by the three scripts below |
| `record_check.py` | 1.0.0 | 8106 | `86c514bc7e0e8ccc49454bb70f395de3a5a91bfd5cf8ce6616c96d911aba6b51` | `AIUPR - SAVE`, `AIUPR - CHECKPOINT` and `AIUPR - SAVE AIUPR` (with a project open), before the save; `AIUPR - RESUME` step 4 | `PROJECT_<Project>.md` and its archive (`PROJECT_<Project>_ARCHIVE.md` beside it, or `--archive`); the files listed in Current versions, beside the record | none | Record check of Record format rule 14 (a to i), with rule 15's exceptions; one Test record row when `--when` and `--by` are given |
| `contents_build.py` | 1.1.0 | 13995 | `6a7144e124cc5ead7463e5c6d2181d0dcd0d5ad46ab9020e69f4f5baab61e02d` | Every `AIUPR - SAVE`, `AIUPR - CHECKPOINT` and `AIUPR - SAVE AIUPR` of a record that needs Contents (Record format rule 18) | `PROJECT_<Project>.md` and its archive | One new file named by `--out`, holding only the `## Contents` table | Builds the Contents table: one row per `##` section and one for the archive |
| `checkpoint_check.py` | 1.0.0 | 11846 | `e0725237dee8f190314f52c1ed568cbe033619d271c1d1f8ba3cc1a083c51586` | `AIUPR - CHECKPOINT`, after packing (section 10, checkpoint .zip rule 4); `AIUPR - RESUME` step 3 | A checkpoint .zip (read in memory, never unpacked) or its unpacked folder | none | Checks every file against the handoff's file table (size, SHA-256, missing, extra, twice), the handoff's own row, the .zip's one folder, and that no rules file is inside |
