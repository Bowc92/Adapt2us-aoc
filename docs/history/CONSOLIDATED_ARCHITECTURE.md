# AOC and Goose Engineering lineage
**Architecture reconciliation — 2026-12-13.** Target design, not a production audit. Historical references are not competing product requirements. Current owner decisions and framework v1.1 govern.

Preserve original AOC specs in docs/history/originals, Engineering Control Center, GooseConcordBridge, private task/status relay, Goose/Concord/OpenCode/GitHub adapter proposals. Observe, Coordinate, Execute; Overview, Projects, Tasks, Agents & Sessions, Flight Recorder, Truth Dashboard, Recovery Center, Health, Integrations, Logs, Settings, Context Guardian, Capability Matchmaker, Project Passport. Durable independent supervisor, SQLite tasks, leases, retries, heartbeats, restart recovery and independently verified receipts. One active coding job on 8 GB is initial benchmark. Treat GitHub comments/model output as untrusted; no arbitrary execution. Historical controller/launcher source and current roundtrip remain unrecovered. AOC remains standalone and optional for Cortex.

## Recovered architecture (Mermaid reconstruction)
```mermaid
flowchart TD
 A[Operator] --> B[Observe Coordinate Execute]
 B --> C[Durable supervisor and scoped task queue]
 C --> D[Approval and resource limits]
 D --> E[Optional agent adapters]
 E --> F[Isolated task and receipts]
 F --> G[Flight Recorder]
 G --> H[Truth Dashboard - independent verification]
 H --> I[Recovery Center]
 I --> D
 H --> J[Project Passport and reviewed handoff]
```

## Historical register references
- P008 — Universal Capability Index (historical status: PLANNED)
- P016 — AOC (historical status: PLANNED)
- P017 — Engineering Control Center (historical status: PARTIALLY WORKING)
- P018 — Goose and bridge integrations (historical status: PARTIALLY WORKING)

These are scoped summaries and reconstructed diagrams, not a complete verbatim chat export. Retain original documents and existing repo architecture, test evidence, source, branches and licenses. Recover unavailable files in authorized private staging; never infer a source migration or current runtime readiness from this record. No production writes or paid resources. Product-owned data and independent operation take priority; use versioned authenticated adapters.
