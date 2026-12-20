"""Ajoute la fiche avant/apres « air comprime 7 -> 6 bar » dans le ch.6.

Trame de Zoheir (2026-11-27) : situation initiale -> scene de l'etat initial ->
action admissible -> scene de l'etat ameliore -> gain chiffre -> renvoi au site.
Les deux puissances viennent des scenes exportees : 316,1 kW a 7 bar et
289,7 kW a 6 bar (lues sur les SVG, pas recalculees a la main).
"""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\06-usages-finaux.tex"
texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

BLOC = r"""
\subsubsection{Réduire la pression du réseau au juste besoin : de 7 à 6~bar}

\paragraph{Situation initiale.} Un atelier alimente ses vérins et ses outils à
7~bar relatifs (8,013~bar absolus). Le relevé au compteur donne \textbf{1~kg/s}
en moyenne sur \textbf{4\,000~h/an} ; le contrat électrique est à
\textbf{120~\euro/MWh}. La question posée est simple : que coûte le dernier bar ?

\begin{center}
\includesvg[inkscape=false,width=0.8\textwidth]{figures/scenes/scene-air-comprime-7bar.svg}
\captionof{figure}{\textbf{État initial} : compression de 1~kg/s d'air de 1,013 à 8,013~bar absolus, $\eta_{is} = 0{,}75$. La puissance de compression est \textbf{lue sur la scène} : 316,1~kW.}
\label{fig:air-avant}
\end{center}

\paragraph{L'action, et sa condition.} Ramener le réseau à 6~bar relatifs
(7,013~bar absolus) demande d'abord de vérifier le \textbf{juste besoin} : aucun
récepteur ne doit exiger plus de 5,5~bar à pleine charge, et le débit ne doit pas
être limité par le débitmètre des outils les plus consommateurs. La condition est
donc un relevé de pression au point le plus défavorisé, pas une intuition. Le
compresseur, lui, ne change pas : seule sa pression de refoulement est abaissée.

\begin{center}
\includesvg[inkscape=false,width=0.8\textwidth]{figures/scenes/scene-air-comprime-6bar.svg}
\captionof{figure}{\textbf{État amélioré} : la même scène, la pression de refoulement passée de 8,013 à 7,013~bar absolus. La puissance tombe à \textbf{289,7~kW}.}
\label{fig:air-apres}
\end{center}

\paragraph{Le gain.} Le bar supprimé fait passer la puissance de compression de
316,1 à 289,7~kW, soit \textbf{$-26{,}4$~kW} ($-8{,}4\,\%$) :
\begin{align*}
\Delta E &= 26{,}4~\mathrm{kW} \times 4\,000~\mathrm{h/an} = 105{,}6~\mathrm{MWh/an}, \\
\Delta \text{coût} &= 105{,}6 \times 120 = \mathbf{12\,672~\euro/an}, \\
\text{retour} &= \frac{1\,000~\euro \text{ (manomètres + réglage)}}{12\,672} \approx \mathbf{1~\text{mois}}.
\end{align*}

À comparer aux \textbf{30~MWh$_e$} et \textbf{3\,600~\euro/an} retenus dans l'audit
agroalimentaire (section~\ref{sec:cas-audit-agroalimentaire}) : l'écart vient du
débit et des heures, pas de la physique. Le rapport $-8{,}4\,\%$ par bar, lui, ne
dépend que du taux de compression initial et se retrouve d'un site à l'autre.

\begin{warningbox}
\textbf{Ce que l'action ne fait pas}
Ramener le réseau à 6~bar ne corrige ni les fuites (25~\% typiques) ni le
rendement du vérin, qui reste le premier poste de perte
(\S\ref{subsubsec:chaine-pneumatique}). Les trois actions se cumulent sans se
remplacer, et c'est l'ordre du retour sur investissement qui décide de la
séquence : pression d'abord, fuites ensuite, substitution en dernier.
\end{warningbox}

Pour le modèle de compression utilisé (rendement isentropique, refroidissement,
détente), voir la page \emph{Compresseur} du guide
\texttt{energysystemmodels-fr}.

"""

if "Réduire la pression du réseau au juste besoin" in texte:
    print("deja present")
else:
    ancre = "\\subsection{Procédés Thermiques Industriels}"
    assert ancre in texte, "ancre introuvable"
    texte = texte.replace(ancre, BLOC.strip() + "\n\n" + ancre, 1)
    io.open(CHEMIN, "w", encoding="utf-8", newline="").write(texte)
    print("fiche air comprime inseree")
