#!/usr/bin/env python3
"""OC Print Forge preflight. Dec 16, 2026 12:29 PM PST.

Ace outside is Master Swarm Orchestrator. Zero LLM agents inside OC; no
CAD Coder or vision model claimed live. Print Forge is PREFLIGHT ONLY:
no printer, filament or test print recorded. Deterministic work order,
parametric OpenSCAD for one safe original object, static checks. Absent
tools stay BLOCKED; no faked STL, watertight, time, filament or render.
"""
import hashlib,importlib.util,json,shutil
from pathlib import Path
FAC=Path(__file__).resolve().parent
RESEARCH={"checked":"2026-12-16 12:29 PST","timezone":"America/Los_Angeles","sources":[
 {"date":"2026-11-16","url":"https://skillmd.com/skills/ksprashu/cad","ingredient":"params first, mm, Z=0, manifold/bbox/overhang gates, visual check"},
 {"date":"2026-12-01","url":"https://framesfield.com/guides/ai-parametric-code-cad-mcp-and-watertight-3d-printing-guide","ingredient":"unitless STL footgun, pre-slice manifold auditor, slicer only after pass"}],
 "rule":"ingredients only, OC recipe; claims unverified"}
WORK_ORDER={"schema":"oc-print-work-order-v1","product_id":"PF-PREFLIGHT-001",
 "object":"original parametric cable comb blank","niche":"internal preflight drill only",
 "dimensions_mm":{"x":60.0,"y":20.0,"z":8.0},"wall_thickness_mm":2.4,
 "tolerance_mm":0.3,"slots":4,"slot_width_mm":5.0,"bed_z_mm":0.0,"fn":64,
 "thresholds":{"max_print_hours":"UNKNOWN_UNTIL_SLICER","max_filament_g":"UNKNOWN_UNTIL_SLICER",
  "supports":"UNKNOWN_UNTIL_SLICER"},
 "inputsRule":"dimensions and thresholds are explicit work-order inputs, not market claims",
 "maker":"printforge natives","checker":"VERA Threshold","rights":"UNKNOWN",
 "ip":"original simple geometry; no protected design, logo or character",
 "status":"PREFLIGHT_ONLY"}
def scad(w=WORK_ORDER):
 d=w["dimensions_mm"]
 return f"""// OC Print Forge preflight, original parametric blank. Units: mm.
x={d['x']}; y={d['y']}; z={d['z']}; wall={w['wall_thickness_mm']};
slots={w['slots']}; slot_w={w['slot_width_mm']}; $fn={w['fn']};
difference() {{
  cube([x,y,z]);
  for(i=[0:slots-1])
    translate([wall+i*(slot_w+wall), wall, wall])
      cube([slot_w, y-2*wall, z]);
}}
"""
def validate(w):
 e=[]; d=w.get("dimensions_mm",{})
 if set(d)!={"x","y","z"} or any(not isinstance(v,(int,float)) or v<=0 for v in d.values()): e.append("dimensions_mm positive x/y/z required")
 if w.get("bed_z_mm")!=0.0: e.append("Z=0 bed required")
 if w.get("wall_thickness_mm",0)<1.2: e.append("wall below 1.2mm preflight floor")
 if w.get("maker")==w.get("checker"): e.append("maker never checks own work")
 if w.get("status")!="PREFLIGHT_ONLY": e.append("Print Forge preflight only")
 if d and w.get("slots",0)*(w.get("slot_width_mm",0)+w.get("wall_thickness_mm",0))+w.get("wall_thickness_mm",0)>d.get("x",0): e.append("slots exceed x bounds")
 if any(k in json.dumps(w).lower() for k in ("disney","nike","protected logo")): e.append("protected design refused")
 return e
def tools():
 return {"openscad":shutil.which("openscad"),"prusaSlicer":shutil.which("prusa-slicer") or shutil.which("PrusaSlicer"),
  "trimesh":bool(importlib.util.find_spec("trimesh"))}
def repair(w,attempts):
 # exact errors, 3 strikes to MARLO/human, truth never deleted
 out=[]
 for i,a in enumerate(attempts[:3],1): out.append({"attempt":i,"exactError":validate(a)})
 return {"attempts":out,"fate":"MARLO/human hold" if out and out[-1]["exactError"] else "PASS static",
  "truthDeleted":0,"cancelled":False}
