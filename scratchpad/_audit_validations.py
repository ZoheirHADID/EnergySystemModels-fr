import os, re, io, sys, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

FR = r"A:\OneDrive\_Github_\EnergySystemModels-fr\docs\source"
pages = []
for d, _, fs in os.walk(FR):
    for f in fs:
        if f.endswith(".rst"):
            pages.append(os.path.join(d, f))

total_val = 0
avec_source = avec_simul = avec_ecart = avec_conclusion = 0
par_page = []
for p in sorted(pages):
    t = open(p, encoding="utf-8", errors="replace").read()
    # une validation = un admonition contenant "validation" en classe
    blocs = re.findall(r"(?s)\.\. admonition::\s*([^\n]+)\n\s*:class:\s*validation(.*?)(?=\n\.\. |\n\S[^\n]*\n[-=~]{3,}|\Z)",
                       t)
    # repli : tout bloc ayant :class: validation
    if not blocs:
        blocs = [(m.group(1), t[m.end():m.end()+1500]) for m in
                 re.finditer(r"(?s)\.\. admonition::\s*([^\n]+)\n\s*:class:\s*validation", t)]
    n = len(blocs)
    if not n:
        continue
    txt = " ".join(b[0] + b[1] for b in blocs).lower()
    src = bool(re.search(r"source\s*:", txt))
    sim = bool(re.search(r"simul|calcul|mod[eè]le rend|obtenu", txt))
    ec = bool(re.search(r"[eé]cart", txt))
    co = bool(re.search(r"conclu|valid[eé]|retrouv|confirme", txt))
    total_val += n
    avec_source += src; avec_simul += sim; avec_ecart += ec; avec_conclusion += co
    par_page.append((n, src, sim, ec, co, p.replace(FR + "\\", "")))

print("validations recensees :", total_val, "sur", len(par_page), "pages")
print("  avec << Source: >>        :", avec_source)
print("  avec resultats simules    :", avec_simul)
print("  avec ecarts chiffres      :", avec_ecart)
print("  avec conclusion           :", avec_conclusion)
print("\npages sans ecart chiffre :")
for n, src, sim, ec, co, p in par_page:
    if not ec:
        print("   ", p)
