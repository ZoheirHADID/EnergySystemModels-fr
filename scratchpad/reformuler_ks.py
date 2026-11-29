"""Reformule proprement l'entree k_s du tableau de nomenclature."""
import io

B = chr(92)
CHEMIN = r"A:\OneDrive\_Github_\Formation---Solveur-MINLP\article\Article-2026-layout\article.tex"
tex = io.open(CHEMIN, encoding="utf-8", errors="replace", newline="").read()

AVANT = ("hypothèse de conception, sans source dans les antériorités lues, non\r\n"
         "balayée " + B + "emph{sensibilit\\'e non r\\'ealis\\'ee}")
APRES = ("hypothèse de conception, sans source dans les antériorités lues~; "
         "la sensibilité correspondante n'a pas été exécutée")

if AVANT in tex:
    tex = tex.replace(AVANT, APRES, 1)
    io.open(CHEMIN, "w", encoding="utf-8", newline="").write(tex)
    print("reformule")
else:
    # repli : on cherche la sous-chaine sur une seule ligne
    simple = "balayée " + B + "emph{sensibilit\\'e non r\\'ealis\\'ee}"
    if simple in tex:
        tex = tex.replace(simple, "et la sensibilité correspondante n'a pas été exécutée", 1)
        io.open(CHEMIN, "w", encoding="utf-8", newline="").write(tex)
        print("reformule (variante)")
    else:
        print("motif introuvable, rien change")

i = tex.find("k_s$ & 1,5")
print(repr(tex[i:i + 150]) if i > 0 else "entree k_s introuvable")
