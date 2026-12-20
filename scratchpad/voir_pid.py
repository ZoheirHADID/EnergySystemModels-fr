"""Comment un PID pilote-t-il une vanne dans une scene livree ?"""
import glob
import io
import json

for chemin in glob.glob(r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator"
                        r"\json\**\*.json", recursive=True):
    d = json.load(io.open(chemin, encoding="utf-8"))
    liens = d.get("signal_links") or []
    if not liens:
        continue
    ops = {n.get("op_code") for n in d["nodes"]}
    if not (ops & {910, 911, 933}):
        continue
    print("==", chemin.split("\\")[-1])
    print("   ops :", sorted(ops))
    print("   signal_links :", len(liens))
    for l in liens[:4]:
        print("     ", {k: l.get(k) for k in ("src_attr", "tgt_attr", "src", "tgt")})
    # sockets de la vanne / du PID
    for n in d["nodes"]:
        if n.get("op_code") in (910, 911, 933):
            print("   op %s : in=%s out=%s" %
                  (n["op_code"],
                   [s.get("socket_type") for s in n.get("inputs", [])],
                   [s.get("socket_type") for s in n.get("outputs", [])]))
    break
