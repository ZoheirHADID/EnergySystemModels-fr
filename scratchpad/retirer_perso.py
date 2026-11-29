"""Retire des PAGES_SECTEURS les sections « Paramètres à personnaliser »
redondantes avec la colonne « Paramètres de la fonction » du tableau."""

import io

CHEMIN = "tools/pages_cee.py"
s = io.open(CHEMIN, encoding="utf-8").read()
avant = len(s)
n = 0
while '("Paramètres à personnaliser", perso([' in s:
    d = s.index('("Paramètres à personnaliser", perso([')
    f = s.index('        ]), """\n', d) + len('        """)')
    f = s.index('"""\n', f) + len('"""\n') + len("\n")
    s = s[:d] + s[f:]
    n += 1
io.open(CHEMIN, "w", encoding="utf-8").write(s)
print("sections retirées :", n, "|", avant, "->", len(s))
