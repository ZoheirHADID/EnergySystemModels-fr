"""Liste les titres d'un .rst (niveau par caractere de soulignement)."""
import io
import sys

chemin = sys.argv[1]
lignes = io.open(chemin, encoding="utf-8").read().split("\n")
for i in range(len(lignes) - 1):
    t = lignes[i].strip()
    s = lignes[i + 1].strip()
    if t and s and len(s) >= 3 and set(s) <= set("=-~^\"'") and len(s) >= len(t) - 2:
        print("%4d  %s  %s" % (i + 1, s[0], t.encode("ascii", "replace").decode()))
