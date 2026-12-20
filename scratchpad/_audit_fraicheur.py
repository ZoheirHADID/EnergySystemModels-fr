import subprocess, io, sys, re, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

LIB = r"A:\OneDrive\_Github_\EnergySystemModels"
FR = r"A:\OneDrive\_Github_\EnergySystemModels-fr\docs\source"

def git(*a, cwd=LIB):
    return subprocess.run(["git"] + list(a), cwd=cwd, capture_output=True,
                          text=True, encoding="utf-8", errors="replace").stdout

# 1. commits de validation recents
log = git("log", "--since=14 days ago", "--format=%h|%s", "--", "src/ThermodynamicCycles",
          "src/energysystemmodels", "src/Facture")
lignes = [l for l in log.splitlines() if l.strip()]
print("commits de validation (14 j) :", len(lignes))

# 2. texte du guide (normalise)
tout = []
for p in [os.path.join(d, f) for d, _, fs in os.walk(FR) for f in fs if f.endswith(".rst")]:
    tout.append(open(p, encoding="utf-8", errors="replace").read())
tout = " ".join(tout).lower()
for a, b in (("é", "e"), ("è", "e"), ("ê", "e"), ("à", "a"), ("ç", "c"), ("ô", "o"), ("û", "u")):
    tout = tout.replace(a, b)

# 3. pour chaque commit, extraire les cles de reference citees (auteur annee)
cles = set()
for h, s in (l.split("|", 1) for l in lignes):
    for m in re.finditer(r"([A-Z][A-Za-z\u00c0-\u00ff]+)\s+(\d{4})", s):
        cles.add((m.group(1), m.group(2)))

print("\nreferences citees dans les messages de commit :", len(cles))
manquantes = []
for auteur, annee in sorted(cles):
    if auteur.lower() not in tout:
        manquantes.append((auteur, annee))
print("auteurs ABSENTS du guide :", len(manquantes))
for a, y in manquantes:
    print("   -", a, y)
