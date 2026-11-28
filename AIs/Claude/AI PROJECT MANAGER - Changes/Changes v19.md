# AIPM Changes v19
Origin: Claude, skill v19, 2026-11-28
Parent: 7103e4d21ae6ef854b4b553ce1c2a097acadd347

Change 1: Applying the rules — when a checkpoint .zip is delivered (AIUPR - CHECKPOINT), PROJECT_<Project>.md and Handoff_<Project>.md are also delivered as two separate downloads, byte-identical to the copies inside the .zip, so the owner can read them without unzipping; the .zip stays the file to attach in a new chat.
          Applies to: all AIs
          Commands: AIUPR - CHECKPOINT
          New text: "**Checkpoint downloads.** When a checkpoint .zip is delivered (`AIUPR - CHECKPOINT`), also deliver `PROJECT_<Project>.md` and `Handoff_<Project>.md` as two separate downloads, byte-identical to the copies inside the .zip, and say so. The .zip stays the file to attach in a new chat."
          Platform parts: how downloads are shown (Claude: download cards; other AIs: their own file delivery).
