# AI Engineering Decision Log

Tool: Claude (Claude Code) – Assessment 3

| # | Goal | Summary of Prompt | Claude's Suggestion | Verification Steps | Final Decision |
|---|---|---|---|---|---|
| 1 | Baseline | Analyze difference between ZIP of A2 and the GitHub repository | ZIP file has same content as repo commit b6bad3a with CRLF line endings | Ran baseline tests, total of 418 tests | Adopted |
| 2 | Git workflow | Suggest a way of committing and tagging with git | Make a tag ‘a3-baseline’ on the starting commit, make branch ‘a3/kenji’, make a commit for each step | Verified with VS Code and GitHub | Adopted |
| 3 | Diagnosis | Provide evidence explaining design flaws of the controller | 17% coverage, 0 out of 64 branches are covered, provided list of lines in controller with details about covered branches | Verified by running a coverage test inside VS Code. | Adopted. I am the author of A1. |
| 4 | History correction | Locate which commit introduced the one action-one method approach | It was first claimed to be in one of my commits. Checked history and it’s in commits 62b2c8c & a91855b. | Verified Commits. | Initial claim rejected; real origin adopted. |
| 5 | Pattern choice | Suggest pattern. Strategy or Command. | Suggested Command Pattern. | Tutor in class suggested Strategy Pattern. | Strategy Pattern adopted. |
| 6 | Characterisation tests | Write tests to cover the 31 actions. | Generated 98 tests using a mock game to parameterize actions. | Verified actions table inside the controller, total coverage is 99%. | Adopted. |
| 7 | Implementation | Complete steps 1-5 | Wrote strategy code for steps inside strategies.py and implemented inside controller. | All 519 tests passed after every step; final coverage 100%. | Adopted. |
| 8 | A1 review | Review of my draft of A1 | Suggests phrasing changes and correction of fact checks | Verified against code and git history | Adopted after implementing the corrections. |
| 9 | Documentation drafts | Create drafts of A2, A3, A5, README, AI log and statement of authorship. | Drafts for each document. | The AI checked my paraphrased versions against the code and git history; I reviewed and applied its corrections. | Accepted after rewriting and checking the source code. |