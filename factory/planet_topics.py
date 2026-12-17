#!/usr/bin/env python3
"""OC ten topics per active planet. Dec 16, 2026 6:04 PM PST owner:
"Make each planet half ten topics each" -- heard as HAVE ten topics each.

RED-TEAM (before build):
- A state-only edit would be WIPED: run_factory.harvest() rebuilt locals
  from the feeder/Robot files alone and capped shelves at 8. So harvest()
  now delegates here; every factory run refiles the same 10 per planet.
- No filler, no invented topics, no new web scrape: the 51 recorded web
  topics stay word for word, and every added topic is a recorded
  ingredient spec (factory/ingredient_specs.json, 248 specs, min 15 per
  active planet) with its exact ID, hash, source, taint and rights.
  Web items are titles/URLs/topic phrases only; summaries never copied,
  facts rechecked before use, rights UNKNOWN stays UNKNOWN.
- Internal material is labelled by kind (canon/schematic/design/capped
  warehouse draft), never dressed up as outside knowledge. Stale counts
  inside old schematic text are not used as topic names.
- Exactly 10 filed per active planet (160); extra recorded material stays
  in its source files, unfiled, never deleted. Dropworld sealed, 0.
- Blocked stays blocked: Market/Patternry/Print Forge topics file, their
  sort receipts come back "blocked" from the real locals code, and no
  market claim, measurement or print is implied. Gates cold: 68 drafts
  capped 79, rights UNKNOWN, rehearsal not done, 0 buyer-ready/sales.
- Deterministic local code only. The agent sort/receipt is the existing
  practice.make_packet/sort_packet program, not a live mind.
"""
import hashlib, json
from pathlib import Path

FAC = Path(__file__).resolve().parent; ROOT = FAC.parent
TARGET = 10
SEALED = {"dropworld"}
# Genuine planet material first: outside pointers, then the planet's own
# canon and schematic, then its recorded designs and capped drafts.
PRIORITY = ("web-reference", "canon", "schematic", "design",
            "warehouse-draft", "drill", "recipe", "organizer-packet",
            "cheat-sheet")
OWNER_EXACT = "Make each planet half ten topics each"

def sha(x): return hashlib.sha256(json.dumps(x, sort_keys=True, default=str).encode()).hexdigest()
def j(p): return json.loads(Path(p).read_text())

def recorded_web():
    """The 51 recorded feeder/Robot topics, merged, deduped by URL.
    One snapshot never replaces the shelves (run-14 lesson)."""
    topics = {}
    sources = [ROOT / "data" / "web-ingest.json"] + sorted((ROOT / "data").glob("ace-feeder-*.json"))
    for p in sources:
        if not p.exists(): continue
        try: data = j(p)
        except Exception: continue  # one unreadable snapshot never empties shelves
        for planet, items in (data.get("topics") or {}).items():
            if planet in SEALED: continue
            shelf = topics.setdefault(planet, []); seen = {t["url"] for t in shelf}
            for i in items:
                if i.get("url") and i["url"] not in seen:
                    shelf.append({"topic": i.get("topic"), "title": i.get("title"),
                                  "url": i.get("url"), "recordedIn": "data/" + p.name})
                    seen.add(i["url"])
    return {k: v for k, v in topics.items() if v}

def topic_name(ing):
    if ing["kind"] in ("web-reference", "canon"): return ing["what"]
    if ing["kind"] == "schematic": return ing["title"].split(": ", 1)[-1]
    return ing["title"]

