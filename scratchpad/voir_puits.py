"""Comment une scene hydraulique livree termine-t-elle son circuit ?"""
import glob
import io
import json
import os

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator\json"
for chemin in glob.glob(os.path.join(RACINE, "3*", "**", "*.json"), recursive=True):
    d = json.load(io.open(chemin, encoding="utf-8"))
    ops = {n.get("op_code") for n in d["nodes"]}
    if 30 in ops and 933 in ops:
        print("==", os.path.basename(chemin))
        for n in d["nodes"]:
            if n["op_code"] in (10, 30, 933):
                print("   op %-4s %-26s %s" % (
                    n["op_code"],
                    str(n.get("title", ""))[:26].encode("ascii", "replace").decode(),
                    n.get("content")))
        break
