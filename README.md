# Assessment 3 (Kenji Decena): Strategy refactor of GameController

- Branch: a3/kenji | Baseline tag: a3-baseline (commit b6bad3a)
- Supported Python: 3.14
- Target code: src/zimp/integration/game_controller.py and the new
  src/zimp/integration/strategies.py

## Setup (Windows PowerShell)
```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e . pytest pytest-cov
```

## Tests and coverage
```powershell
python -m pytest -q
python -m pytest -q --cov=src/zimp/integration --cov-branch --cov-report=term-missing
```
Expected: 519 passed; 100% branch coverage of src/zimp/integration.

## Run the application
```powershell
python -m zimp.main
```

## Where the evidence is
| Criterion | Location |
|---|---|
| A1 baseline and ownership | docs/a3/baseline-record.md |
| A1 diagnosis | docs/a3/a1-diagnosis.md |
| A2 tests and baseline coverage | tests/test_game_controller_characterisation.py, docs/a3/a2-protection.md, docs/a3/evidence/coverage-baseline.txt, docs/a3/evidence/coverage-before-refactor.txt |
| A3 pattern, UML and plan | docs/a3/a3-design-plan.md |
| A4 implementation | src/zimp/integration/strategies.py, src/zimp/integration/game_controller.py, commits "step 1" to "step 5" |
| A5 verification | docs/a3/a5-verification.md, docs/a3/evidence/coverage-after-refactor.txt, tests/test_strategies.py |
| AI log | docs/a3/ai-log.md |
| Authorship | docs/a3/authorship.md |

---

# BCDE321 Advanced Programming: Zombies In My Pocket
This repository contains the ZIMP game that was created by "Just a couple of cool guys" for Assessment 2.

## Requirements
- Python 3.14 or later
- Tkinter
- pytest

## Setup
Create and activate a virtual environment, then install the project and pytest:

```powershell
python -m pip install -e .
python -m pip install pytest
```

## Run the objective smoke checker
```powershell
python scripts/smoke_check.py
```

The smoke checker verifies required paths, non-GUI imports, pytest collection and runs baseline tests. It does not calculate marks.

## Run the tests
```powershell
python -m pytest
```

## Run the application
```powershell
python -m zimp.main
```

## How to Play
- The goal of the game is to disperse the corruption causing the zombies to appear
- To accomplish this the totem must be found in the house and buried in the garden
- The player must explore the house and fight zombies
- Use the found items to help you survive encounters!!

## Troubleshooting
- If _tkinter cannot be imported, use the supported campus Python installation and report the exact Python command and error.
- If tests cannot find zimp, run python -m pip install -e . from the repository root.
- Do not create Tk windows at module import time.