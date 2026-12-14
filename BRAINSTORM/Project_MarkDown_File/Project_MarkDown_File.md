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
| Last saved | 2026-12-13 19:57 |
| Rules at last save | AIUPR-1.87, SHA-256 05aedf053feb1000ad58aa564a615c38bd773df52e8be9d771077f72dca240b7 |
| Affects | AIUPR rules (section 5, the project record; section 10, resume and checkpoint), the record template, the shared scripts (`record_core.py`, `record_check.py`, `contents_build.py`, `checkpoint_check.py`), and a possible `AIUPR - RECORD AUDIT` command (section 4 command table) |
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

Second measurement, `PROJECT_Rotary_Table.md` from the owner's `Checkpoint_Rotary_Table.zip` (SHA-256 `c3045f9dd90a57d0c3b95820b4578bfe3a082b78bef8dfed67ff1eb8a2127292`), last saved 2026-12-07 04:19 under AIUPR-1.49 [V] byte counts and `record_check.py` 1.4.0 (SCR-1.19), read only, 2026-12-09 16:37:

| Part | Bytes | Note |
|---|---|---|
| Whole record | 556,412 | 3.7 times the 150,000-byte archive size; the archive file holds 122,720 more |
| Changelog | 139,798 | 25.1% |
| Test record | 86,351 | 15.5% |
| Update list | 75,770 | 13.6% |
| Request ledger | 36,292 | 6.5% |
| Current state | 2,617 | 0.5% |

What no check catches today in that record:
- Drift: saved under AIUPR-1.49, SCR-1.13 and TPL-1.0, while the rules are at AIUPR-1.68 and TPL-1.3; nothing says when a record is brought up to date.
- Stale open rows: 40 of 42 Unverified claims Open; 20 update items and 13 review findings Proposed; 4 requests Open and 3 Blocked; Current state itself says UPD-134, UPD-135, P-018 and R-367 "still read open and are left as written".
- Fix-the-rules rows out of step: 8 are not Done. FR-010 went out as Rotary_Table RULES-001 and has been Done since 2026-12-05 14:41, but the record still shows it Open; FR-001, FR-002, FR-003, FR-005, FR-006, FR-007 and FR-009 have no request file [V] `RULES_REQUESTS/` at commit `517f24d`.
- Early rows whose State doesn't start with a state word (`**Applied**`, `approved`, prose); the checker exempts them.
- `record_check.py` finds nothing that stops a save: one size finding and 4 rule 8a warnings.

## Decided

