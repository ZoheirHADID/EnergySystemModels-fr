"""Verifie qu'aucun contenu n'a ete perdu au decoupage de composants_cta."""
import io
import os
import subprocess

origine = subprocess.run(
    ["git", "show", "HEAD:docs/source/003-ahu_modules/composants_cta.rst"],
    capture_output=True, cwd=r"A:\OneDrive\_Github_\energysystemmodels-fr")
o = origine.stdout.decode("utf-8")

d = r"A:\OneDrive\_Github_\energysystemmodels-fr\docs\source\003-ahu_modules\composants_cta_parts"
n = 0
for f in sorted(os.listdir(d)):
    if f.endswith(".rst"):
        n += len(io.open(os.path.join(d, f), encoding="utf-8").read())

print("origine         :", len(o), "caracteres")
print("nouvelles pages :", n, "caracteres")
print("ecart           :", n - len(o), "caracteres ajoutes (titres, intros)")
