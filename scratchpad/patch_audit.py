import io

p = "docs/source/010-achat-energie/guide_audit_facture.rst"
t = io.open(p, encoding="utf-8").read()
B = chr(96) * 2
t = t.replace("un `DataFrame` par section", "un %sDataFrame%s par section"
              % (B, B), 1)
t = t.replace("`df` en r\u00e9capitulatif", "%sdf%s en r\u00e9capitulatif"
              % (B, B), 1)
io.open(p, "w", encoding="utf-8", newline="").write(t)
print(t.count(B))
