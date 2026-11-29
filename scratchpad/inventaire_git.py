"""Inventaire precis de ce qui est versionne alors qu'il ne devrait pas l'etre."""
import subprocess

R = r"A:\OneDrive\_Github_\EnergySystemModels"

def git(*args):
    out = subprocess.run(["git"] + list(args), cwd=R, capture_output=True,
                         text=True, encoding="utf-8", errors="replace")
    return out.stdout.splitlines()

fichiers = git("ls-files")
print("fichiers versionnes :", len(fichiers))

CATEGORIES = {
    ".venv/": (".venv/",),
    "__pycache__": ("__pycache__",),
    ".pyc": (".pyc",),
    ".vscode/": (".vscode/",),
    ".pytest_cache": (".pytest_cache",),
    "build/": ("build/",),
    "dist/": ("dist/",),
    "PDF": (".pdf",),
    "images racine": (".png", ".jpg"),
    "logs": (".log",),
}

for nom, motifs in CATEGORIES.items():
    trouves = [f for f in fichiers if any(m in f for m in motifs)]
    if trouves:
        print("%-16s %4d  ex. %s" % (nom, len(trouves), trouves[0][:60]))

print("\ntaille .git :")
import os
total = 0
for d, _, fs in os.walk(os.path.join(R, ".git")):
    for f in fs:
        try:
            total += os.path.getsize(os.path.join(d, f))
        except OSError:
            pass
print("   %.1f Mo" % (total / 1e6))
