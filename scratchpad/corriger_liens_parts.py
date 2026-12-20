"""Corrige les :doc: internes entre pages composants_cta_*."""
import io
import os

SRAC = r"docs/source/003-ahu_modules"
CIBLES = ("airport", "air_neuf", "melange", "recuperateur_plaques",
          "recuperateur_roue", "humidificateur", "capteur_air")

for nom in sorted(os.listdir(SRAC)):
    if not nom.endswith(".rst"):
        continue
    chemin = os.path.join(SRAC, nom)
    t = io.open(chemin, encoding="utf-8").read()
    avant = t
    for cible in CIBLES:
        t = t.replace(":doc:`%s`" % cible, ":doc:`composants_cta_%s`" % cible)
    if t != avant:
        io.open(chemin, "w", encoding="utf-8", newline="").write(t)
        n = sum(1 for a, b in zip(avant.split("\n"), t.split("\n")) if a != b)
        print("%-42s %d ligne(s)" % (nom, n))
print("fait")
