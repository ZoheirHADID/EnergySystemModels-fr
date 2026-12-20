"""Quels resultats de sensibilite existent, et avec quels parametres ?"""
import glob
import io
import json

B = chr(92)
D = r"A:\OneDrive\_Github_\Formation---Solveur-MINLP\validation\results"

for chemin in sorted(glob.glob(D + B + "*.json")):
    nom = chemin.rsplit(B, 1)[-1]
    try:
        d = json.load(io.open(chemin, encoding="utf-8"))
    except Exception as e:
        print("%-42s illisible (%s)" % (nom, e))
        continue
    s = d.get("summary", d)
    cles = [k for k in s if not isinstance(s[k], (list, dict))]
    interet = [k for k in cles if any(m in k.lower() for m in
                                      ("ks", "sing", "k_s", "lambda", "scale", "exp", "sensib"))]
    print("%-42s %s" % (nom, ", ".join("%s=%s" % (k, s[k]) for k in interet) or "-"))
