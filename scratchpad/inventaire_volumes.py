"""Candidats precis a un modele de VOLUME DE BATIMENT."""
import os

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels\src"

CIBLES = (
    "ThermodynamicCycles/Tank/MixedStorage.py",
    "ThermodynamicCycles/Tank/StratifiedStorageTank.py",
    "ThermodynamicCycles/Building/volume.py",
    "HeatTransfer/CompositeWall.py",
    "HeatTransfer/ThermalNetwork.py",
)

for rel in CIBLES:
    chemin = os.path.join(RACINE, rel.replace("/", os.sep))
    if not os.path.exists(chemin):
        print("%-42s ABSENT" % rel)
        continue
    t = open(chemin, encoding="utf-8", errors="replace").read()
    bas = t.lower()
    marques = []
    if any(m in bas for m in ("capacite", "capacity", "self.cp", "self.c =")):
        marques.append("capacite")
    if any(m in bas for m in ("resistance", "self.u", "conductance", "ua")):
        marques.append("resistance")
    if any(m in bas for m in ("renouv", "aeration", "infiltration", "air_change")):
        marques.append("renouvellement")
    if any(m in bas for m in ("volume", "self.v")):
        marques.append("volume")
    if any(m in bas for m in ("besoin", "consigne")):
        marques.append("besoin")
    print("%-42s %s" % (rel, ", ".join(marques) or "-"))
