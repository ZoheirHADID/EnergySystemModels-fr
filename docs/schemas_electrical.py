"""Schémas du chapitre « Modèles électriques » (``012-electrical``).

Deux figures, une par modèle, produites par les mêmes primitives que les
autres schémas du guide (``generate_param_diagrams``) :

* ``schema_electrique_compensation.svg`` — ``MotorPFCompensation`` : le moteur
  vu de la ligne (P, Q), la batterie de condensateurs qui remonte le facteur
  de puissance, la limite de facturation ``Q ≤ 0,5 P`` et le nouvel état
  (``I_new``, pertes Joule). Le schéma distingue **entrées** (bleu : ce que
  l'auditeur relève sur la plaque), **grandeurs calculées** (vert) et
  **éléments normalisés** (gris pointillé : la gamme de condensateurs du
  marché, qui n'est pas une valeur continue).
* ``schema_electrique_transfo.svg`` — ``TransformerEnergyBalance`` : le jeu de
  barres, ``n`` transformateurs identiques en parallèle, leurs pertes fer
  (permanentes, dès la mise sous tension) et cuivre (en ``S²``), et la charge
  de bascule entre ``n`` et ``n+1`` appareils, ``S* = S_n·√(n(n+1)·P0/Pcc)``,
  que la bibliothèque calcule avec l'option ``n_installed``.

Les noms portés sont ceux du code, relevés dans ``src/Electrical``. Les figures
montrent le calcul, pas l'interface : elles n'emploient pas d'icône de la palette.

    py -3.12 docs/schemas_electrical.py

Sortie : ``docs/source/images/schema_electrique_compensation.svg`` et
``docs/source/images/schema_electrique_transfo.svg``.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent
sys.path.insert(0, str(RACINE))

from generate_param_diagrams import (AXE, MONO, TRAIT, _ecrire, _entete, _ligne,  # noqa: E402
                                     _polyligne, _rect, _texte, _verifier_debordements)

ENTREE = "#1d5f86"         # grandeur relevée (plaque, facture)
CALCUL = "#1e7b4a"         # grandeur calculée
ABSENT = "#8a939c"         # élément normalisé / hors du modèle
FOND_ENTREE = "#e6f1f8"
FOND_CALCUL = "#e5f4ec"
FOND_ABSENT = "#f3f4f5"
REACTIF = "#8e44ad"        # puissance réactive
ACTIF = "#c0392b"          # puissance active

L, H = 1200.0, 760.0


def _fleche_bas(x, y1, y2, couleur, epaisseur):
    """Flèche verticale vers le bas : la pointe est dessinée, le marqueur commun ne s'oriente pas."""
    return [_ligne(x, y1, x, y2 - 9, couleur, epaisseur),
            f'<polygon points="{x - 5:.1f},{y2 - 10:.1f} {x + 5:.1f},{y2 - 10:.1f} {x:.1f},{y2:.1f}" fill="{couleur}"/>']


def _pastille(x, y, n, couleur):
    return [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{couleur}"/>',
            _texte(x, y + 4.5, str(n), 12, "#ffffff", "middle", gras=True)]


def _boite(x, y, w, h, statut, titre, sous_titre=""):
    fond, bord = {"entree": (FOND_ENTREE, ENTREE), "calcul": (FOND_CALCUL, CALCUL),
                  "absent": (FOND_ABSENT, ABSENT)}[statut]
    sortie = [_rect(x, y, w, h, fond, bord, 6, 1.8)]
    if statut == "absent":
        sortie[-1] = sortie[-1].replace("/>", ' stroke-dasharray="6 4"/>')
    sortie.append(_texte(x + w / 2, y + h + 18, titre, 13, TRAIT, "middle", gras=True))
    if sous_titre:
        sortie.append(_texte(x + w / 2, y + h + 34, sous_titre, 11, AXE, "middle"))
    return sortie


def _moteur(cx, cy, r=34.0):
    """Symbole de machine : cercle barré d'un M (moteur asynchrone)."""
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{TRAIT}" '
            f'stroke-width="2"/>',
            _texte(cx, cy + 8, "M", 22, TRAIT, "middle", gras=True)]


