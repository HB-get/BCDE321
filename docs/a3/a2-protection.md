# A2: Protect Existing Behaviour

## Target scope
- Target code: src/zimp/integration/game_controller.py (GameController)
- Coverage measured on src/zimp/integration/ only.

## Observable behaviour (contract)
Each of the 31 action methods do the following:
1. Calls its corresponding Game method with any required arguments
   (flee_left_with_oil() -> flee(Direction.WEST, with_oil=True)).
2. Returns success message of that action if Game method returns None.
3. Returns str(error) if the Game method returns an ErrorCode
   (e.g. "ErrorCode.CANT_MOVE_NOW").

Other methods include:
- reset() resets the game and returns "Game reset."
- get_status() returns Game debug messages.
- check_win_loss() returns a win/loss message or None if the game
  is still playing.

Current quirks are also tested; for instance, success messages of use_soda, end_turn, zombie_door_left/right/down do not have a full stop in them.

## Tests
- File: tests/test_game_controller_characterisation.py (98 tests).
- FakeGame, in this file, is used to record method calls and return expected results for individual actions. This allows each controller action to be tested for correct implementation and behaviour, for success and for failure.
- test_every_public_action_is_in_the_table verifies that no controller action is omitted from the table (boundary condition).

## Commands
- To run tests: python -m pytest -q
- To measure coverage: python -m pytest -q --cov=src/zimp/integration --cov-branch --cov-report=term-missing

## Results (before implementation)
- Coverage of tests before any addition: 17% (docs/a3/evidence/coverage-baseline.txt), 0 of 64
  branches executed.
- Coverage of tests after additions: 99% branch coverage, 516 tests passed. (docs/a3/evidence/coverage-before-refactor.txt, commit cc7190b).
- This was committed prior to making any changes to game_controller.py.

## Uncovered branch
- check_win_loss(): Line 239, else: return None; can't be executed.
  Win_loss checks in the Game class return a Result class object; hence, the result of the isinstance check is always True. This poses no issue in actual execution.
  This reveals that result checking in the controller was poorly written.

## Exclusions
- src/zimp/ui/tk_app.py: Is not modified by the refactoring. It relies on names of public methods in the controller which are preserved, and therefore covered by the test suite above. This file requires a display and therefore, was not unit tested. Risk associated is that some control names are evaluated at runtime (line 32) only upon activation of that control.
- Test code, third party modules and virtual environments have also been excluded as specified by the task.