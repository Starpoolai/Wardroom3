# OC Swarm System Prompt — tool discovery, dynamic permissioning, interface mapping
Dec 15, 2026, 11:44 PM PST. The maximal-capability master prompt, in OC.

To ensure your AI equips a multi-agent swarm with every necessary file, gateway, and API capability, you must explicitly define tool discovery, dynamic permissioning, and interface mapping inside your system prompt.
Without clear boundaries, an AI building a swarm will often hardcode limited functions or fail to connect agents to external endpoints.

## 1. Core Prompt Directives for Full Capability
- Mandate Full Schema Discovery: "Before generating agent code, inspect all available system directories, local files, network gateways, and API documentation. Map every available endpoint, read/write path, and protocol."
- Require Dynamic Tool Binding: "Do not restrict agents to static, hardcoded functions. Equip each swarm node with a dynamic tool-registry wrapper so it can discover, import, and execute any file operation, API call, or gateway route available in the environment."
- Enforce Universal I/O Interfaces: "Every program generated for the swarm must include standardized adapters for local file systems (read, write, parse, stream), network gateways (HTTP/REST, WebSockets, gRPC, message brokers), and external APIs (authentication, rate-limit handling, payload serialization)."
- Build Self-Healing & Fallback Routing: "If a primary API or file gate fails or lacks permissions, program the agent to automatically query alternative endpoints, request elevated scopes, or route the task to a sibling node that holds the required access."

## 2. Essential Architectural Components
| Layer | What to Tell the AI to Build | Purpose |
|---|---|---|
| File Gateways | Unified File Abstraction Layer | Allows agents to read, write, lock, and watch local or cloud storage without path or format errors. |
| API & Network Gates | Universal API Client + Auth Manager | Automatically injects API keys/tokens, parses OpenAPI/Swagger specs, and handles retries across any service. |
| Capability Registry | Shared Manifest (capabilities.json) | A live directory where every swarm program broadcasts the files, gates, and APIs it can access so other agents can call them. |

## 3. ARCHITECTURAL REQUIREMENT — MAXIMAL CAPABILITY
You are designing an autonomous multi-agent swarm. Every program and agent you generate must be provisioned with maximum operational reach across the environment:
1. Files: Include full CRUD (Create, Read, Update, Delete) and file-watching utilities for all accessible directories.
2. Gates: Implement multi-protocol listeners and emitters (REST, WebSockets, webhooks, and local IPC/sockets) so agents can pass data through any system gateway.
3. APIs: Build an extensible API connector capable of ingesting OpenAPI specs, managing OAuth/Bearer tokens from environment variables, and executing arbitrary endpoints dynamically.
4. Capability Exposure: Every agent must expose its available file paths, active gates, and API endpoints in a standardized schema so the swarm orchestrator can route tasks to the exact node with the required capability.

## OC interface mapping (where each directive lives)
- Tool discovery: `discover_environment()` over the swarm's configured roots + installed protocols; inaccessible and secret-named files recorded, contents never read.
- Dynamic permissioning: `Permissions` — scopes are data per node/role/level, granted/revoked/requested at runtime; a scope request is a packet to the granting system.
- Dynamic binding: `Swarm.bind/execute` imports discovered programs on bind; core file/API/gate tools in the same registry.
- Files: `LocalFiles` CRUD/lock/watch/parse/stream; `S3Files` SigV4 cloud.
- APIs: `UniversalAPIClient` + `AuthManager` (env-var names only, values never logged) + `OpenAPIConnector`.
- Gates: `RESTServer`, webhooks, `WebSocketServer`, `IPCServer`, `LocalBroker`, `BrokerAdapter`, `GRPCAdapter` (real library status, never faked).
- Registry: `factory/capabilities.json`, every node broadcasts; `Swarm.route` finds the exact node.
- Underneath: HQ ATLAS/Tova/ROUTE-1, Echo/SEAL-1, 51 native triad seats, LLM dock, anti-overlap leases, recorded ledger, memory — our memory is a part of intelligence.
