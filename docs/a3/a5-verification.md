# A5: Verify and Package

## Protected-behaviour tests (rerun after implementation)
- Tests/test_game_controller_characterisation.py remained the same during refactoring. 98 tests in this file were executed after each step 1-5 (commits 10272af to 0277b2c) and all of them passed. Therefore, observable behaviour in A2 is exactly the same, the same game calls, success messages, some of which may be missing full stops, and the same error messages.

## Tests for new code
- tests/test_strategies.py currently contains 3 tests. Each test verifies a GameActionStrategy instance’s behaviour on success, failure and checks that action is invoked exactly once.
- test_every_public_action_is_in_the_table confirms each public action is in the table. This allows tk_app.py to use those public actions.

## Wider regression
- There were 519 successful tests (418 team tests + 98 characterisation tests + 3 strategy tests). No existing tests were modified.

## Final coverage (branch mode)
- Command: python -m pytest -q --cov=src/zimp/integration --cov-branch --cov-report=term-missing
- game_controller.py 100%, strategies.py 100%, total coverage 100% (evidence in docs/a3/evidence/coverage-after-refactor.txt).
- The scope of coverage is src/zimp/integration/. As was the case in A2, tk_app.py, third party libraries, virtual environment and test code are excluded.

## Change from the plan
- In step 5 I replaced check_win_loss()’s isinstance check with result.is_fail(). This removed the unreachable branch on line 239 of game_controller.py, as identified in A2.
  No functionality was changed and tests for check_win_loss() exist.
- The design matches the after diagram in a3-design-plan.md.

## Remaining testing risk
- String keys are used by public methods to look up their strategies. If the key of the public method is misspelled as opposed to the strategy key, the error will only show up when the public method is run.
  Characterization tests mitigate this to some degree since they run all public methods.
  Any public method added would also need to be run in characterization tests.
- tk_app.py remains un-tested. It continues to use getattr to run public methods on the controller.