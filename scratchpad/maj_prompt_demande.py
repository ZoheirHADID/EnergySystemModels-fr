"""Ajoute le canal de demande de modeles dans le prompt de la boucle handbook."""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\scripts\loop_handbook_prompt.txt"

BLOC = """- Si un modele, un noeud ou un signal manque pour la trame avant/apres, NE LE CALCULE PAS A LA MAIN : ecris la demande dans le tableau A faire de A:\\OneDrive\\_Github_\\EnergySystemModels\\sprint\\loop-energysystemmodels.md (origine handbook) avec le cas du livre, le champ ou signal manquant, ce qui existe deja a reutiliser et un controle chiffre rejouable ; puis passe a un autre cas. Tant que la demande n'est pas livree, une valeur calculee a la main se publie avec un commentaire "% TODO modele <nom>", jamais presentee comme issue de la librairie."""

texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()
if "demande dans le tableau A faire" in texte:
    print("deja present")
else:
    ancre = "- Travaille uniquement dans ce depot (EnergySystemModels-handbook)."
    assert ancre in texte, "ancre introuvable"
    texte = texte.replace(ancre, BLOC + "\n" + ancre, 1)
    io.open(CHEMIN, "w", encoding="utf-8", newline="").write(texte)
    print("bloc insere")
