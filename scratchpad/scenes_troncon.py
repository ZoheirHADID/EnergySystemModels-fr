"""Construit la paire avant/apres du chapitre 5 : tronçon d'eau glacée + variateur.

Le livre prend le DN NOMINAL comme diametre interieur (100 / 125 / 150 mm) et
retrouve ses trois pertes de charge a 2 % pres, avec les vitesses annoncees
(3,18 / 2,04 / 1,41 m/s) : c'est la convention de ce calcul, et on la suit.

  AVANT : 90 m3/h en DN125.
  APRES : 80 % du debit (72 m3/h), obtenu par VARIATION DE VITESSE.
"""
import subprocess
import sys

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook"
SCRIPT = RACINE + r"\scripts\scene_export.py"
SCENES = RACINE + r"\figures\scenes"

CAS = [("scene-eau-glacee-troncon-avant", 90.0),
       ("scene-eau-glacee-troncon-apres", 72.0)]

base = [
    "--add-node", "10:Source eau glacée 7 C@0,0",
    "--set", "0.fluid=water",
    "--set", "0.t=7", "--set", "0.p=4",
    "--add-node", "530:Tronçon 250 m DN125@170,0",
    "--set", "1.dmm=125", "--set", "1.length=250", "--set", "1.rough=0.046",
    "--connect", "0>1",
    "--multi", "1=delta_P|dP|Pa|0|1",
]

for nom, debit in CAS:
    args = [sys.executable, SCRIPT, "-"] + base + [
        "--set", "0.f=%g" % (debit / 3.6),
        "--width-cm", "12.7", "--tight", "--ppu", "8",
        SCENES + "\\" + nom + ".svg",
    ]
    out = subprocess.run(args, capture_output=True, text=True, encoding="utf-8",
                         errors="replace")
    print("===", nom, "(%.0f m3/h)" % debit)
    for ligne in (out.stdout + out.stderr).splitlines():
        if any(k in ligne for k in ("net ", "ATTENTION", "svg ", "ERREUR", "Error")):
            print("   ", ligne.strip()[:120])

