# AIUPR CHILD: REVIEWS

**Rules version:** AIUPR-1.87
**Date:** December 13, 2026
**Parent:** `UNIVERSAL_AI_PROJECT_RULES/UNIVERSAL_AI_PROJECT_RULES_UAPR.md` (AI UNIVERSAL PROJECT RULES), the same version

---

## How to read this file

1. This is a child file of the AI UNIVERSAL PROJECT RULES (parent section 0, "Rules set"). It holds section 8's Review rules, Each finding contains, Responding to another AI's review and Review files. Section 8's opening and its Roles table stay in the parent. It only adds rules: the parent always wins, and nothing here overrides it.
2. It counts only when its version line, size and SHA-256 match the parent's Rules set table for the same version (parent section 2 rule 13l). It is never a copy of the rules (parent section 2 rule 2).
3. Every "rule N" with no section named means the parent's section 2 rule N (for example "rule 13i" is the parent's section 2 rule 13i). A bare letter ("rule e") means that sub-rule of the numbered rule it stands under, in this file or in the parent. "Core Card rule N" and "section N ..." mean the parent's.

---

## 8. Reviews and work between AIs (from Review rules on)

### Review rules

1. Work only from the newly supplied source. Verify its version and compute its SHA-256 with a command, never from memory.
2. Process any Disagree or Response file first, and say where you agree or disagree, with reasons. Never ignore one.
3. Never assume an old issue still exists after the code changed; recheck it or mark it "not yet reverified".
4. Review only the requested scope; report out-of-scope concerns separately. If nothing was found, say "no findings within the requested scope", never "the project is error-free".
5. Never present a self-written review as independent.
6. Reviews never authorize edits. Changes need `AIUPR - UPDATE FROM REVIEWS <IDs>` or a section 4 rule 9 request naming the finding IDs.
7. Check facts in the reviewed scope (section 7 rules 11 and 12): every outside fact has `[V] <source>` or a disclaimer tag, and every file header has the tag legend. A statement written as a fact with no source and no tag is reported as an untagged claim.
8. Review active code for behavior (section 7 rule 13). A problem found only in commented-out or inactive code is reported as an inactive code note, never as a defect in what the program does. A comment that disagrees with the active code is a behavior or comment mismatch.

### Each finding contains

- Review ID (`<AI>-<PROJECT>-v<XX>-<NNN>`) and finding ID (`F-001`, `F-002`, …), kept forever.
- Exact files, version and SHA-256.
- Classification: confirmed defect, behavior or comment mismatch, untagged claim (section 7 rule 11), inactive code note (section 7 rule 13), conditional concern, documented limitation, intentional owner decision, or optional suggestion.
- Severity and confidence, kept separate. Severity is never proof.
- File, function and line numbers, with a short excerpt.
- Trigger or reproduction scenario, evidence and consequence.
- Proposed fix and a test that would prove it fixed.
- Evidence level reached (L0–L5).

### Responding to another AI's review

1. Quote each finding ID and summarize the claim in one line.
2. Give one disposition: **Accept**, **Accept with changes**, **Disagree** (with evidence) or **Needs information or testing**.
3. Recheck against the current source. A confident reviewer is not automatically right. Don't invent agreement.
4. Allow one clarification round between AIs, then return unresolved points to the owner. The owner decides which recommendations to accept.

### Review files

- Markdown is the canonical record. A PDF is made from it when the owner asks or a project addendum requires it, and its words are checked to match.
- Header line: `Reviewed by <actual AI name>`. Never impersonate another AI.
- File name: `<AI>_<Project>_Review_For_v<XX>_<ReviewID>_r<revision>.md` (and `.pdf` if made).
- Disagree file: `<AI>_<OtherAI>_<Project>_Disagree_v<XX>.md`; response file: `<AI>_<OtherAI>_<Project>_Response_v<XX>.md`.
- A wording or file-name-only update keeps the Review ID and findings and bumps only the report revision. It never implies a new review happened.
- End every review with the checkpoint block (section 10).
