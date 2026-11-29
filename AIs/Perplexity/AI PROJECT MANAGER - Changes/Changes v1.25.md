# AIPM Changes v1.25
Origin: Perplexity, skill v1.25, 2026-11-29
Parent: a54f928d979ffe11ab14bb48a3ac8f3722960b37

Change 1: Folder paths forms and steps 4 to 6 — only Active rows of the Folders table count: a path already saved and Active is not added twice, the show form, the DIR PATHS reply and the save-to lines use Active paths only, and REMOVE marks the row Removed.
          Applies to: all AIs
          IDs: Perplexity UPD-090
          Synced from: Claude v24 Change 1
          Commands: AIPM - DIR PATHS, AIPM - DIR PATHS: <path>, AIPM - DIR PATHS REMOVE: <path>, every reply that delivers files
          New text: "A path already saved and Active (same text, case ignored) is not added twice."; "shows every Active saved path"; "`AIPM - DIR PATHS REMOVE: <path>` marks that path Removed (case ignored; step 2). A path that isn't saved and Active gets one line saying so, and nothing changes."; steps 4 to 6: "every Active saved path", "has Active saved folder paths", "has no Active saved folder paths".
          Platform parts: Perplexity's step numbers (Folder paths steps 4, 5 and 6).

Change 2: Folder paths step 2 — the Path cell keeps the path exactly as typed, in a code span, with back slashes (Record format rule 11's forward slashes don't fit a Save dialog), and the removal amendment names the command.
          Applies to: all AIs
          IDs: Perplexity UPD-091
          Synced from: Claude v24 Change 1
          Commands: AIPM - DIR PATHS: <path>, AIPM - DIR PATHS REMOVE: <path>
          New text: "Path in a code span exactly as typed (with back slashes: the rules' forward-slash form, Record format rule 11, doesn't fit a Save dialog)"; removal: "`**Amended YYYY-MM-DD HH:MM** by <AI name> (<model>): Removed: AIPM - DIR PATHS REMOVE by the owner`".
          Platform parts: none.

Change 3: Help — the Status line shows the skill's own version, read from the skill, never a fixed number.
          Applies to: all AIs
          IDs: Perplexity UPD-092
          Synced from: Claude v24 Change 1
          Commands: AIPM - HELP
          New text: "1. **Status:** this skill's version (from its `metadata.version`), rules in use (`<file name>` or `GitHub <commit>`), version, time, SHA-256 first 12 characters…, and the mode (budget or full)."
          Platform parts: Claude shows it in the help page header; Perplexity in the Status line.

Change 4: Folder paths step 2 — By names who asked and who wrote the row; in an older Path, Added, By table a removal is an amendment to the By cell.
          Applies to: all AIs
          IDs: Perplexity UPD-093
          Synced from: Claude v25 Change 2
          Commands: AIPM - DIR PATHS: <path>, AIPM - DIR PATHS REMOVE: <path>
          New text: "By as `Owner; <AI name> (<model>)` (the owner asked; the AI wrote the row, as in the Request ledger)"; "In an older table, a removal is an amendment to the row's By cell, in the rules' amendment form, starting \"Removed\"."
          Platform parts: none.
