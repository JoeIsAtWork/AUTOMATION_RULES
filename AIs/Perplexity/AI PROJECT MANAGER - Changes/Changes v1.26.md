# AIPM Changes v1.26
Origin: Perplexity, skill v1.26, 2026-11-29
Parent: 8885f698e816f3ff46aacacd55e7ac502d0e9356

Change 1: Step 2 action table, Help item 7, Folder paths section and Perplexity Computer adapter — save-to folders, download questions and checkpoint downloads now live in the rules (AIUPR-1.34 and AIUPR-1.35), so the skill no longer repeats them. AIPM - DIR PATHS and the Folder paths section are removed (the rules' AIUPR - SAVE TO DIR commands and the Folders `For` column replace them); the description and command list drop DIR PATHS; the adapter drops the Checkpoint downloads and Arduino compile downloads bullets, and Downloads only points to AIUPR section 9 Files rule 4.
          Applies to: all AIs
          IDs: Perplexity UPD-103
          Synced from: Claude v26 Change 1
          Commands: AIPM - DIR PATHS; AIPM - DIR PATHS: <path>; AIPM - DIR PATHS REMOVE: <path> (removed)
          New text (adapter, replaces the "Downloads only" bullet): "**Downloads only** (Perplexity Computer's way of following AIUPR section 9 Files rule 4): share each file as an attached download, with only the title and short description the platform requires and no other caption. Save-to lines (Files rule 10), download questions (section 2 rule 12) and checkpoint downloads (section 10, checkpoint rule 6) follow the rules in use."
          New text (help item 7, replaces "Folder paths"): "7. **Save-to folders:** save-to folders are set with `AIUPR - SAVE TO DIR` (AIUPR section 4); the skill no longer keeps its own."
          Platform parts: Perplexity shares files as attached downloads with the title and short description the platform requires; the skill's own section names and numbers.
