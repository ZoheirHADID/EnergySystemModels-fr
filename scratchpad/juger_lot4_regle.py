"""Tache 2 : applique la regle fixee a l'avance au jeu de controle complet.

Ne relance aucun calcul : lit le CSV de 64 lignes et applique les criteres
ecrits dans docs/LOT4_CONVECTION_CRITERES.md.
"""
import sys

import numpy as np
import pandas as pd

CSV = (r"A:\OneDrive\_Github_\EnergySystemModels\test\Building\data"
       r"\vivian2017_energyplus_maison.csv")
# seuil de reference : on ne juge que les cas ou EnergyPlus consomme vraiment
SEUIL_REFERENCE = 100.0     # kWh

t = pd.read_csv(CSV)
print("lignes :", len(t))
print("cas    :", t.groupby("montage").size().to_dict())
print()

COLONNES = ("besoin_chaud_pct", "besoin_froid_pct",
            "pointe_chaud_pct", "pointe_froid_pct")

resume = {}
for nom, g in t.groupby("montage"):
    c = {}
    for col in COLONNES:
        # le seuil de reference n'existe que pour les besoins : il filtre les
        # cas ou EnergyPlus consomme vraiment, et sert aussi aux pointes
        ref = g["besoin_" + col.split("_")[1] + "_ep_kWh"]
        garde = g.loc[ref >= SEUIL_REFERENCE, col]
        c[col] = garde.abs().median()
        c[col + " max"] = garde.abs().max()
    c["libre_ete_rmse_K"] = g["libre_ete_rmse_K"].median()
    resume[nom] = c

r = pd.DataFrame(resume).round(2)
print("=== medianes (valeur absolue) et maxima ===")
print(r.to_string())
print()

print("=== medianes par ville (montage doe2) ===")
print(t[t.montage == "doe2"].groupby("ville")[list(COLONNES) + ["libre_ete_rmse_K"]]
      .median().abs().round(1).to_string())
print()

# --- la regle proprement dite -------------------------------------------
print("=== regle de decision ===")
const = resume.get("constant", {})
doe2 = resume.get("doe2", {})
variations = {c: doe2[c] - const[c] for c in COLONNES}
for c, v in variations.items():
    print("  %-18s %+6.2f points" % (c, v))

baisse_forte = any(variations[c] <= -5.0
                   for c in ("besoin_chaud_pct", "besoin_froid_pct"))
montee = any(v > 1.0 for v in variations.values())

print()
print("  critere 1 (froid ou chaud baisse de > 5 pts) :", "OUI" if baisse_forte else "NON")
print("  critere 2 (aucune montee de > 1 pt)          :", "OUI" if not montee else "NON")
print()
print("  VERDICT :", "INTEGRER" if (baisse_forte and not montee) else "NE PAS INTEGRER")
sys.exit(0)
