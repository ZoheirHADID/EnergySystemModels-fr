"""Restaure la section Anciennes versions, oubliee au decoupage."""
import io

SRC = "docs/source/003-ahu_modules/composants_cta_parts/"
import subprocess

origine = subprocess.run(
    ["git", "show", "HEAD:docs/source/003-ahu_modules/composants_cta.rst"],
    capture_output=True, cwd=r"A:\OneDrive\_Github_\energysystemmodels-fr")
L = origine.stdout.decode("utf-8").split("\n")

# section "Anciennes versions" : de l'ancre a la veille de "Parametres"
debut = next(i for i, l in enumerate(L) if l.startswith(".. _composants_cta_old:"))
fin = next(i for i, l in enumerate(L) if l.startswith("Paramètres à personnaliser"))
bloc = L[debut:fin]

# on remplace l'ancre de section par une ancre de page et un titre de niveau 1
corps = bloc[2:]                       # saute l'ancre et la ligne vide
titre = corps[0]
souligne = "=" * len(titre)
corps = corps[1:]                      # saute le titre d'origine
corps = corps[1:]                      # saute son soulignement

# les :ref: internes pointent vers les pages decoupees
remplacements = {
    ":ref:`composants_cta_freshair`": ":doc:`air_neuf`",
    ":ref:`composants_cta_airmix`": ":doc:`melange`",
}
texte = "\n".join(corps)
for avant, apres in remplacements.items():
    texte = texte.replace(avant, apres)

sortie = [".. _composants_cta_old:", "", titre, souligne, ""] + texte.split("\n")
io.open(SRC + "anciennes_versions.rst", "w", encoding="utf-8",
        newline="").write("\n".join(sortie).rstrip() + "\n")
print("anciennes_versions.rst :", len(sortie), "lignes")
