# Lab 7 — Fuzzing for Input Validation Bugs (House Painting Quote)

Assigned repo: `SETAPESU26/L6_L7_63_house_painting_quote` (LAB7).

## Deliverables
| File | Description |
| --- | --- |
| `house_painting_quote_parser.py` | Fixed module: all three functions handle any input without crashing |
| `test_house_painting_quote_parser.py` | Completed Hypothesis tests (one per function, using try/except, 200 examples each) plus example tests |
| [`PES1UG25CS816_HEMANT_LAB7.pdf`](PES1UG25CS816_HEMANT_LAB7.pdf) | Screenshots SS1–SS4, bugs found, fixes and reflection answers |

## Screenshots
**SS1 — `python house_painting_quote_parser.py` on the buggy module (crashes on "12 by 10" and "120;bad;110")**
![SS1](screenshots/SS1_buggy_module_run.png)

**SS2 — `pytest test_house_painting_quote_parser.py` failing on the buggy module (5 failed)**
![SS2](screenshots/SS2_tests_fail_on_buggy_module.png)

**SS3 — `python house_painting_quote_parser.py` on the fixed module (bad input returns 0, no crash)**
![SS3](screenshots/SS3_fixed_module_run.png)

**SS4 — `pytest test_house_painting_quote_parser.py` passing on the fixed module (5 passed)**
![SS4](screenshots/SS4_tests_pass_on_fixed_module.png)

## Bugs found and fixed
| Function | Crashing inputs found by Hypothesis | Fix |
| --- | --- | --- |
| `clean_colour_name` | `None`; repeated spaces gave `light___blue` | Type check; collapse all whitespace into one `_` |
| `room_area` | `None`, `''`, `'X'`, `12 by 10` | Type check; validate `LENGTHxWIDTH` with a regex before `int()`; positive values only |
| `total_wall_area` | `None`, `''`, `120;bad;110` | Type check; validate every `;` part as a whole number; size limits |

Invalid input returns a safe value (`""` or `0`) instead of crashing the program.

## Run
```sh
pip install -r requirements.txt
python house_painting_quote_parser.py
pytest test_house_painting_quote_parser.py
```
