"""Toutes les occurrences de 'nef{' et leur contexte en codes de caracteres."""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\02-approvisionnement.tex"
texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

pos = 0
while True:
    i = texte.find("nef{", pos)
    if i < 0:
        break
    print("pos %6d  codes avant : %s" % (i, [ord(c) for c in texte[i - 6:i]]))
    pos = i + 1
print("total 'nef{' :", texte.count("nef{"))

