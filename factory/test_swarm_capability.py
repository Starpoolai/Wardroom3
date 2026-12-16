#!/usr/bin/env python3
"""Real local tests: temp dirs, local test servers, dummy env values
generated at runtime. No external calls, no real credentials, nothing
real deleted."""
import json, os, secrets, sys, tempfile, urllib.parse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import swarm_capability as S
n = f = 0
def c(name, ok):
    global n, f; n += 1
    if not ok: f += 1; print("FAIL", name)

with tempfile.TemporaryDirectory() as td:
    root = Path(td)
    # --- Unified file layer: CRUD, lock, watch, stream, parse
    fs = S.LocalFiles(root)
    c("create", fs.create("a/b.json", json.dumps({"x": 1}))["bytes"] > 0)
    c("read+parse json", fs.parse("a/b.json") == {"x": 1})
    fs.create("a/t.csv", "k,v\none,2\n"); c("parse csv", fs.parse("a/t.csv") == [{"k": "one", "v": "2"}])
    c("update", fs.update("a/b.json", json.dumps({"x": 2})) and fs.parse("a/b.json")["x"] == 2)
    c("stream", b"".join(fs.stream("a/b.json", chunk=3)) == fs.read("a/b.json"))
    before = fs.snapshot(); fs.create("a/new.txt", "hi"); fs.update("a/t.csv", "k,v\none,3\n")
    d, _ = fs.watch(before); c("watch", d["created"] == ["a/new.txt"] and d["updated"] == ["a/t.csv"])
    locked = False
    with fs.lock("a/b.json"):
        try:
            with fs.lock("a/b.json"): pass
        except BlockingIOError: locked = True
    c("lock excludes", locked)
    c("delete temp", fs.delete("a/new.txt") and not (root / "a/new.txt").exists())
    try: fs.read("../outside"); c("root resolve", False)
    except ValueError: c("root resolve", True)

    # --- Discovery + dynamic binding of a discovered program
    (root / "toolmod.py").write_text("def double(x):\n    return x * 2\n")
    spec = {"openapi": "3.0.0", "info": {"title": "T"}, "paths": {
        "/items/{id}": {"get": {"operationId": "getItem"}},
        "/items": {"post": {"operationId": "makeItem"}}}}
    (root / "openapi.json").write_text(json.dumps(spec))
    (root / ".env").write_text("NEVER_READ=" + secrets.token_hex(8))
    sw = S.Swarm([root], registry_file=root / "capabilities.json")
    disc = sw.discover()
    c("discovery files/dirs", any(x["path"] == "toolmod.py" for x in disc["files"]) and "a" in disc["directories"])
    c("discovery read/write paths", "toolmod.py" in disc["readPaths"] and "toolmod.py" in disc["writePaths"])
    c("discovery program functions", disc["programs"]["toolmod.py"]["functions"] == ["double"])
    c("discovery endpoints+protocols", {e["operationId"] for e in disc["endpoints"]} == {"getItem", "makeItem"}
      and "HTTP/REST" in disc["protocols"] and disc["networkGateways"])
    c("secret named not read", any(x["path"] == ".env" for x in disc["inaccessible"])
      and "NEVER_READ" not in json.dumps(disc))
    c("dynamic bind+execute discovered", sw.execute("ROUTE-1", "program:toolmod.py:double", 21)["result"] == 42)

    # --- Dynamic permissioning, scope request, sibling routing
    sw.broadcast("ATLAS", 2, "Monitor"); sw.broadcast("ROUTE-1", 2, "Executor")
    denied = sw.execute("ATLAS", "file.create", "x.txt", "x")
    c("missing scope -> request packet", denied["scopeRequest"]["status"] == "REQUESTED"
      and denied["scopeRequest"]["scope"] == "file:create")
    sib = sw.route_to_sibling("ATLAS", "file.create", "sib.txt", "made by sibling")
    c("sibling routing", sib["ok"] and sib["sibling"] == "ROUTE-1" and (root / "sib.txt").exists())
    sw.perms.grant("ATLAS", "file:create")
    c("permission granted as data", sw.execute("ATLAS", "file.create", "g.txt", "g")["ok"])
    c("orchestrator route exact node", sw.route("file.create") in ("ATLAS", "ROUTE-1") and sw.route("ledger.read"))
    reg = sw.save_registry()
    c("registry broadcast file", json.loads((root / "capabilities.json").read_text())["nodes"]["ROUTE-1"]["role"] == "Executor"
      and "program:toolmod.py:double" in reg["tools"])
    mem = {}
    sw.execute("ROUTE-1", "file.update", "g.txt", "g2", resource="file:g.txt", planet="social", memory=mem)
    c("lease+memory lesson", mem["social"] and "capability" in mem["social"][0]["kind"])

    # --- API client: bearer from env (never logged), OpenAPI dynamic,
    #     429 retry, fallback, OAuth, webhook, S3 mock
    dummy = secrets.token_hex(16); os.environ["OC_TEST_TOKEN"] = dummy
    os.environ["OC_TEST_ID"] = secrets.token_hex(6); os.environ["OC_TEST_SECRET"] = secrets.token_hex(6)
    os.environ["OC_S3_ACCESS_KEY"] = secrets.token_hex(6); os.environ["OC_S3_SECRET_KEY"] = secrets.token_hex(6)
    seen = {"auth": None, "hits": 0}; store = {}
    def item(body, headers, path):
        seen["auth"] = headers.get("Authorization"); return 200, {"id": path.rsplit("/", 1)[-1], "ok": True}
    def flaky(body, headers, path):
        seen["hits"] += 1
        return (429, {"slow": True}) if seen["hits"] == 1 else (200, {"ok": True})
    def token(body, headers, path): return 200, {"access_token": dummy, "expires_in": 3600}
    def s3(body, headers, path):
        return 200, {"n": 1}
    routes = {("GET", "/items/7"): item, ("POST", "/items"): lambda b, h, p: (201, {"made": b}),
              ("GET", "/flaky"): flaky, ("POST", "/token"): token, ("GET", "/data"): item}
    hooks = {"/hook": lambda b, h, p: (200, {"hooked": b})}
    srv = S.RESTServer(routes, hooks)
    auth = S.AuthManager(); auth.register("t", "bearer", env="OC_TEST_TOKEN")
    auth.register("o", "oauth", token_url=srv.url + "/token", client_id_env="OC_TEST_ID", client_secret_env="OC_TEST_SECRET")
    api = S.UniversalAPIClient(auth)
    conn = S.OpenAPIConnector(spec, api, base=srv.url, service="t")
    r = conn.execute("getItem", path_params={"id": 7})
    c("openapi dynamic endpoint", r["status"] == 200 and r["body"]["id"] == "7")
    c("bearer injected from env", seen["auth"] == "Bearer " + dummy)
    c("token never logged/described", dummy not in json.dumps(r) and dummy not in json.dumps(auth.describe()))
    c("openapi POST serialization", conn.execute("makeItem", body={"a": 1})["body"] == {"made": {"a": 1}})
    c("429 rate-limit retry", api.request("GET", srv.url + "/flaky")["attempts"] == 2)
    c("fallback alternative endpoint", api.with_fallback("GET", [srv.url + "/nope", srv.url + "/items/7"])["status"] == 200)
    c("oauth client credentials", api.request("GET", srv.url + "/data", service="o")["status"] == 200)
    c("webhook listener+emitter", S.emit_webhook(srv.url + "/hook", {"e": 1})["body"] == {"hooked": {"e": 1}})
    # S3-compatible against a local mock store
    class S3Mock(S.RESTServer): pass
    def put(b, h, p): store[p] = b; return 200, {}
    def get(b, h, p): return 200, store.get(p, {})
    def dele(b, h, p): store.pop(p, None); return 200, {}
    s3srv = S.RESTServer({("PUT", "/bkt/k.json"): put, ("GET", "/bkt/k.json"): get, ("DELETE", "/bkt/k.json"): dele})
    cloud = S.S3Files(endpoint=s3srv.url, bucket="bkt")
    cloud.create("k.json", json.dumps({"cloud": 1}))
    c("s3 mock put/get", json.loads(cloud.read("k.json")) == {"cloud": 1})
    c("s3 mock delete", cloud.delete("k.json")["status"] == 200 and not store)

    # --- WebSocket, IPC, broker, gRPC/broker status honesty
    ws = S.WebSocketServer(lambda m: "echo:" + m)
    c("websocket real", S.websocket_call(ws.url, "ping") == "echo:ping"); ws.stop()
    ipc = S.IPCServer(root / "oc.sock", lambda m: {"got": m["x"] + 1})
    c("ipc socket real", S.ipc_call(root / "oc.sock", {"x": 1}) == {"got": 2}); ipc.stop()
    broker = S.LocalBroker(); got = []; broker.subscribe("t", got.append); broker.publish("t", {"m": 1})
    c("local broker", got == [{"m": 1}] and broker.consume("t") == {"m": 1})
    c("grpc status honest", "NOT installed" in S.GRPCAdapter().status() or S.GRPCAdapter().status() == "installed")
    c("external broker status honest", "installed" in S.BrokerAdapter("amqp").status())
    srv.stop(); s3srv.stop()
    for k in ("OC_TEST_TOKEN", "OC_TEST_ID", "OC_TEST_SECRET", "OC_S3_ACCESS_KEY", "OC_S3_SECRET_KEY"):
        os.environ.pop(k, None)

# --- Real OC integration: HQ + triads broadcast, ledger tool
real = S.build_swarm(registry_file=Path(tempfile.mkdtemp()) / "capabilities.json")
c("57 nodes broadcast", len(real.nodes) == 57)  # Ace + HQ 3 + 2 checkers + 51 natives
c("native seats", sum(1 for d in real.nodes.values() if d["level"] == 6) == 51)
c("real discovery", len(real.discovery["programs"]) >= 20 and len(real.discovery["files"]) > 300)
c("ledger tool", real.execute("ATLAS", "ledger.read")["result"]["runs"] is not None)
c("system prompt directives", all(x in (S.FAC / "swarm_system_prompt.md").read_text() for x in
  ("tool discovery", "dynamic permissioning", "interface mapping", "MAXIMAL CAPABILITY", "capabilities.json")))
print(f"swarm-capability {n-f}/{n}"); sys.exit(1 if f else 0)
