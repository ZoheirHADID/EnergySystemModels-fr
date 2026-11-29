"""Ajoute l'item 22 (groupe froid a charge partielle) au tableau A faire."""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels\sprint\loop-energysystemmodels.md"
t = io.open(CHEMIN, encoding="utf-8", errors="replace", newline="").read()

LIGNE = (
    "| 22 | **Groupe froid reel : variabilite du COP avec le taux de charge** "
    "(question de Zoheir, 2026-11-28) — le cycle `Chiller` n'a **aucune** notion "
    "de taux de charge : mesure en reduisant le debit de frigorigene, l'EER reste "
    "**strictement constant** (5,350 a 100 %, 75 %, 50 % et 25 %). Un cycle mis a "
    "l'echelle n'est pas un groupe a charge partielle. Quatre causes distinctes : "
    "rendement du compresseur, ecart de temperature des echangeurs qui se creuse, "
    "auxiliaires a part fixe, tout-ou-rien sous le seuil de modulation. "
    "**Fait 2026-11-28** (commit `8449dc3e`) : `ChillerPerf/part_load.py` — "
    "`CourbePLR` (points mesures, interpolation par morceaux, extrapolation a plat "
    "signalee) et `GroupeFroidChargePartielle` (auxiliaires fixe et variable, "
    "seuil de coupure). Exemple : EER global 4,540 a 100 % contre 3,004 a 25 % "
    "(-34 %). 24 tests, 1 533 tests ThermodynamicCycles verts. "
    "**Reste** : (a) `eta_is` fonction du debit pour le compresseur seul "
    "(lot (f), Winandy 2002 et Lemort 2009 sont sur disque) ; (b) nœud PyqtSimulator "
    "prenant `Q_demande` en entree (ou une serie chronologique) et rendant PLR, EER "
    "instantane, W, arrets ; (c) **normes a acquerir** : AHRI 550/590, EN 14511, "
    "Hydeman et al. 2002, Braun-Klein-Mitchell 1989 — aucun coefficient n'a ete "
    "fourni sans source | Zoheir | en cours |\r\n"
)

# on insere juste avant la fin du tableau (premiere ligne vide apres l'item 21)
i = t.find("| 21 |")
if i < 0:
    raise SystemExit("item 21 introuvable")
# fin de la ligne de l'item 21, en gerant CRLF
fin = t.find("\n", i)
if fin < 0:
    raise SystemExit("fin de ligne introuvable")
t = t[:fin + 1] + LIGNE.replace("\r\n", "\n") + t[fin + 1:]
io.open(CHEMIN, "w", encoding="utf-8", newline="").write(t)

j = t.find("| 22 |")
ligne = t[j:t.find("\n", j)]
print("barres de l'item 22 :", ligne.count("|"))

