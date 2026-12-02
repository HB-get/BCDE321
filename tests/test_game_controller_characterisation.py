import pytest

from zimp.domain.common.direction import Direction
from zimp.domain.common.error_code import ErrorCode
from zimp.domain.common.item_code import ItemCode
from zimp.domain.common.result import Result
from zimp.integration.game_controller import GameController


class FakeGame:
    """Fake Game used to isolate GameController from the real domain classes"""

    def __init__(self, result=None, win_loss=None, debug_msgs=""):
        self.result = result
        self.win_loss = win_loss
        self.debug_msgs = debug_msgs
        self.calls = []

    def _record(self, name, *args, **kwargs):
        self.calls.append((name, args, kwargs))
        return self.result

    def reset(self):
        self.calls.append(("reset", (), {}))

    def move_player(self, direction):
        return self._record("move_player", direction)

    def rotate_tile(self):
        return self._record("rotate_tile")

    def place_tile(self):
        return self._record("place_tile")

    def pick_zombie_door(self, direction):
        return self._record("pick_zombie_door", direction)

    def attack(self, **kwargs):
        return self._record("attack", **kwargs)

    def flee(self, direction, **kwargs):
        return self._record("flee", direction, **kwargs)

    def end_turn(self, **kwargs):
        return self._record("end_turn", **kwargs)

    def perform_search_for_item(self):
        return self._record("perform_search_for_item")

    def ignore_search_for_item(self):
        return self._record("ignore_search_for_item")

    def take_item(self):
        return self._record("take_item")

    def dont_take_item(self):
        return self._record("dont_take_item")

    def discard_item(self, slot_id):
        return self._record("discard_item", slot_id)

    def use_item(self, item_id):
        return self._record("use_item", item_id)

    def check_win_loss(self):
        return self.win_loss

    def get_debug_msgs(self):
        return self.debug_msgs


# -----------------------------------------------------------------------------------------------------------
# action methods
# -----------------------------------------------------------------------------------------------------------

# (controller method, expected game call, args, kwargs, success message)
# Messages are copied exactly from the baseline, including the ones without a full stop.
ACTIONS = [
    ("move_up", "move_player", (Direction.NORTH,), {}, "Moved up."),
    ("move_left", "move_player", (Direction.WEST,), {}, "Moved left."),
    ("move_right", "move_player", (Direction.EAST,), {}, "Moved right."),
    ("move_down", "move_player", (Direction.SOUTH,), {}, "Moved down."),
    ("rotate_active_tile", "rotate_tile", (), {}, "Active tile rotated."),
    ("place_active_tile", "place_tile", (), {}, "Active tile placed."),
    ("zombie_door_up", "pick_zombie_door", (Direction.NORTH,), {}, "Zombie door from north."),
    ("zombie_door_left", "pick_zombie_door", (Direction.WEST,), {}, "Zombie door from west"),
    ("zombie_door_right", "pick_zombie_door", (Direction.EAST,), {}, "Zombie door from east"),
    ("zombie_door_down", "pick_zombie_door", (Direction.SOUTH,), {}, "Zombie door from south"),
    ("attack", "attack", (), {}, "Attacked."),
    ("attack_with_chainsaw", "attack", (), {"use_chainsaw": True}, "Attacked with the chainsaw."),
    ("attack_with_candle_fuel", "attack", (), {"instant_kill": True},
     "Attacked with candle and fuel."),
    ("flee_up", "flee", (Direction.NORTH,), {}, "Fled north."),
    ("flee_left", "flee", (Direction.WEST,), {}, "Fled west."),
    ("flee_right", "flee", (Direction.EAST,), {}, "Fled east."),
    ("flee_down", "flee", (Direction.SOUTH,), {}, "Fled south."),
    ("flee_up_with_oil", "flee", (Direction.NORTH,), {"with_oil": True}, "Fled north with oil."),
    ("flee_left_with_oil", "flee", (Direction.WEST,), {"with_oil": True}, "Fled west with oil."),
    ("flee_right_with_oil", "flee", (Direction.EAST,), {"with_oil": True}, "Fled east with oil."),
    ("flee_down_with_oil", "flee", (Direction.SOUTH,), {"with_oil": True}, "Fled south with oil."),
    ("end_turn", "end_turn", (), {}, "Turn ended"),
    ("cower_and_end_turn", "end_turn", (), {"is_cower": True}, "Cowered and ended the turn."),
    ("search_for_item", "perform_search_for_item", (), {}, "Searched for an item."),
    ("dont_search_for_item", "ignore_search_for_item", (), {}, "Did not search for an item."),
    ("take_found_item", "take_item", (), {}, "Took the found item."),
    ("dont_take_found_item", "dont_take_item", (), {}, "Discarded the found item."),
    ("discard_item_1", "discard_item", (0,), {}, "Discarded item 1."),
    ("discard_item_2", "discard_item", (1,), {}, "Discarded item 2."),
    ("use_soda", "use_item", (ItemCode.SODA,), {}, "Drank soda"),
    ("use_gasoline", "use_item", (ItemCode.GASOLINE,), {}, "Refueled chainsaw."),
]


@pytest.mark.parametrize("method, call, args, kwargs, message", ACTIONS)
class TestActionMethods:

    def test_calls_game_with_correct_arguments(
            self, method, call, args, kwargs, message):
        game = FakeGame()

        getattr(GameController(game), method)()

        assert game.calls == [(call, args, kwargs)]

    def test_returns_success_message_when_game_returns_none(
            self, method, call, args, kwargs, message):
        game = FakeGame(result=None)

        result = getattr(GameController(game), method)()

        assert result == message

    def test_returns_error_text_when_game_returns_error(
            self, method, call, args, kwargs, message):
        game = FakeGame(result=ErrorCode.CANT_MOVE_NOW)

        result = getattr(GameController(game), method)()

        assert result == "ErrorCode.CANT_MOVE_NOW"


def test_every_public_action_is_in_the_table():
    """Boundary check: no controller action is left unprotected."""
    other_methods = {"reset", "check_win_loss", "get_status"}
    public_methods = {
        name for name in vars(GameController)
        if not name.startswith("_") and name not in other_methods
    }

    assert public_methods == {row[0] for row in ACTIONS}


# -----------------------------------------------------------------------------------------------------------
# reset, status and win/loss
# -----------------------------------------------------------------------------------------------------------

class TestOtherMethods:

    def test_reset_resets_the_game_and_reports_it(self):
        game = FakeGame()

        result = GameController(game).reset()

        assert game.calls == [("reset", (), {})]
        assert result == "Game reset."

    def test_get_status_returns_the_game_debug_messages(self):
        game = FakeGame(debug_msgs="HP: 5")

        result = GameController(game).get_status()

        assert result == "HP: 5"

    def test_check_win_loss_returns_the_message_when_the_game_is_won_or_lost(self):
        game = FakeGame(win_loss=Result.success("You win!"))

        result = GameController(game).check_win_loss()

        assert result == "You win!"

    def test_check_win_loss_returns_none_while_the_game_is_still_going(self):
        game = FakeGame(win_loss=Result.fail(ErrorCode.NOT_WON_OR_LOST))

        result = GameController(game).check_win_loss()

        assert result is None