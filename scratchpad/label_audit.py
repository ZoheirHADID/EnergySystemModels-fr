"""Pose le label sec:cas-audit-agroalimentaire et insere la fiche air comprime."""
import io

UTIL = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\04-production-utilites.tex"
texte = io.open(UTIL, encoding="utf-8", errors="replace").read()

ancien = "\\section{Étude de cas : audit énergétique d'un site agroalimentaire}"
if "\\label{sec:cas-audit-agroalimentaire}" not in texte:
    texte = texte.replace(
        ancien, ancien + "\n\\label{sec:cas-audit-agroalimentaire}", 1)
    io.open(UTIL, "w", encoding="utf-8", newline="").write(texte)
    print("label sec:cas-audit-agroalimentaire pose")
else:
    print("label deja present")
