<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-012

| Key | Value |
|---|---|
| ID | Owner RULES-012 |
| Date | 2026-12-10 15:03 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Brainstorm topics: no AI ever deletes or changes text in a topic file; a deletion or change is shown with strike-through and a marker. Draft wording: (1) Section 2 rule 23d, replace "Every other section holds the topic as it stands now and is rewritten freely, except by a review, which only adds (rule n)." with: "No AI ever deletes or changes text in a topic file, in any section, its own text included (Owner RULES-012). To delete text, the AI strikes it through (`~~text~~`) and writes `(Deleted By: <AI name> <YYYY-MM-DD HH:MM>)` right after it. To change text, the AI strikes the old text through, writes the new text after it, and writes `(Edited By: <AI name> <YYYY-MM-DD HH:MM>)` at the end of that sentence, or on the line under it when that fits better (for example in a table cell or a long bullet). `<AI name>` is the short name of rule 18 (Claude, ChatGPT, Grok, Perplexity, Gemini, Copilot), with no model; the time is ET (rule 9 form). Struck text is never removed later, and a struck passage is never struck again. Only these are replaced without a strike: the values of the keys Last saved and Rules at last save (rule e), State (rule c), Became (rule i), Created By when it is added (rule o), and a References row's Git SHA (rule b); each save's History line records them." (2) Rule 23e: after "writes the topic file from the talk in the chat, or updates the one loaded" add "following rule d's strike-through". (3) Rule 23k: "References is updated to match" becomes "References is updated to match: a removed file's row is struck through as rule d says, and a replaced file's Size and SHA-256 are struck through with the new values after them". (4) Rule 23l: the old single file `BRAINSTORM/<Topic>.md` is still removed when it moves; the move changes no text. (5) Rule 23n, "Only adding": add "Rule d holds for reviews too: a review never strikes another AI's text or the owner's; it replies instead." (6) Topics saved before this version keep their text as written; rule d applies from their next save. (7) A changelog row for the new version. |
| Reason | The owner's decision of 2026-12-10 14:49 and 15:02 ET. Rule 23d lets an AI rewrite a topic's sections freely, so text can vanish with only a one-line History summary left, and the owner can't see what was there or who changed it. Strike-through was first used at the owner's request in the `BRAINSTORM/Hardware_Tables` save of 2026-12-10 14:51 [V] commit `ea1ada0d6117b21dd38927e68cc41aab462d7af8`, without the Deleted By and Edited By markers, which this request adds. Draft choices for the AIUPR_Rules project to confirm [A]: the time in full rule 9 form; the list of header keys that are still replaced; References rows struck rather than removed; reviews never strike others' text. |
| State | Open |
| Answer | none |
