# AIPM Changes v24
Origin: Claude, skill v24, 2026-11-29
Parent: 1dab26c220dcb786626a8ef74b57d4b50b682ff3

Change 1: AIPM - DIR PATHS and the save-to lines (sections 14 and 3), help page (section 4) — the saved folders follow the AIUPR-1.33 Folders table (Record format rule 13), so every AI and the md-Project Reader read them the same way; and the help page header shows the skill's own version instead of a fixed number that had gone stale.
          Applies to: all AIs
          IDs: Claude UPD-046, Claude UPD-047
          Commands: AIPM - DIR PATHS; AIPM - DIR PATHS: <path>; AIPM - DIR PATHS REMOVE: <path>; AIUPR - RESUME; every reply that delivers files; AIPM - help
          New text (section 14 step 2, replaces the old step): "2. **Where they are kept.** In `PROJECT_<Project>.md`, in the `## Folders` section the rules define (AIUPR-1.33 section 5, Record format rule 13), just after "Brief and project rules", as a table `| ID | Date | Path | State | By |`. ID is the next `DIR-NNN`, Date is `YYYY-MM-DD HH:MM` read from a clock, Path is the path in a code span exactly as typed (with back slashes; the rules' forward-slash form doesn't fit a Save dialog, rules gap FR-001), State is `Active`, By is `Owner`. A change is used at once in this chat and written to the record at the next `AIUPR - SAVE` or `AIUPR - CHECKPOINT` (AIUPR section 5: the record is updated then, not after every message); the reply says "Recorded at the next AIUPR - SAVE." A removal is an amendment to that row's State cell in the rules' form: `**Amended YYYY-MM-DD HH:MM** by <AI name> (<model>): Removed: AIPM - DIR PATHS REMOVE by the owner` (history is never rewritten). Rows of an older `| Path | Added | By |` table count as Active unless amended "Removed" (AIUPR-1.33 Record format rule 15). With rules older than AIUPR-1.33, new rows use the old `| Path | Added | By |` form."
          New text (section 14 step 6): "(rows whose current State is Active; rows of an older `| Path | Added | By |` table count as Active unless amended "Removed")"
          New text (section 14 step 5 and the forms): "every Active saved path"; "A path already saved and Active (same text, case ignored) is not added twice."; REMOVE "marks that path Removed (case ignored; step 2). A path that isn't saved and Active gets one line saying so, and nothing changes."
          New text (section 3): "has Active saved folder paths (section 14)"; "it has no Active saved folder paths"
          New text (help page header): "**AI PROJECT MANAGER — help** (skill [the version on this skill's "Skill version:" line])"
          Platform parts: the skill's own section numbers; the help page header is in each AI's own help text.
