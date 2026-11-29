"""La scene finale est-elle coherente : noeuds, aretes, liens de signal ?"""
import io
import json

CHEMIN = (r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator\json"
          r"\4 - Composants et utilites\Volume de batiment - CTA et echangeur EC.json")
d = json.load(io.open(CHEMIN, encoding="utf-8"))
print("noeuds :", len(d["nodes"]), "| aretes fluides :", len(d["edges"]),
      "| liens de signal :", len(d.get("signal_links") or []))

codes = {}
for n in d["nodes"]:
    codes[n["op_code"]] = codes.get(n["op_code"], 0) + 1
print("opcodes :", dict(sorted(codes.items())))

ids = {n["id"]: n.get("title", "?") for n in d["nodes"]}
propre = lambda s: str(s).encode("ascii", "replace").decode("ascii")
print("\nliens de signal :")
for l in d.get("signal_links", []):
    print("  %-24s.%-22s -> %-24s.%s"
          % (propre(ids.get(l["src"], "?"))[:24], l["src_attr"],
             propre(ids.get(l["tgt"], "?"))[:24], l["tgt_attr"]))
