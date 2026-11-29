"""Insere la trame avant/apres dans BOUCLE_REDACTION.md, juste avant le protocole."""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\BOUCLE_REDACTION.md"

BLOC = """## Trame de redaction (consigne de Zoheir, 2026-11-27) — A LIRE AVANT LE PROTOCOLE

> « Il faut toujours, dans le livre, partir sur une situation initiale, puis
> situation amelioree, tout en utilisant une simulation PyqtSimulator avant/apres,
> et montrer le gain. »
>
> « N'hesitez pas a demander a la loop-energysystemmodels des modeles
> complementaires s'ils n'existent pas pour repondre au besoin du livre. »

**Toute section qui decrit une action d'efficacite energetique suit cette trame** :
situation initiale mesuree -> scene PyqtSimulator de l'etat initial -> l'action et
sa condition d'admissibilite -> scene de l'etat ameliore (meme scene, champs
changes) -> gain en dkWh/an, dEuros/an et temps de retour -> renvoi a
EnergySystemModels-fr pour la theorie.

Etat au 2026-11-27 : **aucune section ne suit encore cette trame**, et plusieurs
paires de scenes existent sans etre rapprochees (`scene-chaudiere-22mw-180` et
`-50`, `scene-pv-orientation-20` et `scene-pv-lyon-100`). Les cas a traiter en
priorite, parce que la matiere est deja la :

1. **air comprime 7 -> 6 bar** (ch.6, §« Air comprime ») : le tableau 6/7/8 bar
   donne -8,4 % sur la compression, mais aucun gain en kW, en Euros/an ni en
   temps de retour ;
2. **chaudiere 180 -> 50 degC** (ch.4) : les deux scenes existent, le gain n'est
   jamais ecrit ;
3. **PV orientation 20 deg contre 35 deg / Lyon** : deux scenes, aucun ecart
   chiffre.

"""

texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()
if "Trame de redaction (consigne de Zoheir, 2026-11-27)" in texte:
    print("deja present")
else:
    ancre = "## Une it\u00e9ration = un commit"
    assert ancre in texte, "ancre introuvable"
    texte = texte.replace(ancre, BLOC + ancre, 1)
    io.open(CHEMIN, "w", encoding="utf-8", newline="").write(texte)
    print("bloc insere")
