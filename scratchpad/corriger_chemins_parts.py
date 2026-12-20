"""Corrige les chemins relatifs des pages deplacees dans composants_cta_parts/."""
import io
import os
import re

DOSSIER = "docs/source/003-ahu_modules/composants_cta_parts/"

# documents du chapitre 003-ahu_modules (un cran au-dessus du sous-dossier)
DOCs_CHAPITRE = ("batteries", "cta_air_neuf", "generic_ahu", "air_humide",
                 "refroidisseur_evaporatif", "nomenclature", "composants_cta")
# documents d'autres chapitres (deux crans)
DOCs_RACINE = ("interface/noeuds", "interface/scenes", "gui_tools",
               "001-heat_transfer/index", "001-heat_transfer/reseau_thermique",
               "004-hydraulic/index")

modifs = 0
for nom in sorted(os.listdir(DOSSIER)):
    if not nom.endswith(".rst"):
        continue
    chemin = DOSSIER + nom
    t = io.open(chemin, encoding="utf-8").read()
    avant = t

    # images : ../images -> ../../images
    t = t.replace(":doc:`../images", ":doc:`../../images")
    t = t.replace("image:: ../images", "image:: ../../images")
    t = t.replace("figure:: ../images", "figure:: ../../images")
    t = t.replace("«1px»", "")

    # :doc:`xxx` d'un document du chapitre -> :doc:`../xxx`
    for doc in DOCs_CHAPITRE:
        t = t.replace(":doc:`%s`" % doc, ":doc:`../%s`" % doc)
    # :doc:`../chapitre/doc` -> :doc:`../../chapitre/doc`
    for doc in DOCs_RACINE:
        t = t.replace(":doc:`../%s`" % doc, ":doc:`../../%s`" % doc)

    if t != avant:
        io.open(chemin, "w", encoding="utf-8", newline="").write(t)
        n = sum(1 for a, b in zip(avant.split("\n"), t.split("\n")) if a != b)
        print("%-28s %d ligne(s)" % (nom, n))
        modifs += 1
print("fichiers modifies :", modifs)