def build(write=True):
 t=tools(); code=scad(); errs=validate(WORK_ORDER)
 bad=[{**WORK_ORDER,"bed_z_mm":2.0},{**WORK_ORDER,"wall_thickness_mm":0.4},
      {**WORK_ORDER,"checker":"printforge natives"},{**WORK_ORDER,"status":"BUYER_READY"},
      {**WORK_ORDER,"slots":20},{**WORK_ORDER,"object":"protected logo stand"}]
 gates={"schemaStaticGeometry":"PASS" if not errs else errs,
  "openscadCompileSTL":"BLOCKED tool absent" if not t["openscad"] else "available, not run in this preflight",
  "trimeshWatertightBounds":"BLOCKED tool absent" if not t["trimesh"] else "PARTIAL no STL",
  "prusaSlicerTimeFilament":"BLOCKED tool absent" if not t["prusaSlicer"] else "PARTIAL no STL",
  "visualFourRenders":"BLOCKED no renders, no vision LLM inside OC",
  "printerFilamentTestPrint":"BLOCKED none recorded"}
 out={"schema":"oc-print-forge-preflight-v1","at":"2026-12-16 12:29 PST","research":RESEARCH,
  "redTeam":["Ace outside orchestrator; zero LLM agents inside OC","preflight only, no product or sale",
   "absent tools BLOCKED, never faked","3 strikes MARLO/human, never cancel/delete",
   "explicit dimensions, UNKNOWN slicer thresholds","maker/checker separate, rights UNKNOWN"],
  "workOrder":WORK_ORDER,"openscad":code,"openscadHash":hashlib.sha256(code.encode()).hexdigest(),
  "tools":t,"gates":gates,
  "jobTree":{"planet":"printforge","natives":"printforge natives","rings":["outer work order","middle parametric code","inner VERA static gates","core recorded truth"],
   "cycle":"fixed track, moving planet; backbone connected, tree consent unchanged"},
  "proof":{"staticPass":not errs,"badCases":[validate(b) for b in bad],
   "repairThreeStrikes":repair(WORK_ORDER,bad[:3]),"vera":"PASS static preflight only, without rewriting"},
  "filterRows":[{"system":"print-forge","id":"PF-PREFLIGHT-001","text":"Print Forge preflight work order and OpenSCAD blank. Compile, STL, slicer, renders and test print BLOCKED.",
   "status":"PREFLIGHT_ONLY","who":"printforge natives","planet":"printforge","gate":"preflight","when":"2026-12-16","visibility":"shared",
   "speak":"Print Forge preflight only. No printer, filament or test print.","kind":"preflight"}],
  "historyEntries":[{"id":"2026-12-16-print-forge-preflight","at":"2026-12-16","kind":"print-forge",
   "text":"Dec 16, 2026 recorded: Print Forge got a deterministic work order and parametric OpenSCAD preflight; compile, STL, slicer, renders and test print stayed BLOCKED.","evidence":"factory/print_forge_preflight.json"}],
  "factory":{"run":16,"drafts":68,"scoreCapped":79,"rights":"UNKNOWN","humanRehearsal":"not done","buyerReady":0,"sales":0,"dollars":0},
  "honest":"preflight only; no STL, watertight, G-code, print time, filament, render, printer, test print, buyer-ready or sale",
  "nextProof":"owner-approved tool install or printer profile, then compile and mesh audit"}
 if write:
  (FAC/"print_forge_preflight.json").write_text(json.dumps(out,indent=1,sort_keys=True)+"\n")
  (FAC/"print_forge_preflight.scad").write_text(code)
  (FAC/"PRINT-FORGE-PREFLIGHT.md").write_text("# Print Forge Preflight\n\n"+out["honest"]+
   "\n\nWork order `PF-PREFLIGHT-001`, original parametric cable comb blank, 60 x 20 x 8 mm, Z=0. "
   "Static gates pass. OpenSCAD compile/STL, trimesh, PrusaSlicer, four renders, printer and test print: **BLOCKED** as recorded in JSON.\n")
 return out
if __name__=="__main__":
 d=build(); print(d["gates"],d["honest"])
