"""Compile le handbook deux fois et journalise le resultat dans un fichier.

Les compilations lancees directement dans le terminal ont ete interrompues par
une autre session ; ce script tourne en tache detachee et ecrit tout ce qui
compte (pages, erreurs, refs non resolues) dans compile_resultat.txt.
"""
import re
import subprocess

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook"
SORTIE = RACINE + r"\compile_resultat.txt"
LOG = RACINE + r"\compile_brut.log"

lignes = []
for passe in (1, 2):
    with open(LOG, "w", encoding="utf-8", errors="replace") as f:
        subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error",
                        "main.tex"], cwd=RACINE, stdout=f, stderr=subprocess.STDOUT)
    texte = open(LOG, encoding="utf-8", errors="replace").read()
    m = re.search(r"Output written on main\.pdf \((\d+) pages", texte)
    pages = m.group(1) if m else "ECHEC"
    erreurs = len(re.findall(r"^! ", texte, re.M))
    nonres = [l.strip() for l in texte.splitlines() if "Reference" in l and "undefined" in l]
    lignes.append("passe %d : %s pages, %d erreur(s), %d renvoi(s) non resolu(s)"
                  % (passe, pages, erreurs, len(nonres)))
    if passe == 2:
        lignes += ["    " + l[:110] for l in nonres[:10]]

open(SORTIE, "w", encoding="utf-8").write("\n".join(lignes) + "\n")
