from zimp.domain.common.error_code import ErrorCode
from zimp.integration.strategies import GameActionStrategy


class TestGameActionStrategy:

    def test_returns_success_message_when_action_returns_none(self):
        strategy = GameActionStrategy(lambda: None, "Moved up.")

        result = strategy.execute()

        assert result == "Moved up."

    def test_returns_error_text_when_action_returns_error(self):
        strategy = GameActionStrategy(lambda: ErrorCode.CANT_MOVE_NOW, "Moved up.")

        result = strategy.execute()

        assert result == "ErrorCode.CANT_MOVE_NOW"

    def test_calls_the_action_exactly_once(self):
        calls = []
        strategy = GameActionStrategy(lambda: calls.append("called"), "Done.")

        strategy.execute()

        assert calls == ["called"]