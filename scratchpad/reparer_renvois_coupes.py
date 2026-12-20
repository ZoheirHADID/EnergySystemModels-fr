"""Répare les renvois coupés : backslash suivi d'un saut de ligne puis "nef{..."."""
import glob
import io

B = chr(92)
CORRIGES = 0

for chemin in glob.glob(r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\*.tex"):
    texte = io.open(chemin, encoding="utf-8", errors="replace").read()
    avant = texte
    for saut in ("\r\n", "\n", "\r"):
        texte = texte.replace(B + saut + "nef{", B + "ref{")
    if texte != avant:
        n = avant.count(saut + "nef{")
        io.open(chemin, "w", encoding="utf-8", newline="").write(texte)
        CORRIGES += n
        print("%-30s %d renvoi(s) repare(s)" % (chemin.rsplit(chr(92), 1)[-1], n))

print("total :", CORRIGES)

