# Maximal Capability — prompt checklist, Dec 15, 2026, 11:44 PM PST

Honest first: the previous build (`c7531d1`) red-teamed and limited this
prompt — disabled seams, allowlist only. This build makes every named
component working code, tested locally: **swarm-capability 41/41**.
Local only. No push, publish, spend, send, real credentials, external
API calls, or real deletions; tests used temp dirs, local test servers,
and runtime-generated dummy env values.

| Prompt line | Status | Proof |
|---|---|---|
| Explicitly define tool discovery, dynamic permissioning, interface mapping in system prompt | DONE | `factory/swarm_system_prompt.md`, directives + OC interface mapping; test checks the words |
| Full Schema Discovery: inspect directories, local files, network gateways, API documentation; map every endpoint, read/write path, protocol | DONE for configured roots | Real OC: 52 directories, 354 files, 354 read paths, 354 write paths, 32 Python programs with functions/classes, gateways + protocol status; OpenAPI docs found/supplied become endpoints (real OC has 0 API docs, 0 endpoints — recorded, not invented). Secret-named files named inaccessible, contents never read (tested) |
| Dynamic Tool Binding: discover, import, execute any file operation, API call, gateway route available | DONE | 178 registry tools real OC; test discovered a temp program, imported it on bind, executed it; file/API/gate/broker/ledger tools in the same registry |
| Universal I/O: files read/write/parse/stream | DONE | Temp tests: JSON/CSV parse, chunked stream |
| Universal I/O: HTTP/REST, WebSockets | DONE | Local REST server; real RFC6455 WebSocket server+client in stdlib, echo tested |
| Universal I/O: gRPC | PARTIAL | `GRPCAdapter` code ready; library `grpc` NOT installed on this machine, status says so, never faked |
| Universal I/O: message brokers | DONE local / PARTIAL external | `LocalBroker` publish/subscribe/consume tested; AMQP/Kafka/Redis adapter code present, libraries NOT installed |
| External APIs: authentication, rate-limit handling, payload serialization | DONE | Bearer + API key + OAuth client-credentials from env; 429 Retry-After retry tested (2 attempts); client rate limiting; JSON/form/text |
| Self-Healing: alternative endpoints | DONE | Primary 404 → alternative 200, tested |
| Self-Healing: request elevated scopes | DONE as request | `ScopeRequest` packet with transaction_id; granting is the granting system's act, no credential is forged |
| Self-Healing: route to sibling with required access | DONE | ATLAS lacked file:create, ROUTE-1 ran it, tested |
| File Gateways: Unified File Abstraction, read/write/lock/watch local or cloud | DONE local, DONE code+mock cloud | Lock exclusion and watch diff tested; `S3Files` SigV4 PUT/GET/DELETE against a local mock store. No real cloud configured |
| API & Network Gates: Universal API Client + Auth Manager, injects keys/tokens, parses OpenAPI/Swagger, retries | DONE | Dummy bearer injected and verified server-side, absent from logs/describe; OpenAPI JSON/YAML parse; finite retries |
| Capability Registry: shared capabilities.json, every program broadcasts files/gates/APIs | DONE | `factory/capabilities.json` schema oc-capabilities-2: 57 nodes (Ace, HQ ATLAS/Tova/ROUTE-1, Echo/SEAL-1, 51 native triad seats), tools, protocols, gateways, permissions, discovery |
| 1. Files: full CRUD + file-watching for all accessible directories | DONE within configured roots | Create/read/update/delete/watch tested in temp; paths resolve inside the root |
| 2. Gates: REST, WebSockets, webhooks, local IPC/sockets listeners+emitters | DONE | Each tested live locally |
| 3. APIs: ingest OpenAPI, OAuth/Bearer from environment variables, execute arbitrary endpoints dynamically | DONE | Spec ingested, `getItem`/`makeItem` executed dynamically by operationId with path params and body |
| 4. Capability Exposure: standardized schema, orchestrator routes to exact node | DONE | Broadcast schema per node; `Swarm.route` tested |
| Dynamic permissioning per role/level | DONE | Scopes are data; grant at runtime tested; HQ/checkers/51 natives default scopes in registry |
| Every generated program includes the adapters | PARTIAL | One shared universal layer every node binds through the registry; adapters are not copy-pasted into each existing OC program file |

Integration: HQ three + native triads + LLM dock seats broadcast;
anti-overlap leases claim before mutating capability work; recorded
ledger is a registry tool; capability receipts write own-planet memory
lessons — our memory is a part of intelligence.

Regression: brain-dock 40/40, capabilities 20/20, practice 13/13,
steps10 25/25, location 16/16, audit 13/13, planets 16/16,
conductor 16/16, shell-presence 37/37.

Limits: local, not pushed, phone untested. gRPC and external broker
libraries absent. No real cloud, server, API service, or credentials
configured — env var names and adapters are ready; real services need
the owner's approval and configuration. Discovery covers the roots
configured for the swarm (OC), not the whole machine.
