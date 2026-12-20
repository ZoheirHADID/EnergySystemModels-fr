"""Reconstruire l'eq. (18) de Martin (1996) et verifier qu'elle est plausible.

Modele : le canal a chevrons combine deux ecoulements en parallele, l'un
suivant les sillons (cos phi), l'autre les traversant (1 - cos phi). Les
facteurs de frottement s'additionnent en racines carrees inverses.

Forme publiee (Martin 1996, eq. 18) :
    1/sqrt(f) = cos(phi)/sqrt(b*tan(phi) + c*sin(phi) + f0(Re)/cos(phi))
                + (1 - cos(phi))/sqrt(f1(Re))
avec f0 = a*f1, a = 3,8 (jeu standard), b = 0,18, c = 0,36.
"""
import math


def f1(Re, K=0.32, n=0.28):
    """Facteur de frottement longitudinal, f1 = K/Re^n (Heavner 1993, tab. 1)."""
    return K / Re ** n


def f_martin(Re, phi_deg, a=3.8, b=0.18, c=0.36):
    """Facteur de frottement de Martin (1996), eq. (18)."""
    phi = math.radians(phi_deg)
    f1_ = f1(Re)
    f0_ = a * f1_
    x = math.cos(phi)
    terme_croise = 1.0 / math.sqrt(b * math.tan(phi) + c * math.sin(phi)
                                   + f0_ / x)
    terme_long = 1.0 / math.sqrt(f1_)
    return 1.0 / (x * terme_croise + (1.0 - x) * terme_long)


print("facteur de frottement de Martin (1996), eau, Re = 2000")
print("%8s %12s" % ("phi", "f"))
for phi in (0, 30, 45, 60, 72, 80, 90):
    try:
        print("%8d %12.4f" % (phi, f_martin(2000.0, phi)))
    except ZeroDivisionError:
        print("%8d  (tan infini : phi = 90 non representable)" % phi)

print("\neffet du Reynolds a phi = 45 deg :")
for Re in (500.0, 1000.0, 2000.0, 5000.0):
    print("  Re = %6.0f -> f = %.4f" % (Re, f_martin(Re, 45)))
