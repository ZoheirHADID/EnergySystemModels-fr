"""Rétablit les accents graves de `test_noeud_production_pv.py` dans l'item 5."""
import io

p = "sprint/loop-energysystemmodels.md"
s = io.open(p, encoding="utf-8").read()
p = "sprint/loop-energysystemmodels.md"
s = io.open(p, encoding="utf-8").read()
deb = s.index("Test ")
fin = s.index("test_noeud_production_pv.py", deb) + len("test_noeud_production_pv.py")
print("bloc actuel :", repr(s[deb:fin + 6]))
vrai = "Test `test_noeud_production_pv.py` (14)."
s = s[:deb] + vrai + s[s.index(")", fin) + 1:]
io.open(p, "w", encoding="utf-8", newline="").write(s)
print("corrigé :", vrai in io.open(p, encoding="utf-8").read())
