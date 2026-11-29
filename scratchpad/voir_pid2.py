"""Comment la scene PID livre le signal 'output' a la vanne ?"""
import glob
import io
import json

for chemin in glob.glob(r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator"
                        r"\json\**\*PID*.json", recursive=True):
    print("fichier :", chemin.split("\\")[-1])
    d = json.load(io.open(chemin, encoding="utf-8"))
    for l in d.get("signal_links", []):
        print("  link :", l)
    print("  edges :", len(d.get("edges", [])))
    for n in d["nodes"]:
        if n.get("op_code") == 933:
            print("  vanne sockets in :", n.get("inputs"))
            print("  vanne sockets out:", n.get("outputs"))
