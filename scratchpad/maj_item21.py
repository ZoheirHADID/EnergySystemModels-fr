"""Insere le statut a la fin de la cellule STATUT de l'item 21 (4e colonne)."""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels\sprint\loop-energysystemmodels.md"
t = io.open(CHEMIN, encoding="utf-8", errors="replace", newline="").read()

AJOUT = (
    " ; **(g) 2026-11-28** : `Refrigeration/TranscriticalCO2.py` - "
    "Liao, Zhao & Jakobsen (2000), eq. (13) avec K/C et eq. (15) pour un "
    "rendement independant de la pression, relues p. 839. Controle : "
    "te = 5 degC, tc = 40 degC -> 119,2 bar (eq. 15), 126,9 bar (eq. 13, "
    "K/C = 0). Le texte extrait perd les signes : la lecture naive de l'eq. (15) "
    "rend -102 bar, et c'est le domaine publie (71-120 bar) qui a tranche entre "
    "les cinq lectures possibles. Tests 11 ; "
    "**condensation en calandre** `HEX/CondensationCalandre.py` (commit "
    "`5056c03b`) : Kern traite le cote calandre en monophasique ; mesure R-134a "
    "40 degC, d = 8 mm, G = 300, x = 0,5 -> Shah 2009 3 160 W/m2K contre 430 par "
    "Dittus-Boelter liquide seul (rapport 7,4), 18 tests ; "
    "**lot (c) partiellement bloquee** : Kim & Mudawar 2012 utilise la "
    "formulation originale de Lockhart et Martinelli (p. 8), ce n'est pas une "
    "correlation concurrente et ses constantes sont illisibles au texte ; "
    "Muller-Steinhagen 1986 et Chisholm 1967 sont au registre mais absents du "
    "disque ; module supprime car `fluid_regime.march_two_phase_pipe` fait mieux. "
    "Audit : `docs/AUDIT_ARTICLES_2026-11-28.md`."
)

i = t.find("| 21 |")
fin = t.find("\n", i)
ligne = t[i:fin].rstrip("\r")
barres = [k for k, c in enumerate(ligne) if c == "|"]
print("barres a", barres)
if len(barres) != 5:
    raise SystemExit("structure inattendue : %d barres" % len(barres))
avant = barres[3]
nouvelle = ligne[:avant] + AJOUT + " " + ligne[avant:]
t = t[:i] + nouvelle + t[fin:]
io.open(CHEMIN, "w", encoding="utf-8", newline="").write(t)

debut = t.find("| 21 |")
controle = t[debut:t.find("\n", debut)]
print("colonnes apres :", controle.count("|"))
