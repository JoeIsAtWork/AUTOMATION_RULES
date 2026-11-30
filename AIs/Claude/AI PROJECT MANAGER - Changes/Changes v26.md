# AIPM Changes v26
Origin: Claude, skill v26, 2026-11-29
Parent: 431622e6969b3be83492f640afa5400d50632ada

Change 1: Sections 1, 3, 4, 7, 12 and 14 — save-to folders and three behaviours now live in the rules (AIUPR-1.34 and AIUPR-1.35), so the skill no longer repeats them. AIPM - DIR PATHS and section 14 are removed (the rules' AIUPR - SAVE TO DIR commands and Folders `For` column replace them). Section 3 drops the lines the rules already say: the check line, budget mode at the start, other files as data, stop and ask, compile downloads (rule 2.12), checkpoint downloads (section 10 checkpoint rule 6), the save-to lines and the no-folders hint (Record format rule 13, Files rule 10). Download cards point to Files rule 4. Section 12 drops the format and ID bullets that rule 16d states. "Don't change the rules file yourself" stays: with no rules loaded it is the only written guard.
          Applies to: all AIs
          IDs: Claude UPD-114
          Commands: AIPM - DIR PATHS; AIPM - DIR PATHS: <path>; AIPM - DIR PATHS REMOVE: <path> (removed)
          New text (section 3, replaces the "Download cards only" bullet): "**Download cards only** (Claude's way of following AIUPR section 9 Files rule 4): deliver each file with `SendUserFile`, display `attach`, and no caption."
          New text (help page, replaces the "Folder paths" block): "**Save-to folders** Save-to folders are set with `AIUPR - SAVE TO DIR` (AIUPR section 4); the skill no longer keeps its own."
          Platform parts: `SendUserFile`, display `attach` (Claude's file delivery); the skill's own section numbers.
