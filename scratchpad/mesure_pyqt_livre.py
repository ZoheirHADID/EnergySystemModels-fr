"""Combien d'exemples du livre passent par PyqtSimulator, et combien montrent la scene ?

Deux mesures distinctes, parce que ce sont deux exigences differentes :
  1. la scene EST-ELLE UTILISEE (calcul fait par un noeud) ?
  2. la scene EST-ELLE MONTREE (figure exportee) ?
Un exemple peut calculer par un noeud sans montrer la figure, et inversement.
"""
import glob
import io
import re

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters"
chapitres = {}
for chemin in glob.glob(RACINE + r"\*.tex"):
    chapitres[chemin.split("\\")[-1]] = io.open(
        chemin, encoding="utf-8", errors="replace").read()

total_exemples = 0
total_listings = 0
total_scenes_fig = 0
total_pyqt = 0

print("%-28s %6s %7s %7s %7s" % ("chapitre", "exemp.", "listings", "figures", "PyqtSim"))
print("-" * 60)
for nom, texte in sorted(chapitres.items()):
    exemples = len(re.findall(r"\\begin\{examplebox\}", texte))
    listings = len(re.findall(r"\\begin\{lstlisting\}", texte))
    scenes = len(re.findall(r"figures/scenes/[\w\-]+\.svg", texte))
    pyqt = len(re.findall(r"PyqtSimulator", texte))
    if exemples == 0 and listings == 0 and scenes == 0:
        continue
    total_exemples += exemples
    total_listings += listings
    total_scenes_fig += scenes
    total_pyqt += pyqt
    print("%-28s %6d %7d %7d %7d" % (nom[:28], exemples, listings, scenes, pyqt))

print("-" * 60)
print("%-28s %6d %7d %7d %7d" % ("TOTAL", total_exemples, total_listings,
                                 total_scenes_fig, total_pyqt))
print()
print("scenes distinctes citees :",
      len({s for t in chapitres.values()
           for s in re.findall(r"figures/scenes/[\w\-]+\.svg", t)}))
