"""Verification numerique des correlations (13) et (15) de Liao & Zhao 2000.

L'extraction texte coupe les fractions : on reconstruit les deux equations et on
verifie qu'elles rendent des pressions optimales PLAUSIBLES (70-120 bar) sur le
domaine annonce par l'article (te de -10 a 20 degC, tc de 30 a 60 degC).
"""


def popt_eq13(te, tc, kc):
    """Eq. (13) : K/C = sensibilite du rendement isentropique a la pression."""
    num = 2.7572 - 0.1304 * te - 3.072 * kc
    den = 1.0 - 0.0538 * te - 0.1606 * kc
    num2 = 8.7946 - 0.02605 * te - 105.48 * kc
    den2 = 1.0 - 0.05163 * te - 0.2212 * kc
    return (num / den) * tc + num2 / den2


def popt_eq15(te, tc):
    """Eq. (15) : rendement isentropique independant de la pression de refoulement."""
    return (-2.778 + 0.0157 * te) * tc + (-0.381 * te + 9.34)


print("Eq. (15), K/C independant de pc :")
print("%6s %6s %10s" % ("te", "tc", "p_opt (bar)"))
for te in (-10.0, 0.0, 10.0):
    for tc in (30.0, 35.0, 40.0):
        print("%6.0f %6.0f %10.1f" % (te, tc, popt_eq15(te, tc)))

print("\nEq. (13), avec K/C :")
print("%6s %6s %6s %12s" % ("te", "tc", "K/C", "p_opt (bar)"))
for te in (-10.0, 0.0, 10.0):
    for tc in (35.0, 40.0):
        for kc in (0.0, 0.1, 0.2):
            print("%6.0f %6.0f %6.1f %12.1f" % (te, tc, kc, popt_eq13(te, tc, kc)))
