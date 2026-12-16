"""Natural Explorers (owner, Dec 15 2026): 1% of each species sometimes
explores if not actively working. Fractions carry across runs for small
species. Approved recorded/public topics only, hashes, Hands, energy."""
import hashlib, json, re

def quota(n, run):
    return (run + 1) * n // 100 - run * n // 100

def explore(state, designs, topics, made):
    run = state["runs"]; busy = {m["maker"] for m in made} | {m["checker"] for m in made}
    agents = sorted({d.get("maker") for d in designs} | {d.get("checker") for d in designs} - {None})
    pops = [
        ("named-agent", [{"id": a, "planet": "command", "active": a in busy} for a in agents if a]),
        ("workers", [{"id": a, "planet": pid, "active": a in busy}
                      for pid,w in (state.get("planetWork") or {}).items() for a in w.get("workers",[])]),
        ("natives", [{"id": "natives:" + p, "planet": p,
                      "active": p in {m["planet"] for m in made}} for p in topics]),
        ("drone-pool", [{"id": f"drones:{p}:{i}", "planet": p, "active": False}
                        for p in topics for i in range(180)]),
    ]
    sources = [dict(t, planet=p) for p, ts in topics.items() for t in ts if t.get("url")]
    out, species = [], []
    for name, members in pops:
        q = quota(len(members), run)
        idle = [m for m in members if not m["active"]]
        idle.sort(key=lambda m: hashlib.sha256(f"{run}:explore:{m['id']}".encode()).hexdigest())
        picked = idle[:q]
        species.append({"species": name, "population": len(members), "onePercent": len(members)/100,
                        "quotaThisRun": q, "idle": len(idle), "picked": len(picked),
                        "plain": "fraction carries across runs" if len(members) < 100 else "1% this run"})
        for m in picked:
            seed = f"{run}:natural-explorer:{m['id']}"
            h = int(hashlib.sha256(seed.encode()).hexdigest()[:12], 16)
            src = sources[h % len(sources)] if sources else None
            sh = hashlib.sha256(json.dumps(src, sort_keys=True).encode()).hexdigest()[:16] if src else None
            terms = sorted(set(re.findall(r"[a-z0-9]{4,}", str((src or {}).get("title","")).lower())))
            out.append({"id": m["id"], "species": name, "planet": m["planet"], "run": run, "seed": seed,
                        "wasIdle": True, "activeJobStolen": False, "energyCost": 3,
                        "found": ({"title": src.get("title"), "url": src.get("url"),
                                   "planet": src.get("planet"), "sourceHash": sh, "approved": True}
                                  if src else None),
                        "hands": {"right": {"receipt": {"recorded": 1 if src else 0, "public": 1 if src else 0},
                                            "honest": "approved recorded topic only" if src else "none invented"},
                                  "left": {"receipt": {"indexed": 1 if src else 0, "terms": len(terms)},
                                           "cues": {"trails": m["planet"] + " data trail", "tools": ["index","packet"]}}},
                        "trail": {"deposit": "scent on " + m["planet"] + " data trail" if src else "none",
                                  "advisory": True},
                        "wordOfMouth": ({"origin": m["planet"], "sourceHash": sh,
                                         "check": "Echo/SEAL-1 before acting"} if src else None)})
    return {"run": run, "rate": .01, "species": species, "explorers": out,
            "lore": "Dec 15, 2026, Supreme Grand Architect: 1% of each species sometimes explores if idle."}
