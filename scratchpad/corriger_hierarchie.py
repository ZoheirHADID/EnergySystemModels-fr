"""Corrige la hierarchie des cas deplaces (subsection dans subsection) + label."""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\04-production-utilites.tex"
texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

corrections = [
    # cas 2 : le sous-titre du cas devient le debut du texte, et le label est pose
    ("\\subsection{Étude de cas : récupération de la chaleur des compresseurs}\n\n"
     "\\subsection{Contexte et analyse énergétique}",
     "\\subsection{Étude de cas : récupération de la chaleur des compresseurs}\n"
     "\\label{sec:cas-chaleur-compresseurs}\n\n"
     "\\subsubsection{Contexte et analyse énergétique}"),
    # cas 3 : idem
    ("\\subsection{Étude de cas : PAC haute température pour la décarbonation}\n\n"
     "\\subsection{Contexte et dimensionnement}",
     "\\subsection{Étude de cas : PAC haute température pour la décarbonation}\n"
     "\\label{sec:cas-pac-ht}\n\n"
     "\\subsubsection{Contexte et dimensionnement}"),
    ("\\subsection{Étude de cas : PAC haute température pour la décarbonation}",
     "\\subsection{Étude de cas : PAC haute température pour la décarbonation}\n"
     "\\label{sec:cas-pac-ht}"),
    # « Bilan Technico-Économique » du cas 3 etait un subsection
    ("\\subsection{Bilan Technico-Économique}",
     "\\subsubsection{Bilan technico-économique}"),
]
for ancien, nouveau in corrections:
    if ancien in texte:
        texte = texte.replace(ancien, nouveau, 1)
        print("corrige :", ancien.splitlines()[0][:70])

# eviter les labels en double
if texte.count("\\label{sec:cas-pac-ht}") > 1:
    premier = texte.find("\\label{sec:cas-pac-ht}")
    suite = texte[:premier + len("\\label{sec:cas-pac-ht}")] + \
        texte[premier + len("\\label{sec:cas-pac-ht}"):].replace("\\label{sec:cas-pac-ht}", "", 1)
    texte = suite
    print("label en double supprime")

io.open(CHEMIN, "w", encoding="utf-8", newline="").write(texte)
print("labels sec:cas-chaleur-compresseurs :", texte.count("\\label{sec:cas-chaleur-compresseurs}"))
print("labels sec:cas-pac-ht :", texte.count("\\label{sec:cas-pac-ht}"))
