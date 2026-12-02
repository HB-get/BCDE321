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
            "attack": GameActionStrategy(
                lambda: game.attack(), "Attacked."),
            "attack_with_chainsaw": GameActionStrategy(
                lambda: game.attack(use_chainsaw=True), "Attacked with the chainsaw."),
            "attack_with_candle_fuel": GameActionStrategy(
                lambda: game.attack(instant_kill=True), "Attacked with candle and fuel."),
            "flee_up": GameActionStrategy(
                lambda: game.flee(Direction.NORTH), "Fled north."),
            "flee_left": GameActionStrategy(
                lambda: game.flee(Direction.WEST), "Fled west."),
            "flee_right": GameActionStrategy(
                lambda: game.flee(Direction.EAST), "Fled east."),
            "flee_down": GameActionStrategy(
                lambda: game.flee(Direction.SOUTH), "Fled south."),
            "flee_up_with_oil": GameActionStrategy(
                lambda: game.flee(Direction.NORTH, with_oil=True), "Fled north with oil."),
            "flee_left_with_oil": GameActionStrategy(
                lambda: game.flee(Direction.WEST, with_oil=True), "Fled west with oil."),
            "flee_right_with_oil": GameActionStrategy(
                lambda: game.flee(Direction.EAST, with_oil=True), "Fled east with oil."),
            "flee_down_with_oil": GameActionStrategy(
                lambda: game.flee(Direction.SOUTH, with_oil=True), "Fled south with oil."),
            "end_turn": GameActionStrategy(
                lambda: game.end_turn(), "Turn ended"),
            "cower_and_end_turn": GameActionStrategy(
                lambda: game.end_turn(is_cower=True), "Cowered and ended the turn."),
            "search_for_item": GameActionStrategy(
                lambda: game.perform_search_for_item(), "Searched for an item."),
            "dont_search_for_item": GameActionStrategy(
                lambda: game.ignore_search_for_item(), "Did not search for an item."),
            "take_found_item": GameActionStrategy(
                lambda: game.take_item(), "Took the found item."),
            "dont_take_found_item": GameActionStrategy(
                lambda: game.dont_take_item(), "Discarded the found item."),
            "discard_item_1": GameActionStrategy(
                lambda: game.discard_item(0), "Discarded item 1."),
            "discard_item_2": GameActionStrategy(
                lambda: game.discard_item(1), "Discarded item 2."),
            "use_soda": GameActionStrategy(
                lambda: game.use_item(ItemCode.SODA), "Drank soda"),
            "use_gasoline": GameActionStrategy(
                lambda: game.use_item(ItemCode.GASOLINE), "Refueled chainsaw."),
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
        return self._run("attack")

    def attack_with_chainsaw(self) -> str:
        return self._run("attack_with_chainsaw")

    def attack_with_candle_fuel(self) -> str:
        return self._run("attack_with_candle_fuel")

    def flee_up(self) -> str:
        return self._run("flee_up")

    def flee_left(self) -> str:
        return self._run("flee_left")

    def flee_right(self) -> str:
        return self._run("flee_right")

    def flee_down(self) -> str:
        return self._run("flee_down")

    def flee_up_with_oil(self) -> str:
        return self._run("flee_up_with_oil")

    def flee_left_with_oil(self) -> str:
        return self._run("flee_left_with_oil")

    def flee_right_with_oil(self) -> str:
        return self._run("flee_right_with_oil")

    def flee_down_with_oil(self) -> str:
        return self._run("flee_down_with_oil")

    def end_turn(self) -> str:
        return self._run("end_turn")

    def cower_and_end_turn(self) -> str:
        return self._run("cower_and_end_turn")

    def search_for_item(self) -> str:
        return self._run("search_for_item")

    def dont_search_for_item(self) -> str:
        return self._run("dont_search_for_item")

    def take_found_item(self) -> str:
        return self._run("take_found_item")

    def dont_take_found_item(self) -> str:
        return self._run("dont_take_found_item")

    def discard_item_1(self) -> str:
        return self._run("discard_item_1")

    def discard_item_2(self) -> str:
        return self._run("discard_item_2")

    def use_soda(self) -> str:
        return self._run("use_soda")

    def use_gasoline(self) -> str:
        return self._run("use_gasoline")

    def check_win_loss(self) -> str | None:
        result = self._game.check_win_loss()
        if not isinstance(result, ErrorCode):
            return result.get_data()
        else:
            return None

    def get_status(self) -> str:
        return self._game.get_debug_msgs()