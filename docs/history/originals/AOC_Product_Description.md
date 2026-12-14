# Agent Operations Center (AOC)
## Product Description and Capability Catalog
**Version:** 1.0 | **Status:** Proposed design, not a verified product release

### Purpose
AOC is a vendor-neutral, local-first desktop control center for monitoring, coordinating, recovering and verifying AI agent work. Goose is the first planned execution adapter; AOC is not part of Goose and is not the ADAPT2US application.

### Target users
Solo developers, open-source maintainers, small software teams, local AI enthusiasts, AI-agent power users, and technical project managers.

### Core operating modes
- **Observe:** Inspect real processes, task status, logs and results without making changes.
- **Coordinate:** Assign bounded tasks, manage dependencies, review agent handoffs and approve operations.
- **Execute:** Run authorized agent tasks, verify outcomes and safely advance the queue.

### Screens
Overview; Projects; Tasks; Agents & Sessions; Flight Recorder; Recovery Center; Truth Dashboard; Project Health; Integrations; Logs; Settings.

### Capabilities
1. **Truth Dashboard:** separate agent claims from independently verified builds, tests, files and installations.
2. **Engineering Flight Recorder:** inspect timestamped events, source changes, errors and repair attempts.
3. **Recovery Center:** self-repair, optional cloud/local AI escalation and human-assisted ChatGPT review.
4. **Project Health Check:** examine a Git repository and available build/test evidence.
5. **Context Guardian:** preserve decisions and produce compact, evidence-linked handoffs.
6. **One-Click Project Rescue:** diagnostics and authorized reversible fixes.
7. **Capability Matchmaker:** match tasks to available agent interfaces and machine resources.
8. **Portable Project Passport:** export redacted manifests, evidence and handoff records.
9. **Continuous Supervisor:** durable task queue, restart recovery, retries, leases and heartbeats.
10. **Integrations:** Goose, Concord and GitHub initially; additional agent adapters later.

### Non-goals for v0.1
No replacement code editor, proprietary model engine, new operating-system kernel, or unlimited autonomous execution.

### Differentiation and traction
Lead with a one-click Project Health Check and a demonstrable failure-to-repair-to-verification replay. Publish inspectable source, installation instructions, honest test evidence and contributor-friendly adapter interfaces. Market differentiation is a hypothesis requiring validation.

### Release boundaries
A running local dashboard is not a production release. Public release needs installer, security review, clean-machine testing, licensing, checksums, and reproducible builds.