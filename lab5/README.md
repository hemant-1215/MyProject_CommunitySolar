# Lab 5 — Static Code Analysis (Bandit, Pylint, Flake8)

Module analysed: `billing_system.py` (subscription billing: trials, coupons, proration, refunds, card encryption, webhooks, invoices).

## Deliverables
| File | Description |
| --- | --- |
| [`PES1UG25CS816_HEMANT_LAB5.pdf`](PES1UG25CS816_HEMANT_LAB5.pdf) | Report: terminal screenshots before/after, issues and fixes, behaviour comparison, reflection |
| `billing_system.py` | Fixed code (original is in commit `3d9e308`) |
| `reports/before/`, `reports/after/` | Raw Bandit, Pylint and Flake8 output |
| [`issues.md`](issues.md) | Issue table (type, lines, description, fix) |
| [`reflection.md`](reflection.md) | Answers to the reflection questions |
| [`screenshots/`](screenshots/) | Terminal screenshots SS1–SS6 |

## Results
| Tool | Before | After |
| --- | --- | --- |
| Bandit | 5 issues (1 High, 1 Medium, 3 Low) | **0** |
| Pylint | 4.43 / 10 | **10.00 / 10** |
| Flake8 | 36 violations | **0** |

Fixes were committed one tool at a time: `ca188cd` (Bandit) → `7d8e051` (Pylint) → `22f2290` (Flake8).

## Screenshots
**Before:** Bandit · Pylint · Flake8 · program output

![SS1](screenshots/01_before_bandit.png)
![SS2](screenshots/02_before_pylint.png)
![SS3](screenshots/03_before_flake8.png)
![SS4](screenshots/04_before_program_output.png)

**After:** all three tools clean · correct program output

![SS5](screenshots/05_after_bandit_pylint_flake8.png)
![SS6](screenshots/06_after_program_output.png)

## Run
```sh
pip install bandit pylint flake8 cryptography defusedxml
bandit billing_system.py
pylint billing_system.py
flake8 billing_system.py
python billing_system.py
```
