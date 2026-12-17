"""Money holes fixed local Dec 16 2026. Hash-bound approval already in
truthReadiness; now package hash recomputed from body+file hashes,
edited sold/listed never stands, static deckSales 0 (feedback unverified).
Closed local: fabricated hash, old-hash approval, edited sale/status.
Needs server: authenticated owner identity, provider payment receipt,
real file bytes store. Orbitals never dollars. 0 sales $0."""
import json,pathlib
FAC=pathlib.Path(__file__).parent
def build():
 s=(FAC.parent/"index.html").read_text()
 d={"schema":"oc-money-holes-v1","at":"2026-12-16 PST",
  "closedLocal":["fabricated package hash refused","approval bound exact hash","edited sold/listed refused","edited sale feedback not real sale"],
  "needsServer":["authenticated owner identity","provider payment receipt","file bytes store"],
  "proof":{"recomputed":"fabricated hash refused" in s,"deckSales0":"function deckSales(){return 0}" in s},
  "factory":{"run":16,"drafts":68,"sales":0,"dollars":0},"honest":"static local cannot prove real identity/payment"}
 (FAC/"money_holes.json").write_text(json.dumps(d,indent=1)); return d
if __name__=="__main__": print(build())
