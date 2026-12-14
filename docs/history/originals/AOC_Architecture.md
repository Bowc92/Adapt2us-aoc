# AOC Architecture and Module Contracts
**Version:** 1.0 | **Status:** Proposed

### Components
- **Desktop:** Tauri 2 + TypeScript UI (subject to dependency verification).
- **Supervisor:** independent background service/process, not dependent on UI staying open.
- **Task queue:** SQLite durable tasks, dependencies, leases, attempts, approvals and results.
- **Adapters:** Goose execution, Concord coordination, GitHub synchronization, local Ollama-compatible AI, optional cloud provider.
- **Verification:** deterministic commands, exit codes, evidence references, release gates.
- **Recovery:** incident fingerprinting, bounded repair attempts, escalation and human review.

### Task contract
Each task records ID, objective, permitted scope, dependencies, expected artifacts, tests, resource budget, timeout, maximum retries, approval policy, and acceptance criteria.

### Security boundaries
GitHub comments and AI responses are untrusted input; never execute them directly. Authenticate instructions, require approvals where appropriate, isolate worktrees, redact secrets, log decisions, and support rollback.

### ChatGPT limitation
Ordinary ChatGPT conversations cannot receive background wake-up calls. Human-assisted review can use GitHub incidents; unattended cloud review requires a configured provider API. ChatGPT subscription does not include API access.

### Operational constraints
Begin with one active coding job on 8 GB RAM; benchmark before increasing concurrency. Detect Ollama/Llama rather than assuming availability. Preserve Goose's existing model/provider configuration.