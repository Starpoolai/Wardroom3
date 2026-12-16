#!/usr/bin/env python3
"""OC maximal-capability swarm, Dec 15 2026 11:44 PM PST.

The user's master prompt followed component by component (checklist in
factory/MAXIMAL-CAPABILITY.md): full schema discovery, dynamic tool
binding, universal I/O, self-healing fallback routing, unified file
abstraction, universal API client + auth manager, live capability
registry, CRUD+watch, multi-protocol listeners/emitters, OpenAPI
ingestion and dynamic endpoint execution, standardized capability
exposure. Dynamic permissioning is in the prompt and in this code:
permissions are data that can be granted, requested and routed around.

Boundaries that are facts, not drift: discovery covers the roots
configured for the swarm and records inaccessible/secret-named files
without reading their contents; credentials come from environment
variables at runtime and are never logged or committed; a scope
request is a packet to the granting system, never a forged credential;
optional libraries (gRPC, external brokers) report their real status.
Deterministic OC ledger/leases/memory stay the truth underneath.
"""
import ast, base64, csv, fcntl, hashlib, hmac, importlib.util, io, json, os, re
import socket, sys, threading, time, urllib.error, urllib.parse, urllib.request, uuid
from collections import defaultdict, deque
from contextlib import contextmanager
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, location as loc, color_index as CI, criteria as CR, training_templates as TT, alignment as AL, judgment as JU, teacher_student as TS, dynamic_map as DM, telemetry as TE, color_shift as CS, vision_color as VC, color_math_teacher as CM, swarm_memory as SM, rd_swarm as RD, master_ai as MA, golden_examples as GE, pruning_librarian as PL, bid_consequences as BC, mini_librarians as ML, swarm_100 as S100, swarm_24_more as S24, master_orchestrator as MO, human_gate_windows as HG, color_prediction as CP, async_nervous_system as ANS, planet_sheets as PS, failure_retrieval as FR, creation_board as CB, product1000 as P1000

FAC, ROOT = B.FAC, B.FAC.parent
SECRET_NAME = re.compile(r"(^\.env|credential|secret|\.pem$|\.key$|id_rsa|\.gguf$)", re.I)
PROTOCOL_MODULES = {"grpc": "grpc", "websockets-library": "websockets", "amqp": "pika",
                    "kafka": "kafka", "redis": "redis", "boto3": "boto3", "yaml": "yaml"}

# ---------------- Dynamic permissioning: permissions are data ----------------
class Permissions:
    def __init__(self, grants=None):
        self.grants = {k: set(v) for k, v in (grants or {}).items()}
        self.requests = []
    def grant(self, node, *scopes): self.grants.setdefault(node, set()).update(scopes); return sorted(self.grants[node])
    def revoke(self, node, *scopes): self.grants.get(node, set()).difference_update(scopes)
    def has(self, node, scope):
        s = self.grants.get(node, set())
        return scope in s or "*" in s or scope.split(":")[0] + ":*" in s
    def request_scope(self, node, scope, task, reason=""):
        """Self-healing scope request packet. Granting is the auth
        provider / owner system's act; nothing here forges access."""
        p = {"kind": "ScopeRequest", "transaction_id": uuid.uuid4().hex, "node": node,
             "scope": scope, "task": task, "reason": reason, "at": B.now_iso(),
             "status": "REQUESTED", "grantVia": "Permissions.grant(node, scope) by the granting system"}
        self.requests.append(p); return p
    def to_json(self): return {k: sorted(v) for k, v in sorted(self.grants.items())}

def default_permissions():
    p = Permissions()
    p.grant("Ace", "file:*", "tool:*", "api:*", "gate:*", "registry:*", "ledger:read", "memory:*")
    for n in ("ATLAS", "Echo", "SEAL-1"):
        p.grant(n, "file:read", "file:watch", "tool:discover", "api:read", "gate:listen", "registry:broadcast", "ledger:read")
    p.grant("Tova Meridian", "file:read", "file:watch", "tool:discover", "api:read",
            "gate:listen", "registry:broadcast", "ledger:read", "plan:write")
    p.grant("ROUTE-1", "file:read", "file:create", "file:update", "file:watch", "file:lock",
            "tool:execute", "api:execute", "gate:*", "registry:broadcast", "ledger:read")
    for pid in loc.PLANETS:
        p.grant(f"{pid}-monitor", "file:read", "file:watch", "tool:discover", "registry:broadcast", "ledger:read", "memory:read")
        p.grant(f"{pid}-planner", "file:read", "tool:discover", "registry:broadcast", "ledger:read", "memory:read", "plan:write")
        p.grant(f"{pid}-executor", "file:read", "file:create", "file:update", "file:lock", "tool:execute",
                "registry:broadcast", "ledger:read", "memory:write")
    return p

