"""Ou sont les figures de scene ? Dans un examplebox, ou ailleurs ?"""
import glob
import io
import re

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters"
for chemin in sorted(glob.glob(RACINE + r"\*.tex")):
    texte = io.open(chemin, encoding="utf-8", errors="replace").read()
    positions = [m.start() for m in re.finditer(r"figures/scenes/[\w\-]+\.svg", texte)]
    if not positions:
        continue
    print("\n===", chemin.split("\\")[-1], ":", len(positions), "scene(s)")
    for pos in positions[:12]:
        avant = texte[:pos]
        # dans quel environnement sommes-nous ?
        envs = re.findall(r"\\begin\{(\w+)\}", avant)
        envs_fermes = re.findall(r"\\end\{(\w+)\}", avant)
        # environnement courant = dernier non ferme
        pile = []
        for m in re.finditer(r"\\(begin|end)\{(\w+)\}", avant):
            if m.group(1) == "begin":
                pile.append(m.group(2))
            elif pile:
                pile.pop()
        scene = re.search(r"figures/scenes/[\w\-]+\.svg", texte[pos:]).group(0)
        print("   %-40s dans %s" % (scene.split("/")[-1], pile[-1] if pile else "(hors environnement)"))
