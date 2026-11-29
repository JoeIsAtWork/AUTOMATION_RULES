# AIPM Changes v1.22
Origin: Perplexity, skill v1.22, 2026-11-29
Parent: 55e5ae70e70a3e44d4e6a1c0a431525359db826a

Change 1: Perplexity Computer adapter — Arduino compile downloads: every download a check needs is asked as one Yes/No card naming the exact sources, in either mode; Yes covers that check only, No reports it Blocked. Replaces the old budget-mode-only question.
          Applies to: all AIs
          IDs: Perplexity UPD-058
          Synced from: Claude v18 Change 1
          Commands: AIUPR - TEST, AIUPR - RESUME, AIUPR - BUILD (any compile or test check)
          New text: "**Arduino compile downloads.** In an Arduino project, when a check (compile, tests) needs anything downloaded (arduino-cli, the board core, libraries), ask it as one Yes/No card naming the exact sources, before any download, in either mode. Yes covers those downloads for that check only; No reports the check as Blocked."
          Platform parts: Yes/No shown as a clickable question card.

Change 2: Perplexity Computer adapter — Checkpoint downloads: AIUPR - CHECKPOINT also delivers PROJECT_<Project>.md and Handoff_<Project>.md as two separate downloads, byte-identical to the copies in the .zip.
          Applies to: all AIs
          IDs: Perplexity UPD-059
          Synced from: Claude v19 Change 1
          Commands: AIUPR - CHECKPOINT
          New text: "**Checkpoint downloads.** When a checkpoint .zip is delivered (`AIUPR - CHECKPOINT`), also deliver `PROJECT_<Project>.md` and `Handoff_<Project>.md` as two separate downloads, byte-identical to the copies inside the .zip, and say so. The .zip stays the file to attach in a new chat."
          Platform parts: Downloads are shared files in the conversation.

Change 3: Step 2 action table, help, new Folder paths section — New action AIPM - DIR PATHS keeps the user's save-to folder paths for the open project in a ## Folders table of PROJECT_<Project>.md and shows them back; never reads or writes those folders.
          Applies to: all AIs
          IDs: Perplexity UPD-060
          Synced from: Claude v20 Change 1
          Commands: AIPM - DIR PATHS, AIPM - DIR PATHS: <path>, AIPM - DIR PATHS REMOVE: <path>, AIPM - HELP, AIPM - CMDS
          New text: Folder paths section intro, Forms and steps 1-4 and 8 as in Claude v20 Change 1 (section 14), word for word. CMDS.txt line: "AIPM - DIR PATHS - Saves, lists or removes save-to folder paths for the open project (AIPM - DIR PATHS: <path>, AIPM - DIR PATHS REMOVE: <path>); each download shows the saved folder matching the file's path"
          Platform parts: Copy box is a fenced code block; Perplexity keeps the section as "Folder paths" in its skill.

Change 4: Perplexity Computer adapter — Downloads only: every file is delivered as an attached download only, with nothing else around it in the file part except the save-to lines or the no-folders hint.
          Applies to: all AIs
          IDs: Perplexity UPD-061
          Synced from: Claude v20 Change 2
          Commands: every reply that delivers files
          New text: "**Downloads only.** Every file is delivered as an attached download only, never as a link, preview or pasted copy, with only the title and short description the platform requires (no other caption). The reply's file part holds only the downloads, then either the save-to lines and their path boxes when the project has saved folders, or the no-folders hint (Folder paths step 6) when it has none; nothing else goes around them."
          Platform parts: Perplexity's file sharing always shows a title and short description, so those stay; Claude uses SendUserFile with display attach and no caption.

Change 5: Folder paths step 6 — No-folders hint when a project is open and has no saved folders.
          Applies to: all AIs
          IDs: Perplexity UPD-062
          Synced from: Claude v21 Change 1
          Commands: every reply that delivers files; AIPM - DIR PATHS: <path>
          New text: "**No folders saved.** When a project is open (step 1) and it has no saved folder paths, every reply that delivers files ends its file part, once, with the line `No save-to folders saved for this project. To add one, send:` and one copy box holding only `AIPM - DIR PATHS: <path>`. With no project open, no hint is shown. The box is a next-command box (AIUPR section 9 rule 11), not a choice."
          Platform parts: Copy box is a fenced code block.

Change 6: Folder paths step 7 — A reply that delivers no file shows no save-to line and no no-folders hint.
          Applies to: all AIs
          IDs: Perplexity UPD-063
          Synced from: Claude v22 Change 1
          Commands: every reply
          New text: "**No file, no save-to line.** A reply that delivers no file shows no save-to line and no no-folders hint, even right after a reply that did."
          Platform parts: none.

Change 7: Folder paths step 5 — Save-to folder chosen per file from its folder inside the project (longest matching saved path wins; top-level files and .zip files go to the project root; unmatched folders built from the root; one line per folder).
          Applies to: all AIs
          IDs: Perplexity UPD-064
          Synced from: Claude v23 Change 1
          Commands: every reply that delivers files; AIPM - DIR PATHS: <path>
          New text: Folder paths step 5 and its sub-steps 1-4, word for word as in Claude v23 Change 1 ("Save-to folders on every download"); help: "Every time I give you files, the saved folder that matches each file's path in the project is shown in a copy box, ready to paste into the Save dialog."
          Platform parts: none.
