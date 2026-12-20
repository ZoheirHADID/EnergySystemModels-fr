"""Restaure calculate() dans CompositeWall.py, ecrasee par une insertion."""
import io

ORIG = r"C:\Users\zohei\AppData\Local\Temp\cw_orig.py"
CIBLE = r"A:\OneDrive\_Github_\EnergySystemModels\src\HeatTransfer\CompositeWall.py"

orig = io.open(ORIG, encoding="utf-8", errors="replace").read()
actuel = io.open(CIBLE, encoding="utf-8", errors="replace").read()

# extraire la methode calculate() de l'original (de 'def calculate' a 'def thickness_for')
deb = orig.find("    def calculate(self):")
fin = orig.find("    def thickness_for_heat_loss")
bloc = orig[deb:fin]
print("bloc extrait : %d caracteres" % len(bloc))

# l'inserer dans le fichier actuel, avant thickness_for_heat_loss
if "def calculate(self):" in actuel:
    print("calculate() deja presente, rien a faire")
else:
    pos = actuel.find("    def thickness_for_heat_loss")
    if pos < 0:
        raise SystemExit("point d'insertion introuvable")
    actuel = actuel[:pos] + bloc + actuel[pos:]
    io.open(CIBLE, "w", encoding="utf-8", newline="").write(actuel)
    print("calculate() restauree")

verif = io.open(CIBLE, encoding="utf-8", errors="replace").read()
for nom in ("def calculate", "def activer_inertie", "def pas_de_temps",
            "def capacite_thermique", "def thickness_for_heat_loss", "def summary"):
    print("%-32s %s" % (nom, "OK" if nom in verif else "ABSENT"))
