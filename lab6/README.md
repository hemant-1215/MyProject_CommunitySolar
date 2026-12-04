# Lab 6 — Code and Branch Coverage Analysis (House Painting Quote)

Assigned repo: `SETAPESU26/L6_L7_63_house_painting_quote` (LAB6). Module under test: `house_painting_quote.py`.

## Report
- [PES1UG25CS816_HEMANT_LAB6.pdf](PES1UG25CS816_HEMANT_LAB6.pdf): coverage analysis with the terminal screenshots, the test-case design and the results.

## Deliverables
| Deliverable | File |
| --- | --- |
| Code coverage test cases | `CodeCoverageTest_PES1UG25CS816_house_painting_quote.py` |
| Branch coverage test cases | `BranchCoverageTest_PES1UG25CS816_house_painting_quote.py` |
| Terminal output screenshots | `screenshots/` |

## Results
| Test suite | Tests | Line coverage | Branch coverage |
| --- | --- | --- | --- |
| Starter (given) | 2 | 51% | 44% |
| CodeCoverageTest | 11 | **100%** | 97% (misses 40→42, 42→44) |
| BranchCoverageTest | 25 | 100% | **100%** |

### Screenshots
**Code coverage (100% line coverage)**
![Code coverage](screenshots/01_code_coverage.png)

**Code-coverage tests viewed with `--branch`: lines are 100% but two branches are missed**
![Code tests branch view](screenshots/02_code_tests_branch_view.png)

**Branch coverage (100% branch coverage)**
![Branch coverage](screenshots/03_branch_coverage.png)

## Run
```sh
pip install -r requirements.txt

# Code (line) coverage
coverage run -m pytest CodeCoverageTest_PES1UG25CS816_house_painting_quote.py
coverage report -m

# Branch coverage
coverage run --branch -m pytest BranchCoverageTest_PES1UG25CS816_house_painting_quote.py
coverage report -m
```

`test_house_painting_quote.py` is the earlier combined test suite, kept for reference.
