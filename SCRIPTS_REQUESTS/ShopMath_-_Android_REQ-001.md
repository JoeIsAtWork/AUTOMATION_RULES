<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# ShopMath_-_Android REQ-001

| Key | Value |
|---|---|
| ID | ShopMath_-_Android REQ-001 |
| Date | 2027-01-02 13:54 |
| From | ShopMath_-_Android |
| By | Claude (Anthropic) |
| Scripts | `dled_note.py` (new) and its `SCRIPTS/MANIFEST.md` row |
| Request | A new read-only script that prints the download note for a checkpoint .zip, for the new command `AIUPR - DLED` (ShopMath_-_Android RULES-001), so every AI shows the same text. Input: the path of the .zip, and `--attached` for a .zip the owner uploaded. Output: the JSON result, then exactly 3 lines: line 1 `DOWNLOADED: Checkpoint_ShopMath_-_Android.zip`; line 2 `Size:       7.23 MB (7,585,540 bytes)`; line 3 `Modified:   Saturday, January 2, 2027, 1:38:59 PM`. Name: the file name without an upload prefix. Size: 1,024-based, 3 digits, cut off and not rounded, then the exact bytes with commas; under 1,024 bytes it is `394 bytes (394 bytes)`. The time is the time the AI made the .zip, read from the file itself, in the owner’s time zone (America/New_York), with seconds. For a .zip the owner attached, whose own time is only the upload time, it is the `Made` time of the handoff inside it, without seconds. English day and month names whatever the computer’s language; no leading zero on the day or hour. A file that is not a checkpoint (not exactly one handoff inside) exits with 2. Writes: none. Acceptance tests: the .zip of 7,585,540 bytes made 2027-01-02 13:38:59 ET gives the 3 lines above, character for character; 7,589,888 bytes gives `7.23 MB`; 428,533 bytes gives `418 KB`; 00:05:09 gives `12:05:09 AM` and 12:00:00 gives `12:00:00 PM`. A tested draft, `dled_note.py` 0.1.0, is with the owner, who can attach it. |
| Reason | The owner compares the note with the Windows Properties box by eye, so the layout must be the same from every AI (the owner, 2027-01-02). Cut off, not rounded: the owner’s box shows 7,589,888 bytes as 7.23 MB; rounded it would be 7.24 [V] the owner’s screenshot, 2027-01-02. [M] From 1,000 units up Windows shows the next unit, for example 0.97 MB. |
| Project ref | R-169 |
| State | Open **Amended 2027-01-02 13:58** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-090 **Amended 2027-01-02 14:05** by Claude (Opus 5.5): Done: SCR-1.33, commit `fe2095e9a75d4f1d60b53bc07d21c7ffd8c1a2bf`; new dled_note.py 1.0.0, Runs at on request only until the rules add AIUPR - DLED; the 1,000 to 1,023 unit rule is tagged [A] |
| Answer | none |
