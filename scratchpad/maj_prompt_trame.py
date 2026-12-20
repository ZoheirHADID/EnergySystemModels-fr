"""Insere la trame avant/apres dans le prompt de la boucle handbook.

Le fichier est encode de facon variable selon les lignes (ascii/utf-8) : on
travaille en octets-decodes utf-8 avec errors='replace' pour ne rien casser,
et on insere le bloc APRES le paragraphe d'introduction du skill.
"""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\scripts\loop_handbook_prompt.txt"

BLOC = """
TRAME OBLIGATOIRE (consigne de Zoheir du 2026-11-27), pour toute section qui decrit une action d'efficacite energetique : situation INITIALE mesuree -> scene PyqtSimulator de l'etat initial -> l'action et sa CONDITION D'ADMISSIBILITE -> scene de l'etat AMELIORE (meme scene, champs changes) -> le GAIN en dkWh/an, dEuros/an et temps de retour -> renvoi a EnergySystemModels-fr pour la theorie. Deux figures `figures/scenes/<cas>-avant.svg` et `<cas>-apres.svg`, dans la meme sous-section. Une section d'action sans gain chiffre ne satisfait pas l'objectif du livre.

"""

texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()
if "TRAME OBLIGATOIRE" in texte:
    print("deja present")
else:
    ancre = "Contraintes propres au mode tache de fond :"
    assert ancre in texte, "ancre introuvable"
    texte = texte.replace(ancre, BLOC.rstrip("\n") + "\n\n" + ancre, 1)
    io.open(CHEMIN, "w", encoding="utf-8", newline="").write(texte)
    print("bloc insere")
