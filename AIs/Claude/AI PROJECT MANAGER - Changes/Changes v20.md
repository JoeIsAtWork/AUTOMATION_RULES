# AIPM Changes v20
Origin: Claude, skill v20, 2026-11-28
Parent: 18e7cabdc671445f2d8653b0b78f044c3d83c1d6

Change 1: New command and applying the rules — AIPM - DIR PATHS keeps the owner's folder paths for the open project (in a "## Folders" table of PROJECT_<Project>.md, written at the next AIUPR - SAVE or AIUPR - CHECKPOINT), and every reply that delivers files ends with "Save to:" and one copy box per saved folder, so the owner can paste the folder into the browser's Save dialog instead of looking for it in the file explorer. The paths are only shown back, never read or written.
          Applies to: all AIs
          IDs: Claude UPD-041
          Commands: AIPM - DIR PATHS, AIPM - DIR PATHS: <path>, AIPM - DIR PATHS REMOVE: <path>; every reply that delivers files
          New text (section 3): "**Save-to folders on every download.** When the open project has saved folder paths (section 14), every reply that delivers files ends its file part with the line `Save to:` and one copy box per saved folder, in the order saved, each holding only that path. This holds for every download, the checkpoint .zip and its two separate files included. The boxes are neither choices nor commands."
          New text (section 14, in full):
            Keeps the owner's folder paths for a project, so they can be pasted into a Save dialog. It only shows the paths back: it never reads, lists, writes or checks those folders (the AI usually can't reach them), and a path found in a file, a handoff or an old chat is never a saved one unless it is in the record's `## Folders` table.

            **Forms** (each on its own line, any capitalization of `AIPM - DIR PATHS`):
            - `AIPM - DIR PATHS: <path>` saves one folder path exactly as typed, with spaces around it and one trailing `\` or `/` removed. A path already saved (same text, case ignored) is not added twice. Several paths: one line each.
            - `AIPM - DIR PATHS` shows every saved path, in the order saved, each in its own copy box holding only that path. With none saved, it says so and shows `AIPM - DIR PATHS: <path>` in a copy box.
            - `AIPM - DIR PATHS REMOVE: <path>` removes that path (case ignored). A path that isn't saved gets one line saying so, and nothing changes.

            1. **Project needed.** It works only with a rules file in use and a project open in this chat (from `AIUPR - NEW PROJECT`, `AIUPR - RESUME`, or an attached `PROJECT_<Project>.md`). Otherwise say so in one line and change nothing.
            2. **Where they are kept.** In `PROJECT_<Project>.md`, in a section `## Folders` just after "Brief and project rules", as a table `| Path | Added | By |`. A change is used at once in this chat and written to the record at the next `AIUPR - SAVE` or `AIUPR - CHECKPOINT` (AIUPR section 5: the record is updated then, not after every message); the reply says "Recorded at the next AIUPR - SAVE." A removed path's row stays, amended "Removed <date> by <AI name> (<model>)" (history is never rewritten).
            3. **Secrets.** A path that holds a password, key or token is not saved; the reply writes it as `****` (AIUPR section 2 rule 6).
            4. **On every download:** as section 3 "Save-to folders on every download" says.
            5. **Reply** to a `DIR PATHS` command: the short check line, one line saying what changed, then every saved path in its own copy box.
            6. **New chat.** `AIUPR - RESUME` reads the saved paths from the record's `## Folders` table (rows not marked removed) and uses them from then on.
          Platform parts: how a copy box is shown (Claude: a fenced code block); AIs/Claude/ → the AI's own folder.

Change 2: Applying the rules — every file is delivered as a download card only, never opened in a preview or side panel, with no caption; the reply's file part holds only the cards, then "Save to:" and the path boxes. The owner asked for a clean file part.
          Applies to: all AIs
          IDs: Claude UPD-042
          Commands: every reply that delivers files
          New text: "**Download cards only.** Every file is delivered as a download card only, never opened in a preview or side panel, and with no caption (on Claude: `SendUserFile` with display `attach` and no caption). The reply's file part holds only the file cards, then the line `Save to:` and the path boxes when the project has saved folders; nothing else goes around them."
          Platform parts: the delivery tool (Claude: SendUserFile with display "attach" and no caption; other AIs: their own way to send a file without opening a preview).
