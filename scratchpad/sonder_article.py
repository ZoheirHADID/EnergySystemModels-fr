"""Etat des passages a corriger selon docs/article-layout/anteriorite-tuyauterie.md."""
import io

B = chr(92)
CHEMIN = r"A:\OneDrive\_Github_\Formation---Solveur-MINLP\article\Article-2026-layout\article.tex"
tex = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

SONDES = [
    ("2 L1 / Manhattan", "Manhattan"),
    ("eta pompe 0,70", "0,70"),
    ("k_sing 1,5", "k_{\\mathrm{sing}}"),
    ("exposant 0,58", "0,58"),
    ("Stijepovic", "Stijepovic"),
    ("Rathjens 2018", "Rathjens"),
    ("vitesse 1 m/s", "1~m/s"),
]
for libelle, motif in SONDES:
    n = tex.count(motif)
    print("%-20s %-24s %d occurrence(s)" % (libelle, motif, n))
    if n and n <= 4:
        pos = 0
        for _ in range(n):
            i = tex.find(motif, pos)
            extrait = tex[max(0, i - 130):i + 130].replace("\r", " ").replace("\n", " ")
            print("     ...%s..." % extrait.encode("ascii", "replace").decode("ascii")[:230])
            pos = i + 1
