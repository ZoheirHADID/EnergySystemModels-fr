"""Ajoute la scene 180 degC en regard de la 50 degC (trame avant/apres).

Le passage publiait une seule scene (fumees a 50 degC). La trame impose de
montrer l'etat initial ET l'etat ameliore : la scene 180 existe deja
(figures/scenes/chaudiere-22mw-180.json), on la publie avant.
"""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\04-production-utilites.tex"
texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

BLOC = r"""\begin{center}
\includesvg[inkscape=false,width=\textwidth]{figures/scenes/scene-chaudiere-22mw-180.svg}
\captionof{figure}[Scène PyqtSimulator : chaudière gaz 22 MW, fumées à 180 °C]{\textbf{Situation initiale} : la même chaudière de 22~MW (gaz de Hassi R'Mel, 2\,000~Nm³/h, O$_2$ 3,5\,\%) avec fumées évacuées à 180~°C, au-dessus du point de rosée (57,2~°C) : aucun condensat n'est récupéré. Calculée par le nœud \og{}Chaudière GN\fg{} (EN~12952-15). Scène rouvrable : \texttt{figures/scenes/chaudiere-22mw-180.json}.}
\label{fig:scene-chaudiere-22mw-avant}
\end{center}

"""

if "scene-chaudiere-22mw-avant" in texte:
    print("deja present")
else:
    ancre = ("\\begin{center}\n\\includesvg[inkscape=false,width=\\textwidth]"
             "{figures/scenes/scene-chaudiere-22mw-50.svg}")
    assert ancre in texte, "ancre de la scene 50 degC introuvable"
    texte = texte.replace(
        ancre,
        BLOC
        + "\\begin{center}\n\\includesvg[inkscape=false,width=\\textwidth]"
          "{figures/scenes/scene-chaudiere-22mw-50.svg}", 1)
    io.open(CHEMIN, "w", encoding="utf-8", newline="").write(texte)
    print("scene 180 degC inseree avant la scene 50 degC")
