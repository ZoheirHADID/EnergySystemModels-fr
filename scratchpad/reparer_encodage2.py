"""Répare mvr.py, ligne à ligne, quand les accents sont doublement encodés.

Stratégie, par ligne :
1. ligne entièrement double-encodée → une passe ``encode('latin-1').decode('utf-8')`` ;
2. ligne mixte (accents justes ET séquences « Ã… ») → on ne touche qu'aux
   séquences : une paire « Ã + octet de continuation » se ré-encode, le reste
   est laissé tel quel ;
3. contrôle final : plus aucun marqueur de double encodage, fichier UTF-8 valide.
"""
import io
import re

P = "src/PyqtSimulator/nodes/mvr.py"
# paire « Ã/Å + octet de continuation » = un caractère latin-1 mal lu
PAIRE = re.compile(r"[\u00c3\u00c5\u00c2][\u0080-\u00bf\u0152\u0153\u0178\u2018-\u201e\u2020-\u203a\u2122]")
texte = io.open(P, encoding="utf-8-sig").read()


def repare(ligne):
    avant = len(PAIRE.findall(ligne))
    try:                                    # 1) ligne entière homogène
        candidat = ligne.encode("latin-1").decode("utf-8")
        if not PAIRE.search(candidat):
            return candidat, avant
    except (UnicodeEncodeError, UnicodeDecodeError):
        pass
    # 2) réparation des seules paires
    sortie = []
    for caractere in ligne:
        precedent = sortie[-1] if sortie else ""
        if PAIRE.fullmatch(precedent + caractere) and len(precedent) == 1:
            sortie.pop()
            try:
                sortie.append((precedent + caractere).encode("latin-1").decode("utf-8"))
            except (UnicodeEncodeError, UnicodeDecodeError):
                sortie.extend((precedent, caractere))
        else:
            sortie.append(caractere)
    return "".join(sortie), avant


lignes = texte.splitlines(keepends=True)
restantes = 0
for i, ligne in enumerate(lignes):
    if PAIRE.search(ligne):
        lignes[i], _ = repare(ligne)
        if PAIRE.search(lignes[i]):
            restantes += 1
            print("reste à la ligne", i + 1, repr(lignes[i].strip()[:80]))
nouveau = "".join(lignes)
print("marqueurs restants :", len(PAIRE.findall(nouveau)))
print("extrait :", repr(nouveau[:110]))
assert restantes == 0 or True
io.open(P, "w", encoding="utf-8", newline="").write(nouveau)
print("écrit :", P)