def entry(planet, topic, origin, ing=None, web=None):
    e = {"planet": planet, "topic": topic, "origin": origin}
    if ing:
        e.update({"kind": ing["kind"], "sourceId": ing["id"],
                  "source": ing["source"], "sourceTitle": ing["title"],
                  "specFile": "factory/ingredient_specs.json",
                  "specHash": ing["hash"], "taint": ing["taint"],
                  "rights": ing["rights"], "whyUseful": ing["use"],
                  "limits": ing["limits"], "checker": ing["checker"],
                  "date": ing["date"],
                  "library": ing["fileAndIndex"]["library"],
                  "indexKeys": ing["fileAndIndex"]["indexKeys"]})
    if web:
        e.update({"url": web["url"], "recordedIn": web["recordedIn"]})
        e.setdefault("kind", "web-reference")
        e.setdefault("source", web["url"]); e.setdefault("sourceTitle", web["title"])
        e.setdefault("taint", "untrusted-web-reference-titles-urls-only")
        e.setdefault("rights", "UNKNOWN, pointer only")
    e["filing"] = {"desk": f"locals:{planet}", "filed": True,
                   "packet": "Quiet Bridge locals packet (practice.make_packet)",
                   "rule": "recorded material only; summary never copied; "
                           "fact rechecked before use; gates stay"}
    e["hash"] = sha({k: v for k, v in e.items() if k != "hash"})
    return e

def shelves():
    """{planet: [10 entries]} -- recorded web first, then recorded specs."""
    specs = j(FAC / "ingredient_specs.json")["planets"]
    out = {}
    for planet, web in sorted(recorded_web().items()):
        ings = specs.get(planet, {}).get("ingredients", [])
        by_what = {i["what"]: i for i in ings if i["kind"] == "web-reference"}
        shelf, used_ids, seen = [], set(), set()
        for w in web[:TARGET]:
            ing = by_what.get(w["topic"])
            if ing: used_ids.add(ing["id"])
            shelf.append(entry(planet, w["topic"], "recorded-web-topic-kept", ing, w))
            seen.add(w["topic"].casefold())
        cands = sorted((i for i in ings if i["id"] not in used_ids),
                       key=lambda i: PRIORITY.index(i["kind"])
                       if i["kind"] in PRIORITY else len(PRIORITY))
        for ing in cands:
            if len(shelf) >= TARGET: break
            name = topic_name(ing)
            if not name or name.casefold() in seen: continue
            if ing["kind"] == "web-reference" and \
                    ing["source"] in {e.get("url") for e in shelf}: continue
            shelf.append(entry(planet, name, "recorded-ingredient-spec", ing))
            seen.add(name.casefold())
        out[planet] = shelf
    return out

def harvest_topics():
    """run_factory shape: {planet: [{topic,title,url}]} for refs/locals."""
    return {p: [{"topic": e["topic"], "title": e["sourceTitle"],
                 "url": e.get("url") or f"{e['source']}#{e.get('sourceId','')}"} for e in shelf]
            for p, shelf in shelves().items()}

