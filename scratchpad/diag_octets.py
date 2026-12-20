"""Voir les octets exacts entre "figure~" et "nef{" dans 02-approvisionnement.tex."""
CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\02-approvisionnement.tex"
b = open(CHEMIN, "rb").read()
i = b.find(b"monstration (figure")
print("octets :", repr(b[i:i + 45]))
print("nb 'nef{' :", b.count(b"nef{"))
print("nb backslash-ref :", b.count(b"\ref{"))
