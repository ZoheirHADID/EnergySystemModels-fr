"""Leve le todo k_s avec le balayage reel (validation/results/layout_sweep)."""
import io

B = chr(92)
CHEMIN = r"A:\OneDrive\_Github_\Formation---Solveur-MINLP\article\Article-2026-layout\article.tex"
tex = io.open(CHEMIN, encoding="utf-8", errors="replace", newline="").read()

AVANT = ("hypothèse de conception, sans source dans les antériorités lues~; "
         "la sensibilité correspondante n'a pas été exécutée")
APRES = ("hypothèse de conception, sans source dans les antériorités lues~; "
         "balayée sur $\\{0{,}5\\,;\\,1{,}5\\,;\\,3\\}$~W/(m$\\cdot$K) "
         "(section~\\ref{sec:resultats})")

if AVANT in tex:
    tex = tex.replace(AVANT, APRES, 1)
    io.open(CHEMIN, "w", encoding="utf-8", newline="").write(tex)
    print("k_s : balayage renvoye")
else:
    print("motif introuvable")
    i = tex.find("k_s$ & 1,5")
    print(repr(tex[i:i + 160]))
