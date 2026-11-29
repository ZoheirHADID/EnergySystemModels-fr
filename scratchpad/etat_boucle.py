"""Quels items de la boucle sont encore ouverts ? (tableau A faire seulement)"""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels\sprint\loop-energysystemmodels.md"
t = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

debut = t.find("| # | Item | Origine | Statut |")
if debut < 0:
    raise SystemExit("tableau A faire introuvable")

ouverts, faits = [], 0
for ligne in t[debut:].splitlines():
    if not ligne.startswith("| "):
        if ouverts or faits:
            break
        continue
    cols = [c.strip() for c in ligne.split("|")]
    if len(cols) < 5:
        continue
    num, item, statut = cols[1], cols[2], cols[-2]
    if num in ("#", "") or set(num) <= set("-"):
        continue
    if "\u2705" in statut:
        faits += 1
        continue
    ouverts.append((num, item[:70], statut[:80]))

propre = lambda s: s.encode("ascii", "replace").decode("ascii")
print("faits : %d, ouverts : %d\n" % (faits, len(ouverts)))
for num, item, statut in ouverts:
    print("%-4s %s" % (num, propre(item)))
    print("     %s" % propre(statut))

