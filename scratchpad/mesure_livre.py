"""Mesure la structure du livre : volume, sections, sous-sections par chapitre."""
import glob
import io
import os

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters"
lignes = []
total_octets = 0
total_sec = 0
for chemin in sorted(glob.glob(os.path.join(RACINE, "*.tex"))):
    texte = io.open(chemin, encoding="utf-8", errors="replace").read()
    sections = texte.count("\\section{")
    sous = texte.count("\\subsection{")
    if sections == 0 and sous == 0:
        continue                      # fragments inclus par un autre fichier
    total_octets += len(texte)
    total_sec += sections
    lignes.append((os.path.basename(chemin), len(texte), sections, sous))

print("%-32s %9s %5s %6s" % ("fichier", "octets", "sec.", "sous-s."))
for nom, taille, sec, sous in lignes:
    print("%-32s %9d %5d %6d" % (nom, taille, sec, sous))
print("-" * 58)
print("%-32s %9d %5d" % ("TOTAL (chapitres)", total_octets, total_sec))
print()
print("soit environ %d pages de source a 3 000 octets la page" % (total_octets / 3000))