def compensation(nom="schema_electrique_compensation.svg") -> Path:
    """Compensation du facteur de puissance d'un moteur : triangle P-Q-S."""
    s = _entete(L, 600.0, "Compensation d'un moteur : ce que calcule "
                          "Electrical.MotorPFCompensation")
    s.append(_texte(24, 32, "Compensation du facteur de puissance d'un moteur — "
                            "plaque, limite, batterie retenue",
                    16, TRAIT, gras=True))

    # --- la ligne d'alimentation et le moteur -------------------------------
    bus = 150
    s.append(_ligne(40, bus, 336, bus, ACTIF, 3.2))
    s += _pastille(38, bus - 26, 1, ENTREE)
    s.append(_texte(58, bus - 22, "ligne 400 V", 12, TRAIT))
    s += _moteur(370, bus)
    s += _pastille(404, bus - 34, 2, ENTREE)
    s.append(_texte(370, bus + 56, "Moteur", 13, TRAIT, "middle", gras=True))
    s.append(_texte(370, bus + 72, "I, cos φ (plaque)", 11, AXE, "middle"))

    # --- la batterie, en dérivation sous la ligne ---------------------------
    x = 160
    s += [_ligne(x, bus, x, bus + 60, REACTIF, 2.6), _ligne(x, bus + 72, x, bus + 130, REACTIF, 2.6),
          _ligne(x - 18, bus + 60, x + 18, bus + 60, REACTIF, 2.8),
          _ligne(x - 18, bus + 72, x + 18, bus + 72, REACTIF, 2.8),
          _texte(x + 26, bus + 71, "Qc", 12, REACTIF, "start", MONO, gras=True)]
    s += _cadre(40, bus + 130, 300, 84, "absent", "Batterie de condensateurs",
                "gamme normalisée : 5, 10, 15, 20, 25… kVAr", "Qc_normalise_kVAr")
    s += _pastille(40, bus + 130, 3, ABSENT)

    # --- le triangle des puissances, même échelle pour P et Q ---
    x0, y0, dx, dy = 600.0, 350.0, 250.0, 215.0      # tan φ = 0,86, soit cos φ = 0,76
    y_lim = y0 - 0.5 * dx                             # limite de facturation : tan φ = 0,5
    x1 = x0 + dx
    s += [_polyligne([(x0, y0), (x1, y0), (x1, y0 - dy), (x0, y0)], TRAIT, 2),
          _ligne(x0, y0, x1, y_lim, CALCUL, 2),
          _ligne(x0, y_lim, x1 + 14, y_lim, CALCUL, 1.4, pointille="5 4"),
          *_fleche_bas(x1 + 14, y0 - dy, y_lim, REACTIF, 2.4),
          _texte(x0 + dx / 2, y0 + 20, "P (kW)", 12, ACTIF, "middle", MONO, gras=True),
          _texte(x1 + 10, y0 - 40, "Q_new (kVAr)", 12, CALCUL, "start", MONO, gras=True),
          _texte(x1 + 24, (y0 - dy + y_lim) / 2 + 4, "Qc", 12, REACTIF, "start", MONO, gras=True),
          _texte(x1 + 20, y_lim + 4, "Q_limite = 0,5 P", 11, CALCUL, "start", MONO),
          _texte(x1 + 20, y0 - dy + 4, "Q avant (kVAr)", 12, TRAIT, "start", MONO, gras=True),
          _texte(x0 + 0.55 * dx, y0 - 0.55 * dy - 12, "S avant", 12, TRAIT, "end", MONO),
          _texte(x0 + 0.62 * dx, y0 - 0.31 * dx + 22, "S après", 12, CALCUL, "start", MONO)]
    s += _pastille(x0 - 18, y0 - 4, 4, CALCUL)

    # --- ce que la bibliothèque calcule ------------------------------------
    lignes = (
        (1, ENTREE, "Ligne", "U (400 V triphasé), I nominal, cos φ de plaque"),
        (2, ENTREE, "Moteur", "P = √3·U·I·cos φ ; Q = P·tan(arccos cos φ)"),
        (3, ABSENT, "Condensateurs", "Qc_theorique = Q − Q_cible, arrondi à la gamme "
                                     "normalisée (jamais une valeur continue)"),
        (4, CALCUL, "Nouvel état", "Q_new = Q − Qc ; cos φ_new ; I_new ; "
                                   "gain_I ; gain_pertes = 1 − (I_new/I)²"),
    )
    y = 470
    for n, couleur, nom_c, texte in lignes:
        s += _pastille(38, y, n, couleur)
        s.append(_texte(58, y + 4.5, nom_c, 12, TRAIT, gras=True))
        s.append(_texte(200, y + 4.5, texte, 11.5,
                        couleur if couleur != ABSENT else TRAIT, "start", MONO))
        y += 30

    fautes = _verifier_debordements(nom, s, L)
    if fautes:
        raise SystemExit("\n".join(fautes))
    return _ecrire(nom, s)


