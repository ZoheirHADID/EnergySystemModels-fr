"""Un exemple qui MONTRE une scene la fait-il CALCULER ?

Pour chaque block examplebox contenant 'figure/scene', on regarde s'il contient
aussi une mention du noeud ou de PyqtSimulator. Sinon, la scene illustre mais le
calcul vient d'un listing : c'est le point a mesurer.
"""
import glob
import io
import re

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters"
blocs = []
for chemin in glob.glob(RACINE + r"\*.tex"):
    texte = io.open(chemin, encoding="utf-8", errors="replace").read()
    nom = chemin.split("\\")[-1]
    # decoupe grossiere sur les environments examplebox
    for m in re.finditer(r"\\begin\{examplebox\}(.*?)\\end\{examplebox\}", texte, re.S):
        blocs.append((nom, m.group(1)))

print("blocs examplebox analyses :", len(blocs))
avec_scene = [b for b in blocs if "figures/scenes/" in b[1]]
avec_listing = [b for b in blocs if "lstlisting" in b[1]]
print("  dont avec une figure de scene  :", len(avec_scene))
print("  dont avec un listing Python    :", len(avec_listing))
print()
print("exemples qui MONTRENT une scene ET gardent un listing (calcul hors IHM) :")
for nom, contenu in avec_scene:
    if "lstlisting" in contenu:
        titre = re.search(r"textbf\{([^}]{5,90})\}", contenu)
        print("  %-26s %s" % (nom, (titre.group(1) if titre else "(sans titre)")[:70]))
print()
print("exemples qui montrent une scene SANS listing (calcul par la scene) :")
for nom, contenu in avec_scene:
    if "lstlisting" not in contenu:
        titre = re.search(r"textbf\{([^}]{5,90})\}", contenu)
        print("  %-26s %s" % (nom, (titre.group(1) if titre else "(sans titre)")[:70]))
