<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# ShopMath_-_Android RULES-001

| Key | Value |
|---|---|
| ID | ShopMath_-_Android RULES-001 |
| Date | 2027-01-02 13:54 |
| From | ShopMath_-_Android |
| By | Claude (Anthropic) |
| Topic | Rules |
| Request | (1) New command `AIUPR - DLED`: the owner sends it after downloading a checkpoint. The reply is only this block, in a code box, with no check line and no other text, so the owner can compare it at a glance with the Windows Properties box: line 1 `DOWNLOADED: Checkpoint_ShopMath_-_Android.zip`; line 2 `Size:       7.23 MB (7,585,540 bytes)`; line 3 `Modified:   Saturday, January 2, 2027, 1:38:59 PM`. The labels, their order, the spaces after them and the number and date forms never change. It uses the .zip made by the last `AIUPR - CHECKPOINT` in this chat, or else the newest checkpoint .zip attached in this chat; with neither, one line says so. The time is the time the AI made the .zip, read from the file itself, in the owner’s time zone (America/New_York), with seconds. For a .zip the owner attached, whose own time is only the upload time, it is the `Made` time of the handoff inside it, without seconds. The three lines are copied from the output of the shared script `dled_note.py` (ShopMath_-_Android REQ-001); where it isn’t loaded, the AI fills in the same layout by hand. It changes no file, and nothing is written to the project record. Add its row to the command list (Does not authorize: any change). (2) `AIUPR - CHECKPOINT`: after the files are sent, the reply ends with `AIUPR - DLED`, as the very last thing in the post: a card or button that sends it where the app has one, otherwise a copy box holding only `AIUPR - DLED`. This is an exception to section 9, Files rule 4, which puts next-command boxes above the files. In an app that shows every file card after the text, it is the last thing in the text. |
| Reason | The owner notes each checkpoint download in the chat and compares it with the Windows Properties box (the owner, 2027-01-02). The layout is the one the owner approved in the chat, and every AI should show it the same way. The Size must match exactly. The Modified time in Windows can be a few minutes later: the owner’s box showed 1:41:56 PM for a .zip made at 1:38:59 PM. |
| State | Open **Amended 2027-01-02 14:40** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2027-01-02 14:40** by Claude (Opus 5.5): Done in AIUPR-1.91 (UPD-079), published in commit `60ca8e33e247148cee3af7bae33460cbc948b7bf`: new command `AIUPR - DLED` (section 4 row; section 10, Download note) replies with only the three-line box in the requested layout, copied from `dled_note.py` where loaded; its Size follows the Windows form (1,024-byte units, three significant digits, cut off); an attached .zip uses the handoff's `Made` time without seconds; section 10 Checkpoint .zip rule 8 ends every checkpoint reply with `AIUPR - DLED`; section 9 Replies rule 2 and Files rule 4 name the two exceptions (no check line; the one item after the file group). |
