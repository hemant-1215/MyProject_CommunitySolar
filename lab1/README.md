# Lab 1 — Requirements Engineering & UML Use-Case Modelling

Problem Statement #63 — **Community Solar Credit Allocation Manager** (Sustainability & Green Tech)

## Deliverables
| Deliverable | File |
| --- | --- |
| Full report (all deliverables in one PDF) | [`PES1UG25CS816_HEMANT_LAB1.pdf`](PES1UG25CS816_HEMANT_LAB1.pdf) |
| Requirements table — 5 FR + 2 NFR with ID, Type, Description, Priority, Acceptance Criteria, Rationale (+ traceability matrix) | [`Requirements-Traceability-Matrix.pdf`](Requirements-Traceability-Matrix.pdf) |
| UML use-case diagram (all actors, «include» and «extend») | [`UML-Use-Case-Diagram.pdf`](UML-Use-Case-Diagram.pdf) · [`.png`](UML-Use-Case-Diagram.png) · [`source/`](source/) |
| Use-case flow specification (1 page) — UC-03 Transfer Solar Credits | [`Use-Case-Flow-Specification.pdf`](Use-Case-Flow-Specification.pdf) |
| Problem statement | [`Problem-Statement-63.pdf`](Problem-Statement-63.pdf) |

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
