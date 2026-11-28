# AIPM Changes v21
Origin: Claude, skill v21, 2026-11-28
Parent: df8b2cc546f715489c63c8c6ed53203ba49ef5a9

Change 1: Applying the rules — when a project is open and has no saved folder paths, every reply that delivers files ends its file part, once, with a one-line hint and a copy box to add a folder, so the owner knows the Save-to folders exist. With no project open, no hint is shown. "Download cards only" now allows the hint in the file part.
          Applies to: all AIs
          IDs: Claude UPD-043
          Commands: every reply that delivers files; AIPM - DIR PATHS: <path>
          New text (section 3, new bullet after "Save-to folders on every download"): "**No folders saved.** When a project is open (section 14 step 1) and it has no saved folder paths, every reply that delivers files ends its file part, once, with the line `No save-to folders saved for this project. To add one, send:` and one copy box holding only `AIPM - DIR PATHS: <path>`. With no project open, no hint is shown. The box is a next-command box (AIUPR section 9 rule 11), not a choice."
          New text (section 3, "Download cards only", last sentence): "The reply's file part holds only the file cards, then either the line `Save to:` and the path boxes when the project has saved folders, or the no-folders hint (above) when it has none; nothing else goes around them."
          Platform parts: how a copy box is shown (Claude: a fenced code block).
