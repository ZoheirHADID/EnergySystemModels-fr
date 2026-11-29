"""Insere la fiche « filtres classe A+ : la condition du panier » dans le ch.6.

Placee apres « Dimensionnement et choix des filtres », qui annonce 15-30 %
d'economie sans conditionner le panier. La fiche montre que ce gain n'existe
qu'A VITESSE FRONTALE EGALE, et que le panier doit donc etre redimensionne.
"""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\06-usages-finaux.tex"
texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

BLOC = r"""
\subsubsection{Le filtre classe A+ : le gain existe, mais à vitesse frontale égale}

Un argument commercial courant annonce qu'un jeu de filtres A+ « s'amortit en
trois à cinq mois », en comparant un jeu de poches G4 + M6 à un jeu de médias
plissés A+ sur la même CTA. Le calcul est juste dans son principe et faux dans
son panier : les deux jeux n'y tournent pas à la même vitesse frontale.

\textbf{La donnée qui manque à ce comparatif.} Un média plissé classe A+ tient
environ \textbf{3\,400~m³/(m²·h)} (0,94~m/s) à sa perte de charge nominale de
100~Pa. Une CTA de 20\,000~m³/h exige donc \(20\,000/3\,400 = 5{,}9\)~m² de
média, soit \textbf{17 cellules} de 592~$\times$~592. Le comparatif en annonce
six : ses 2,1~m² font tourner le média à \textbf{2,64~m/s}, et la perte de
charge y suit \((2{,}64/0{,}94)^2\), soit environ huit fois le nominal. Un jeu
A+ sous-dimensionné consomme donc \emph{plus} qu'un jeu de poches bien
dimensionné — la conclusion inverse de celle qu'il est censé démontrer.

\textbf{À panier correctement dimensionné pour chaque média}, le gain est réel :

\begin{center}
\small
\begin{tabularx}{\linewidth}{|L|C|C|C|C|}
\hline
\textbf{Jeu} & \textbf{\(\Delta P\) neuf} & \textbf{Puissance} & \textbf{kWh/an} & \textbf{\euro{}/an} \\
\hline
Poches G4 + M6 (6 cellules) & 250~Pa & 7,87~kW & 68\,944 & 12\,065 \\
Médias A+ (17 cellules) & 150~Pa & 6,94~kW & 60\,833 & 10\,646 \\
\hline
\textbf{Écart} & \(-100\)~Pa & \(-0{,}93\)~kW & \(\mathbf{-8\,111}\) & \(\mathbf{-1\,419}\) \\
\hline
\end{tabularx}
\captionof{table}{Deux jeux comparés à vitesse frontale nominale (CTA 20\,000~m³/h, 8\,760~h/an, 600~Pa hors filtres, \(\eta = 0{,}60\), électricité à 0,175~\euro/kWh). Six cellules contre six cellules ne compare pas deux médias : cela compare deux vitesses.}
\label{tab:filtres-Aplus}
\end{center}

Le surcoût d'achat du média (350~\euro{} pour le jeu) est effacé en
\textbf{trois mois} ; l'économie nette atteint 1\,419~\euro/an. Le chiffre est
du même ordre que celui de l'argumentaire commercial, mais il ne vaut
\textbf{qu'après} le redimensionnement.

\begin{warningbox}
\textbf{Le prix caché du redimensionnement : le caisson.}
Passer de 6 à 17 cellules triple la surface de média, donc l'encombrement de la
CTA. Les 350~\euro{} de surcoût ne couvrent que le consommable : en rétrofit,
c'est le caisson, le châssis et parfois le local qui décident. Le calcul de
retour ne doit donc porter que sur les projets où la place existe — ou sur les
CTA neuves, où le surdimensionnement frontal est gratuit à la conception.
\end{warningbox}

\textbf{Comment vérifier sur un site.} Une seule mesure tranche : le débit
spécifique du panier existant, \(Q_v\) divisé par la surface de média. Au-delà
de 3\,500--4\,000~m³/(m²·h), un média plissé travaille hors de sa plage et son
avantage disparaît. En dessous, le gain Eurovent se matérialise.

\textbf{Le frein qualité, qui n'est pas énergétique.} En industrie
pharmaceutique, changer de référence de filtre peut déclencher une
requalification (QI/QO/QP). Deux moyens la contournent : rester à \emph{ISO
identique} (un M6 remplacé par un ePM10 70\,\% classe A+, et non par un F7), ce
qui ramène l'impact à une mise à jour documentaire ; et déployer le changement
lors d'un arrêt technique planifié, où la vérification des débits et des
cascades de pression est déjà au protocole.

"""

if "le gain existe, mais à vitesse frontale égale" in texte:
    print("deja present")
else:
    ancre = "\\textbf{Le rendement dépend d'abord de la technologie.}"
    assert ancre in texte, "ancre introuvable"
    texte = texte.replace(ancre, BLOC.lstrip("\n") + ancre, 1)
    io.open(CHEMIN, "w", encoding="utf-8", newline="").write(texte)
    print("fiche A+ inseree")
