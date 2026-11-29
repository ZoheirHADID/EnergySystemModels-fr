"""Deplace la section BuildingRC de la page CTA vers le chapitre Bâtiment."""
import io

CHEMIN = r"docs/source/003-ahu_modules/composants_cta.rst"

REMPLACEMENT = [
    ".. _composants_cta_building:",
    "",
    "Modèle thermique de bâtiment — ``Building.BuildingRC``",
    "------------------------------------------------------",
    "",
    "Cette section est désormais dans le chapitre :doc:`../003-batiment/buildingrc`.",
    "",
    "``BuildingRC`` vit dans le paquet ``AHU.Building``, mais ce n'est pas un",
    "composant de CTA : c'est la zone qu'une CTA dessert. La page y est placée",
    "avec :doc:`../003-batiment/volume_batiment`, l'autre modèle thermique de",
    "bâtiment de la bibliothèque.",
    "",
    "",
]

lignes = io.open(CHEMIN, encoding="utf-8").read().split("\n")
avant = len(lignes)

# bornes verifiees : L674 (index 673) .. L814 (index 813) exclu
assert lignes[673] == ".. _composants_cta_building:", lignes[673]
assert lignes[813] == "", repr(lignes[813])
assert lignes[814] == ".. _composants_cta_old:", lignes[814]

nouvelles = lignes[:673] + REMPLACEMENT + lignes[814:]
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(nouvelles))
print("avant", avant, "-> apres", len(nouvelles))
print("controle :", repr(nouvelles[673]), "|", repr(nouvelles[673 + len(REMPLACEMENT)]))
