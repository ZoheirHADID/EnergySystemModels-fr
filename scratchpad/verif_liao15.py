"""Reconstruire l'eq. (15) de Liao & Zhao et verifier qu'elle est plausible.

Texte extrait :  popt ? ?2:778 ? 0:0157te?tc ? ?0:381te ? 9:34?
Les '?' sont des signes perdus. Plusieurs lectures sont possibles ; on les
teste toutes et on garde celle qui rend 70-120 bar sur le domaine publie.
"""


def essais(te, tc):
    """Les lectures plausibles de l'eq. (15)."""
    return {
        "(-2,778+0,0157te)*tc + (-0,381te+9,34)":
            (-2.778 + 0.0157 * te) * tc + (-0.381 * te + 9.34),
        "(-2,778+0,0157te)*(tc-0,381te+9,34)":
            (-2.778 + 0.0157 * te) * (tc - 0.381 * te + 9.34),
        "(2,778-0,0157te)*tc+(0,381te+9,34)":
            (2.778 - 0.0157 * te) * tc + (0.381 * te + 9.34),
        "2,778*(tc+0,381te)+9,34":
            2.778 * (tc + 0.381 * te) + 9.34,
        "2,778*tc - 0,381te + 9,34 - 0,0157te*tc":
            2.778 * tc - 0.381 * te + 9.34 - 0.0157 * te * tc,
    }


for nom, f in essais(0.0, 40.0).items():
    print("%-46s te=0  tc=40 -> %7.1f bar" % (nom, f))
print()
for nom in essais(0.0, 40.0):
    valeurs = [essais(te, tc)[nom] for te in (-10.0, 0.0, 10.0)
               for tc in (30.0, 35.0, 40.0)]
    ok = all(60.0 <= v <= 130.0 for v in valeurs)
    print("%-46s plage %7.1f a %7.1f  %s"
          % (nom, min(valeurs), max(valeurs), "PLAUSIBLE" if ok else ""))
