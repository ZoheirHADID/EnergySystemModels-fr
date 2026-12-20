"""Etat mesure des items de la Phase 0 du plan d'action 2026."""
import io
import os

R = r"A:\OneDrive\_Github_\EnergySystemModels"

print("=== 0.7 pytest.ini : testpaths ===")
p = os.path.join(R, "pytest.ini")
if os.path.exists(p):
    t = io.open(p, encoding="utf-8", errors="replace").read()
    print(t.strip()[:300])
else:
    print("pytest.ini ABSENT")

print("\n=== 0.8 print dans FluidPort.P.setter ===")
fp = os.path.join(R, "src", "ThermodynamicCycles", "FluidPort", "FluidPort.py")
t = io.open(fp, encoding="utf-8", errors="replace").read()
i = t.find("def P(self")
if i > 0:
    extrait = t[i:i + 700]
    print("setter P trouve, contient print :", "print(" in extrait.split("def ")[0])
    for ligne in extrait.splitlines()[:16]:
        print("   ", ligne.strip()[:90])

print("\n=== 0.9 converged = True en dur ===")
cs = os.path.join(R, "src", "PyqtSimulator", "calc_sub_window.py")
if os.path.exists(cs):
    t = io.open(cs, encoding="utf-8", errors="replace").read()
    n = t.count("converged = True") + t.count("converged=True")
    print("occurrences 'converged = True' :", n)

print("\n=== 0.6 licence ===")
for f in ("LICENSE", "setup.py", "pyproject.toml"):
    p = os.path.join(R, f)
    if os.path.exists(p):
        t = io.open(p, encoding="utf-8", errors="replace").read()
        for mot in ("MIT", "GPL", "license"):
            if mot.lower() in t.lower():
                idx = t.lower().find(mot.lower())
                print("%-14s -> ...%s..." % (f, t[max(0, idx - 40):idx + 60].replace("\n", " ")))
                break