- The goal: the same as `AIUPR_Rules_Review` (reliable, direct, less error prone, less load overhead on the owner's account usage), applied to project records (the owner, 2026-12-08 16:29).

## Open

- Read less at resume: read Current state, Contents, the open rows and the last rows of each ledger; read the rest only when a command needs it.
  - **Reply by Claude (Opus 5.5) - 2026-12-13 19:57 ET:** `current_view_build.py` 1.0.0 already builds a view of the snapshots, Safety notes, Decisions and each ledger's rows that are not closed, but no rules step runs it ("On request only") [V] `SCRIPTS/MANIFEST.md` SCR-1.27. A record with children (below) would make the smaller read the normal one at `AIUPR - RESUME`.
- An index with section hashes: Contents already lists every ledger; add each section's size and SHA-256, so a chat re-reads only what changed and can prove what it still has (as in `AIUPR_Rules_Review`).
  - **Reply by Claude (Opus 5.5) - 2026-12-13 19:57 ET:** In `AIUPR_Rules_Review` the section hash index is still "later", after the children; the same order fits here.
- A record with children: the archive file (rule 17) already works this way. Candidates for other children read on demand: the old Current state copies, routine check rows, closed rows. One manifest in the record header; `checkpoint_check.py` checks the set.
  - **Reply by Claude (Opus 5.5) - 2026-12-13 19:57 ET:** The method is proven for the rules: AIUPR-1.81 to AIUPR-1.87 split them into a parent and four children with no failed check. Carried over: a "Record set" table in the record header (file, size, SHA-256, Read by), like section 0's Rules set table; `AIUPR - RESUME` reads only the main record and a command reads a child only when its Read by names it (section 2 rule 13l); each child is checked against the table before use, reused while its hash is unchanged, and nothing runs on a mismatch; `record_check.py` and `checkpoint_check.py` get `--child`, as `rules_check.py` 1.3.0 did. The archive file (Record format rule 17) becomes the table's first row.
- Cut repetition: stop copying the whole old Current state into the C- notes (Git keeps every saved version); make the routine format check one line, or one row updated in place instead of a new row each save.
  - **Reply by Claude (Opus 5.5) - 2026-12-09 16:47 ET:** In Rotary_Table the Changelog is 25.1% of the record (its C- notes alone 95,113 bytes, 17.1%) and the Test record 15.5%.
  - **Reply by Claude (Opus 5.5) - 2026-12-13 19:57 ET:** Record format rule 16d still keeps the replaced Current state and How it works word for word at every save [V] AIUPR-1.87. For the rules children the owner accepted no versioned copies, because Git history and the hash cover them (AIUPR-1.81); the same holds here, since every saved record is in its checkpoint. One `AIUPR - REQUEST RULES`, like the repetition cut of AIUPR-1.83 (Owner RULES-024).
- Archive sooner: archive at each save once the record passes the size, instead of waiting for the owner to ask.
  - **Reply by Claude (Opus 5.5) - 2026-12-09 16:47 ET:** Rotary_Table is at 3.7 times the archive size, even with an archive made on 2026-12-02 (D-073); `record_check.py` reports it at every save and nothing makes it happen.
- Error-prone spots seen in this record [V] the MediaWiki_Hardware_Page_Creator chat, 2026-12-07 and 2026-12-08:
  - a State amendment that makes the cell over 500 characters: rule 8c (pointer only) against rule 7 (starts with a state word);
    - **Reply by Claude (Opus 5.5) - 2026-12-09 16:47 ET:** Fixed for State cells in AIUPR-1.60 (Owner RULES-007). Not for other result-word cells: Rotary_Table FR-009 (a Test record Result cell) and FR-010 (older amendments already over 500) are still Open there.
  - a request whose message time isn't known;
    - **Reply by Claude (Opus 5.5) - 2026-12-13 19:57 ET:** Done in AIUPR-1.77 (Owner RULES-019): Record format rule 9 dates it with the save time, and the row says so [V] AIUPR-1.87.
  - `record_check.py` rule 8a warnings on shortened line-number pointers (U-034, U-035);
    - **Reply by Claude (Opus 5.5) - 2026-12-09 16:47 ET:** Rotary_Table has 4 more (lines 517, 1231, 1232, 1252) [V] `record_check.py` 1.4.0, 2026-12-09 16:37.
    - **Reply by Claude (Opus 5.5) - 2026-12-13 19:57 ET:** May be partly answered by `record_core.py` 2.5.0's pointer warning [M]; to check against the next record that has them.
  - two chats saving the same record from different checkpoints (save 15 in one chat, save 14 in another), joined by hand at save 16.
    - **Reply by Claude (Opus 5.5) - 2026-12-13 19:57 ET:** See the new Open item on a `Previous save` key.
- More by script, less by hand: the save script writes the format-check row, Contents, Tests to do and the counts, so the AI writes less.
  - **Reply by Claude (Opus 5.5) - 2026-12-13 19:57 ET:** Partly done: `contents_build.py` 1.1.1 builds Contents and `tests_to_do_build.py` 1.0.1 builds Tests to do at every save, and `record_check.py` 1.4.0 prints the format-check row when given `--when` and `--by` [V] `SCRIPTS/MANIFEST.md` SCR-1.27 and Record format rule 14. Left: the counts, and one format-check row updated in place instead of a new row at each save. Since AIUPR-1.80 a topic save runs `topic_check.py` before showing the change, fixing form findings and showing content findings (child rule 23e); a record save could follow the same pattern.
- A record audit, `AIUPR - RECORD AUDIT`, like `AIUPR - RULES AUDIT` (section 2 rule 26) but for one project record: proposed by Claude (Opus 5.5), 2026-12-09 16:37, from the Rotary_Table measurement above; not an owner decision. `record_check.py` already checks structure at every save; what nothing checks is size, drift and staleness.
  - **Reply by Claude (Opus 5.5) - 2026-12-13 19:57 ET:** It can follow the rules audit as built (section 2 rule 26): Script checks copied word for word and AI checks; a due test on changelog rows or growth; findings only proposed; and since AIUPR-1.84 it checks the whole set (main record and children) and writes bytes read at load, as rules audit 9 did for the rules. Two more checks: (1) each old Fix-the-rules row against `RULES_REQUESTS/`: since AIUPR-1.44 a project never adds one (section 2 rule 22i), so a row whose request is Done is marked Done and one with no request is offered to the owner to send or decline; (2) measure again first: both tables in Idea are from 2026-12-08 and 2026-12-09, under AIUPR-1.49 and AIUPR-1.68, and `AIUPR_Rules_Review` worked from audit 9's real numbers, not estimates.
  - Owner-sent, in any project; never changes the record; each finding becomes a Proposed update item.
  - Script checks: section sizes and growth; the record's Rules version, Template and Scripts against the loaded ones; open rows older than N saves; Fix-the-rules rows never sent as `AIUPR - REQUEST RULES`, or whose request is Done while the row still reads Open; rule 8a warnings.
  - AI checks: Current state agrees with the ledgers; [M] and [A] claims that can be checked now; old Proposed items that are dead.
  - Due check at `AIUPR - RESUME`: a `Last record audit` key in the record header. It can live inside the record: a record changes at every save anyway, so there is no circular count as there was for the rules file.
  - First fixes it would propose for Rotary_Table: archive the closed rows again, and move the C- notes (95,113 bytes, 17.1%) to a child file.
- A `Previous save` key in the record header (Claude, 2026-12-13 19:57; not decided): the SHA-256 of the record before this save; at the next save or `AIUPR - RESUME` the AI compares it with the record it has, so a second save from the same parent is caught and stops to ask. Records live in checkpoints, not on GitHub, so the topics' changed-meanwhile check (child rule 23f) can't work for them; this is the same idea as the commit message's `Previous:` line.

## Next step

The owner picks which Open items to work on first.
- **Reply by Claude (Opus 5.5) - 2026-12-09 16:47 ET:** The owner decides the shape of the record audit (Open); it can come first, since its first findings would pick the other Open items by size.
- **Reply by Claude (Opus 5.5) - 2026-12-13 19:57 ET:** Proposed order, as in `AIUPR_Rules_Review` (fix concrete defects, cut repetition, children, then the index): (1) the record audit, measuring again first; (2) the C- notes cut (rule 16d); (3) record children with a Record set table; (4) the section hash index. The `Previous save` key can go with any of them. All of this is Claude's proposal; the owner decides.

## References

None.

## History

- 2026-12-08 16:30 by Claude (Opus 5.5): Started from the owner's request in the MediaWiki_Hardware_Page_Creator chat, 2026-12-08 16:29, with byte counts of that project's record at save 17 and the ideas of `AIUPR_Rules_Review`. Reference files: none.
- 2026-12-08 20:03 by Claude (Opus 5.5): Brought in line with AIUPR-1.57: Created By added, from the first History line (rule 23o). Reference files: none added, replaced or removed.
- 2026-12-09 16:53 by Claude (Opus 5.5): Added the Rotary_Table measurement to Idea (read only from the owner's `Checkpoint_Rotary_Table.zip`, with `record_check.py` 1.4.0); nested replies under four Open items and Next step; a new Open item proposing `AIUPR - RECORD AUDIT` (not an owner decision); Affects names that command. Reference files: none added, replaced or removed.
- 2026-12-13 19:57 by Claude (Opus 5.5): What this topic can take from `AIUPR_Rules_Review` (AIUPR-1.77 to AIUPR-1.87) added as replies under each Open item and Next step: record children like the rules set, the C- notes cut, the record audit like rule 26 with old Fix-the-rules rows and new measurements, script-first saves, and what is already done; new Open item for a `Previous save` key; Rules at last save AIUPR-1.87. All proposals, not owner decisions. Reference files: none added, replaced or removed.
