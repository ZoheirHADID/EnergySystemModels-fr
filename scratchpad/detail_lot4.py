"""Detail par ville et par cas, y compris les moins bons (exige par la tache 2)."""
import pandas as pd

CSV = (r"A:\OneDrive\_Github_\EnergySystemModels\test\Building\data"
       r"\vivian2017_energyplus_maison.csv")

t = pd.read_csv(CSV)
COL = ["besoin_chaud_pct", "besoin_froid_pct", "pointe_chaud_pct",
       "pointe_froid_pct"]

p = t.pivot_table(index=["ville", "rotation", "enveloppe"], columns="montage",
                  values=COL)
lignes = []
for (ville, rot, env), r in p.iterrows():
    ligne = {"ville": ville, "cas": "%s_%s" % (rot, env)}
    for c in COL:
        ligne[c + " constant"] = r[(c, "constant")]
        ligne[c + " doe2"] = r[(c, "doe2")]
    lignes.append(ligne)
d = pd.DataFrame(lignes).round(1)

print("=== les 5 cas ou le chauffage se degrade le plus (doe2 - constant) ===")
d["delta chaud"] = (d["besoin_chaud_pct doe2"].abs()
                    - d["besoin_chaud_pct constant"].abs())
print(d.nlargest(5, "delta chaud")
      [["ville", "cas", "besoin_chaud_pct constant", "besoin_chaud_pct doe2",
        "delta chaud"]].to_string(index=False))
print()
print("=== les 5 cas ou le froid s'ameliore le plus ===")
d["gain froid"] = (d["besoin_froid_pct constant"].abs()
                   - d["besoin_froid_pct doe2"].abs())
print(d.nlargest(5, "gain froid")
      [["ville", "cas", "besoin_froid_pct constant", "besoin_froid_pct doe2",
        "gain froid"]].to_string(index=False))
