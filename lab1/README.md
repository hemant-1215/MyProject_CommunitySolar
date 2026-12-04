# Lab 1 — Requirements Engineering & UML Use-Case Modelling

Problem Statement #63 — **Community Solar Credit Allocation Manager** (Sustainability & Green Tech)

## Deliverables
| # | Required deliverable | File |
| --- | --- | --- |
| 1 | **Requirements table** — exactly 5 FR (FR-001 – FR-005) + 2 NFR (NFR-001, NFR-002) with ID, Type, Description, Priority, Acceptance Criteria, Rationale | [`Requirements-Table.pdf`](Requirements-Table.pdf) |
| 2 | **UML use-case diagram** — all actors, primary use cases, «include» and «extend» | [`UML-Use-Case-Diagram.pdf`](UML-Use-Case-Diagram.pdf) · [`.png`](UML-Use-Case-Diagram.png) |
| 3 | **Use-case flow specification** — UC-03 Transfer Solar Credits: preconditions, postconditions, main success scenario | [`Use-Case-Flow-Specification.pdf`](Use-Case-Flow-Specification.pdf) |
| 4 | **Alternate flow** — UC-03: A1 Insufficient balance, A2 Recipient not found (branch point, condition, steps, rejoin point, postcondition) | [`Alternate-Flow-Specification.pdf`](Alternate-Flow-Specification.pdf) |
| + | Requirements traceability matrix (requirement → use case → verification) | [`Requirements-Traceability-Matrix.pdf`](Requirements-Traceability-Matrix.pdf) |
| + | Full report (all of the above in one PDF) | [`PES1UG25CS816_HEMANT_LAB1.pdf`](PES1UG25CS816_HEMANT_LAB1.pdf) |
| + | Problem statement | [`Problem-Statement-63.pdf`](Problem-Statement-63.pdf) |

## Use-case diagram
![UML use-case diagram](UML-Use-Case-Diagram.png)

- **Actors:** Prosumer Resident, Co-op Manager (primary); Smart Meter System, Utility Billing System (external systems)
- **«include»:** UC-03 Transfer Solar Credits → UC-06 Validate Credit Transfer; UC-01 Record Solar Generation → UC-08 Validate Meter Reading
- **«extend»:** UC-07 Send Transfer Notification → UC-03 at extension point *Transfer Confirmed* `{recipient has notifications enabled}`

## Requirements summary
| ID | Type | Priority | Requirement |
| --- | --- | --- | --- |
| FR-001 | Functional | High | Record solar generation (kWh) from smart meters and transfer surplus credits to neighbours |
| FR-002 | Functional | High | View current credit balance and monthly generation |
| FR-003 | Functional | High | Validate recipient and balance before a transfer |
| FR-004 | Functional | High | Apply credits to the monthly utility bill and compute the offset |
| FR-005 | Functional | Medium | Co-op Manager generates monthly reports |
| NFR-001 | Performance & Reliability | High | Validate/store hourly data for 500 households with 99.9% uptime |
| NFR-002 | Security | High | Only authenticated, authorised users can access or modify credit/billing data |

## Alternate flows (UC-03 Transfer Solar Credits)
- **A1 – Insufficient balance (step 5):** the system rejects the amount, shows the available balance and asks for a smaller amount; the resident retries from step 4 or cancels with no change.
- **A2 – Recipient not found (step 5):** the household ID does not exist or is the sender's own; the system shows "Recipient not valid" and returns to step 2.
