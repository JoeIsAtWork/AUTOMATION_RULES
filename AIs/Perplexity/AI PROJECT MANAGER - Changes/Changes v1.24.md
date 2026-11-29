# AIPM Changes v1.24
Origin: Perplexity, skill v1.24, 2026-11-29
Parent: dfea439826d0c510091b2c7fe30850395d462449

Change 1: After every save or update of this skill step 3, AIPM - PUSH step 5 — On Perplexity Computer the platform blocks a GitHub push the user didn't ask for in this chat, so the AIUPR section 2 rule 16 standing approval can't be used there. A push after AIUPR - BUILD goes ahead without asking only when the same message holds AIPM - PUSH on its own line; otherwise one Yes/No card shows the exact write first.
          Applies to: Perplexity only
          IDs: Perplexity UPD-089
          Commands: AIUPR - BUILD, AIPM - PUSH
          New text: Step 3: "Run `AIPM - PUSH`. On Perplexity Computer, a push after `AIUPR - BUILD` goes ahead without asking only when the same message also holds `AIPM - PUSH` on its own line (that line counts as the yes in step 5). Otherwise, even when the rules in use give standing approval (AIUPR section 2 rule 16), show the exact write as one Yes/No card and push only after Yes: the platform blocks a push to GitHub that the user didn't ask for in this chat. All other checks still run, and any check that stops the push gets a question. Report the exact write, the commit link and the read-back result. On No, the download stands and nothing is pushed." Push step 5 ends: "Never push without it. `AIPM - PUSH` sent on its own line in the same message as `AIUPR - BUILD` counts as that yes ("After every save or update of this skill" step 3)."
          Platform parts: The platform's push block and the Yes/No card are Perplexity's only. Other AIs keep the rule 16 standing approval.