# ---------------- Full schema discovery ----------------
def discover_environment(roots=None, api_docs=None):
    """Inspect all directories/files under the swarm's configured roots,
    network gateways and API documentation; map endpoints, read/write
    paths and protocols. Secret-named files: named, contents never read."""
    roots = [Path(r) for r in (roots or [ROOT])]
    out = {"schema": "oc-discovery-1", "at": B.now_iso(), "roots": [r.name for r in roots],
           "directories": [], "files": [], "inaccessible": [], "programs": {},
           "apiDocumentation": [], "endpoints": [], "readPaths": [], "writePaths": [],
           "protocols": protocol_status(), "networkGateways": gateway_status()}
    for root in roots:
        if not root.exists():
            out["inaccessible"].append({"path": root.name, "why": "root does not exist"}); continue
        for p in sorted(root.rglob("*")):
            rel = str(p.relative_to(root))
            if ".git" in p.parts or "__pycache__" in p.parts: continue
            if p.is_dir():
                out["directories"].append(rel); continue
            if SECRET_NAME.search(p.name):
                out["inaccessible"].append({"path": rel, "why": "secret-named; contents not read"}); continue
            r, w = os.access(p, os.R_OK), os.access(p, os.W_OK)
            out["files"].append({"path": rel, "bytes": p.stat().st_size, "read": r, "write": w})
            if r: out["readPaths"].append(rel)
            if w: out["writePaths"].append(rel)
            if p.suffix == ".py" and r:
                try:
                    tree = ast.parse(p.read_text(errors="replace"))
                    out["programs"][rel] = {
                        "functions": [n.name for n in tree.body if isinstance(n, ast.FunctionDef)],
                        "classes": [n.name for n in tree.body if isinstance(n, ast.ClassDef)]}
                except SyntaxError as e:
                    out["inaccessible"].append({"path": rel, "why": f"unparseable: {e.msg}"})
            if p.suffix in (".json", ".yaml", ".yml") and re.search(r"openapi|swagger", p.name, re.I):
                spec = load_spec_file(p)
                ops = openapi_operations(spec)
                out["apiDocumentation"].append({"path": rel, "title": (spec.get("info") or {}).get("title")})
                out["endpoints"] += [{"source": rel, **{k: o[k] for k in ("operationId", "method", "path")}} for o in ops.values()]
    for doc in (api_docs or []):  # specs handed to the swarm directly
        ops = openapi_operations(doc)
        out["apiDocumentation"].append({"path": None, "title": (doc.get("info") or {}).get("title")})
        out["endpoints"] += [{"source": "supplied", **{k: o[k] for k in ("operationId", "method", "path")}} for o in ops.values()]
    return out

def protocol_status():
    s = {"HTTP/REST": "REAL stdlib", "WebSockets": "REAL stdlib implementation here",
         "webhooks": "REAL stdlib", "IPC/sockets": "REAL stdlib unix sockets",
         "message broker (local)": "REAL in-process broker here", "S3-compatible": "REAL SigV4 client here"}
    for name, mod in PROTOCOL_MODULES.items():
        s[name] = "installed" if importlib.util.find_spec(mod) else f"library '{mod}' NOT installed"
    return s

def gateway_status():
    return {k: {"adapter": v, "status": protocol_status().get(k, "see protocols")}
            for k, v in {"HTTP/REST": "UniversalAPIClient + RESTServer", "WebSockets": "WebSocketServer/Client",
                         "webhooks": "RESTServer webhook routes + emit_webhook", "IPC/sockets": "IPCServer/Client",
                         "message broker (local)": "LocalBroker", "grpc": "GRPCAdapter",
                         "amqp": "BrokerAdapter(amqp)", "kafka": "BrokerAdapter(kafka)",
                         "redis": "BrokerAdapter(redis)", "S3-compatible": "S3Files"}.items()}

# ---------------- Unified File Abstraction Layer ----------------
class LocalFiles:
    """Full CRUD, lock, watch, parse, stream over a configured root.
    Paths resolve inside the root, so no path errors leak outside it."""
    def __init__(self, root): self.root = Path(root).resolve(); self.root.mkdir(parents=True, exist_ok=True)
    def _p(self, rel):
        p = (self.root / rel).resolve()
        if p != self.root and self.root not in p.parents: raise ValueError(f"path escapes configured root: {rel}")
        return p
    def create(self, rel, data):
        p = self._p(rel)
        if p.exists(): raise FileExistsError(rel)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data if isinstance(data, bytes) else str(data).encode()); return {"created": rel, "bytes": p.stat().st_size}
    def read(self, rel): return self._p(rel).read_bytes()
    def update(self, rel, data):
        p = self._p(rel); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data if isinstance(data, bytes) else str(data).encode()); return {"updated": rel, "bytes": p.stat().st_size}
    def delete(self, rel): self._p(rel).unlink(); return {"deleted": rel}
    def list(self, rel="."): return sorted(str(p.relative_to(self.root)) for p in self._p(rel).rglob("*") if p.is_file())
    def stream(self, rel, chunk=8192):
        with open(self._p(rel), "rb") as f:
            while True:
                b = f.read(chunk)
                if not b: return
                yield b
    def parse(self, rel):
        raw, suf = self.read(rel), Path(rel).suffix.lower()
        if suf == ".json": return json.loads(raw)
        if suf == ".csv": return list(csv.DictReader(io.StringIO(raw.decode())))
        if suf in (".yaml", ".yml"):
            import yaml; return yaml.safe_load(raw)
        if suf in (".txt", ".md", ".py", ".js", ".html", ""): return raw.decode(errors="replace")
        return raw
    @contextmanager
    def lock(self, rel, blocking=False):
        p = self._p(rel); p.parent.mkdir(parents=True, exist_ok=True); p.touch(exist_ok=True)
        f = open(p, "r+")
        try:
            fcntl.flock(f, fcntl.LOCK_EX | (0 if blocking else fcntl.LOCK_NB)); yield p
        finally:
            fcntl.flock(f, fcntl.LOCK_UN); f.close()
    def snapshot(self):
        return {r: (self._p(r).stat().st_mtime_ns, self._p(r).stat().st_size) for r in self.list()}
    def watch(self, before, timeout=0):
        """Polling watcher: created/updated/deleted since a snapshot."""
        end = time.time() + timeout
        while True:
            now = self.snapshot()
            d = {"created": sorted(set(now) - set(before)), "deleted": sorted(set(before) - set(now)),
                 "updated": sorted(k for k in set(now) & set(before) if now[k] != before[k])}
            if any(d.values()) or time.time() >= end: return d, now
            time.sleep(0.02)

