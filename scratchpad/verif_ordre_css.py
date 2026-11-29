"""La feuille locale est-elle chargée APRÈS celle du thème (donc prioritaire) ?"""
import io
import re

html = io.open("docs/_build/html/011-cee/index.html", encoding="utf-8").read()
liens = re.findall(r'<link[^>]+href="([^"]+)"', html)
ordre = [l for l in liens if l.endswith(".css") or ".css?" in l]
print("ordre de chargement :")
for i, l in enumerate(ordre, 1):
    print("  %d. %s" % (i, l))
print("locale après le thème :",
      any("esm_pleine" in l for l in ordre) and
      ordre.index(next(l for l in ordre if "esm_pleine" in l)) >
      ordre.index(next(l for l in ordre if "theme.css" in l)))
