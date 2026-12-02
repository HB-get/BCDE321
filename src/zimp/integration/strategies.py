from dataclasses import dataclass
from typing import Callable, Protocol

from zimp.domain.common.error_code import ErrorCode


class ActionStrategy(Protocol):
    """Strategy: one player action that the controller can run"""

    def execute(self) -> str:
        """Run the action and return the message to show the player"""


@dataclass(frozen=True)
class GameActionStrategy:
    """Concrete strategy: calls one Game action and turns its result into a message"""

    action: Callable[[], ErrorCode | None]
    success_message: str

    def execute(self) -> str:
        error = self.action()
        if error is None:
            return self.success_message
        return str(error)