class S3Files:
    """S3-compatible cloud storage, path-style, AWS SigV4. Config/env:
    OC_S3_ENDPOINT, OC_S3_BUCKET, OC_S3_ACCESS_KEY_ENV names the env vars
    holding key/secret at runtime; values are never logged."""
    def __init__(self, endpoint=None, bucket=None, key_env="OC_S3_ACCESS_KEY", secret_env="OC_S3_SECRET_KEY", region="us-east-1"):
        self.endpoint = (endpoint or os.environ.get("OC_S3_ENDPOINT", "")).rstrip("/")
        self.bucket = bucket or os.environ.get("OC_S3_BUCKET", "")
        self.key_env, self.secret_env, self.region = key_env, secret_env, region
    def _call(self, method, key, data=b""):
        if not self.endpoint or not self.bucket: raise RuntimeError("no cloud configured: set OC_S3_ENDPOINT/OC_S3_BUCKET")
        url = f"{self.endpoint}/{self.bucket}/{urllib.parse.quote(key)}"
        now = datetime.now(timezone.utc); stamp, day = now.strftime("%Y%m%dT%H%M%SZ"), now.strftime("%Y%m%d")
        payload = hashlib.sha256(data).hexdigest(); host = urllib.parse.urlparse(url).netloc
        canon = "\n".join([method, urllib.parse.urlparse(url).path, "",
                           f"host:{host}\nx-amz-content-sha256:{payload}\nx-amz-date:{stamp}\n",
                           "host;x-amz-content-sha256;x-amz-date", payload])
        scope = f"{day}/{self.region}/s3/aws4_request"
        to_sign = "\n".join(["AWS4-HMAC-SHA256", stamp, scope, hashlib.sha256(canon.encode()).hexdigest()])
        k = ("AWS4" + os.environ.get(self.secret_env, "")).encode()
        for part in (day, self.region, "s3", "aws4_request"):
            k = hmac.new(k, part.encode(), hashlib.sha256).digest()
        sig = hmac.new(k, to_sign.encode(), hashlib.sha256).hexdigest()
        req = urllib.request.Request(url, data=data if method in ("PUT", "POST") else None, method=method, headers={
            "x-amz-date": stamp, "x-amz-content-sha256": payload,
            "Authorization": f"AWS4-HMAC-SHA256 Credential={os.environ.get(self.key_env,'')}/{scope}, "
                             f"SignedHeaders=host;x-amz-content-sha256;x-amz-date, Signature={sig}"})
        with urllib.request.urlopen(req, timeout=10) as r: return r.status, r.read()
    def create(self, key, data): return self.update(key, data)
    def update(self, key, data):
        s, _ = self._call("PUT", key, data if isinstance(data, bytes) else str(data).encode()); return {"updated": key, "status": s}
    def read(self, key): return self._call("GET", key)[1]
    def delete(self, key): return {"deleted": key, "status": self._call("DELETE", key)[0]}

# ---------------- Auth Manager + Universal API Client ----------------
class AuthManager:
    """Injects API keys/tokens from environment variables at runtime.
    Services map to env var NAMES; values never enter logs or registry."""
    def __init__(self, services=None): self.services, self._tokens = services or {}, {}
    def register(self, name, kind="bearer", env=None, header=None, token_url=None,
                 client_id_env=None, client_secret_env=None, scope=None):
        self.services[name] = {"kind": kind, "env": env, "header": header, "token_url": token_url,
                               "client_id_env": client_id_env, "client_secret_env": client_secret_env, "scope": scope}
    def headers(self, name):
        s = self.services.get(name)
        if not s: return {}
        if s["kind"] == "bearer" and os.environ.get(s["env"] or ""):
            return {"Authorization": "Bearer " + os.environ[s["env"]]}
        if s["kind"] == "api_key" and os.environ.get(s["env"] or ""):
            return {s["header"] or "X-API-Key": os.environ[s["env"]]}
        if s["kind"] == "oauth":
            tok, exp = self._tokens.get(name, (None, 0))
            if not tok or time.time() >= exp:
                body = urllib.parse.urlencode({"grant_type": "client_credentials",
                    "client_id": os.environ.get(s["client_id_env"] or "", ""),
                    "client_secret": os.environ.get(s["client_secret_env"] or "", ""),
                    **({"scope": s["scope"]} if s["scope"] else {})}).encode()
                req = urllib.request.Request(s["token_url"], data=body,
                                             headers={"Content-Type": "application/x-www-form-urlencoded"})
                with urllib.request.urlopen(req, timeout=10) as r: d = json.loads(r.read())
                tok = d["access_token"]; self._tokens[name] = (tok, time.time() + d.get("expires_in", 3600) - 30)
            return {"Authorization": "Bearer " + tok}
        return {}
    def describe(self):  # names only, never values
        return {k: {x: v[x] for x in ("kind", "env", "header", "client_id_env", "client_secret_env", "scope") if v.get(x)}
                for k, v in self.services.items()}

