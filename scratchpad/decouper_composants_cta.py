"""Decoupe composants_cta.rst en une page par equipement + un index.

Bornes verifiees par assertions : si le fichier bouge, le script s'arrete au
lieu de produire des pages tronquees.
"""
import io

SRC = "docs/source/003-ahu_modules/composants_cta.rst"
DOSSIER = "docs/source/003-ahu_modules/composants_cta_parts/"

L = io.open(SRC, encoding="utf-8").read().split("\n")


def bloc(debut, fin):
    """Lignes debut..fin incluses, 1-based."""
    return L[debut - 1:fin]


# --- assertions : les reperes attendus sont bien a ces lignes --------------
assert L[2] == "Composants de CTA hors batteries", L[2]
assert L[11] == "Le connecteur ``AirPort``", L[11]
assert L[51] == ".. _composants_cta_freshair:", L[51]
assert L[145] == ".. _composants_cta_airmix:", L[145]
assert L[206] == ".. _composants_cta_plate:", L[206]
assert L[335] == ".. _composants_cta_wheel:", L[335]
assert L[425] == ".. _composants_cta_humidifier:", L[425]
assert L[579] == ".. _composants_cta_airsensor:", L[579]
assert L[673] == ".. _composants_cta_building:", L[673]
assert L[687] == ".. _composants_cta_old:", L[687]
assert L[730] == "Paramètres à personnaliser", L[730]
assert L[769] == "Variante : la part d'air neuf du mélange", L[769]
assert L[806] == "Voir aussi", L[806]

# --- decoupage -------------------------------------------------------------
PAGES = {
    "airport": (11, 51),          # le connecteur AirPort
    "air_neuf": (52, 145),        # FreshAir
    "melange": (146, 206),        # AirMix
    "recuperateur_plaques": (207, 335),
    "recuperateur_roue": (336, 425),
    "humidificateur": (426, 579),
    "capteur_air": (580, 673),
}
COMMUN = (730, 813)               # parametres, variante, voir aussi

ENTETES = {
    "airport": (
        "Le connecteur ``AirPort``",
        "==========================",
        "Tous les composants de CTA communiquent par un même objet : ``AirPort``.\n"
        "Cette page décrit ce qui circule entre eux, avant d'entrer dans chaque\n"
        "équipement."),
    "air_neuf": (
        "Air neuf — ``FreshAir``",
        "========================",
        "L'entrée d'une CTA : l'état de l'air extérieur, calculé à partir de sa\n"
        "température sèche, de son humidité relative et de son débit."),
    "melange": (
        "Mélange air neuf / air repris — ``AirMix``",
        "===========================================",
        "La chambre de mélange : deux flux d'air (neuf et repris) réunis en un\n"
        "seul, à la température et à l'humidité résultantes."),
    "recuperateur_plaques": (
        "Récupérateur à plaques — ``Heat_plate_exchanger``",
        "==================================================",
        "Un échangeur air/air à plaques : l'air extrait cède sa chaleur à l'air\n"
        "neuf, sans transfert d'humidité ni de polluant."),
    "recuperateur_roue": (
        "Récupérateur à roue — ``Thermal_wheel_exchanger``",
        "==================================================",
        "Une roue thermique : elle transfère chaleur **et** humidité selon son\n"
        "efficacité, ce qui la distingue de l'échangeur à plaques."),
    "humidificateur": (
        "Humidificateur — ``Humidifier``",
        "================================",
        "L'humidification de l'air soufflé, par injection de vapeur ou\n"
        "évaporation adiabatique."),
    "capteur_air": (
        "Capteur d'air — ``AirSensor``",
        "==============================",
        "La mesure d'un état d'air : température, humidité relative ou débit\n"
        "volumique, dans l'unité demandée."),
}

for nom, (debut, fin) in PAGES.items():
    titre, souligne, intro = ENTETES[nom]
    lignes = [".. _composants_cta_%s:" % nom, "", titre, souligne, "", intro, ""]
    corps = bloc(debut, fin)
    # on retire l'ancre d'origine et l'ancien titre de section (2 lignes),
    # qui font doublon avec le titre de page
    if corps and corps[0].startswith(".. _"):
        corps = corps[2:]
    if len(corps) > 1 and set(corps[1].strip()) <= set("-=") and corps[1].strip():
        corps = corps[2:]
    lignes += corps
    io.open(DOSSIER + nom + ".rst", "w", encoding="utf-8",
            newline="").write("\n".join(lignes).rstrip() + "\n")
    print("%-24s lignes %4d-%-4d -> %d lignes" % (nom, debut, fin, len(lignes)))

# --- sections communes -----------------------------------------------------
io.open(DOSSIER + "_commun.rst", "w", encoding="utf-8", newline="").write(
    "\n".join(bloc(*COMMUN)).rstrip() + "\n")
print("commun                   lignes %4d-%-4d" % COMMUN)
