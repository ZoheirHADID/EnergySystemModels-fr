"""Paire avant/apres du chapitre 7 : recuperation sur la pasteurisation du lait.

Cas du livre (ch. 7, Application pratique) : trois flux, deux actifs.
  CS_pasteur : lait cru 4 -> 72 degC, mCp = 13,79 kW/K
  HS_refroid : lait pasteurise 72 -> 4 degC, mCp = 13,79 kW/K

  AVANT : aucun echangeur interne. Chauffe 4 -> 72 par utilite chaude,
          refroidit 72 -> 4 par utilite froide. 2 x 937,7 kW.
  APRES : recuperateur a plaques 854,98 kW. Need chaud 3,07 MW -> 2,21 MW ;
          need froid 937,7 -> 82,7 kW.

La scene montre le recuperateur entre les deux flux ; les deux afficheurs
portent la puissance echangee et les temperatures de sortie.
"""
import subprocess
import sys

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook"
SCRIPT = RACINE + r"\scripts\scene_export.py"
SCENES = RACINE + r"\figures\scenes"

CAS = [
    ("scene-lait-sans-recuperation", "No", "0"),
    ("scene-lait-recuperateur", "Yes", "854980"),
]

AVANT = [
    # aucun echangeur : le lait cru reste a 4 degC, le pasteurise a 72 degC.
    # Ce sont les deux utilites qui font tout le travail (2 x 937,7 kW).
    # Meme emprise que la scene APRES pour que les deux images se comparent.
    "--add-node", "10:Lait cru 4 C@0,0",
    "--set", "0.fluid=water", "--set", "0.t=4", "--set", "0.p=3",
    "--add-node", "10:Lait pasteurise 72 C@0,-220",
    "--set", "1.fluid=water", "--set", "1.t=72", "--set", "1.p=3",
    "--add-node", "20:Utilite chaude 937,7 kW@200,0",
    "--add-node", "20:Utilite froide 937,7 kW@200,-220",
    "--sensor", "Lait cru 4 C:0=Température::::0,120",
    "--sensor", "Lait pasteurise 72 C:0=Température::::0,-340",
]

APRES = [
    # recuperateur a plaques : UA = 142,5 m2 x 1000 W/(m2.K) = 142 500 W/K
    "--add-node", "10:Lait cru 4 C@0,0",
    "--set", "0.fluid=water", "--set", "0.t=4", "--set", "0.p=3",
    "--add-node", "10:Lait pasteurise 72 C@0,-220",
    "--set", "1.fluid=water", "--set", "1.t=72", "--set", "1.p=3",
    "--add-node", "390:Recuperateur a plaques@200,0",
    "--set", "2.ua=142500",
    "--connect", "0:0>2:0", "--connect", "1:0>2:1",
    "--sensor", "Recuperateur a plaques:0=Température::::0,120",
    "--sensor", "Recuperateur a plaques:1=Température::::0,-340",
]

for nom, description in (("scene-lait-sans-recuperation", AVANT),
                         ("scene-lait-recuperateur", APRES)):
    args = [sys.executable, SCRIPT, "-"] + description + [
        "--set", "0.f=3.3", "--set", "1.f=3.3",
        "--width-cm", "12.7", "--tight", "--ppu", "8",
        SCENES + "\\" + nom + ".svg",
    ]
    out = subprocess.run(args, capture_output=True, text=True, encoding="utf-8",
                         errors="replace")
    print("===", nom)
    for ligne in (out.stdout + out.stderr).splitlines():
        if any(k in ligne for k in ("net ", "ATTENTION", "svg ", "ERREUR",
                                    "Error", "absent", "inconnu", "refus",
                                    "sorties", "entr", "introuvable")):
            # la console Windows est en cp1252 : on nettoie avant d'ecrire
            propre = ligne.strip().encode("ascii", "replace").decode("ascii")
            print("   ", propre[:130])



