"""Ajoute le tableau des rendements par technologie de ventilateur dans le ch.6.

Manque identifie en confrontant le PDF de formation au livre : le livre ne donne
que 0,444 (rendement cale) et 0,60-0,70 (direct/EC), jamais les plages par
technologie, qui decidens du choix a la conception.
"""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\06-usages-finaux.tex"
texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

BLOC = r"""\textbf{Le rendement dépend d'abord de la technologie.} Le choix du ventilateur
fixe le rendement avant tout réglage : à débit et pression totale donnés, il
sépare deux machines d'un facteur deux sur la puissance.

\begin{center}
\small
\begin{tabularx}{\linewidth}{|L|C|L|}
\hline
\textbf{Technologie} & \textbf{Rendement total} & \textbf{Usage} \\
\hline
Centrifuge à aubes inclinées vers l'arrière (réaction) & 80--87\,\% & CTA de process, forts \(\Delta P\) \\
Centrifuge à aubes inclinées vers l'avant (action) & 57--73\,\% & petits débits, encombrement réduit \\
Hélicoïde (axial) avec diffuseur et redresseur & 60--89\,\% & grands débits, faible \(\Delta P\) \\
Hélicoïde (axial) sans diffuseur & 50--88\,\% & extraction, désenfumage \\
Hélicoïde de paroi & 35--50\,\% & ventilation de local, mur \\
\hline
\end{tabularx}
\captionof{table}{Rendements totaux par technologie de ventilateur (plages constructeur). À \(\Delta P\) et débit donnés, passer d'une machine de paroi (0,40) à une machine à réaction (0,85) divise la puissance par \(0{,}85/0{,}40 = 2{,}1\).}
\label{tab:rendement-ventilateurs}
\end{center}

Ces plages sont celles que prend le modèle \texttt{FanPower} du guide
\texttt{energysystemmodels-fr} (\texttt{eta\_fan}) : la puissance se calcule par
\(P = Q_v\,\Delta P / (\eta_{\text{ventilateur}}\,\eta_{\text{transmission}}\,\eta_{\text{moteur}})\),
et le \textbf{SFP} qui en découle (\(P/Q_v\)) est la grandeur des cahiers des
charges de CTA. Un même réseau à 800~Pa donne ainsi 1\,333~W/(m³/s) à
\(\eta = 0{,}60\), mais 941~W/(m³/s) à \(\eta = 0{,}85\) — et le rendement de
transmission (courroie 0,90 contre accouplement direct 1,00) s'y multiplie.

"""

if "Rendements totaux par technologie de ventilateur" in texte:
    print("deja present")
else:
    ancre = "\\textbf{4. Batteries.}"
    assert ancre in texte, "ancre introuvable"
    texte = texte.replace(ancre, BLOC + ancre, 1)
    io.open(CHEMIN, "w", encoding="utf-8", newline="").write(texte)
    print("tableau des rendements insere avant « 4. Batteries »")