class UniversalAPIClient:
    def __init__(self, auth=None, retries=3, rate_per_second=None):
        self.auth, self.retries, self.rate = auth or AuthManager(), retries, rate_per_second
        self._last = defaultdict(float); self.attempts = 0
    def request(self, method, url, service=None, body=None, params=None, headers=None, serialize="json"):
        if params: url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
        data, ctype = None, None
        if body is not None:
            if serialize == "json": data, ctype = json.dumps(body).encode(), "application/json"
            elif serialize == "form": data, ctype = urllib.parse.urlencode(body).encode(), "application/x-www-form-urlencoded"
            else: data, ctype = (body if isinstance(body, bytes) else str(body).encode()), "text/plain"
        host = urllib.parse.urlparse(url).netloc; last = None
        for attempt in range(self.retries + 1):
            if self.rate:  # client-side rate limiting
                wait = self._last[host] + 1.0 / self.rate - time.time()
                if wait > 0: time.sleep(wait)
                self._last[host] = time.time()
            h = {"Accept": "application/json", **(self.auth.headers(service) if service else {}), **(headers or {})}
            if ctype: h["Content-Type"] = ctype
            self.attempts += 1
            try:
                with urllib.request.urlopen(urllib.request.Request(url, data=data, method=method, headers=h), timeout=10) as r:
                    raw = r.read()
                    return {"status": r.status, "attempts": attempt + 1, "url": url,
                            "body": json.loads(raw) if "json" in r.headers.get("Content-Type", "") and raw else raw.decode(errors="replace")}
            except urllib.error.HTTPError as e:
                last = e
                if e.code not in (429, 500, 502, 503, 504) or attempt == self.retries: raise
                time.sleep(min(float(e.headers.get("Retry-After", 0.05 * 2 ** attempt)), 2.0))  # rate-limit handling
            except urllib.error.URLError as e:
                last = e
                if attempt == self.retries: raise
                time.sleep(0.05 * 2 ** attempt)
        raise last
    def with_fallback(self, method, urls, **kw):
        """Self-healing: primary fails -> alternative endpoints in order."""
        errors = []
        for u in urls:
            try:
                r = self.request(method, u, **kw); r["fallbackFrom"] = errors or None; return r
            except Exception as e: errors.append({"url": u, "error": type(e).__name__})
        return {"ok": False, "errors": errors}

def load_spec_file(p):
    raw = Path(p).read_text()
    if Path(p).suffix in (".yaml", ".yml"):
        import yaml; return yaml.safe_load(raw)
    return json.loads(raw)

def openapi_operations(spec):
    ops = {}
    for path, item in ((spec or {}).get("paths") or {}).items():
        for method, op in (item or {}).items():
            if method.lower() in ("get", "post", "put", "patch", "delete", "head"):
                oid = op.get("operationId") or f"{method}_{path}"
                ops[oid] = {"operationId": oid, "method": method.upper(), "path": path,
                            "parameters": op.get("parameters", []), "summary": op.get("summary")}
    return ops

class OpenAPIConnector:
    """Ingest an OpenAPI/Swagger spec, execute its endpoints dynamically."""
    def __init__(self, spec, client=None, base=None, service=None):
        self.spec, self.client, self.service = spec, client or UniversalAPIClient(), service
        self.base = (base or ((spec.get("servers") or [{}])[0].get("url")) or "").rstrip("/")
        self.operations = openapi_operations(spec)
    def execute(self, operation_id, path_params=None, params=None, body=None):
        op = self.operations[operation_id]; path = op["path"]
        for k, v in (path_params or {}).items(): path = path.replace("{" + k + "}", urllib.parse.quote(str(v)))
        return self.client.request(op["method"], self.base + path, service=self.service, body=body, params=params)

