# AIPM Changes v25
Origin: Claude, skill v25, 2026-11-29
Parent: 1fdf846bd5c3c4c4bf6e8f75cf68f4a8c96bcbc9

Change 1: AIPM - DIR PATHS (section 14 step 2) — the Folders section is there only when the project has saved folders; an older Path, Added, By table stays as written, its rows count as Active unless marked removed, and new rows in it follow its columns (AIUPR-1.33 Record format rule 15); with rules older than AIUPR-1.33 a removal is marked "Removed <date> by <AI name> (<model>)".
          Applies to: all AIs
          IDs: Claude UPD-048
          Synced from: Perplexity v1.23 Change 1
          Commands: AIPM - DIR PATHS: <path>; AIPM - DIR PATHS REMOVE: <path>
          New text (section 14 step 2, replaces "Rows of an older `| Path | Added | By |` table count as Active unless amended "Removed" (AIUPR-1.33 Record format rule 15). With rules older than AIUPR-1.33, new rows use the old `| Path | Added | By |` form."): "The section is there only when the project has saved folders. An older `| Path | Added | By |` table stays as written: its rows count as Active unless marked removed, and new rows in it follow its columns (AIUPR-1.33 Record format rule 15). With rules older than AIUPR-1.33, new rows use the `| Path | Added | By |` table and a removal is marked "Removed <date> by <AI name> (<model>)"."
          Platform parts: the skill's own step numbers.

Change 2: AIPM - DIR PATHS (section 14 step 2) — the By column of a Folders row names both who asked and who wrote it, as the Request ledger does, and a removal in an older table has one fixed form.
          Applies to: all AIs
          IDs: Claude UPD-049
          Commands: AIPM - DIR PATHS: <path>; AIPM - DIR PATHS REMOVE: <path>
          New text (section 14 step 2, replaces "By is `Owner`."): "By is `Owner; <AI name> (<model>)` (the owner asked; the AI wrote the row, as in the Request ledger)."
          New text (section 14 step 2, added after "new rows in it follow its columns (AIUPR-1.33 Record format rule 15)."): "In an older table, a removal is an amendment to the row's By cell, in the rules' amendment form, starting "Removed"."
          Platform parts: the skill's own step numbers.
