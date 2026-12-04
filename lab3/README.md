# Lab 3 — Architectural Pattern Selection & Justification

Selected style: **Layered (3-tier) architecture** — Presentation → Business Logic → Data.

## Deliverables
| Deliverable | File |
| --- | --- |
| Architecture selection & justification report (drivers, style comparison, two reasons, security advantage, performance benefit, components, interfaces, trade-offs) | [`Lab3_Architecture_Justification.pdf`](Lab3_Architecture_Justification.pdf) |
| UML component diagram | [`Lab3_Component_Diagram.pdf`](Lab3_Component_Diagram.pdf) · [`.png`](Lab3_Component_Diagram.png) |
| UML sequence diagram — UC-03 Transfer Solar Credits (runtime view of the layers) | [`Lab3_Sequence_Diagram_UC03.pdf`](Lab3_Sequence_Diagram_UC03.pdf) · [`.png`](Lab3_Sequence_Diagram_UC03.png) |
| Diagram sources (SVG) | [`source/`](source/) |

## Component diagram
![UML component diagram](Lab3_Component_Diagram.png)

| Layer | Components | Provided interfaces |
| --- | --- | --- |
| Presentation | Web Portal UI | — |
| Business | Authentication Service, Credit Transfer Manager, Billing Offset Service, Reporting Service, Notification Service, Telemetry Ingestion Service | IAuth, ITransfer, IBilling, IReport, INotify, ITelemetry |
| Data | Credit Ledger Database | IDataAccess |
| External | Smart Meter Feed, Utility Billing System | IUtilityBilling |

## Why layered (short version)
1. **Scale and consistency:** one microgrid (~500 households); a single ledger gives ACID transfers (debit + credit atomically) without distributed transactions.
2. **Layers match the concerns:** UI, business rules (transfer, billing, reporting, telemetry) and storage are separated behind interfaces, so billing rules or the meter protocol can change independently.

## Sequence diagram (UC-03)
![Sequence diagram](Lab3_Sequence_Diagram_UC03.png)