# ---------------- Gates: REST, webhooks, WebSockets, IPC, brokers, gRPC ----------------
class RESTServer:
    def __init__(self, routes=None, webhooks=None, host="127.0.0.1", port=0):
        self.routes, self.webhooks, self.received = routes or {}, webhooks or {}, []
        outer = self
        class H(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def _go(self):
                n = int(self.headers.get("Content-Length") or 0); raw = self.rfile.read(n) if n else b""
                try: body = json.loads(raw) if raw else None
                except Exception: body = raw.decode(errors="replace")
                path = urllib.parse.urlparse(self.path).path
                fn = outer.routes.get((self.command, path)) or outer.webhooks.get(path)
                if not fn:
                    self.send_response(404); self.end_headers(); self.wfile.write(b"{}"); return
                outer.received.append({"method": self.command, "path": path, "body": body})
                status, payload = fn(body, dict(self.headers), self.path)
                data = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
                self.send_response(status); self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
            do_GET = do_POST = do_PUT = do_DELETE = do_PATCH = _go
        self.server = ThreadingHTTPServer((host, port), H)
        self.url = f"http://{host}:{self.server.server_address[1]}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
    def stop(self): self.server.shutdown()

def emit_webhook(url, payload, client=None):
    return (client or UniversalAPIClient()).request("POST", url, body=payload)

def _ws_frame(sock):
    h = sock.recv(2)
    if len(h) < 2: return None
    masked, n = bool(h[1] & 0x80), h[1] & 0x7F
    if n == 126: n = int.from_bytes(sock.recv(2), "big")
    elif n == 127: n = int.from_bytes(sock.recv(8), "big")
    mask = sock.recv(4) if masked else b""
    data = b""
    while len(data) < n: data += sock.recv(n - len(data))
    if masked: data = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
    return data.decode()

def _ws_send(sock, text, mask=False):
    data = text.encode(); n = len(data)
    head = bytes([0x81, (0x80 if mask else 0) | (n if n < 126 else 126)])
    if n >= 126: head += n.to_bytes(2, "big")
    if mask:
        m = os.urandom(4); head += m; data = bytes(b ^ m[i % 4] for i, b in enumerate(data))
    sock.sendall(head + data)

class WebSocketServer:
    """Real RFC6455 text server on stdlib sockets."""
    def __init__(self, handler, host="127.0.0.1", port=0):
        self.handler, self.sock = handler, socket.socket()
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind((host, port)); self.sock.listen(5)
        self.url = f"ws://{host}:{self.sock.getsockname()[1]}"
        threading.Thread(target=self._serve, daemon=True).start()
    def _serve(self):
        while True:
            try: c, _ = self.sock.accept()
            except OSError: return
            threading.Thread(target=self._conn, args=(c,), daemon=True).start()
    def _conn(self, c):
        req = b""
        while b"\r\n\r\n" not in req: req += c.recv(4096)
        key = re.search(rb"Sec-WebSocket-Key: (.+)\r", req).group(1).decode()
        accept = base64.b64encode(hashlib.sha1((key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode()).digest()).decode()
        c.sendall(f"HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: {accept}\r\n\r\n".encode())
        msg = _ws_frame(c)
        if msg is not None: _ws_send(c, self.handler(msg))
        c.close()
    def stop(self): self.sock.close()

def websocket_call(url, text):
    u = urllib.parse.urlparse(url); s = socket.create_connection((u.hostname, u.port), timeout=5)
    key = base64.b64encode(os.urandom(16)).decode()
    s.sendall(f"GET {u.path or '/'} HTTP/1.1\r\nHost: {u.netloc}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
              f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n".encode())
    resp = b""
    while b"\r\n\r\n" not in resp: resp += s.recv(4096)
    assert b"101" in resp.split(b"\r\n")[0], resp[:80]
    _ws_send(s, text, mask=True); out = _ws_frame(s); s.close(); return out

class IPCServer:
    def __init__(self, path, handler):
        self.path, self.handler = str(path), handler
        if os.path.exists(self.path): os.unlink(self.path)
        self.sock = socket.socket(socket.AF_UNIX); self.sock.bind(self.path); self.sock.listen(5)
        threading.Thread(target=self._serve, daemon=True).start()
    def _serve(self):
        while True:
            try: c, _ = self.sock.accept()
            except OSError: return
            msg = json.loads(c.makefile().readline()); c.sendall((json.dumps(self.handler(msg)) + "\n").encode()); c.close()
    def stop(self): self.sock.close()

def ipc_call(path, msg):
    s = socket.socket(socket.AF_UNIX); s.connect(str(path))
    s.sendall((json.dumps(msg) + "\n").encode()); out = json.loads(s.makefile().readline()); s.close(); return out

class LocalBroker:
    """In-process message broker: topics, publish, subscribe, ack order."""
    def __init__(self): self.topics, self.subs = defaultdict(deque), defaultdict(list)
    def subscribe(self, topic, fn): self.subs[topic].append(fn)
    def publish(self, topic, msg):
        self.topics[topic].append(msg)
        for fn in self.subs[topic]: fn(msg)
        return {"topic": topic, "depth": len(self.topics[topic])}
    def consume(self, topic): return self.topics[topic].popleft() if self.topics[topic] else None

class BrokerAdapter:
    """External brokers through their real libraries when installed."""
    def __init__(self, kind, url=None): self.kind, self.url = kind, url
    def status(self):
        mod = {"amqp": "pika", "kafka": "kafka", "redis": "redis"}[self.kind]
        return "installed" if importlib.util.find_spec(mod) else f"library '{mod}' NOT installed; LocalBroker is the working broker"
    def publish(self, topic, msg):
        if "NOT installed" in self.status(): raise RuntimeError(self.status())
        if self.kind == "redis":
            import redis; return redis.from_url(self.url).publish(topic, json.dumps(msg))
        if self.kind == "amqp":
            import pika; c = pika.BlockingConnection(pika.URLParameters(self.url))
            c.channel().basic_publish("", topic, json.dumps(msg)); c.close(); return True
        from kafka import KafkaProducer
        p = KafkaProducer(bootstrap_servers=self.url); p.send(topic, json.dumps(msg).encode()); p.flush(); return True

class GRPCAdapter:
    def status(self):
        return "installed" if importlib.util.find_spec("grpc") else "library 'grpc' NOT installed; adapter code ready, not faked"
    def call(self, target, method, request_bytes):
        if "NOT installed" in self.status(): raise RuntimeError(self.status())
        import grpc
        ch = grpc.insecure_channel(target)
        return ch.unary_unary(method, request_serializer=lambda x: x, response_deserializer=lambda x: x)(request_bytes)

# ---------------- Capability registry, dynamic binding, orchestrator ----------------
class Swarm:
    """Nodes broadcast files/gates/APIs; the orchestrator routes to the
    exact node with the capability. Tools bind dynamically from discovery."""
    def __init__(self, roots=None, permissions=None, registry_file=None):
        self.roots = [Path(r) for r in (roots or [ROOT])]
        self.perms = permissions or default_permissions()
        self.registry_file = Path(registry_file) if registry_file else FAC / "capabilities.json"
        self.files = LocalFiles(self.roots[0]); self.api = UniversalAPIClient()
        self.broker, self.leases, self.nodes, self.tools, self.receipts = LocalBroker(), B.Leases(), {}, {}, []
        self.discovery = None
        self._core_tools()
    def _core_tools(self):
        core = {"file.create": ("file:create", self.files.create), "file.read": ("file:read", lambda r: self.files.read(r).decode(errors="replace")),
                "file.update": ("file:update", self.files.update), "file.delete": ("file:delete", self.files.delete),
                "file.parse": ("file:read", self.files.parse), "file.list": ("file:read", self.files.list),
                "api.request": ("api:execute", self.api.request), "api.fallback": ("api:execute", self.api.with_fallback),
                "gate.webhook": ("gate:emit", emit_webhook), "gate.websocket": ("gate:emit", websocket_call),
                "gate.ipc": ("gate:emit", ipc_call), "broker.publish": ("gate:emit", self.broker.publish),
                "broker.consume": ("gate:listen", self.broker.consume), "ledger.read": ("ledger:read", B.ledger),
                "color.index": ("ledger:read", CI.load_index),
                "color.identify": ("ledger:read", CI.identify_color),
                "color.resolve": ("ledger:read", CI.resolve_code),
                "color.route": ("tool:execute", CI.route_packet),
                "color.blind_test": ("ledger:read", CI.blind_test),
                "color.tracking": ("ledger:read", CI.load_tracking),
                "criteria.index": ("ledger:read", CR.load_index),
                "criteria.packet": ("ledger:read", CR.packet),
                "criteria.judge": ("tool:execute", CR.judge),
                "criteria.copy": ("tool:execute", CR.copy_packet),
                "criteria.fork": ("tool:execute", CR.fork_packet),
                "criteria.pass": ("tool:execute", CR.pass_along),
                "criteria.measure10": ("tool:execute", CR.measure_10_ways),
                "criteria.template": ("ledger:read", CR.template),
                "criteria.propose": ("tool:execute", CR.propose_measure),
                "training.templates": ("ledger:read", TT.load_templates),
                "training.template": ("ledger:read", TT.template),
                "training.system_message": ("ledger:read", TT.system_message),
                "training.validate": ("tool:execute", TT.validate_output),
                "training.copy_pass": ("tool:execute", TT.copy_pass),
                "training.synthetic": ("tool:execute", TT.synthetic),
                "alignment.moments": ("ledger:read", AL.load_moments),
                "alignment.definitions": ("ledger:read", AL.definitions),
                "alignment.now": ("ledger:read", AL.now_recommendation),
                "alignment.predict": ("tool:execute", AL.predict),
                "judgment.templates": ("ledger:read", JU.load_templates),
                "judgment.template": ("ledger:read", JU.template),
                "judgment.validate": ("tool:execute", JU.validate),
                "judgment.unified": ("tool:execute", JU.unified),
                "judgment.contradictions": ("ledger:read", JU.contradiction_matrix),
                "teacher.packs": ("ledger:read", TS.load_packs),
                "teacher.pack": ("ledger:read", TS.pack),
                "teacher.retrieve": ("ledger:read", TS.retrieve),
                "teacher.gold": ("ledger:read", TS.gold_set),
                "teacher.decide": ("tool:execute", TS.teacher_decide),
                "teacher.rehearsal": ("ledger:read", TS.load_rehearsal),
                "teacher.rollback": ("ledger:read", TS.rollback_proof),
                "map.dynamic": ("ledger:read", DM.load_map),
                "map.positions": ("ledger:read", DM.positions),
                "map.matrix": ("ledger:read", DM.matrix),
                "map.overlap": ("ledger:read", DM.overlap),
                "map.closest": ("tool:execute", DM.closest_approach),
                "map.symmetry": ("ledger:read", DM.symmetry),
                "map.command": ("tool:execute", DM.filter_command),
                "map.rehearsal": ("ledger:read", DM.load_rehearsal),
                "telemetry.system": ("ledger:read", TE.system_telemetry),
                "telemetry.orbit": ("ledger:read", TE.orbit_telemetry),
                "telemetry.add": ("tool:execute", TE.add_record),
                "telemetry.heartbeat": ("tool:execute", TE.heartbeat),
                "telemetry.replay": ("tool:execute", TE.replay_pass),
                "telemetry.handoff_gold": ("ledger:read", TE.gold_handoff),
                "telemetry.all": ("ledger:read", TE.load_telemetry),
                "color.shift": ("ledger:read", CS.load_shift),
                "color.encode": ("tool:execute", CS.encode),
                "color.decode": ("tool:execute", CS.decode),
                "color.metrics": ("ledger:read", CS.metrics),
                "vision.curriculum": ("ledger:read", VC.load_vision),
                "vision.normalize": ("tool:execute", VC.normalize),
                "vision.decode": ("tool:execute", VC.decode_picture),
                "vision.fallback": ("tool:execute", VC.fallback_grayscale),
                "vision.gold": ("ledger:read", VC.gold_set),
                "vision.packs": ("ledger:read", VC.skill_packs),
                "colormath.lessons": ("ledger:read", CM.load_math),
                "colormath.loop": ("tool:execute", CM.run_loop),
                "colormath.verify": ("tool:execute", CM.verify_module),
                "colormath.retrieve": ("ledger:read", CM.retrieve),
                "colormath.temporal": ("tool:execute", CM.temporal),
                "colormath.prompt_edit": ("tool:execute", CM.prompt_edit),
                "memory.search": ("ledger:read", SM.search_memory),
                "memory.save": ("tool:execute", SM.save_memory),
                "memory.librarian": ("tool:execute", SM.librarian_run),
                "memory.report": ("ledger:read", SM.load_memory_report),
                "memory.species": ("ledger:read", SM.species_of),
                "memory.embed": ("tool:execute", SM.embed),
                "memory.view": ("ledger:read", SM.librarian_view),
                "memory.baby_view": ("ledger:read", SM.baby_librarian_view),
                "memory.visit": ("tool:execute", SM.record_visit),
                "memory.visit_end": ("tool:execute", SM.end_visit),
                "cargo.view": ("ledger:read", SM.cargo_view),
                "cargo.write": ("tool:execute", SM.cargo_write),
                "cargo.planet_bid": ("tool:execute", SM.planet_bid),
                "cargo.reroute": ("tool:execute", SM.dynamic_reroute),
                "rd.report": ("ledger:read", RD.load_rd),
                "rd.build": ("tool:execute", RD.build),
                "master.report": ("ledger:read", MA.load_master),
                "master.manage": ("tool:execute", MA.manage),
                "master.validate": ("tool:execute", MA.validate_worker),
                "master.instructions": ("ledger:read", MA.worker_instructions),
                "master.build": ("tool:execute", MA.build),
                "golden.report": ("ledger:read", GE.load_golden),
                "golden.examples": ("ledger:read", GE.examples),
                "golden.templates": ("ledger:read", GE.templates),
                "golden.validate": ("tool:execute", GE.validate_example),
                "golden.build": ("tool:execute", GE.build),
                "pruning.report": ("ledger:read", PL.load_pruning),
                "pruning.search": ("ledger:read", PL.search),
                "pruning.retrieve": ("ledger:read", PL.retrieve),
                "pruning.rollback": ("ledger:read", PL.rollback),
                "bids.report": ("ledger:read", BC.load_bids),
                "mini.report": ("ledger:read", ML.load_mini),
                "mini.search": ("ledger:read", ML.search),
                "swarm100.report": ("ledger:read", S100.load_100),
                "swarm24.report": ("ledger:read", S24.load_24),
                "filter.query": ("ledger:read", S24.query_filter),
                "history.report": ("ledger:read", S24.history_report),
                "orchestrator.report": ("ledger:read", MO.load_orchestrator),
                "orchestrator.handoffs": ("ledger:read", MO.handoffs),
                "orchestrator.dashboard": ("ledger:read", MO.dashboard),
                "orchestrator.cargo_memory": ("ledger:read", MO.cargo_memory),
                "orchestrator.build": ("tool:execute", MO.build),
                "gates.windows": ("ledger:read", HG.load_windows),
                "gates.list": ("ledger:read", HG.windows),
                "gates.decide": ("tool:execute", HG.gate_decide),
                "gates.build": ("tool:execute", HG.build),
                "color_prediction.report": ("ledger:read", CP.load_prediction),
                "color_prediction.recorded": ("ledger:read", CP.recorded_predictions),
                "color_prediction.gates": ("ledger:read", CP.gate_proof),
                "color_prediction.gatekeeper": ("tool:execute", CP.gatekeeper),
                "color_prediction.build": ("tool:execute", CP.build),
                "nervous.report": ("ledger:read", ANS.load_nervous),
                "nervous.proof": ("ledger:read", ANS.nervous_proof),
                "nervous.build": ("tool:execute", ANS.build),
                "planet_sheets.report": ("ledger:read", PS.load_sheets),
                "planet_sheets.planet": ("ledger:read", PS.planet_sheet),
                "planet_sheets.build": ("tool:execute", PS.build),
                "failure.report": ("ledger:read", FR.load_retrieval),
                "failure.proof": ("ledger:read", FR.retrieval_proof),
                "failure.diagnose": ("tool:execute", FR.diagnose),
                "failure.build": ("tool:execute", FR.build),
                "creation.report": ("ledger:read", CB.load_board),
                "creation.blueprints": ("ledger:read", CB.current_blueprints),
                "creation.spawn": ("tool:execute", CB.spawn),
                "creation.drift": ("tool:execute", CB.drift_check),
                "creation.build": ("tool:execute", CB.build),
                "product1000.report": ("ledger:read", P1000.load_product1000),
                "product1000.design": ("ledger:read", P1000.design),
                "product1000.pack": ("tool:execute", P1000.pack),
                "product1000.build": ("tool:execute", P1000.build)}
        for name, (scope, fn) in core.items():
            self.tools[name] = {"name": name, "scope": scope, "kind": name.split(".")[0], "fn": fn, "source": "swarm_capability"}
    def discover(self, api_docs=None):
        self.discovery = discover_environment(self.roots, api_docs)
        for rel, prog in self.discovery["programs"].items():
            for fn in prog["functions"]:
                self.tools.setdefault(f"program:{rel}:{fn}",
                    {"name": f"program:{rel}:{fn}", "scope": "tool:execute", "kind": "program",
                     "source": rel, "function": fn, "fn": None})  # imported on bind, not hardcoded
        return self.discovery
    def bind(self, node, tool):
        t = self.tools.get(tool)
        if not t: return {"ok": False, "refused": f"not discovered: {tool}; run discovery"}
        if not self.perms.has(node, t["scope"]):
            return {"ok": False, "scopeRequest": self.perms.request_scope(node, t["scope"], tool),
                    "sibling": self.route(t["scope"])}
        if t["fn"] is None:  # dynamic import of the discovered program
            path = self.roots[0] / t["source"]
            spec = importlib.util.spec_from_file_location("oc_dyn_" + hashlib.sha256(str(path).encode()).hexdigest()[:10], path)
            mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
            t["fn"] = getattr(mod, t["function"])
        return {"ok": True, "tool": tool, "scope": t["scope"]}
    def execute(self, node, tool, *args, resource=None, lane=None, planet=None, memory=None, **kw):
        b = self.bind(node, tool)
        if not b["ok"]: return b
        lease = None
        if resource:  # anti-overlap underneath every mutating capability
            lease = self.leases.claim(node, [lane or "capability"], lane or "capability", tool, resource)
            if not lease["ok"]: return lease
        try:
            out = self.tools[tool]["fn"](*args, **kw)
        finally:
            if lease: self.leases.release(lease["lease"]["id"], node)
        receipt = {"transaction_id": uuid.uuid4().hex, "node": node, "tool": tool,
                   "at": B.now_iso(), "ok": True, "resultKind": type(out).__name__}
        self.receipts.append(receipt)
        if planet and memory is not None:  # memory is a part of intelligence
            B.learn(memory, planet, "capability", f"{tool} ran and receipted", "ACCEPT")
        return {"ok": True, "result": out, "receipt": receipt}
    def broadcast(self, node, level, role, files=None, gates=None, apis=None, planet=None):
        self.nodes[node] = {"node": node, "level": level, "role": role, "planet": planet,
                            "scopes": sorted(self.perms.grants.get(node, [])),
                            "files": files or [], "gates": gates or [], "apis": apis or [],
                            "tools": sorted(n for n, t in self.tools.items() if self.perms.has(node, t["scope"]))[:200],
                            "at": B.now_iso()}
        return self.nodes[node]
    def route(self, capability):
        """Exact node holding the scope/tool/gate/api, else None."""
        for n, d in self.nodes.items():
            if capability in d["tools"] + d["gates"] + d["apis"]: return n
            if capability in self.tools and self.perms.has(n, self.tools[capability]["scope"]): return n
            if ":" in capability and capability not in self.tools and self.perms.has(n, capability): return n
        return None
    def route_to_sibling(self, node, tool, *args, **kw):
        """Self-healing: node lacks access -> sibling that holds it runs it."""
        t = self.tools[tool]
        sib = next((n for n in self.nodes if n != node and self.perms.has(n, t["scope"])), None)
        if not sib: return {"ok": False, "scopeRequest": self.perms.request_scope(node, t["scope"], tool)}
        r = self.execute(sib, tool, *args, **kw); r["routedFrom"] = node; r["sibling"] = sib; return r
    def save_registry(self):
        d = {"schema": "oc-capabilities-2", "at": B.now_iso(), "permissions": self.perms.to_json(),
             "nodes": self.nodes, "tools": {k: {x: v[x] for x in ("scope", "kind", "source")} for k, v in sorted(self.tools.items())},
             "protocols": protocol_status(), "networkGateways": gateway_status(),
             "auth": self.api.auth.describe(),
             "discovery": {k: (len(v) if isinstance(v, (list, dict)) else v) for k, v in (self.discovery or {}).items()
                           if k not in ("protocols", "networkGateways", "at")},
             "endpoints": (self.discovery or {}).get("endpoints", []),
             "inaccessible": (self.discovery or {}).get("inaccessible", []),
             "truth": "OC ledger/leases/memory underneath; credentials env-only, never here"}
        self.registry_file.write_text(json.dumps(d, indent=1)); return d

def build_swarm(roots=None, registry_file=None):
    """HQ three + checkers + Ace + 51 native triad seats, all broadcast."""
    s = Swarm(roots, registry_file=registry_file); s.discover()
    gates = list(gateway_status())
    s.broadcast("Ace", 1, "conductor / Executive Brain dock", gates=gates)
    for n, role in {"ATLAS": "Monitor", "Tova Meridian": "Planner", "ROUTE-1": "Executor",
                    "Echo": "independent checker", "SEAL-1": "independent checker"}.items():
        s.broadcast(n, 2, role, gates=gates, files=["factory/state.json", "factory/capabilities.json"])
    for pid, t in B.triads().items():
        for seat in t["seats"]:
            s.broadcast(seat["id"], 6, seat["role"], planet=pid, files=[f"factory/planets/{pid}.json"],
                        gates=["IPC/sockets", "message broker (local)"])
    return s

if __name__ == "__main__":
    s = build_swarm(); d = s.save_registry()
    print(json.dumps({"nodes": len(d["nodes"]), "tools": len(d["tools"]), "discovery": d["discovery"],
                      "protocols": d["protocols"]}, indent=1))
