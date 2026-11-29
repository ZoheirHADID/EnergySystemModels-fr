"""Pourquoi le puits 30 echoue-t-il dans MA scene ? Comparaison avec la scene PID."""
import glob
import io
import json

def charger(p):
    return json.load(io.open(p, encoding="utf-8"))

MINE = (r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator\json"
        r"\4 - Composants et utilites\Volume de batiment - CTA et echangeur EC.json")
REF = glob.glob(r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator"
                r"\json\**\Regulation de debit par PID.json", recursive=True)[0]

propre = lambda s: str(s).encode("ascii", "replace").decode("ascii")
for nom, chemin, ops in (("REF", REF, (30, 500)), ("MINE", MINE, (30, 500))):
    d = charger(chemin)
    print("==", nom)
    for n in d["nodes"]:
        if n["op_code"] in ops:
            print("   op %-4s %-22s content=%s" % (
                n["op_code"], propre(n.get("title", ""))[:22],
                propre(n.get("content"))[:110]))
            print("        in=%s out=%s" % (
                [(s["index"], s["socket_type"]) for s in n.get("inputs", [])],
                [(s["index"], s["socket_type"]) for s in n.get("outputs", [])]))
