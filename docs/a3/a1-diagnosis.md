# A1: Baseline, Ownership and Problem Diagnosis

Baseline and ownership are recorded in `docs/a3/baseline-record.md`
(tag `a3-baseline`, commit `b6bad3a`).

An issue with the validated baseline exists in
`src/zimp/integration/game_controller.py`. This code has result-handling
logic repeated in 31 different action methods (lines 17–232) instead of
in one single place. For example, `move_up()` (lines 17–22) checks if
the result is `None` and then either returns a success message or the
result as a string. The result is also handled in a similar way in the
other movement, attack, flee, tile, search and item action methods.

The larger issue is not repeating code; rather it is 31 methods trying to
interpret the result of a game action to output to the user, instead of
this being handled in one place. Even with what's there now, there are
inconsistencies. Methods `end_turn()` (line 166) and
`cower_and_end_turn()` (line 173) check if an `ErrorCode` was returned,
while all the other result methods check for `None`. Yet `end_turn()` is
supposed to return `ErrorCode | None`, as are all of the others
(`contract_game.py`, line 49). Additionally, on lines 69, 76, 83, 167
and 223 some of the output success messages are missing a full stop.
Strangely, `zombie_door_up()` does include it, but `zombie_door_left()`,
`zombie_door_right()` and `zombie_door_down()` do not. These issues
already exist in the baseline, not just as a future risk.

With this design, code to be written to support new or altered actions
becomes larger and more prone to errors. To add a new action, a
controller method and a string value in the `controls` tuple in
`tk_app.py` (line 32) would have to be added as well. This value is used
later with `getattr` at line 153, so a misspelled value in `controls`
may not be detected until the program is executed. Baseline coverage for
`game_controller.py` is reported as 17% (coverage.py, branch mode; see
A2 evidence), but this only reflects the import and `def` lines executed
when the module loads: no baseline test creates a `GameController`, so
0 of its 64 branches are executed. As a result, bugs in checking action
results or creating success messages would not be detected by the tests.

The repeated structure was first added in `62b2c8c` (18 Aug) and
remained the same in `c151ac6` and the baseline. Therefore, every
revision of the controller following that will also process results in
that manner. When the game's result type changed in `a91855b` (20 Aug),
all 32 result checks had to be rewritten by hand, and this is where the
inconsistent `isinstance` checks and missing full stops first appear.
My A2 version of the controller (`0a6b87c`, branch `user/kenji`) used
the same structure for movement. It seems like instead of centralising,
it was used in multiple different places.