"""Renforce le paragraphe de gain : les trois nombres de la trame + retour."""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\04-production-utilites.tex"
texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

ANCIEN = (r"\textbf{Gain condensation} : +10,0 points PCI, soit 2\,043~kW récupérés "
          r"et 552~kEUR/an (6\,000~h/an, 45~€/MWh gaz).")

NOUVEAU = (r"\textbf{Le gain, en trois nombres.} \emph{Énergie} : 2\,043~kW récupérés "
           r"pendant 6\,000~h/an, soit \textbf{12\,258~MWh/an} de gaz non brûlé. "
           r"\emph{Coût} : à 45~€/MWh, \textbf{552~k€/an}. "
           r"\emph{Retour} : un économiseur à condensation coûte de l'ordre de "
           r"120~k€ pour une chaudière de 5~MW ; transposé ici en proportion de "
           r"la puissance (528~k€ pour 22~MW, la loi la plus prudente — une loi "
           r"de surface donnerait 324~k€), le retour vaut \textbf{11 à 12~mois}. "
           r"Le rendement passe de 92,09 à 102,10\,\% PCI (+10,0 points) et de "
           r"82,43 à 91,44\,\% PCS.")

if "Le gain, en trois nombres" in texte:
    print("deja present")
elif ANCIEN in texte:
    io.open(CHEMIN, "w", encoding="utf-8", newline="").write(
        texte.replace(ANCIEN, NOUVEAU, 1))
    print("paragraphe de gain renforce")
else:
    print("ANCRE INTROUVABLE")
