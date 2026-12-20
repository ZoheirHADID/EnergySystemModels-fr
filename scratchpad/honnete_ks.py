"""Rend le todo k_s honnete : hypothese declaree, non balayee, sensiblite a faire."""
import io

B = chr(92)
CHEMIN = r"A:\OneDrive\_Github_\Formation---Solveur-MINLP\article\Article-2026-layout\article.tex"
tex = io.open(CHEMIN, encoding="utf-8", errors="replace", newline="").read()

OUVRE = B + "todo{"
i = tex.find(OUVRE, tex.find("balayage"))
print("position :", i)
if i < 0:
    raise SystemExit("todo k_s introuvable")

j = i + len(OUVRE)
profondeur = 1
while j < len(tex) and profondeur:
    if tex[j] == "{":
        profondeur += 1
    elif tex[j] == "}":
        profondeur -= 1
    j += 1
print("todo lu :", tex[i:j].encode("ascii", "replace").decode("ascii")[:120])

# On remplace le marqueur par une declaration d'hypothese explicite.
REMPLACE = (B + "emph{sensibilit\\'e non r\\'ealis\\'ee}")
tex = tex[:i] + REMPLACE + tex[j:]
io.open(CHEMIN, "w", encoding="utf-8", newline="").write(tex)
print("marqueurs restants :", tex.count(OUVRE))
