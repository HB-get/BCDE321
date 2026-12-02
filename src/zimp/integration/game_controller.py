from zimp.domain.common.contract_game import ContractGame
from zimp.domain.common.direction import Direction
from zimp.domain.common.error_code import ErrorCode
from zimp.domain.common.item_code import ItemCode
from zimp.integration.strategies import ActionStrategy, GameActionStrategy


class GameController:
    """Thin, testable boundary between Tkinter events and domain behaviour."""

    def __init__(self, game: ContractGame):
        self._game = game
        self._strategies: dict[str, ActionStrategy] = {
            "move_up": GameActionStrategy(
                lambda: game.move_player(Direction.NORTH), "Moved up."),
            "move_left": GameActionStrategy(
                lambda: game.move_player(Direction.WEST), "Moved left."),
            "move_right": GameActionStrategy(
                lambda: game.move_player(Direction.EAST), "Moved right."),
            "move_down": GameActionStrategy(
                lambda: game.move_player(Direction.SOUTH), "Moved down."),
            "rotate_active_tile": GameActionStrategy(
                lambda: game.rotate_tile(), "Active tile rotated."),
            "place_active_tile": GameActionStrategy(
                lambda: game.place_tile(), "Active tile placed."),
            "zombie_door_up": GameActionStrategy(
                lambda: game.pick_zombie_door(Direction.NORTH), "Zombie door from north."),
            "zombie_door_left": GameActionStrategy(
                lambda: game.pick_zombie_door(Direction.WEST), "Zombie door from west"),
            "zombie_door_right": GameActionStrategy(
                lambda: game.pick_zombie_door(Direction.EAST), "Zombie door from east"),
            "zombie_door_down": GameActionStrategy(
                lambda: game.pick_zombie_door(Direction.SOUTH), "Zombie door from south"),
        }

    def _run(self, name: str) -> str:
        """Run the strategy registered for this action"""
        return self._strategies[name].execute()

    def reset(self) -> str:
        self._game.reset()
        return "Game reset."

    def move_up(self) -> str:
        return self._run("move_up")

    def move_left(self) -> str:
        return self._run("move_left")

    def move_right(self) -> str:
        return self._run("move_right")

    def move_down(self) -> str:
        return self._run("move_down")

    def rotate_active_tile(self) -> str:
        return self._run("rotate_active_tile")

    def place_active_tile(self) -> str:
        return self._run("place_active_tile")

    def zombie_door_up(self) -> str:
        return self._run("zombie_door_up")

    def zombie_door_left(self) -> str:
        return self._run("zombie_door_left")

    def zombie_door_right(self) -> str:
        return self._run("zombie_door_right")

    def zombie_door_down(self) -> str:
        return self._run("zombie_door_down")

    def attack(self) -> str:
        result = self._game.attack()
        if result is None:
            return "Attacked."
        else:
            return str(result)

    def attack_with_chainsaw(self) -> str:
        result = self._game.attack(use_chainsaw=True)
        if result is None:
            return "Attacked with the chainsaw."
        else:
            return str(result)

    def attack_with_candle_fuel(self) -> str:
        result = self._game.attack(instant_kill=True)
        if result is None:
            return "Attacked with candle and fuel."
        else:
            return str(result)

    def flee_up(self) -> str:
        result = self._game.flee(Direction.NORTH)
        if result is None:
            return "Fled north."
        else:
            return str(result)

    def flee_left(self) -> str:
        result = self._game.flee(Direction.WEST)
        if result is None:
            return "Fled west."
        else:
            return str(result)

    def flee_right(self) -> str:
        result = self._game.flee(Direction.EAST)
        if result is None:
            return "Fled east."
        else:
            return str(result)

    def flee_down(self) -> str:
        result = self._game.flee(Direction.SOUTH)
        if result is None:
            return "Fled south."
        else:
            return str(result)

    def flee_up_with_oil(self) -> str:
        result = self._game.flee(Direction.NORTH, with_oil=True)
        if result is None:
            return "Fled north with oil."
        else:
            return str(result)

    def flee_left_with_oil(self) -> str:
        result = self._game.flee(Direction.WEST, with_oil=True)
        if result is None:
            return "Fled west with oil."
        else:
            return str(result)

    def flee_right_with_oil(self) -> str:
        result = self._game.flee(Direction.EAST, with_oil=True)
        if result is None:
            return "Fled east with oil."
        else:
            return str(result)

    def flee_down_with_oil(self) -> str:
        result = self._game.flee(Direction.SOUTH, with_oil=True)
        if result is None:
            return "Fled south with oil."
        else:
            return str(result)

    def end_turn(self) -> str:
        result = self._game.end_turn()
        if not isinstance(result, ErrorCode):
            return "Turn ended"
        else:
            return str(result)

    def cower_and_end_turn(self) -> str:
        result = self._game.end_turn(is_cower=True)
        if not isinstance(result, ErrorCode):
            return "Cowered and ended the turn."
        else:
            return str(result)

    def search_for_item(self) -> str:
        result = self._game.perform_search_for_item()
        if result is None:
            return "Searched for an item."
        else:
            return str(result)

    def dont_search_for_item(self) -> str:
        result = self._game.ignore_search_for_item()
        if result is None:
            return "Did not search for an item."
        else:
            return str(result)

    def take_found_item(self) -> str:
        result = self._game.take_item()
        if result is None:
            return "Took the found item."
        else:
            return str(result)

    def dont_take_found_item(self) -> str:
        result = self._game.dont_take_item()
        if result is None:
            return "Discarded the found item."
        else:
            return str(result)

    def discard_item_1(self) -> str:
        result = self._game.discard_item(0)
        if result is None:
            return "Discarded item 1."
        else:
            return str(result)

    def discard_item_2(self) -> str:
        result = self._game.discard_item(1)
        if result is None:
            return "Discarded item 2."
        else:
            return str(result)

    def use_soda(self) -> str:
        result = self._game.use_item(ItemCode.SODA)
        if result is None:
            return "Drank soda"
        else:
            return str(result)

    def use_gasoline(self) -> str:
        result = self._game.use_item(ItemCode.GASOLINE)
        if result is None:
            return "Refueled chainsaw."
        else:
            return str(result)

    def check_win_loss(self) -> str | None:
        result = self._game.check_win_loss()
        if not isinstance(result, ErrorCode):
            return result.get_data()
        else:
            return None

    def get_status(self) -> str:
        return self._game.get_debug_msgs()