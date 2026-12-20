"""Les messages d'erreur du code CEE énumèrent-ils les valeurs admises ?

On lit la source de quelques fiches pour voir si les `raise ValueError(...)`
portent la liste des valeurs (ce qui permettrait de l'extraire sans l'inventer).
"""
import re
import sys

sys.path.insert(0, "../EnergySystemModels/src")

P = "../EnergySystemModels/src/CEE/"
import pathlib  # noqa: E402

motif = re.compile(r"raise ValueError\(([^)]{0,200})", re.S)
total = avec_liste = 0
for chemin in sorted(pathlib.Path(P).glob("fiches_*.py")):
    texte = chemin.read_text(encoding="utf-8-sig")
    for message in motif.findall(texte):
        total += 1
        if "admis" in message or "connu" in message:
            avec_liste += 1
print("messages ValueError :", total, "| qui énumèrent des valeurs :", avec_liste)
exemples = [m.strip()[:110] for m in motif.findall(
    (pathlib.Path(P) / "fiches_bar.py").read_text(encoding="utf-8-sig"))][:5]
for e in exemples:
    print("  ", e.replace("\n", " "))
