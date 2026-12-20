"""Anatomie complete de la scene 'Regulation de debit par PID' livree."""
import glob
import io
import json

f = glob.glob(r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator"
              r"\json\**\Regulation de debit par PID.json", recursive=True)[0]
d = json.load(io.open(f, encoding="utf-8"))

propre = lambda s: str(s).encode("ascii", "replace").decode("ascii")
ids = {n["id"]: (n["op_code"], propre(n.get("title", ""))[:24]) for n in d["nodes"]}

print("NOEUDS :")
for n in d["nodes"]:
    print("  id=%-14s op %-4s %-24s content=%s" % (
        n["id"], n["op_code"], propre(n.get("title", ""))[:24],
        propre(n.get("content"))[:90]))
    print("      in=%s out=%s" % (
        [(s["index"], s["socket_type"]) for s in n.get("inputs", [])],
        [(s["index"], s["socket_type"]) for s in n.get("outputs", [])]))

print("\nARETES :")
for e in d["edges"]:
    print("  ", propres(e) if False else propre(e)[:180])
