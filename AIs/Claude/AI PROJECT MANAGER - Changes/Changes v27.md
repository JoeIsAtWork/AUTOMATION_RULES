# AIPM Changes v27
Origin: Claude, skill v27, 2026-11-29
Parent: 3262a4584ce70a282f32c4416446444c2403917c

Change 1: Check the save and AIPM - PUSH (section 3; section 5 steps 1 and 5) — the save check failed even when the save worked, because the skill library stores SKILL.md without a final newline and the built copy had one. Now the AI reloads the saved skill fresh from disk (reading again while it still shows the old version), compares it with the built file line by line and ignores only a missing final newline; any other difference is "Save failed" and nothing is pushed. A push always uses the bytes reloaded from the saved skill, never the built copy, and the built copy is made without a final newline.
          Applies to: all AIs
          IDs: Claude UPD-115
          Commands: AIPM - PUSH
          New text (section 3, replaces the "Check the save" bullet): "**Check the save.** After the owner saves an update card for this skill, reload the saved skill fresh from disk (on Claude, the synced copy of its `SKILL.md`; it can lag a minute behind the save, so read it again while it still shows the old version) and compare it with the built file line by line. The library stores the file without a final newline, so a missing final newline is not a difference. Any other difference is reported as `Save failed: library has v<X>, built v<Y>`, and nothing is pushed until it is fixed. Only then report `Saved v<VER>`. A push always uses the bytes reloaded from the saved skill, never the built copy."
          Platform parts: where the saved skill is read from (on Claude, the synced `SKILL.md`); whether the platform's skill store drops the final newline.
