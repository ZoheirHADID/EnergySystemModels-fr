"""Le livre documente-t-il l'export CSV du tableau des courants, et l'export SVG ?"""
import io
from pathlib import Path

B = chr(92)
RACINE = Path(r"A:\OneDrive\_Github_\EnergySystemModels-handbook")

for motif, libelle in (
    ("CSV", "export CSV"),
    ("stream_table", "tableau des courants"),
    ("courants", "courants"),
    ("scene_export", "scene_export.py"),
    ("Exporter", "bouton Exporter"),
):
    total = 0
    ou = []
    for f in sorted((RACINE / "chapters").glob("*.tex")):
        t = io.open(f, encoding="utf-8", errors="replace").read()
        n = t.count(motif)
        if n:
            total += n
            ou.append("%s(%d)" % (f.name[:18], n))
    print("%-18s %3d  %s" % (libelle, total, ", ".join(ou) or "-"))

# les SVG de scene : export par scene_export.py, pas par le livre
scenes = list((RACINE / "figures" / "scenes").glob("*.svg"))
print("\nscenes SVG dans figures/scenes :", len(scenes))
json_ = list((RACINE / "figures" / "scenes").glob("*.json"))
print("scenes JSON rouvrables         :", len(json_))
