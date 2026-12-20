import os, re, io, sys, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

FR = r"A:\OneDrive\_Github_\EnergySystemModels-fr\docs\source"
LIB = r"A:\OneDrive\_Github_\EnergySystemModels"

pages = []
for d, _, fs in os.walk(FR):
    for f in fs:
        if f.endswith(".rst"):
            pages.append(os.path.join(d, f))

resultat = []
for p in sorted(pages):
    t = open(p, encoding="utf-8", errors="replace").read()
    for m in re.finditer(r"(?s)\.\. admonition::\s*([^\n]*)\n\s*:class:\s*validation\s*\n(.*?)(?=\n\.\. admonition::|\n\.\. _|\n[A-Z\u00c0-\u00dc][^\n]*\n[-=~]{3,}\n|\Z)", t):
        corps = m.group(2)
        # source citee
        src = re.search(r"Source\s*:\s*(.+)", corps)
        test = re.search(r"``(test/[\w/\.]+\.py)``", corps)
        # ecart chiffre dans le corps du bloc ?
        ecart_dans_bloc = bool(re.search(r"[ée]cart", corps, re.I))
        # ecart chiffre hors bloc (section qui suit) ?
        apres = t[m.end():m.end() + 4000]
        ecart_apres = bool(re.search(r"[ée]cart", apres, re.I))
        conclusion_apres = bool(re.search(r"conclu", apres, re.I))
        resultat.append({
            "page": p.replace(FR + "\\", ""),
            "titre": m.group(1).strip()[:60],
            "source": (src.group(1).strip()[:90] if src else ""),
            "test": (test.group(1) if test else ""),
            "ecart_bloc": ecart_dans_bloc,
            "ecart_apres": ecart_apres,
            "conclusion": conclusion_apres,
        })

json.dump(resultat, open(r"A:\OneDrive\_Github_\EnergySystemModels-fr\scratchpad\_val.json", "w",
                         encoding="utf-8"), ensure_ascii=False, indent=1)

ok = sum(1 for r in resultat if r["ecart_bloc"] or r["ecart_apres"])
print("validations :", len(resultat))
print("deja avec ecart :", ok)
print("a convertir :", len(resultat) - ok)
print("avec un fichier de test identifie :", sum(1 for r in resultat if r["test"]))
print("sans test identifie :", sum(1 for r in resultat if not r["test"]))
print("\n--- liste a convertir (page | test) ---")
for r in resultat:
    if not (r["ecart_bloc"] or r["ecart_apres"]):
        print("%-62s %s" % (r["page"], r["test"] or "(aucun test)"))
