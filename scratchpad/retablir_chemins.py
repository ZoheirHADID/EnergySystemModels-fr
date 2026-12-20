"""Retablit les chemins relatifs d'origine (pages remontees au niveau du chapitre)."""
import io
import os

SRAC = r"docs/source/003-ahu_modules"

CHAPITRE = ("batteries", "cta_air_neuf", "generic_ahu", "air_humide",
            "refroidisseur_evaporatif", "nomenclature", "composants_cta")
RACINE = ("interface/noeuds", "interface/scenes", "gui_tools",
          "001-heat_transfer/index", "001-heat_transfer/reseau_thermique",
          "004-hydraulic/index")

modifies = 0
for nom in sorted(os.listdir(SRAC)):
    if not nom.endswith(".rst"):
        continue
    chemin = os.path.join(SRAC, nom)
    t = io.open(chemin, encoding="utf-8").read()
    avant = t

    # images : on remonte d'un cran de moins
    t = t.replace("image:: ../../images", "image:: ../images")
    t = t.replace("figure:: ../../images", "figure:: ../images")

    # :doc:`../../chapitre/doc` -> :doc:`../chapitre/doc`
    for doc in RACINE:
        t = t.replace(":doc:`../../%s`" % doc, ":doc:`../%s`" % doc)
    # :doc:`../doc_du_chapitre` -> :doc:`doc_du_chapitre`
    for doc in CHAPITRE:
        t = t.replace(":doc:`../%s`" % doc, ":doc:`%s`" % doc)

    if t != avant:
        io.open(chemin, "w", encoding="utf-8", newline="").write(t)
        n = sum(1 for a, b in zip(avant.split("\n"), t.split("\n")) if a != b)
        print("%-42s %d ligne(s)" % (nom, n))
        modifies += 1
print("fichiers modifies :", modifies)
