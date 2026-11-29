"""Valeurs des ablations SBX pour lever le todo n10 de l'article."""
import io
import json

B = chr(92)
R = r"A:\OneDrive\_Github_\Formation---Solveur-MINLP\validation\results"

for nom in ("yang_ex1_multiseed_sbx_ablation",
            "yang_ex2_table1_full_sbx",
            "yang_ex1_multiseed_binary_ablation",
            "yang_ex1_multiseed_no_warmstart_ablation",
            "yang_ex1_multiseed",
            "yang_ex2_table1_categorical"):
    d = json.load(io.open(R + B + nom + ".json", encoding="utf-8"))
    s = d.get("summary", d)
    print("==", nom)
    for k, v in s.items():
        if isinstance(v, (int, float, str)):
            print("   %-26s %s" % (k, v))
        elif isinstance(v, list):
            print("   %-26s liste de %d" % (k, len(v)))
