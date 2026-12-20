"""Lignes de texte de l'original absentes des pages (hors en-tetes modifies)."""
import io
import os
import subprocess

origine = subprocess.run(
    ["git", "show", "HEAD:docs/source/003-ahu_modules/composants_cta.rst"],
    capture_output=True, cwd=r"A:\OneDrive\_Github_\energysystemmodels-fr")
o = origine.stdout.decode("utf-8")

d = (r"A:\OneDrive\_Github_\energysystemmodels-fr\docs\source"
     r"\003-ahu_modules\composants_cta_parts")
nouveau = ""
for f in sorted(os.listdir(d)):
    if f.endswith(".rst"):
        nouveau += io.open(os.path.join(d, f), encoding="utf-8").read()

candidates = []
for ligne in o.split("\n"):
    s = ligne.strip()
    if len(s) < 30:
        continue
    if s.startswith(("..", "---", "===", "|", ":")) or set(s) <= set("-=~:. "):
        continue
    if s not in nouveau:
        candidates.append(s)

print("lignes de texte manquantes :", len(candidates))
for s in candidates:
    print("  ", s[:110].encode("ascii", "replace").decode())