def _cadre(x, y, w, h, statut, *lignes):
    """Cadre avec ses lignes de texte à l'intérieur, centrées ; la première en gras."""
    m = [_boite(x, y, w, h, statut, "")[0]]
    haut = y + h / 2 - 8 * (len(lignes) - 1) + 4
    for k, ligne in enumerate(lignes):
        m.append(_texte(x + w / 2, haut + 16 * k, ligne, 11 if k else 13, AXE if k else TRAIT, "middle", gras=not k))
    return m


def transfo(nom="schema_electrique_transfo.svg") -> Path:
    """Pertes d'un jeu de ``n`` transformateurs : fer, cuivre, charge de bascule."""
    s = _entete(L, 640.0, "Pertes d'un transformateur : ce que calcule "
                          "Electrical.TransformerEnergyBalance")
    s.append(_texte(24, 32, "Pertes d'un jeu de transformateurs — plaque, pertes fer "
                            "et cuivre, nombre en service", 16, TRAIT, gras=True))

    # --- jeu de barres et appareils en parallèle --------------------------
    bus = 150
    s += _pastille(38, bus - 26, 2, CALCUL)
    s.append(_texte(58, bus - 22, "S_ch (kVA) : charge totale du jeu de barres", 12, TRAIT))
    s.append(_ligne(40, bus, 470, bus, ACTIF, 3.2))
    for k, x in enumerate((105, 255, 405)):
        s.append(_ligne(x, bus, x, bus + 40, ACTIF, 2.6))
        s += _cadre(x - 62, bus + 40, 124, 58, "entree", "Transformateur", "n = %d" % (k + 1))
    s += _pastille(38, bus + 130, 1, ENTREE)
    s.append(_texte(58, bus + 134, "n appareils identiques en parallèle", 12, TRAIT))
    s += _cadre(60, bus + 170, 390, 84, "calcul", "Charge de bascule n → n+1",
                "S* = S_n · √(n(n+1)·P0/Pcc)", "option n_installed ; formule à durées égales")

    # --- décomposition des pertes ------------------------------------------
    x, y, w, h = 540, 96, 330, 66
    for k, (statut, titre, detail) in enumerate((
            ("entree", "Pertes fer", "P0 à U nominal, dès la mise sous tension"),
            ("calcul", "Pertes cuivre", "Pcc · (S_ch / (n·S_n))²"),
            ("calcul", "Énergie et coût", "P0·hours_noload + cuivre·hours_load, × prix"))):
        s += _cadre(x, y + 121 * k, w, h, statut, titre, detail)
        if k:
            s += _fleche_bas(x + w / 2, y + 121 * k - 55, y + 121 * k, TRAIT, 1.6)

    # --- ce que la bibliothèque calcule ------------------------------------
    lignes = (
        (1, ENTREE, "Plaque", "S_n, P0, Pcc, Ucc, I0 ; hours_load, hours_noload ; "
                              "cost_active, cost_reactive"),
        (2, CALCUL, "Point de charge", "taux de charge = S_ch / (n·S_n) ; au-delà de "
                                       "100 %, TransformerOverloadWarning"),
        (3, CALCUL, "Pertes", "actives : P0 + Pcc·(S_ch/(n·S_n))² ; réactives : "
                              "Q0 + Qcc·(S_ch/(n·S_n))²"),
        (4, CALCUL, "Coût", "energie_*_perdue_kWh × prix ; balance_transformers "
                            "compare plusieurs (n, S_ch)"),
    )
    y2 = 500
    for n, couleur, nom_c, texte in lignes:
        s += _pastille(38, y2, n, couleur)
        s.append(_texte(58, y2 + 4.5, nom_c, 12, TRAIT, gras=True))
        s.append(_texte(200, y2 + 4.5, texte, 11.5,
                        couleur if couleur != ABSENT else TRAIT, "start", MONO))
        y2 += 30

    fautes = _verifier_debordements(nom, s, L)
    if fautes:
        raise SystemExit("\n".join(fautes))
    return _ecrire(nom, s)


def main() -> int:
    print(compensation())
    print(transfo())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