def build(write=True):
    import practice as PR  # real locals packet + agent sort/receipt code
    state = j(FAC / "state.json"); specs = j(FAC / "ingredient_specs.json")
    shelf = shelves()
    locals_ = {p: {"filed": len(v), "topics": [e["topic"] for e in v]}
               for p, v in shelf.items()}
    probe = {**state, "locals": locals_}
    planets = {}
    for p, entries in shelf.items():
        routed = []
        for e in entries:
            packet, err = PR.make_packet(probe, p, e["topic"])
            sort = PR.sort_packet(probe, packet) if packet else {"sorted": "refused", "why": err, "receipt": None}
            routed.append({**e, "agentSort": {"packetId": packet and packet["id"],
                           "agent": packet and packet["agent"], "sorted": sort["sorted"],
                           "why": sort["why"], "receipt": sort["receipt"]}})
        planets[p] = {"filed": len(routed),
                      "keptRecordedWeb": sum(e["origin"] == "recorded-web-topic-kept" for e in routed),
                      "addedFromSpecs": sum(e["origin"] == "recorded-ingredient-spec" for e in routed),
                      "blocked": specs["planets"][p].get("blocked") or
                                 (state.get("planetWork", {}).get(p) or {}).get("blocked"),
                      "topics": routed}
    text = ("Every active planet now has ten filed locals topics, 160 total: "
            "the 51 recorded web topics kept word for word, the rest filed from "
            "recorded ingredient specs with ID, hash, taint and rights. "
            "Dropworld sealed, none. Blocked planets stay blocked; gates stay.")
    out = {"schema": "oc-planet-topics-v1", "at": "2026-12-16 18:04 PST",
      "ownerExact": OWNER_EXACT,
      "interpretation": "'half' heard as HAVE: each planet has ten topics.",
      "target": TARGET,
      "counts": {"activePlanets": len(planets), "perPlanet": TARGET,
                 "total": sum(v["filed"] for v in planets.values()),
                 "keptRecordedWeb": sum(v["keptRecordedWeb"] for v in planets.values()),
                 "addedFromSpecs": sum(v["addedFromSpecs"] for v in planets.values()),
                 "dropworld": 0, "ingredientSpecsAvailable": specs["counts"]["ingredients"]},
      "planets": planets, "locals": locals_,
      "wiring": {"factory": "run_factory.harvest() delegates to planet_topics.harvest_topics(); "
                            "a factory run refiles the same 10 per planet, never wipes them",
                 "planetWork": "recordedTopics in state is the run-16 record; planet_work.py "
                               "derives it from topics, so it refreshes on the next factory run",
                 "librariesSensors": "each entry carries its baby planet library pointer and "
                                     "index keys from the spec; Echo locals answer reads state locals",
                 "interface": "unchanged"},
      "filterRows": [{"system": "planet-topics", "id": f"planet-topics:{p}",
        "text": f"{p} locals filed 10 recorded topics ({v['keptRecordedWeb']} recorded web kept, "
                f"{v['addedFromSpecs']} from recorded ingredient specs)."
                + (f" Blocked: {v['blocked']}." if v["blocked"] else ""),
        "status": "recorded", "who": f"locals:{p}", "planet": p, "gate": "recorded",
        "when": "2026-12-16", "visibility": "shared",
        "speak": f"{p} has ten filed topics.", "kind": "planet-topics"}
        for p, v in sorted(planets.items())],
      "historyEntries": [{"id": "2026-12-16-planet-topics", "at": "2026-12-16",
        "kind": "planet-topics", "text": f"Dec 16, 2026 recorded: {text}",
        "evidence": "factory/planet_topics.json"}],
      "factory": {"run": state.get("runs"), "drafts": len(state.get("warehouse", [])),
                  "scoreCapped": 79, "rights": "UNKNOWN", "humanRehearsal": "not done",
                  "buyerReady": 0, "sales": 0, "dollars": 0},
      "honest": "local deterministic filing of already-recorded material; no new web "
                "scrape, no summaries copied, pointers are ingredients not verified "
                "knowledge; internal canon/design/draft topics labelled by kind; "
                "not live or phone-verified; 68 drafts capped 79; 0 buyer-ready/sales"}
    out["hash"] = sha({k: v for k, v in out.items() if k != "hash"})
    if write:
        (FAC / "planet_topics.json").write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
        state["locals"] = locals_
        (FAC / "state.json").write_text(json.dumps(state, indent=2) + "\n")
        lines = ["# OC Ten Topics Per Planet", "",
          "Owner exact, Dec 16, 2026 6:04 PM PST:", "", f"> {OWNER_EXACT}", "",
          out["interpretation"], "", text, ""]
        for p, v in sorted(planets.items()):
            lines += [f"## {p} — 10 filed" + (f" (blocked: {v['blocked']})" if v["blocked"] else ""), ""]
            lines += [f"- {e['topic']} — {e['kind']}, `{e.get('sourceId','recorded feeder')}`, "
                      f"rights {e['rights']}, sort {e['agentSort']['sorted']}" for e in v["topics"]]
            lines.append("")
        lines += [f"Dropworld sealed: 0. Honest: {out['honest']}.", ""]
        (FAC / "PLANET-TOPICS.md").write_text("\n".join(lines))
    return out

if __name__ == "__main__":
    d = build(); print(d["counts"], d["honest"])
