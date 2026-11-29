"""Retire la fonction Muller-Steinhagen (article absent) et repare _dp_monophasique."""
import io

B = chr(92)
CHEMIN = (r"A:\OneDrive\_Github_\EnergySystemModels\src\ThermodynamicCycles"
          r"\Hydraulic\TwoPhaseFriction.py")
tex = io.open(CHEMIN, encoding="utf-8", errors="replace", newline="").read()

# 1. reparer la fin tronquee de _dp_monophasique
FIN_MSH = tex.find("def muller_steinhagen_heck")
DEBUT = tex.find("def _dp_monophasique")
CORPS = ("def _dp_monophasique(G, rho, mu, d):\n"
         '    """Perte de charge par frottement d\'un ecoulement total (Pa/m), tube lisse.\n'
         "\n"
         "    Blasius f = 0,316 Re^-0,25 en turbulent, 64/Re en laminaire.\n"
         '    """\n'
         "    re = G * d / mu\n"
         "    if re < 1.0:\n"
         '        raise ValueError("Reynolds nul : debit massique absent")\n'
         "    f_darcy = 64.0 / re if re < RE_TRANSITION else 0.316 * re ** -0.25\n"
         "    return f_darcy * (G ** 2) / (2.0 * rho * d)\n"
         "\n\n")
if DEBUT >= 0 and FIN_MSH > DEBUT:
    print("bloc muller_steinhagen : positions %d a %d" % (DEBUT, FIN_MSH))
    tex = tex[:DEBUT] + CORPS + tex[FIN_MSH:]
    io.open(CHEMIN, "w", encoding="utf-8", newline="").write(tex)
    print("fonction retiree et _dp_monophasique repare")
else:
    print("positions inattendues : _dp=%d, MSH=%d" % (DEBUT, FIN_MSH))
