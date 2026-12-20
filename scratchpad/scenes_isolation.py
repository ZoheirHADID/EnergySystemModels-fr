"""Genere la paire avant/apres de la fiche AAPE isolation d'un batiment.

Atelier de 12 000 m3, Te = -5 degC, consigne 19 degC, 0,5 vol/h, 8 kW d'apports.
  AVANT : enveloppe non isolee, UA = 2 400 W/K
  APRES : toiture et murs isoles, UA = 900 W/K
"""
import subprocess
import sys

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook"
SCRIPT = RACINE + r"\scripts\scene_export.py"
SCENES = RACINE + r"\figures\scenes"

CAS = [
    ("scene-batiment-isolation-avant", "2400", "Atelier non isole"),
    ("scene-batiment-isolation-apres", "900", "Atelier isole (toiture + murs)"),
]

MULTI = ("0=besoin_chauffage_W|Besoin|kW|1|0.001"
         ";pertes_enveloppe_W|Enveloppe|kW|1|0.001"
         ";pertes_renouv_W|Renouvellement|kW|1|0.001")

for nom, ua, titre in CAS:
    args = [sys.executable, SCRIPT, "-",
            "--add-node", "995:%s@0,0" % titre,
            "--set", "0.vol=12000",
            "--set", "0.text=-5",
            "--set", "0.ua=%s" % ua,
            "--set", "0.qrenouv=6000",
            "--set", "0.tcons=19",
            "--set", "0.apports=8000",
            "--multi", MULTI,
            "--width-cm", "12.7", "--tight", "--ppu", "8",
            SCENES + "\\" + nom + ".svg"]
    out = subprocess.run(args, capture_output=True, text=True, encoding="utf-8",
                         errors="replace")
    print("===", nom)
    for ligne in (out.stdout + out.stderr).splitlines():
        if any(k in ligne for k in ("net ", "svg ", "ATTENTION", "absent")):
            print("   ", ligne.strip()[:120])
