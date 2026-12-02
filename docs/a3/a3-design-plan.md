# A3: Design and Plan

## Selected pattern: Strategy (GoF)
Every action taken by a player is treated as a strategy. Strategies are instances of the class GameActionStrategy. Each Strategy object includes the call to make in the game as well as the success message. Each Strategy implements the ActionStrategy interface. This interface contains the execute method. This method takes the strategy result and, if it’s None, returns the success message. If it’s an ErrorCode, it returns the string representation of that error. GameController is the Context class in the strategy pattern as it holds a table of strategies and on each action call retrieves and executes the strategy. This change removes 31 separate result handling code blocks and reduces it to 1. To add a new action, we now only need to create a strategy in the table.

The Command pattern would have also worked as each action is triggered by pressing a button. This would also have allowed more advanced features like queuing and undoing actions, but these features are not required for this app. The Strategy pattern decouples the context that triggers the action from the action itself.

## Pattern roles
| GoF role | In this design |
|---|---|
| Strategy | ActionStrategy (protocol with execute() -> str) |
| ConcreteStrategy | GameActionStrategy (game call + success message) |
| Context | GameController (selects and runs a strategy per action) |
| Client | GameController.__init__ (builds the strategy table) |

The Game (ContractGame) is the collaborator each strategy calls.
No changes are made to tk_app.py as method names in controller remain the same as in A2, thus satisfying the protected contract.

## Before (baseline b6bad3a)
```mermaid
classDiagram
    class TkGameView {
        -_controller: GameController
        -_call_controller(method_name: str)
    }
    class GameController {
        -_game: ContractGame
        +reset() str
        +move_up() str
        +...() str
        +use_gasoline() str
        +check_win_loss() str|None
        +get_status() str
    }
    note for GameController "31 action methods, each repeating:\ncall game → check result → return message"
    class ContractGame {
        <<interface>>
        +move_player(direction) ErrorCode|None
        +flee(direction, with_oil) ErrorCode|None
        +...()
        +end_turn(is_cower) ErrorCode|None
    }
    TkGameView --> GameController : getattr(method_name)
    GameController --> ContractGame
```

## After (planned)
```mermaid
classDiagram
    class TkGameView {
        -_controller: GameController
        -_call_controller(method_name: str)
    }
    class GameController {
        <<Context>>
        -_game: ContractGame
        -_strategies: dict[str, ActionStrategy]
        -_run(name: str) str
        +move_up() str
        +...() str
        +check_win_loss() str|None
        +get_status() str
    }
    class ActionStrategy {
        <<Strategy>>
        +execute() str
    }
    class GameActionStrategy {
        <<ConcreteStrategy>>
        +action: Callable
        +success_message: str
        +execute() str
    }
    class ContractGame {
        <<interface>>
        +move_player(direction) ErrorCode|None
        +...()
    }
    TkGameView --> GameController
    GameController o-- "31" ActionStrategy
    ActionStrategy <|.. GameActionStrategy
    GameActionStrategy --> ContractGame : action()
```

## Refactoring steps (one commit each, tests green after every step)
1. Implement ActionStrategy and GameActionStrategy in src/zimp/integration/strategies.py and implement their unit tests in tests/test_strategies.py.
2. Create a strategy table in GameController and use _run() to delegate movement, tile and zombie actions to appropriate strategies in the table.
3. Route attacks and fleeing through the strategy table.
4. Also route ending turn, cowering, searching and item actions through the strategy table. For the cowering and ending turn strategies, check for None instead of checking using isinstance. The behaviour will not change.
5. After completing the above, delete unused imports and run all tests to check code coverage and update the coverage report.  Also update the after-diagram.

Strings without periods are protected contracts. Do not add periods to them.
Modifying them would be outside of scope.