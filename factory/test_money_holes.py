import pathlib
s=(pathlib.Path(__file__).parent.parent/"index.html").read_text()
assert "fabricated hash refused" in s and "truth.ownerApproval.packageHash===truth.packageHash" in s
assert "function deckSales(){return 0}" in s and "p.status==='sold'" not in s.split("function productDisplayState")[1][:300]
print("money holes 4/4")
