"""Inventaire : chapitre, libelles, sections de chaque fichier de chapters/."""
import glob
import io
import os
import re

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters"
for chemin in sorted(glob.glob(os.path.join(RACINE, "*.tex"))):
    texte = io.open(chemin, encoding="utf-8", errors="replace").read()
    chap = re.search(r"\\chapter\{([^}]*)\}", texte)
    labels = re.findall(r"\\label\{(chap:[^}]*)\}", texte)
    sections = re.findall(r"\\section\{([^}]*)\}", texte)
    if not chap and not sections:
        continue
    print("%-30s %-42s %s" % (
        os.path.basename(chemin),
        (chap.group(1)[:40] if chap else "(pas de chapitre)"),
        labels))
    for s in sections:
        print("      - " + s[:80])
