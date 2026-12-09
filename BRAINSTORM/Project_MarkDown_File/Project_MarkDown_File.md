<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Project_MarkDown_File

| Key | Value |
|---|---|
| Topic | Project_MarkDown_File |
| Created By | Claude (Opus 5.5) |
| State | Open |
| Started | 2026-12-08 16:29 |
| Last saved | 2026-12-08 20:03 |
| Affects | AIUPR rules (section 5, the project record; section 10, resume and checkpoint), the record template, the shared scripts (`record_core.py`, `record_check.py`, `contents_build.py`, `checkpoint_check.py`) |
| Became | none |

## Idea

Apply the ideas of the `AIUPR_Rules_Review` topic to project records (`PROJECT_<Project>.md`): make them cheaper to read at resume, more direct, and less error prone for AIs to keep. A resume reads the whole record, so its size is paid again in every new chat.

Why, measured on `PROJECT_MediaWiki_Hardware_Page_Creator.md` at save 17 (171,703 bytes) [V] byte counts, 2026-12-08 16:29:

| Part | Bytes | Note |
|---|---|---|
| Changelog | 32,556 | 26,480 of it is the C- notes: a full copy of the old Current state kept at every save (about 15% of the record) |
| Update list | 30,540 | almost all rows Verified, Superseded or Rejected |
| Request ledger | 28,018 | almost all rows Done |
| Test record | 25,767 | 17 routine format-check rows, 7,998 bytes, nearly the same text each save |
| Unverified claims | 16,209 | open and closed claims together |
| Decisions | 14,662 | all needed, but read in full every resume |
| Current state | 1,309 | the part a resume most needs |

The record has been over the 150,000-byte archive size (Record format rule 17) since save 15, and archiving hasn't been done yet.

## Decided

- The goal: the same as `AIUPR_Rules_Review` (reliable, direct, less error prone, less load overhead on the owner's account usage), applied to project records (the owner, 2026-12-08 16:29).

## Open

- Read less at resume: read Current state, Contents, the open rows and the last rows of each ledger; read the rest only when a command needs it.
- An index with section hashes: Contents already lists every ledger; add each section's size and SHA-256, so a chat re-reads only what changed and can prove what it still has (as in `AIUPR_Rules_Review`).
- A record with children: the archive file (rule 17) already works this way. Candidates for other children read on demand: the old Current state copies, routine check rows, closed rows. One manifest in the record header; `checkpoint_check.py` checks the set.
- Cut repetition: stop copying the whole old Current state into the C- notes (Git keeps every saved version); make the routine format check one line, or one row updated in place instead of a new row each save.
- Archive sooner: archive at each save once the record passes the size, instead of waiting for the owner to ask.
- Error-prone spots seen in this record [V] the MediaWiki_Hardware_Page_Creator chat, 2026-12-07 and 2026-12-08:
  - a State amendment that makes the cell over 500 characters: rule 8c (pointer only) against rule 7 (starts with a state word);
  - a request whose message time isn't known;
  - `record_check.py` rule 8a warnings on shortened line-number pointers (U-034, U-035);
  - two chats saving the same record from different checkpoints (save 15 in one chat, save 14 in another), joined by hand at save 16.
- More by script, less by hand: the save script writes the format-check row, Contents, Tests to do and the counts, so the AI writes less.

## Next step

The owner picks which Open items to work on first.

## References

None.

## History

- 2026-12-08 16:30 by Claude (Opus 5.5): Started from the owner's request in the MediaWiki_Hardware_Page_Creator chat, 2026-12-08 16:29, with byte counts of that project's record at save 17 and the ideas of `AIUPR_Rules_Review`. Reference files: none.
- 2026-12-08 20:03 by Claude (Opus 5.5): Brought in line with AIUPR-1.57: Created By added, from the first History line (rule 23o). Reference files: none added, replaced or removed.
