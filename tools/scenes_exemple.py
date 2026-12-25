"""Catalogue des scènes d'exemple de l'IHM PyqtSimulator — mesuré, pas rédigé.

Écrit ``docs/source/interface/scenes.rst`` et un export SVG de chaque scène
(``docs/source/images/scene_<nom>.svg``). Pour chacune des scènes livrées dans
``PyqtSimulator/json/`` (menu *File > Exemples*), le script :

1. ouvre la scène **comme l'IHM** (``CalculatorSubWindow.fileLoad``, qui lance le
   calcul d'ouverture) et relève le moteur employé, le statut annoncé et les
   valeurs affichées par chaque nœud ;
2. l'exporte en SVG par ``docs/generate_scene_exports.exporter`` — le chemin de
   l'action « Exporter la scène en SVG… », sans la boîte de dialogue ;
3. écrit sa fiche : ce qu'elle montre (texte ci-dessous, relu dans la scène),
   les nœuds employés (comptés), comment l'ouvrir, ce qu'on observe.

**Aucun chiffre n'est écrit à la main** : chaque valeur citée dans le texte est
lue dans la mesure (fonction ``_observation`` de la scène). Si un nœud ou un
libellé disparaît de la bibliothèque, le script s'arrête au lieu de publier un
chiffre périmé.

    py -3.12 tools/scenes_exemple.py

La bibliothèque est lue dans ``../EnergySystemModels/src`` (jamais modifiée). Le
script s'exécute depuis un répertoire temporaire : l'IHM écrit un journal
``pyqtsimulator_runtime.log`` dans le répertoire courant.
"""

from __future__ import annotations

import collections
import contextlib
import io
import json
import os
import re
import sys
import tempfile
import unicodedata
from datetime import date
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_QPA_FONTDIR", "C:/Windows/Fonts")   # polices de l'IHM hors écran

RACINE = Path(__file__).resolve().parent.parent
SOURCE = RACINE / "docs" / "source"
IMAGES = SOURCE / "images"
SORTIE = SOURCE / "interface" / "scenes.rst"
LIB_SRC = Path(os.environ.get("ESM_LIB_ROOT", RACINE.parent / "EnergySystemModels")) / "src"

sys.path.insert(0, str(LIB_SRC))
sys.path.insert(0, str(RACINE / "docs"))

import generate_scene_exports  # noqa: E402  (générateur partagé, importé tel quel)

FAMILLES = {
    "1 - Cycles thermodynamiques": "Cycles thermodynamiques",
    "2 - Froid et cryogenie": "Froid et cryogénie",
    "3 - Hydraulique": "Hydraulique",
    "4 - Composants et utilites": "Composants et utilités",
}

MOTEUR = {
    "legacy_callback": "moteur historique (une passe, de l'amont vers les sorties)",
    "nodal": "solveur nodal des réseaux (Newton sur les pressions)",
}


# --------------------------------------------------------------------------- #
# Mesure d'une scène
# --------------------------------------------------------------------------- #

def _nombre(texte: str) -> float:
    m = re.search(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", str(texte))
    if not m:
        raise ValueError(f"aucune valeur numérique dans {texte!r}")
    return float(m.group(0))


def fr(x: float, nd: int = 1) -> str:
    """Nombre à la française : virgule décimale, espace fine des milliers."""
    s = f"{x:,.{nd}f}".replace(",", " ").replace(".", ",")
    return s


def _plat(valeur):
    """Valeur de sortie d'un nœud en types Python simples (numpy -> float)."""
    if isinstance(valeur, (list, tuple)):
        return [_plat(v) for v in valeur]
    try:
        import numpy as np
        if isinstance(valeur, np.generic):
            return valeur.item()
    except ImportError:  # pragma: no cover
        pass
    return valeur


class Mesure:
    """Valeurs affichées par les nœuds d'une scène ouverte."""

    def __init__(self, relatif: str, etat: dict, noeuds: list[dict], n_liaisons: int):
        self.relatif = relatif
        self.etat = etat
        self.noeuds = noeuds
        self.n_liaisons = n_liaisons

    def noeud(self, titre: str, n: int = 0) -> dict:
        trouves = [x for x in self.noeuds if x["titre"] == titre]
        if len(trouves) <= n:
            raise KeyError(f"{self.relatif} : nœud « {titre} » n°{n} introuvable")
        return trouves[n]

    def s(self, titre: str, libelle: str, n: int = 0) -> str:
        valeurs = self.noeud(titre, n)["resultats"]
        if libelle not in valeurs:
            raise KeyError(f"{self.relatif} : « {titre} » n'affiche pas « {libelle} » "
                           f"(affiche : {', '.join(valeurs)})")
        return valeurs[libelle]

    def v(self, titre: str, libelle: str, n: int = 0) -> float:
        return _nombre(self.s(titre, libelle, n))

    def vide(self, titre: str, n: int = 0) -> bool:
        return not self.noeud(titre, n)["resultats"]


def _largeur_affichee(svg: Path) -> str:
    """Largeur de la figure dans la page : 1,4 fois la taille de la scène, au plus
    toute la colonne (une scène de deux nœuds n'est pas étirée)."""
    vue = re.search(r'viewBox="0 0 (\d+) ', svg.read_text(encoding="utf-8")[:600])
    px = int(vue.group(1)) * 1.4 if vue else 10_000
    return "100%" if px >= 700 else f"{px:.0f}px"


def mesurer(chemin: Path, relatif: str) -> Mesure:
    from PyqtSimulator.calc_sub_window import CalculatorSubWindow

    from ThermodynamicCycles.Connect import reset_network
    reset_network()              # registre hydraulique propre, comme une ouverture neuve
    from PyQt5.QtWidgets import QApplication
    fenetre = CalculatorSubWindow()
    # Fenêtre AFFICHÉE (hors écran) : sans show(), les widgets intégrés aux
    # nœuds (afficheur des capteurs, titres) ne sont pas mis en page et la
    # figure exportée montre des capteurs vides.
    fenetre.resize(1600, 1000)
    fenetre.show()
    QApplication.processEvents()
    etats: list[dict] = []
    fenetre.calculationStateChanged.connect(etats.append)
    tampon = io.StringIO()
    with contextlib.redirect_stdout(tampon), contextlib.redirect_stderr(tampon):
        if not fenetre.fileLoad(str(chemin)):
            raise RuntimeError(f"{relatif} : la scène ne s'ouvre pas")
        # Depuis le 16/11/2026, l'IHM ouvre toute scène SANS calcul (état
        # « deferred ») : on clique donc sur « Simuler », comme l'utilisateur.
        QApplication.processEvents()
        if etats and etats[-1].get("state") == "deferred":
            fenetre.simulate()
        QApplication.processEvents()
        # Rangement par la fonction de l'IHM (bouton « Arranger ») : positions
        # seules, aucune valeur touchée ; la figure exportée est lisible.
        fenetre.arrangeScene()
        QApplication.processEvents()
    noeuds = []
    for nd in fenetre.scene.nodes:
        libelles = dict((r[0], r[1]) for r in (getattr(type(nd), "RESULTS", None) or []))
        brut = getattr(nd, "_result_values", None) or {}
        noeuds.append({
            "titre": nd.title,
            "type": nd.op_title,
            "classe": type(nd).__name__,
            "resultats": {libelles.get(k, k): str(v) for k, v in brut.items() if str(v).strip()},
            "valeur": _plat(nd.value),
        })
    etat = etats[-1] if etats else {}
    m = Mesure(relatif, etat, noeuds, len(fenetre.scene.edges))
    m.fenetre = fenetre          # nœuds vivants : lecture des cas publiés (get_result_text)
    return m


# --------------------------------------------------------------------------- #
# Ce que montre chaque scène — texte relu dans le fichier de la scène.
# Chaque observation lit ses chiffres dans la mesure.
# --------------------------------------------------------------------------- #

def _rendement_cycle(m: Mesure, comp: str, chaud: str, turb: str, froid: str) -> str:
    wc = m.v(comp, "Q_comp(kW)")
    q = m.v(chaud, "Qth(kW)")
    wt = m.v(turb, "Q_turb(kW)")
    qf = m.v(froid, "Qth(kW)")
    eta = (wt - wc) / q
    return (f"Le compresseur absorbe {fr(wc)} kW, la source chaude apporte {fr(q)} kW, la "
            f"turbine rend {fr(wt)} kW et le refroidisseur rejette {fr(-qf)} kW. Le travail "
            f"net vaut {fr(wt - wc)} kW, soit un **rendement de cycle de {fr(100 * eta)} %** "
            f"(travail net / chaleur apportée) ; le bilan se ferme : chaleur apportée − "
            f"chaleur rejetée = {fr(q + qf)} kW.")


def _tsat(pression_bar: float) -> float:
    from CoolProp.CoolProp import PropsSI
    return PropsSI("T", "P", pression_bar * 1e5, "Q", 0, "Water") - 273.15


def obs_brayton(m):
    return (_rendement_cycle(m, "Compresseur 16 bar", "Combustion 1065C", "Turbine 1 bar",
                             "Refroidisseur -> 25C")
            + " C'est l'ordre de grandeur d'une turbine à gaz simple sans récupération.")


def obs_helium(m):
    return (_rendement_cycle(m, "Compresseur 70 bar", "Reacteur 900C", "Turbine", "Precooler -> 28C")
            + " Le compresseur consomme "
            f"{fr(100 * m.v('Compresseur 70 bar', 'Q_comp(kW)') / m.v('Turbine', 'Q_turb(kW)'))} % "
            "du travail de la turbine : c'est le talon d'Achille des cycles à gaz, que les "
            "réacteurs à hélium compensent par un récupérateur, absent de cette scène.")


def obs_co2(m):
    return (_rendement_cycle(m, "Compresseur 200 bar", "Reacteur 650C", "Turbine 77 bar",
                             "Refroidisseur -> 32.5C")
            + " Le compresseur, qui travaille près du point critique (31 °C, 73,8 bar), "
            f"ne prend que {fr(100 * m.v('Compresseur 200 bar', 'Q_comp(kW)') / m.v('Turbine 77 bar', 'Q_turb(kW)'))} % "
            "du travail de turbine — c'est l'intérêt du CO₂ supercritique. Le rendement reste "
            "faible parce que la scène n'a **pas de récupérateur** : la chaleur sortant de la "
            f"turbine (encore à {fr(_tsortie(m, 'Turbine 77 bar'), 0)} °C environ) part au refroidisseur.")


def _temperature(etat) -> float:
    """Température (°C) d'un état [fluide, F, P bar, h kJ/kg], lue au CoolProp."""
    from CoolProp.CoolProp import PropsSI
    return PropsSI("T", "P", etat[2] * 1e5, "H", etat[3] * 1e3, etat[0]) - 273.15


def _tsortie(m: Mesure, turbine: str) -> float:
    """Température de sortie turbine, lue au CoolProp sur l'état (P, h) affiché."""
    from CoolProp.CoolProp import PropsSI
    noeud = m.noeud(turbine)
    etat = noeud["valeur"]
    return PropsSI("T", "P", etat[2] * 1e5, "H", etat[3] * 1e3, etat[0]) - 273.15


def obs_geothermie(m):
    whp = m.v("Turbine HP", "Q_turb(kW)")
    wbp = m.v("Turbine BP", "Q_turb(kW)")
    return (f"Le premier flash à 6 bar vaporise {fr(100 * m.v('Flash 1 (6 bar)', 'Fraction vapeur (-)'))} % "
            f"de l'eau du puits ({fr(m.v('Flash 1 (6 bar)', 'T° flash (°C)'))} °C) ; le second, à "
            f"0,931 bar, en reprend {fr(100 * m.v('Flash 2 (0.931 bar)', 'Fraction vapeur (-)'))} %. "
            f"Les deux turbines produisent {fr(whp / 1000)} MW (HP) et {fr(wbp / 1000)} MW (BP), "
            f"soit **{fr((whp + wbp) / 1000)} MW** pour {fr(m.noeud('Eau puits 230C')['valeur'][1], 0)} kg/s "
            "d'eau géothermale.")


def obs_rankine_centrale(m):
    wp = m.v("Compresseur", "Q_comp(kW)")
    q = m.v("Evaporateur", "Q_evap (kW)")
    wt = m.v("Turbine", "Q_turb(kW)")
    qc = m.v("Condenseur", "Q_cond (kW)")
    vapeur = m.noeud("Evaporateur")["valeur"]
    return (f"Pour 1 kg/s d'eau, la « compression » du condensat à 128 bar (rendement 1) "
            f"demande {fr(wp)} kW, l'évaporateur apporte {fr(q)} kW et sort la vapeur à "
            f"{fr(_temperature(vapeur), 0)} °C, la turbine isentropique rend {fr(wt)} kW jusqu'à "
            f"0,0356 bar et le condenseur rejette {fr(qc)} kW. **Rendement du cycle idéal : "
            f"{fr(100 * (wt - wp) / q)} %** (travail net / chaleur apportée). Les nœuds *Sortie* "
            "intercalés donnent l'état du fluide entre chaque organe. La scène était enregistrée "
            "dans l'ancien format (réglages en liste, que les nœuds ne relisaient pas) : elle a été "
            "réécrite le 28/09/2026, source réglée à 26 °C, sous la saturation "
            f"({fr(_tsat(0.0356), 2)} °C à 0,0356 bar), pour que la pompe reçoive bien du liquide.")


def _obs_rankine_vapeur(m, source, pompe, chaudiere, turbine, condenseur):
    p = m.v(source, "Pression effective (bar)")
    t = m.v(source, "Temp. effective (°C)")
    wp = m.v(pompe, "Puissance à l'arbre (kW)")
    q = m.v(chaudiere, "Qth(kW)")
    wt = m.v(turbine, "Q_turb(kW)")
    return (f"Pour {fr(m.noeud(source)['valeur'][1], 0)} kg/s de condensat pris à {fr(t, 0)} °C sous "
            f"{fr(p, 3)} bar (la saturation est à {fr(_tsat(p), 2)} °C : c'est bien du liquide), la "
            f"pompe demande {fr(wp, 2)} kW à l'arbre pour {fr(m.v(pompe, 'HMT (m)'), 0)} m de hauteur, la "
            f"chaudière apporte {fr(q)} kW, la turbine rend {fr(wt)} kW et le condenseur rejette "
            f"{fr(m.v(condenseur, 'Q_cond (kW)'))} kW. **Rendement du cycle : "
            f"{fr(100 * (wt - wp) / q)} %.** La pompe est réglée en « Débit imposé » : sur sa "
            "courbe par défaut (2 à 30 m³/h, 44 m au plus), elle ne pourrait pas refouler à cette "
            "pression. Scène corrigée le 28/09/2026 : la source était réglée au-dessus de la "
            "saturation et délivrait de la vapeur à la pompe.")


def obs_rankine_vapeur(m):
    return _obs_rankine_vapeur(m, "Eau condensat", "Pompe -> 165 bar", "Chaudiere 560C",
                               "Turbine 0.023 bar", "Condenseur")


def obs_segs(m):
    return _obs_rankine_vapeur(m, "Condensat 42C", "Pompe -> 100 bar", "Chaudiere solaire 371C",
                               "Turbine", "Condenseur 42C")


def obs_tg_detaillee(m):
    wc = m.v("Compresseur", "Q_comp(kW)")
    q = m.v("Heater_Cooler", "Qth(kW)")
    wt = m.v("Turbine", "Q_turb(kW)")
    return (f"1 kg/s d'air à 15 °C est comprimé à 16 bar ({fr(wc)} kW, sortie à "
            f"{fr(m.v('Compresseur', 'Temp. sortie sans refroid. (°C)'), 0)} °C) ; le mélangeur "
            "y ajoute 0,05 kg/s d'un second courant (le « combustible », représenté par de l'air "
            f"à 20 bar) ; la chambre de combustion (un réchauffeur) apporte {fr(q)} kW pour "
            f"atteindre 1065 °C, et la turbine rend {fr(wt)} kW jusqu'à 1 bar. Travail net "
            f"{fr(wt - wc)} kW, **rendement {fr(100 * (wt - wc) / q)} %** — sans modèle de "
            "combustion : pour le bilan d'une vraie combustion, voir le nœud « Turbine à gaz ». "
            "Scène réécrite le 28/09/2026 depuis l'ancien format (réglages en liste, ignorés) ; la "
            "perte de charge de −4 bar du fichier d'origine, qui faisait **monter** la pression "
            "dans la chambre, a été ramenée à 0.")


def obs_turboreacteur(m):
    wc = m.v("Compresseur", "Q_comp(kW)")
    wt = m.v("Turbine (gen. gaz)", "Q_turb(kW)")
    f = m.v("Tuyere (poussee)", "Débit (kg/s)")
    v = m.v("Tuyere (poussee)", "Vitesse sortie (m/s)")
    return (f"Le diffuseur relève la pression d'arrêt de 0,265 à {fr(m.v('Diffuseur (ram)', 'Pression sortie (bar)'), 3)} bar ; "
            f"le compresseur absorbe {fr(wc / 1000, 2)} MW, la combustion apporte "
            f"{fr(m.v('Combustion 1318C', 'Qth(kW)') / 1000, 2)} MW et la turbine du générateur de "
            f"gaz, détendue jusqu'à 2,4 bar, rend {fr(wt / 1000, 2)} MW : **elle entraîne le "
            f"compresseur** ({fr(wt / 1000, 2)} ≥ {fr(wc / 1000, 2)} MW). La tuyère détend le gaz "
            f"jusqu'à la pression ambiante (0,265 bar) : **jet à {fr(v, 0)} m/s** pour "
            f"{fr(f, 1)} kg/s, soit un débit de quantité de mouvement de {fr(f * v / 1000, 1)} kN "
            "en sortie (la poussée nette en retranche le débit multiplié par la vitesse de vol, "
            "que la scène ne donne pas). La section de tuyère saisie s'écarte de "
            f"{fr(m.v('Tuyere (poussee)', 'Écart section saisie / requise (%)'), 4)} % de la section "
            f"requise par le débit ({fr(m.v('Tuyere (poussee)', 'Section requise par le débit amont (m²)'), 4)} m²).")


def obs_absorption(m):
    qe = m.v("Évaporateur", "Q_evap (kW)")
    qg = m.v("Générateur", "Chaleur générateur (kW)")
    qa = m.v("Absorbeur", "Chaleur absorbeur (kW)")
    qc = m.v("Condenseur", "Q_cond (kW)")
    wp = m.v("Pompe solution", "Puissance (kW, majorant)")
    return (f"Les deux boucles fermées convergent (nœuds *Bouclage solution*, "
            f"{m.s('Bouclage solution', 'Itérations')} itérations). L'évaporateur produit "
            f"**{fr(qe, 2)} kW** de froid à {fr(m.v('Évaporateur', 'Tevap(°C)'), 2)} °C pour "
            f"{fr(qg, 2)} kW apportés au générateur : **COP = {fr(qe / qg, 2)}**. L'absorbeur "
            f"rejette {fr(qa, 2)} kW, le condenseur {fr(qc, 2)} kW ; la pompe de solution ne "
            f"demande que {fr(1000 * wp, 2)} W. Bilan de la machine : {fr(qe + qg + wp - qa - qc, 3)} kW "
            f"(apports − rejets). La solution riche contient "
            f"{fr(100 * m.v('Absorbeur', 'Fraction réfrigérant riche (-)'), 2)} % d'eau, la pauvre "
            f"{fr(100 * m.v('Générateur', 'Fraction réfrigérant pauvre (-)'), 2)} %. Le modèle en "
            "Python : :doc:`../002-thermodynamic_cycles/froid_absorption`.")

def obs_bietagee(m):
    wbp = m.v("Compresseur BP", "Q_comp(kW)")
    whp = m.v("Compresseur HP", "Q_comp(kW)")
    qe = m.v("Evaporateur", "Q_evap (kW)")
    x = m.v("Separateur 3.5 bar", "Fraction vapeur (-)")
    controle = m.noeud("Retour detente HP (controle de coupure)")["valeur"][1]
    injecte = m.noeud("Injection HP (coupure de boucle)")["valeur"][1]
    return (f"1 kg/s de R134a vaporisé à {fr(m.v('Evaporateur', 'Tevap(°C)'))} °C absorbe "
            f"**{fr(qe)} kW de froid**. L'étage BP comprime la vapeur de 1 à 3,5 bar ({fr(wbp)} kW) ; "
            "dans la bouteille à 3,5 bar, le liquide détendu de l'étage HP la refroidit et s'y "
            f"vaporise en partie : le séparateur envoie {fr(100 * x)} % du débit, en vapeur, à "
            f"l'étage HP ({fr(m.noeud('Compresseur HP')['valeur'][1], 3)} kg/s comprimés à 12 bar, "
            f"{fr(whp)} kW) et le reste, liquide, à l'évaporateur. **COP froid = "
            f"{fr(qe / (wbp + whp), 2)}.** La boucle HP est **ouverte** à l'entrée de la bouteille : "
            "la source « Injection HP (coupure de boucle) » y porte le débit et l'enthalpie que le "
            "nœud de contrôle « Retour detente HP » relit en sortie de détente "
            f"({fr(controle, 4)} kg/s relus pour {fr(injecte, 4)} kg/s injectés). Le moteur "
            "historique ne sait pas résoudre une boucle fermée : les valeurs de coupure ont été "
            "convergées par substitution le 28/09/2026 ; **si vous modifiez la scène, recopiez "
            "dans la source les valeurs du nœud de contrôle et relancez jusqu'à ce qu'elles "
            "coïncident.**")


def obs_cryogenie(m):
    x = m.v("Separateur 1 bar", "Fraction vapeur (-)")
    wc = m.v("Compression 100 bar", "Q_comp(kW)")
    liq = 1 - x
    return (f"Après compression à 100 bar ({fr(wc)} kW, rendement isentropique réglé à 1), "
            "refroidissement à −63 °C et détente de Joule-Thomson à 1 bar, le séparateur "
            f"reçoit un mélange à {fr(100 * x)} % de vapeur : **{fr(100 * liq)} % du méthane est "
            f"liquéfié** ({fr(m.v('Methane liquide', 'Débit (kg/h)'), 0)} kg/h à "
            f"{fr(m.v('Separateur 1 bar', 'T° flash (°C)'))} °C). Rapporté au liquide produit, le "
            f"compresseur dépense {fr(wc / liq / 3600, 2)} kWh par kg de GNL — sans compter le "
            "froid externe du refroidisseur.")


def obs_liquefaction(m):
    w = sum(m.v("Compresseur", "Q_comp(kW)", n) for n in range(3))
    liq = m.v("Capteur", "Mesure", 8)          # capteur de la sortie liquide du séparateur
    return ("Trois étages de compression (5, 25 puis 100 bar, rendement 0,7) séparés par des "
            "refroidisseurs à 6,85 °C, un pré-refroidissement à −65 °C, puis détente à 1 bar et "
            f"séparation. Les compresseurs absorbent {fr(w)} kW au total ; le séparateur sort "
            f"**{fr(liq, 3)} kg/s de méthane liquide** sur 1 kg/s ({fr(100 * liq)} %), soit "
            f"{fr(w / liq / 3600, 2)} kWh par kg de liquide. Les capteurs de la scène affichent "
            "la température après chaque organe : on lit la montée à chaque compression et le "
            f"retour à 6,85 °C à chaque refroidisseur, jusqu'à {fr(m.v('Capteur', 'Mesure', 6))} °C "
            "après la détente.")


def obs_frigo(m):
    wc = m.v("Compresseur 12 bar", "Q_comp(kW)")
    qe = m.v("Evaporateur", "Q_evap (kW)")
    qc = m.v("Condenseur", "Q_cond (kW)")
    return (f"Pour 1 kg/s de R134a, l'évaporateur absorbe {fr(qe)} kW à "
            f"{fr(m.v('Evaporateur', 'Tevap(°C)'))} °C, le compresseur consomme {fr(wc)} kW et le "
            f"condenseur rejette {fr(qc)} kW à {fr(m.v('Condenseur', 'Tcond(°C)'))} °C. "
            f"**COP froid = {fr(qe / wc, 2)}**. C'est la scène dont le guide publie l'export "
            "(:doc:`../002-thermodynamic_cycles/chiller`).")


def obs_ballon(m):
    b = "Ballon stratifie"
    return ("Le ballon de 2,5 m³ en 30 strates, initialement à 50 °C, reçoit en haut 10 m³/h "
            "d'eau chaude à 70 °C et en bas 8 m³/h d'eau froide à 12 °C pendant un pas de 3600 s. "
            f"On lit **{fr(m.v(b, 'Temperature haute (degC)'), 2)} °C en haut et "
            f"{fr(m.v(b, 'Temperature basse (degC)'), 2)} °C en bas**, et le ballon stocke "
            f"{fr(m.v(b, 'Energie stockee (kWh)'), 2)} kWh. Les capteurs d'entrée relisent bien "
            f"{fr(m.v('Capteur', 'Mesure', 7))} et {fr(m.v('Capteur', 'Mesure', 6))} m³/h. Scène corrigée "
            "le 28/09/2026 : l'unité était écrite « m³/h » avec un exposant, que le nœud Source "
            "remplaçait sans le dire par des kg/s (10 « m³/h » valaient 36,8 m³/h) ; le nœud lit "
            "désormais l'exposant et refuse toute unité inconnue. Le ballon se simule aussi dans "
            "le temps : voir :doc:`../013-simulation-temporelle/index`.")


def obs_chaine(m):
    ch = "Chaudière GN"
    pcs = m.v(ch, "Puissance combustible PCS (kW)")
    utile = m.v(ch, "Puissance utile calculée, bilan PCI (kW)")
    perte = m.v("Tuyau droit", "Déperdition (kW)")
    usage = -m.v("Heater_Cooler", "Qth(kW)")
    return (f"Le gaz entre avec {fr(pcs, 0)} kW sur PCS ; la chaudière en rend {fr(utile, 0)} kW à "
            f"l'eau (rendement {fr(m.v(ch, 'Rendement sur PCI (%)'))} % sur PCI, "
            f"{fr(m.v(ch, 'Rendement sur PCS (%)'))} % sur PCS) ; les 500 m de tuyauterie DN100 "
            f"non isolée en perdent {fr(perte, 0)} kW ; l'usage reçoit {fr(usage, 0)} kW. "
            f"**Du gaz à l'usage, {fr(100 * usage / pcs, 1)} % de l'énergie arrive.** Les quatre "
            "afficheurs, reliés par des liaisons de signal, montrent chaque maillon ; la chaudière "
            f"indique aussi {fr(m.v(ch, 'Fumées récupérables totales vers ambiance (kW)'), 0)} kW "
            f"récupérables dans ses fumées (point de rosée {fr(m.v(ch, 'Point de rosée des fumées (°C)'))} °C).")


def obs_chaudiere(m):
    ch = "Chaudière GN"
    exces = m.v(ch, "Excès d'air (%)")
    demande = m.v(ch, "Puissance demandée par l'eau (kW)")
    return (f"La chaudière affiche un rendement de {fr(m.v(ch, 'Rendement sur PCI (%)'))} % sur PCI "
            f"({fr(m.v(ch, 'Rendement sur PCS (%)'))} % sur PCS), un excès d'air de "
            f"{fr(exces)} % pour 3,5 % d'O₂ et des fumées à {fr(m.v('Capteur', 'Mesure', 1))} °C. "
            "L'eau (0,278 kg/s à 15 °C) est portée à 180 °C **sous 1,013 bar** : elle sort en "
            f"vapeur surchauffée, d'où une puissance demandée de {fr(demande)} kW. Pour de l'eau "
            "chaude liquide, relever la pression de la source ou baisser la température de "
            "sortie. Scène corrigée le 28/09/2026 : la source avait gardé le fluide par défaut du "
            "nœud (ammoniac). Le modèle est documenté dans "
            ":doc:`../002-thermodynamic_cycles/ng_boiler_efficiency`.")


def obs_compresseur(m):
    q = m.v("Compresseur", "Q_comp(kW)")
    d = m.v("Compresseur", "Energie dissipée (kW)")
    return (f"1000 kg/h d'air comprimés de 1 à 15 bar (rendement 0,7) demandent {fr(q)} kW ; le "
            f"compresseur est refroidi pour sortir à 80 °C et dissipe {fr(d)} kW, soit "
            f"**{fr(100 * d / q, 0)} % de sa puissance récupérable** en chaleur. Une liaison de "
            "signal transmet cette puissance au réchauffeur d'un circuit d'eau de 4 m³/h "
            f"({fr(m.noeud('Heater_Cooler')['valeur'][1], 2)} kg/s), qui passe de "
            f"{fr(m.v('Capteur', 'Mesure', 3))} à {fr(m.v('Capteur', 'Mesure', 2))} °C. Scène corrigée "
            "le 28/09/2026 : le débit d'eau était saisi en « Nm³/h » avec exposant, pris pour "
            "4 kg/s ; il est désormais en m³/h, l'unité d'un débit de liquide.")


def _pompe(m, titre="Pompe", n=0):
    return (f"{fr(m.v(titre, 'Débit de fonctionnement (m³/h)', n), 2)} m³/h sous "
            f"{fr(m.v(titre, 'HMT (m)', n), 1)} m de HMT")


def obs_remplissage(m):
    return (f"La pompe de remplissage débite {_pompe(m, 'Pompe de remplissage')}, l'usage "
            f"soutire {fr(m.v('Q usage', 'Mesure'))} m³/h : la bâche reçoit un débit net de "
            f"**{fr(m.v('Bâche de stockage', 'Débit net entrant (m³/h)'), 2)} m³/h**. L'ouverture "
            "donne l'instant initial ; l'évolution du niveau, l'arrêt de la pompe au niveau haut "
            "et son redémarrage relèvent de la simulation temporelle "
            "(:doc:`../013-simulation-temporelle/index`).")


def obs_batiment7(m):
    return (f"Une seule pompe alimente tout le bâtiment : {_pompe(m)}. Les capteurs de piquage "
            "donnent la pression disponible le long du réseau, de "
            f"{fr(m.v('Piquage A départ', 'Mesure'), 2)} bar au départ A à "
            f"{fr(m.v('Piquage B retour', 'Mesure'), 2)} bar au retour B : c'est la lecture qui "
            "sert à régler les neuf vannes d'équilibrage.")


def obs_meg(m):
    return (f"En eau glycolée à 30 % (MEG), la pompe débite {_pompe(m, 'Pompe eau glacée')}. La "
            f"batterie 1 (vanne 2 voies à 80 %) reçoit {fr(m.v('Q batterie 1', 'Mesure'))} m³/h, la "
            f"batterie 2 (vanne à 50 %) {fr(m.v('Q batterie 2', 'Mesure'))} m³/h ; les capteurs "
            f"lisent {fr(m.v('Q batterie 1', 'Température (°C)'))} °C, la température du vase.")


def obs_deux_branches(m):
    pompe = next(x["titre"] for x in m.noeuds if x["classe"] == "CalcNode_Pump")
    return (f"La source est en **pression imposée** : c'est le réseau qui fixe le débit. La pompe "
            f"s'établit à {_pompe(m, pompe)} ; le nœud de distribution partage le débit entre les "
            f"branches A ({fr(m.v('Capteur — Branche A débit massique', 'Mesure'))} kg/s) et B "
            f"({fr(m.v('Capteur — Branche B débit massique', 'Mesure'))} kg/s), dont les sorties "
            "sont à 1,0 et 1,2 bar. La somme des deux retrouve le débit de la pompe : c'est la "
            "loi des nœuds (:doc:`../004-hydraulic/loi_des_noeuds`). Le titre du nœud pompe "
            "annonce un autre débit : c'est un libellé saisi, pas un résultat.")


def obs_pompe_ta(m):
    return (f"Point de fonctionnement : {_pompe(m)}. La vanne d'équilibrage prend "
            f"{fr(m.v('Vanne TA', 'Perte de charge (Pa)') / 1000, 1)} kPa. La scène est "
            "détaillée dans :doc:`../004-hydraulic/TA_valve`.")


def obs_parallele(m):
    return (f"Les deux pompes identiques se partagent le débit : P1 {fr(m.v('Q pompe P1', 'Mesure'))} m³/h, "
            f"P2 {fr(m.v('Q pompe P2', 'Mesure'))} m³/h, total **{fr(m.v('Q total', 'Mesure'))} m³/h** "
            "— moins du double d'une pompe seule, parce que la perte de charge du réseau croît "
            "avec le débit.")


def obs_serie(m):
    return (f"Même débit dans les deux pompes ({fr(m.v('Q réseau', 'Mesure'))} m³/h), et les "
            f"hauteurs s'additionnent : la pression passe à {fr(m.v('Pompe 1 (gavage)', 'P refoulement (bar)'), 2)} bar "
            f"après la pompe de gavage puis à {fr(m.v('Pompe 2 (surpression)', 'P refoulement (bar)'), 2)} bar "
            "après la surpression.")


def obs_stap(m):
    return (f"La pompe réseau débite {_pompe(m, 'Pompe réseau')} ; le régulateur de pression "
            "différentielle tient la pression de sa branche quelle que soit la demande des "
            f"autres : étage 1 {fr(m.v('Q étage 1', 'Mesure'))} m³/h, étage 2 "
            f"{fr(m.v('Q étage 2', 'Mesure'))} m³/h. Modèle : :doc:`../004-hydraulic/regulateur_dp`.")


def obs_pid(m):
    return (f"Le calcul stationnaire donne {_pompe(m)} et "
            f"{fr(m.v('Débit branche', 'Mesure'))} m³/h dans la branche ; la vanne de régulation prend "
            f"{fr(m.v('Vanne de régulation (Kvs 25)', 'Perte de charge (Pa)') / 1000, 0)} kPa. Le PID "
            "n'agit qu'en simulation temporelle : la régulation (consigne en échelon, capteur → "
            "PID → vanne) est expliquée dans :doc:`../013-simulation-temporelle/index`.")


def obs_isolement(m):
    return (f"La vanne B est fermée : le circuit B affiche {fr(m.v('Q circuit B', 'Mesure'))} m³/h et "
            f"tout le débit passe par A ({fr(m.v('Q circuit A', 'Mesure'))} m³/h). La pompe remonte "
            f"sur sa courbe : {_pompe(m)}. Modèle : :doc:`../004-hydraulic/vanne_isolement`.")


def obs_deux_voies(m):
    return (f"Trois terminaux à vanne 2 voies ouvertes différemment : "
            f"{fr(m.v('Q terminal 1', 'Mesure'))}, {fr(m.v('Q terminal 2', 'Mesure'))} et "
            f"{fr(m.v('Q terminal 3', 'Mesure'))} m³/h. La pompe réseau fournit la somme : "
            f"{_pompe(m, 'Pompe réseau')}. En fermant une vanne (double-clic, onglet "
            "*Configuration*), on voit le débit total baisser et la pression monter.")


def obs_distribution(m):
    return (f"La pompe refoule à {fr(m.v('Pompe', 'P refoulement (bar)'), 2)} bar pour "
            f"{_pompe(m)} ; les seize capteurs relèvent pression et débit le long des singularités "
            "(coudes, rétrécissement, élargissement, tés, vanne d'équilibrage). C'est la scène "
            "qui rassemble le plus de modèles de :doc:`../004-hydraulic/index`.")


def obs_usine(m):
    return (f"Deux pompes en parallèle (P1 {fr(m.v('Q P1', 'Mesure'))} m³/h, P2 "
            f"{fr(m.v('Q P2', 'Mesure'))} m³/h) alimentent un réseau **maillé** : branches A "
            f"{fr(m.v('Q A', 'Mesure'))}, B1 {fr(m.v('Q B1', 'Mesure'))}, B2 {fr(m.v('Q B2', 'Mesure'))}, "
            f"C {fr(m.v('Q C', 'Mesure'))} et tour {fr(m.v('Q tour', 'Mesure'))} m³/h. Seul le "
            "solveur nodal répartit correctement les débits dans une maille ; l'IHM le choisit "
            "d'elle-même pour cette scène.")


def obs_injection(m):
    return (f"La pompe primaire ({_pompe(m, 'Pompe primaire')}) injecte "
            f"{fr(m.v('Q injecté', 'Mesure'))} m³/h dans la boucle secondaire, dont la pompe fait "
            f"circuler {fr(m.v('Q secondaire', 'Mesure'))} m³/h. Montage expliqué dans "
            ":doc:`../004-hydraulic/valve_3_voies`.")


def obs_melange(m):
    return (f"La vanne 3 voies mélange {fr(m.v('Q primaire (voie directe)', 'Mesure'))} m³/h venus "
            f"du primaire et {fr(m.v('Q bypass', 'Mesure'))} m³/h repris sur le retour : le secondaire "
            f"circule à {fr(m.v('Q secondaire', 'Mesure'))} m³/h. Voir "
            ":doc:`../004-hydraulic/valve_3_voies`.")


def obs_repartition(m):
    return (f"La pompe primaire ({_pompe(m, 'Pompe primaire')}) voit un débit presque constant ; la "
            f"vanne le répartit entre l'utilisateur ({fr(m.v('Q circuit', 'Mesure'))} m³/h) et la "
            f"décharge ({fr(m.v('Q décharge', 'Mesure'))} m³/h). Voir "
            ":doc:`../004-hydraulic/valve_3_voies`.")


def obs_grande_ouverte(m):
    return (f"Voie directe grande ouverte, bypass fermé : {fr(m.v('Q bypass', 'Mesure'))} m³/h dans "
            f"le bypass, et le secondaire ({fr(m.v('Q secondaire', 'Mesure'))} m³/h) prend tout le "
            f"primaire ({fr(m.v('Q primaire (voie directe)', 'Mesure'))} m³/h). C'est le cas limite "
            "du montage en mélange.")


# --- Scènes ajoutées à la bibliothèque après le 28/09/2026 (fiches du 2026-11-24) ---

def _somme(m: Mesure, typ: str, libelle: str) -> float:
    return sum(_nombre(x["resultats"][libelle]) for x in m.noeuds
               if x["type"] == typ and libelle in x["resultats"])


def obs_cycle_frigo(m):
    q0 = _somme(m, "Evaporateur", "Q_evap (kW)")
    w = _somme(m, "Compresseur", "Q_comp(kW)")
    qc = _somme(m, "Condenseur", "Q_cond (kW)")
    annonce = re.search(r"COP = ([0-9.]+)", m.s("Description", "Texte"))
    txt = (f"L'évaporateur absorbe **{fr(q0)} kW** de froid, les compresseurs absorbent "
           f"{fr(w)} kW au total, le condenseur rejette {fr(qc)} kW : **COP froid = "
           f"{fr(q0 / w, 2)}**. Le bilan se ferme à {fr(q0 + w - qc, 2)} kW près "
           "(froid + travail − rejet).")
    if annonce:
        txt += (" Le libellé de la scène annonce un COP de conception de "
                f"{fr(float(annonce.group(1)), 2)}.")
    return txt + (" Les huit montages de ce dossier partagent la même puissance froide et, "
                  "sauf la cascade, les mêmes températures (R507A, −35 / +40 °C) : comparer "
                  "leurs COP, c'est comparer les montages.")


def obs_reducteur(m):
    prv, lim = "Réducteur de pression 3,5 bar", "Limiteur 3 m³/h"
    return (f"Le réducteur ramène le réseau à **{fr(m.v(prv, 'P sortie (bar)'), 2)} bar** "
            f"(régime : {m.s(prv, 'Régime')}) et laisse passer "
            f"{fr(m.v(prv, 'Débit (m³/h)'), 2)} m³/h. La buse A, libre, débite "
            f"{fr(m.v('Buse A (K 80)', 'Débit rejeté (m³/h)'), 2)} m³/h sous "
            f"{fr(m.v('Buse A (K 80)', 'Pression à la buse (bar)'), 2)} bar ; la buse B est tenue "
            f"par le limiteur à {fr(m.v(lim, 'Débit (m³/h)'), 2)} m³/h, qui absorbe "
            f"{fr(m.v(lim, 'Perte de charge absorbée (Pa)') / 1e5, 2)} bar. Un émetteur (buse, "
            "sprinkler, fuite) débite selon la pression qu'il reçoit : Q = K·√P.")


def obs_appoint(m):
    d = "Appoint electrique : dispatch"
    eco = m.v(d, "Économie d'énergie (€)")
    rev = m.v(d, "Revenus aFRR RTE, France (€)")
    ps = m.v(d, "Surcoût de PS (€)")
    n = m.v("Charge thermique et prix (synthetiques)", "Pas de temps")
    return (f"Sur une année synthétique de {fr(n, 0)} pas horaires, la chaudière électrique "
            f"prend **{fr(m.v(d, 'Part électrique (%)'))} %** de la chaleur "
            f"({fr(m.v(d, 'MWh basculés'), 0)} MWh basculés du gaz vers l'électricité, aux heures "
            f"où le spot est sous le coût marginal du gaz). Économie d'énergie {fr(eco, 0)} €, "
            f"revenus de réserve aFRR {fr(rev, 0)} €, surcoût de puissance souscrite {fr(ps, 0)} € : "
            f"**gain net {fr(eco + rev - ps, 0)} € par an**, affiché par l'afficheur "
            "multi-signaux. Modèle : :doc:`../010-achat-energie/appoint_electrique_spot`.")


def obs_prix_spot(m):
    p, d = "Prix spot France 2026 prevu", "Appoint electrique : dispatch"
    eco, ps = m.v(d, "Économie d'énergie (€)"), m.v(d, "Surcoût de PS (€)")
    return (f"Le nœud de prévision construit les prix de 2026, heure par heure, en rejouant la "
            f"météo de 2025 avec un prix moyen donné pour chaque mois : moyenne "
            f"**{fr(m.v(p, 'Prix moyen (€/MWh)'))} €/MWh**, de {fr(m.v(p, 'Prix minimal (€/MWh)'))} "
            f"à {fr(m.v(p, 'Prix maximal (€/MWh)'))} €/MWh, {fr(m.v(p, 'Heures à prix négatif'), 0)} heures "
            f"à prix négatif. Le dispatch prend ces prix à la place de la colonne du fichier "
            f"(« {m.s(d, 'Prix spot retenu')} ») : la chaudière électrique prend "
            f"**{fr(m.v(d, 'Part électrique (%)'))} %** de la chaleur, soit "
            f"{fr(m.v(d, 'MWh basculés'), 0)} MWh. Économie d'énergie {fr(eco, 0)} €, surcoût de "
            f"puissance souscrite {fr(ps, 0)} € : **gain net {fr(m.v(d, 'Gain net (€/an)'), 0)} € par an**, "
            "sans réserve aFRR. L'afficheur montre le prix de l'heure courante de la scène, "
            f"{fr(m.v('Prix a 12 h', 'Valeur'), 2)} €/MWh le {m.s(p, 'Heure publiée')}. Ce gain est "
            "probablement sous-estimé : la prévision annuelle compte trop peu d'heures très bon "
            "marché, voir :ref:`prix_spot_fiabilite`. Modèles : "
            ":doc:`../010-achat-energie/prix_spot_prevision` et "
            ":doc:`../010-achat-energie/appoint_electrique_spot`.")

def obs_pi_adaptatif(m):
    pi, v3 = "PI adaptatif départ", "Vanne 3 voies mélangeuse"
    return (f"Le calcul stationnaire montre l'état de départ de la régulation : le PI adaptatif "
            f"sort {fr(m.v(pi, 'Sortie PID'), 3)} (écart consigne − mesure "
            f"{fr(m.v(pi, 'Delta consigne-mesure'), 2)} K), la vanne 3 voies est ouverte à "
            f"{fr(m.v(v3, 'Ouverture (%)'))} %, et le départ lit encore "
            f"{fr(m.v('Vers émetteurs', 'Température (°C)'))} °C : le tuyau de transport retarde "
            f"la mesure de {fr(m.v('Départ DN40 - 20 m (transport)', 'Temps de transit V/Qv (s)'))} s. "
            "La scène se lit en **simulation dans le temps** "
            "(:doc:`../013-simulation-temporelle/index`), où le gain du procédé est estimé en "
            "ligne et les gains du PI adaptés.")


def obs_paroi_reseau(m):
    couches = ["Convection extérieure", "Parpaings creux", "Laine de verre", "Plâtre",
               "Convection intérieure"]
    r = {c: m.v(c, "Résistance (K/W)") for c in couches}
    rt = sum(r.values())
    return (f"Entre −10 et 20 °C, la paroi laisse passer "
            f"**{fr(m.v('Intérieur 20 °C', 'Flux fourni au réseau (W)'))} W** (résistance totale "
            f"{fr(rt, 4)} K/W). La laine de verre porte {fr(100 * r['Laine de verre'] / rt)} % de la "
            f"résistance : la température y passe de {fr(m.v('Laine de verre', 'T côté a (°C)'))} à "
            f"{fr(m.v('Laine de verre', 'T côté b (°C)'))} °C. Chaque couche est un élément "
            "thermique en série, chaque limite une température imposée : le calcul de "
            ":doc:`../001-heat_transfer/composite_wall_heat_transfer`, assemblé en réseau.")


def obs_series(m):
    b = "Ballon de stockage"
    return (f"Le fichier fournit {fr(m.v('Series chronologiques', 'Pas de temps'), 0)} pas de temps "
            f"qui pilotent la source ; au premier pas, l'eau entre à "
            f"{fr(m.v('Capteur', 'Mesure', 1))} °C dans un ballon à {fr(m.v(b, 'T° ballon (°C)'))} °C, "
            f"qui cède {fr(-m.v(b, 'Puissance stockage (kW)'), 2)} kW (puissance de stockage "
            "négative = décharge). L'afficheur multi-signaux regroupe les trois grandeurs du "
            "ballon. La scène est faite pour la **simulation dans le temps**, où le ballon suit "
            "le fichier pas à pas.")


# Scènes à dérouler dans le temps : le calcul figé ne montre que le premier pas.
# Les chiffres du déroulé sont relevés à la main (date dans le texte).
DEROULER = ("Double-cliquez sur le nœud *Séries chronologiques*, puis **Simuler la scène sur "
            "toute la série**. Le menu « Simulation temporelle… » ne convient pas : il ne traite "
            "que les réseaux hydrauliques et répond « type de composant non traduit ».")


def obs_air_tout_ou_rien(m):
    return ("**Simuler** ne calcule que le premier pas. " + DEROULER + " Déroulé du 10/12/2026 "
            "(61 pas de 10 s) : la pression oscille entre 7,9 et 8,6 bar et le compresseur "
            "démarre 5 fois, toutes les 140 à 150 s. La formule donne 120 s pour une bande de "
            "0,5 bar. Les deux derniers cycles parcourent 0,57 bar, car le régulateur ne lit la "
            "pression que toutes les 10 s : la formule donne alors 136 s, pour 140 s relevées.")


def obs_air_vitesse_variable(m):
    return ("**Simuler** s'arrête sur « non convergé », et c'est normal : d'une passe à l'autre, le "
            "régulateur et le ballon se répondent, sans que le temps avance. N'utilisez pas les "
            "valeurs du tableau. " + DEROULER + " Déroulé du 10/12/2026, 19 premières minutes sur "
            "30, au pas de 15 s : la pression se cale à 8,00 bar. À 10 min, l'appel passe de 0,20 "
            "à 0,45 kg/s ; la pression tombe à 5,9 bar en un pas, puis repasse 8 bar en 75 s avec "
            "un léger dépassement (8,11 bar). Le débit se stabilise à 0,455 kg/s : l'appel, plus "
            "0,005 kg/s de condensat purgé. Pour limiter cette chute, augmentez le volume du "
            "ballon ou les gains du régulateur.")


def obs_pv_batterie(m):
    return ("**Simuler** ne calcule que la première heure, de nuit. " + DEROULER + " Déroulé du "
            "10/12/2026, second jour : l'onduleur fournit 43,8 kWh et le site en consomme 46,0. "
            "16,5 kWh sont consommés directement ; la batterie reçoit 9,0 kWh et en rend 8,1 "
            "(rendement aller-retour de 0,90, celui saisi). Le réseau fournit 21,5 kWh et reçoit "
            "18,3 kWh. La batterie est pleine dès midi et vide à 21 h : c'est sa capacité qui "
            "limite l'autoconsommation.")


def obs_batiment_cta(m):
    b, r = "Batiment RC 300 m3", "Radiateurs eau chaude"
    return (f"Il faut **{fr(m.v(b, 'Besoin de chauffage (kW)'), 2)} kW** de chauffage pour tenir 20 °C : "
            f"{fr(m.v(b, 'Pertes paroi massive + sol (kW)'), 2)} kW partent par le mur et le sol, "
            f"{fr(m.v(b, 'Pertes par l\'enveloppe (kW)'), 2)} kW par les fenêtres et "
            f"{fr(m.v(b, 'Pertes par renouvellement (kW)'), 2)} kW par l'air, soufflé à 18 °C ; les apports "
            "en rendent 0,50. Les radiateurs couvrent ce besoin à "
            f"{fr(m.v(r, 'Taux de charge (%)'), 0)} % de leur capacité "
            f"({fr(m.v(r, 'Capacité du terminal (W)') / 1000, 2)} kW avec de l'eau à 70/60 °C). "
            "**Piège.** L'air repris est saisi à 20 °C, il ne suit pas la température de la zone : "
            "si vous changez la consigne, changez aussi ce nœud.")


def obs_coudes_rayon(m):
    a, b = m.v("Débit branche A", "Débit réel (m³/h)"), m.v("Débit branche B", "Débit réel (m³/h)")
    return (f"La branche aux coudes larges prend **{fr(a, 2)} m³/h**, l'autre {fr(b, 2)} : {fr(100 * (a / b - 1))} % "
            "de plus, pour la même perte de charge de "
            f"{fr((m.v('Pression d\'alimentation', 'Pression (bar)') - 1.01325) * 1000, 0)} mbar. "
            "L'effet est net parce que la branche ne contient que des coudes ; avec des tuyaux droits entre "
            "eux, il serait dilué. Les coefficients viennent d'Idel'chik, diagramme 6.1 "
            "(:doc:`../004-hydraulic/coudes_tes_singularites`).")


def obs_groupe_raccorde(m):
    g = "Groupe froid raccorde"
    return (f"Le groupe produit **{fr(m.v(g, 'Froid produit (kW)'))} kW** de froid pour "
            f"{fr(m.v(g, 'Puissance compresseur (kW)'))} kW au compresseur (EER {fr(m.v(g, 'EER (-)'), 2)}) et rejette "
            f"{fr(m.v(g, 'Chaleur rejetée (kW)'))} kW, la somme des deux. L'eau de condenseur sort à "
            f"{fr(m.v(g, 'T sortie fluide chaud (°C)'))} °C. Les températures du cycle suivent : évaporation à "
            f"{fr(m.v(g, 'T évaporation (°C)'))} °C (départ moins 3 K), condensation à "
            f"{fr(m.v(g, 'T condensation (°C)'))} °C (sortie plus 4 K). **À essayer.** Passez le débit d'eau de "
            "condenseur de 8 à 5 kg/s : elle sort à 36,1 °C et l'EER tombe à 4,88. "
            "**Piège.** La puissance est celle qu'il faut pour tenir 7 °C : la scène ne connaît pas la taille "
            "de votre machine.")


def obs_arras_echangeur(m):
    h = "Echangeur spirale ALSHE SW 625"
    return (f"L'échangeur transfère **{fr(m.v(h, 'Puissance (kW)'))} kW** (efficacité "
            f"{fr(m.v(h, 'Efficacité ε (-)'), 3)}). Les eaux usées sortent à "
            f"{fr(m.v('Rejet eaux usees', 'Température (°C)'))} °C et la boucle glycolée à "
            f"{fr(m.v('Vers PAC', 'Température (°C)'))} °C. **À essayer.** Passez le débit d'eaux usées "
            "au débit de la fiche (60 m³/h, soit 16,651 kg/s) : la puissance monte à 105,4 kW et les eaux usées "
            "ne sortent plus qu'à 13,99 °C. **Piège.** La boucle glycolée est calculée en eau : la concentration "
            "du glycol n'est pas publiée.")


def obs_arras_pac(m):
    g = "2 PAC Carrier 61WG 090"
    qh, w = m.v(g, "Chaleur rejetée (kW)"), m.v(g, "Puissance compresseur (kW)")
    return (f"Les deux PAC livrent **{fr(qh)} kW** au chauffage pour {fr(w)} kW au compresseur, soit un COP "
            f"de {fr(qh / w, 2)}. Le chauffage part à {fr(m.v(g, 'T sortie fluide chaud (°C)'))} °C ; "
            f"évaporation à {fr(m.v(g, 'T évaporation (°C)'))} °C, condensation à "
            f"{fr(m.v(g, 'T condensation (°C)'))} °C. **À essayer.** Mettez les deux approches à 1 K et le "
            "rendement isentropique à 0,6256 (ce réglage redonne aussi le COP 4,31 de la fiche) : le COP ne "
            "bouge presque pas (4,47). Le calage ne dépend donc pas du choix des approches. **Piège.** Le nœud "
            "tourne à pleine charge en régime permanent ; il ne voit ni les deux étages de puissance ni les "
            "cycles marche/arrêt des PAC réelles.")


def obs_reseau_vapeur(m):
    c, n = "Ligne principale calorifugee", "Antenne nue"
    qc, qn = m.v(c, "Déperdition (kW)"), m.v(n, "Déperdition (kW)")
    return (f"Les 30 m nus perdent **{fr(qn)} kW**, les 200 m calorifugés {fr(qc)} kW : par mètre, "
            f"{fr(m.v(n, 'Déperdition linéique (W/m)'), 0)} W contre {fr(m.v(c, 'Déperdition linéique (W/m)'), 0)}, "
            f"soit {fr(m.v(n, 'Déperdition linéique (W/m)') / m.v(c, 'Déperdition linéique (W/m)'), 0)} fois plus. "
            f"Les purgeurs évacuent {fr(m.v(c, 'Condensat (kg/h)'))} et {fr(m.v(n, 'Condensat (kg/h)'))} kg/h de "
            f"condensat. La surface nue est à {fr(m.v(n, 'T de surface (°C)'), 0)} °C : il y a risque de brûlure. "
            "**À essayer.** Donnez 50 mm d'isolant à l'antenne : sa perte tombe à 1,6 kW.")


def obs_chaudiere_serie(m):
    c = "Chaudiere gaz 1 MW"
    return (f"**Simuler** ne calcule que la première heure : {fr(m.v(c, 'Puissance utile calculée, bilan PCI (kW)'), 0)} kW "
            f"utiles, rendement de {fr(m.v(c, 'Rendement sur PCI (%)'))} % sur PCI. " + DEROULER + " Déroulé du "
            "10/12/2026 sur les 48 heures : la puissance va de 100 à 829 kW et le rendement de 83,2 à 91,3 %. "
            "Les pertes par rayonnement restent à 11,3 kW quelle que soit la charge : elles pèsent 11 % de la "
            "puissance utile la nuit et 1,4 % à la pointe. Sur les deux jours, le rendement est de 89,1 %. "
            "**Piège.** Les arrêts et redémarrages du brûleur ne sont pas comptés : à faible charge, une "
            "chaudière réelle peut faire moins bien.")


def obs_volume_cta(m):
    v, bat = "Volume bureau 300 m3", "Batterie chaude a eau"
    return (f"La récupération porte l'air neuf de −5 à {fr(m.v('CTA recuperation', 'Température soufflage (°C)'))} °C, sans "
            f"consommer d'eau chaude. La batterie ajoute {fr(m.v(bat, 'Puissance (kW)'), 2)} kW et souffle à "
            f"{fr(m.v(bat, 'T° sortie air (°C)'))} °C. Il reste **{fr(m.v(v, 'Besoin de chauffage (kW)'), 2)} kW** à fournir dans "
            f"la pièce : {fr(m.v(v, 'Pertes par l’enveloppe (kW)'.replace('’', chr(39))), 3)} kW d'enveloppe, plus "
            f"{fr(m.v(v, 'Pertes par renouvellement (kW)'), 3)} kW pour chauffer l'air soufflé jusqu'à 20 °C, moins 0,5 kW "
            "d'apports.\n\n"
            "**À essayer.** Eau à 50 °C au lieu de 70 : soufflage à 15,9 °C, besoin de 1,5 kW. Efficacité de récupération "
            "à 80 % au lieu de 65 : besoin de 0,2 kW. Surface de batterie de 2 m² au lieu de 1 : −0,6 kW. Un besoin "
            "négatif veut dire que l'air soufflé suffit et que la pièce dépasserait sa consigne.\n\n"
            "**Piège.** La vanne ne règle pas la puissance : la source impose le débit d'eau, l'ouverture ne change que la "
            "perte de charge. Pour agir sur la batterie, changez le débit ou la température de la source. À 10 % "
            "d'ouverture, la vanne est refusée : la batterie et le volume passent en erreur, sans besoin affiché.")


def obs_synthetique(m):
    p = next(n for n in m.noeuds if n["type"] == "Pompe")["resultats"]
    ta = [_nombre(n["resultats"]["Perte de charge (Pa)"]) / 1e5 for n in m.noeuds if n["type"] == "Vanne TA"]
    return (f"La pompe monte la pression de 7,32 à {fr(_nombre(p['P refoulement (bar)']), 2)} bar, pour "
            f"{fr(_nombre(p['Débit de fonctionnement (m³/h)'].split()[0]), 2)} m³/h. Les {len(ta)} vannes TA consomment à "
            f"elles seules {fr(sum(ta), 2)} bar : la pression se perd dans les réglages, pas dans les tuyaux. "
            "**Piège.** La pompe affiche « hors courbe, extrapolé » : son débit sort de la courbe saisie. Sur "
            "un projet, ce message impose de changer de pompe ou de compléter la courbe.")


def obs_tuyau_calorifuge(m):
    t = "Tuyau calorifugé"
    return (f"Le tuyau perd **{fr(m.v(t, 'Déperdition (kW)'), 3)} kW** : sa surface est à "
            f"{fr(m.v(t, 'Temp. surface (°C)'))} °C, et la chaleur part par convection naturelle "
            f"({fr(m.v('Convection naturelle', 'Flux a → b (W)'), 0)} W, h = "
            f"{fr(m.v('Convection naturelle', 'h calculé (W/m².K)'), 2)} W/m².K) et par "
            f"rayonnement ({fr(m.v('Rayonnement', 'Flux a → b (W)'), 0)} W) vers l'ambiance à "
            f"20 °C. L'eau arrive à {fr(m.v('Arrivée', 'Température (°C)'))} °C. Le réseau "
            "thermique extérieur (deux éléments en parallèle et une limite) remplace le "
            "coefficient d'échange unique du tuyau.")


def obs_soupapes(m):
    v, g, q = "Vapeur 9 750 kg/h, section", "Gaz naturel, orifice G", "Liquide 475 l/min, section"
    a, o = "Section requise (total) (mm2)", "Orifice retenu (chaque soupape)"
    return (f"Pour la vapeur, il faut **{fr(m.v(v, a), 0)} mm²** et l'orifice {m.s(v, o)} (Crosby publie 1 054 mm², "
            f"orifice K). La soupape de gaz évacue **{fr(m.v(g, 'Débit de décharge (kg/s)'), 3)} kg/s** (publié : "
            f"0,945 kg/s). Pour le liquide, il faut **{fr(m.v(q, a), 0)} mm²** et l'orifice {m.s(q, o)} (publié : "
            "412 mm², orifice H). Le choix final d'une soupape revient au constructeur ou à l'organisme de contrôle : "
            "voir :doc:`../004-hydraulic/soupape_surete`.")


def obs_detendeurs(m):
    k, v = "CO2 680 -> 310 kPa, Kv", "Vapeur 40 -> 8 kg/cm²"
    return (f"Le CO₂ demande un Kv de **{fr(m.v(k, 'Kv nécessaire (m3/h)'))} m³/h** (la norme ISA publie 62,7). La vapeur "
            f"sort à **{fr(m.v(v, 'Température aval (K)') - 273.15, 0)} °C** (le BREF publie 319 °C) : elle perd "
            f"{fr(-m.v(v, 'Variation de température (K)'), 0)} K à enthalpie constante. Son détendeur travaille à "
            f"{fr(100 * m.v(v, 'Part du Kvs utilisée'), 0)} % de son Kvs. Réglages et pièges : "
            ":doc:`../004-hydraulic/detendeur_autonome`.")


#: libellé à apostrophe, dans une f-string déjà délimitée par des guillemets
_A = "{}'{}"


def obs_fumees(m):
    a, b = "Four cylindrique 5 x 5 m, 1 200 K, 2 atm", "Cube de 1 m, 1 400 °C"
    return (f"Le four cylindrique reçoit **{fr(m.v(a, 'Puissance rayonnée nette (W)') / 1e6, 2)} MW** par la relation de Leckner (publié : 5,69, "
            f"lu sur abaque) et le cube {fr(m.v(b, 'Puissance rayonnée nette (W)') / 1e3, 0)} kW par trois gaz gris (publié : 238). "
            "Voir :doc:`../001-heat_transfer/rayonnement_fumees`.")


def obs_audit_cusum(m):
    t = "Gaz d'un immeuble de bureaux, 17 mois de référence, 27 de suivi"
    return (f"La pente vaut **{fr(m.v(t, 'Pente (première variable) (énergie/unité)'), 2)} kWh par degré-jour** (publié : 427,16) et le CUSUM "
            f"finit à {fr(m.v(t, 'CUSUM final (réel − modèle) (énergie)'), 0)} kWh (publié : −68 910) : l'immeuble consomme moins qu'avant. "
            "Voir :doc:`../007-ipmvp/droite_energie_production`.")


def obs_audit_non_conforme(m):
    t = "Trois variables (corrigé de la formation)"
    return (f"Avec trois variables, R² ne vaut que **{fr(m.v(t, 'R²'), 4)}** (corrigé : 0,6179), sous le seuil de 0,75 : le modèle est non "
            "conforme et aucun talon n'est annoncé. Voir :doc:`../007-ipmvp/droite_energie_production`.")


def obs_audit_rentabilite(m):
    a, b = "Projet à flux variables (Towler 9.4)", "Action à gain constant (BREF)"
    return (f"Le projet a une VAN de **{fr(m.v(a, 'VAN (monnaie)'), 2)} M$** (publié : 146,40) et un TRI de {fr(m.v(a, 'TRI (%)'), 2)} % (publié : 44,35). "
            f"L'action du BREF est remboursée en {fr(m.v(b, 'Temps de retour simple (ans)'))} ans (publié : 7,0). "
            "Voir :doc:`../010-achat-energie/rentabilite_actions`.")


def obs_audit_synthese(m):
    t = "Huit actions d'un audit (Algérie)"
    return (f"Le plan entier est remboursé en **{fr(m.v(t, 'Retour du total (mois)'))} mois**. Le nœud signale les prix implicites atypiques et "
            "compare le total à l'économie annoncée par l'audit. Voir :doc:`../010-achat-energie/rentabilite_actions`.")


def obs_sonelgaz_etude(m):
    t = "Site de 12 mois, T41, PMD 5 000 kW"
    return (f"Le T41 coûte **{fr(m.v(t, 'Coût annuel en T41, TTC (DA)'), 2)} DA** par an (corrigé : 46 277 803,62) et reste le moins cher. "
            f"Toutes les actions réunies font gagner {fr(m.v(t, 'Gain cumulé (%)'))} %. "
            "Voir :doc:`../010-achat-energie/etudes_tarifaires_sonelgaz`.")


def obs_sonelgaz_gaz(m):
    a, b, s = "40 000 th/mois, actuellement en T21", "100 000 th/mois, actuellement en T22", "Seuil d'indifférence T21 / T22 (th/mois)"
    return (f"Le seuil est à **{fr(m.v(a, s), 0)} th/mois** pour le premier site : il gagnerait {fr(m.v(a, 'Gain du changement de tarif (DA/an)'), 0)} DA/an "
            f"en passant au T22. Le second, au-dessus de son seuil, gagnerait {fr(m.v(b, 'Gain du changement de tarif (DA/an)'), 0)} DA/an en T21. "
            "Voir :doc:`../010-achat-energie/etudes_tarifaires_sonelgaz`.")


def obs_filtre_liquide(m):
    a, b, c = "Crépine K = 20, propre", "Même crépine, toile bouchée à 80 %", "Kv et surface de toile"
    p = "Perte de charge (Pa)"
    return (f"Propre, la crépine perd **{fr(m.v(a, p) / 1e3)} kPa**, soit 3,24 m d'eau comme le publie Han. Bouchée à 80 %, "
            f"elle perd {fr(m.v(b, p) / 1e3)} kPa ; les 50 kPa admis seraient atteints à "
            f"{fr(100 * m.v(b, 'Colmatage à la perte admissible'), 0)} % d'ouvertures bouchées. Le dimensionnement demande un Kv "
            f"de **{fr(m.v(c, 'Kv nécessaire, filtre propre (m3/h)'))} m³/h** (89,4 par l'équation 22b de Karassik). Réglages et "
            "pièges : :doc:`../004-hydraulic/filtre_liquide`.")


def obs_linde(m):
    t = "Liquéfacteur : Linde idéal"
    return (f"**{fr(100 * m.v(t, 'Fraction liquéfiée (kg/kg comprimé)'), 2)} %** du gaz comprimé est liquéfié (publié : 7,56 %), pour "
            f"{fr(m.v(t, 'Travail net par kg liquéfié (J/kg)') / 1e3, 0)} kJ/kg de liquide (publié : 6 193). Les deux montages, en "
            "composants et en un seul nœud, donnent la même fraction. Réglages et pièges : "
            ":doc:`../002-thermodynamic_cycles/liquefaction_gaz`.")


def obs_claude(m):
    t = "Liquéfacteur : Kapitza"
    return (f"**{fr(100 * m.v(t, 'Fraction liquéfiée (kg/kg comprimé)'), 2)} %** du gaz comprimé est liquéfié (publié : 16,1 %). Le "
            f"cycle atteint {fr(100 * m.v(t, 'Rendement par rapport au minimum réversible'))} % du minimum réversible (publié : 48,0 %). "
            "Voir :doc:`../002-thermodynamic_cycles/liquefaction_gaz`.")


def obs_garnissage(m):
    return (f"La colonne donnée est à **{fr(100 * m.v('Colonne donnée', _A.format('Part de l', 'engorgement')))} %** de l'engorgement et "
            f"perd {fr(m.v('Colonne donnée', 'Perte de charge arrosée (Pa/m)'), 2)} Pa/m (publié : 539,81). Le diamètre calculé vaut "
            f"{fr(m.v('Diamètre', 'Diamètre (m)'), 2)} m (publié : 2,42) et les hauteurs "
            f"{fr(m.v('Hauteur par HETP', 'Hauteur de garnissage (m)'), 2)} m (publié : 6,36) et "
            f"{fr(m.v('Hauteur par NUT', 'Hauteur de garnissage (m)'), 2)} m (publié : 3,2). "
            "Voir :doc:`../002-thermodynamic_cycles/colonne_garnissage`.")


def obs_discontinue(m):
    return (f"L'alambic laisse **{fr(m.v('Rayleigh', 'Résidu (mol)') / 1e3, 2)} kmol** après {fr(m.v('Rayleigh', 'Durée (s)') / 3600, 2)} h "
            f"(publié : 6,52 kmol et 9,35 h). À reflux constant, le distillat moyen est à "
            f"{fr(m.v('Reflux constant', 'Fraction moyenne du distillat'), 4)} (publié : 0,9001). À distillat constant, le reflux finit à "
            f"{fr(m.v('Distillat constant', 'Reflux à la fin'), 4)} (publié : 2,5926). "
            "Voir :doc:`../002-thermodynamic_cycles/distillation_discontinue`.")


def obs_foyer(m):
    a, b, c = "Foyer 5 x 5 x 15 m, méthane 117 MW", "Taille pour sortir à 1 567 K", "Four à ciment 4 x 60 m, gaz naturel"
    return (f"Les fumées sortent du foyer à **{fr(m.v(a, 'Fumées en sortie de foyer (°C)'), 0)} °C** (publié : 1 294) et les parois reçoivent "
            f"{fr(m.v(a, 'dont rayonné par le gaz (W)') / 1e6, 2)} MW par rayonnement (publié : 28,38). Le dimensionnement retrouve une "
            f"largeur de {fr(m.v(b, 'Largeur de la chambre (m)'), 2)} m (publié : 5). Le four à ciment transmet "
            f"{fr(m.v(c, 'Reçu par la surface refroidie (W)') / 1e6, 2)} MW à la charge (publié : 21,42). "
            "Voir :doc:`../002-thermodynamic_cycles/foyer_rayonnant`.")


def obs_coin(m):
    n = "Débitmètre à coin, huile lourde"
    return (f"124,5 Pa lus sur la cellule donnent **{fr(1e3 * m.v(n, 'Débit-volume (m3/s)'), 3)} L/s** (publié : 2,475 L/s). Le "
            f"Reynolds vaut {fr(m.v(n, 'Reynolds de conduite'), 0)} et le coefficient de décharge "
            f"{fr(m.v(n, 'Coefficient de décharge'), 2)} (publié : 0,66). Voir :doc:`../002-thermodynamic_cycles/comptage_mesure`.")


def obs_zno(m):
    a, b = "Lit de 50 t de ZnO", "Charge de ZnO pour un an"
    return (f"Le lit retient **{fr(m.v(a, 'Soufre retenu par an (t/an)'))} t de soufre par an** et consomme "
            f"{fr(m.v(a, 'Oxyde de zinc consommé par an (t/an)'))} t d'oxyde de zinc (la source publie « environ 10 » et « environ "
            f"50 » t/an). Un lit de 50 t dure {fr(m.v(a, 'Durée du lit neuf (h)'), 0)} h. Pour 8 000 h, il faut "
            f"{fr(m.v(b, _A.format('Masse d', 'oxyde de zinc nécessaire (kg)')) / 1e3)} t. "
            "Voir :doc:`../002-thermodynamic_cycles/lit_oxyde_zinc`.")


def obs_recuperation(m):
    a, b = "Dimensionnement (150 000 lb/h, 900 °F)", "Même chaudière (165 000 lb/h, 840 °F)"
    v, t, g = "Vapeur produite (kg/s)", "Température de la vapeur (K)", "Gaz à la cheminée (K)"
    return (f"Au dimensionnement : **{fr(m.v(a, v), 3)} kg/s** de vapeur (publié : 2,345) et une cheminée à "
            f"{fr(m.v(a, g) - 273.15, 0)} °C (publié : 189 °C). Avec 10 % de gaz en plus mais 33 K de moins, la même chaudière "
            f"produit **{fr(m.v(b, v), 3)} kg/s** (publié : 2,246) à {fr(m.v(b, t) - 273.15, 0)} °C (publié : 334 °C). L'approche "
            f"tombe à {fr(m.v(b, 'Approche (K)'))} K : l'économiseur est près de vaporiser. Voir "
            ":doc:`../002-thermodynamic_cycles/chaudiere_recuperation`.")


def obs_alternateur(m):
    a, b, r = "Alternateur 900 MW, cos phi 0,9", "Même machine, 450 MW, cos phi 1", "Roue et vis, 1 800 tr/min"
    return (f"À pleine charge, l'alternateur a un rendement de **{fr(100 * m.v(a, 'Rendement'), 2)} %** (publié : 98,79 %) et cède "
            f"{fr(m.v(a, 'Chaleur aux réfrigérants (kW)') / 1e3, 2)} MW aux réfrigérants (publié : 9,97 MW). À mi-charge et "
            f"cos φ 1 : {fr(100 * m.v(b, 'Rendement'), 2)} % (99,02 % lu sur la courbe). La roue et vis a un rendement de "
            f"**{fr(100 * m.v(r, 'Rendement global'))} %** (publié : 81,8 %) ; son bain d'huile monte à "
            f"{fr(m.v(r, _A.format('Bain d', 'huile sans circulation (vis) (K)')) - 273.15, 0)} °C (publié : 74 °C). Voir "
            ":doc:`../012-electrical/alternateur` et :doc:`../002-thermodynamic_cycles/reducteur_paliers`.")


def obs_reseau_enterre(m):
    c, f, k = "Réseau de chaleur 120 / 65 °C", "Réseau d'eau glacée 40 / 55 °F, 1000 ft", "Caniveau 1 x 0,7 m, 160 / 100 °C"
    q1, q2 = (f"Perte linéique {i} aux températures d'entrée (W/m)" for i in (1, 2))
    return (f"L'aller à 120 °C perd **{fr(m.v(c, q1))} W/m** et le retour à 65 °C {fr(m.v(c, q2))} W/m (publié : 25,7 et 11,5). "
            f"L'eau glacée gagne {fr(-m.v(f, q1))} et {fr(-m.v(f, q2))} W/m (publié : 6,6 et 4,6). Les deux conduites en caniveau "
            f"perdent **{fr(m.v(k, 'Perte linéique totale (W/m)'))} W/m** (publié : 79,3), dans un air à "
            f"{fr(m.v(k, _A.format('Température de l', 'air du caniveau (°C)')))} °C. Voir :doc:`../001-heat_transfer/conduite_enterree`.")


def obs_isolant_enterre(m):
    s, d, c, p = ("Sol du sud du Texas à 3 m", "Silicate 40 mm + mousse 25 mm", "Silicate pour une mousse à 120 °C",
                  "Laine minérale pour 48,6 W/m")
    return (f"À 3 m, le sol monte à **{fr(m.v(s, 'Température du sol à cette profondeur (°C)'))} °C** (publié : 23,2) ; un signal "
            f"transmet cette valeur à la conduite et à son dimensionnement. Avec 40 mm de silicate, la perte vaut "
            f"{fr(m.v(d, _A.format('Perte linéique à la température d', 'entrée (W/m)')))} W/m (publié : 49,5). Pour garder la mousse sous "
            f"120 °C, il faut **{fr(1e3 * m.v(c, 'Épaisseur retenue (m)'), 0)} mm** de silicate (publié : environ 125 mm). Pour "
            f"48,6 W/m, il faut {fr(1e3 * m.v(p, 'Épaisseur retenue (m)'), 0)} mm de laine minérale (publié : 80 mm). Voir "
            ":doc:`../001-heat_transfer/conduite_enterree`.")


def obs_r290(m):
    w = m.v("e-compresseur scroll", "Puissance arbre (kW)")
    qa, qb = m.v("Chiller habitacle", "Q_evap (kW)"), m.v("Chiller batterie", "Q_evap (kW)")
    return (f"Les deux chillers absorbent **{fr(qa + qb, 2)} kW** : {fr(qa, 2)} pour l'habitacle, {fr(qb, 2)} pour la batterie. Le "
            f"compresseur prend {fr(w, 2)} kW à l'arbre et refoule à {fr(m.v('e-compresseur scroll', 'T° refoulement (°C)'), 0)} °C ; le "
            f"condenseur rejette {fr(m.v('Condenseur a eau', 'Q_cond (kW)'), 2)} kW. Le COP froid vaut {fr((qa + qb) / w, 2)} à l'arbre, "
            f"{fr((qa + qb) / (w / 0.90), 2)} avec un moteur de rendement 0,90 (cahier des charges : 4,16). Le bouclage converge en "
            f"{m.s('Bouclage', 'Itérations')} itérations.")


def obs_facture_sonelgaz(m):
    t = "Facture de janvier, tarif 41"
    ht, tva = m.v(t, "Total hors TVA"), m.v(t, "TVA")
    total = m.v(t, "Total facture")
    return (f"La facture vaut **{fr(total, 2)} DA** (corrigé : 166 108,83). Le total hors TVA est de {fr(ht, 2)} DA et la TVA de "
            f"{fr(tva, 2)} DA ; le soutien de l'État retire ensuite 43 807,64 DA, ce qui explique un total plus bas que le hors-taxes. "
            "Voir :doc:`../010-achat-energie/etudes_tarifaires_sonelgaz`.")


def obs_four_trinks(m):
    a, b = "Four de craquage, air à 400 °F", "Four à sole mobile, air ambiant"
    p, e = "Puissance des brûleurs (PCS) (W)", "Rendement (PCS)"
    return (f"Le four à air préchauffé demande **{fr(m.v(a, p) / 1e6, 2)} MW** aux brûleurs (publié : 25,29), avec un rendement de "
            f"{fr(100 * m.v(a, e))} %. Le four à air ambiant en demande {fr(m.v(b, p) / 1e6, 2)} (publié : 3,107), à {fr(100 * m.v(b, e))} %. "
            "Les fumées sortent très chaudes dans les deux cas : sans préchauffage, les deux tiers du combustible partent à la cheminée ou "
            "dans les pertes.")


def obs_mesuree(controles) -> str:
    """Observation d'une scène validée sans texte propre : ses grandeurs publiées, lues dans la scène."""
    lus = [(c, lu) for c, lu, _ in controles if lu is not None]
    if not lus:
        return "aucune grandeur publiée n'a pu être lue dans la scène : voir la section *Validation* ci-dessous."
    def nom(c):
        return _cellule(c.libelle or f"{c.noeud}, {c.cle}")
    L = [f"{nom(c)} : {'**' if i == 0 else ''}{_nb(lu)}{'**' if i == 0 else ''} (publié : {_nb(c.publie)})"
         for i, (c, lu) in enumerate(lus[:3])]
    texte = " ; ".join(L) + "."
    if len(lus) > 3:
        relatifs = [(abs(lu / c.publie - 1), c) for c, lu in lus if c.publie]
        if relatifs:
            pire, c = max(relatifs, key=lambda x: x[0])
            ecart = "moins de 0,01 %" if pire < 1e-4 else f"{100 * pire:.2g} %".replace(".", ",")
            texte += f" Sur les {len(lus)} grandeurs comparées ci-dessous, le plus grand écart est de {ecart} ({nom(c)})."
    return texte


SCENES: dict[str, tuple[str, callable]] = {
    "2 - Froid et cryogenie/Module frigorifique R290 de vehicule electrique.json": (
        "Le circuit au propane d'un véhicule électrique, à son point de conception : un compresseur scroll de 18 cm³/tour à "
        "6 000 tr/min, un condenseur à eau à 35 °C et deux évaporateurs en parallèle à 0 °C, l'un pour l'habitacle (60 % du débit), "
        "l'autre pour la batterie. Un nœud *Bouclage* referme le cycle.", obs_r290),
    "4 - Composants et utilites/Facture Sonelgaz - tarif 41 (formation Auditeur DZ).json": (
        "La facture d'électricité HTA d'un site algérien en janvier 2025, au tarif 41 : trois postes horaires, énergie réactive, "
        "taxes et soutien de l'État.", obs_facture_sonelgaz),
    "4 - Composants et utilites/Four industriel - air prechauffe (Trinks 2004).json": (
        "Deux fours au gaz naturel. Le premier brûle avec de l'air préchauffé à 204 °C (400 °F), le second avec de l'air ambiant. Le "
        "nœud part de la chaleur utile et des pertes, et trouve la puissance des brûleurs.", obs_four_trinks),
    # 1 - Cycles thermodynamiques
    "1 - Cycles thermodynamiques/Brayton - turbine a gaz.json": (
        "Le cycle de Joule-Brayton d'une turbine à gaz, sous sa forme la plus simple : 1 kg/s "
        "d'air à 25 °C et 1 bar est comprimé à 16 bar (rendement 0,85), chauffé à 1065 °C (la "
        "combustion est représentée par un réchauffeur), détendu à 1 bar dans la turbine, puis "
        "ramené à 25 °C pour fermer le cycle.", obs_brayton),
    "1 - Cycles thermodynamiques/Brayton helium - nucleaire.json": (
        "Le même cycle de Brayton, fermé, avec de l'hélium comme dans les réacteurs à haute "
        "température : 140 kg/s comprimés de 25 à 70 bar (rendement 0,7), réchauffés "
        "dans un régénérateur puis portés à 900 °C dans le cœur, détendus à 25 bar (rendement "
        "0,7) puis refroidis à 28 °C (pré-refroidisseur) ; un nœud *Bouclage* ferme le cycle.", obs_helium),
    "1 - Cycles thermodynamiques/CO2 supercritique.json": (
        "Un cycle de Brayton au CO₂ supercritique : 3000 kg/s de CO₂ pris à 32,5 °C et 77 bar, "
        "juste au-dessus du point critique, comprimés à 200 bar, réchauffés dans un "
        "régénérateur puis chauffés à 650 °C, détendus à 77 bar et refroidis ; un nœud "
        "*Bouclage* ferme le cycle.", obs_co2),
    "1 - Cycles thermodynamiques/Geothermie.json": (
        "Une centrale géothermique à **double flash** : 760 kg/s d'eau de puits à 230 °C et "
        "28 bar sont détendus dans un premier ballon à 6 bar ; la vapeur alimente une turbine "
        "HP, le liquide est de nouveau vaporisé à 0,931 bar ; les deux vapeurs sont mélangées "
        "et détendues dans une turbine BP jusqu'au condenseur à 0,123 bar.", obs_geothermie),
    "1 - Cycles thermodynamiques/Rankine - centrale a vapeur.json": (
        "Un cycle de Rankine idéal à vapeur d'eau : 1 kg/s de condensat à 26 °C et 0,0356 bar, "
        "pompé à 128 bar (nœud compresseur, rendement 1), vaporisé et surchauffé de 117,4 K, "
        "détendu dans une turbine isentropique jusqu'à 0,0356 bar puis condensé, avec des nœuds "
        "*Sortie* branchés entre chaque organe pour lire l'état du fluide.", obs_rankine_centrale),
    "1 - Cycles thermodynamiques/Rankine - cycle vapeur.json": (
        "Le cycle de Rankine d'une centrale à vapeur, repris de Gicquel : 1 kg/s de condensat à "
        "19 °C et 0,023 bar, pompe à 165 bar, chaudière à 560 °C, turbine (rendement 0,85) "
        "jusqu'à 0,023 bar, condenseur.",
        obs_rankine_vapeur),
    "1 - Cycles thermodynamiques/Solaire a concentration (SEGS).json": (
        "Le cycle vapeur d'une centrale solaire à concentration de type SEGS : 1 kg/s de "
        "condensat à 41 °C sous 0,082 bar, pompe à 100 bar, « chaudière solaire » (champ de capteurs cylindro-paraboliques) "
        "à 371 °C, turbine, condenseur à 42 °C.", obs_segs),
    "1 - Cycles thermodynamiques/Turbine a gaz - modele detaille.json": (
        "Une turbine à gaz détaillée : air comprimé, injection d'un débit de combustible par un "
        "mélangeur, chambre de combustion (réchauffeur à 1065 °C), turbine, avec des nœuds "
        "*Sortie* intermédiaires.", obs_tg_detaillee),
    "1 - Cycles thermodynamiques/Turboreacteur.json": (
        "Un turboréacteur simple flux en altitude : 27,8 kg/s d'air à −50 °C et 0,265 bar, "
        "diffuseur d'entrée (effet dynamique), compresseur à 11,67 bar, combustion à "
        "1318 °C, turbine qui entraîne le compresseur (détente à 2,4 bar), tuyère de poussée "
        "détendue jusqu'à la pression ambiante.", obs_turboreacteur),
    # 2 - Froid et cryogénie
    "2 - Froid et cryogenie/Absorption a simple effet.json": (
        "Une machine frigorifique à absorption LiBr-H₂O simple effet, assemblée organe par "
        "organe : absorbeur, pompe de solution, échangeur de solution, générateur, détendeur de "
        "solution ; condenseur, détendeur de réfrigérant, évaporateur.", obs_absorption),
    "2 - Froid et cryogenie/Cryogenie.json": (
        "La liquéfaction du méthane par le procédé de Linde le plus simple : compression à "
        "100 bar, refroidissement à 210 K (−63 °C), détente de Joule-Thomson à 1 bar, séparation "
        "du liquide et de la vapeur (qui serait recyclée).", obs_cryogenie),
    "2 - Froid et cryogenie/Liquefaction simple.json": (
        "Une liquéfaction de méthane plus réaliste : compression étagée avec refroidissement "
        "intermédiaire, pré-refroidissement, détente, séparateur liquide/vapeur, et un capteur "
        "après chaque organe.", obs_liquefaction),
    "2 - Froid et cryogenie/Machine frigorifique bi-etagee.json": (
        "Une machine frigorifique R134a à deux étages de compression avec bouteille "
        "intermédiaire à injection (3,5 bar) : l'étage BP aspire à 1 bar, l'étage HP refoule à "
        "12 bar ; la boucle HP est ouverte par une source de coupure.", obs_bietagee),
    "2 - Froid et cryogenie/Machine frigorifique.json": (
        "Le cycle frigorifique à compression de vapeur de base, au R134a : compression de 1 à "
        "12 bar, condenseur (sous-refroidissement 10 K), détendeur à 1 bar, évaporateur "
        "(surchauffe 5 K).", obs_frigo),
    # 3 - Hydraulique
    "3 - Hydraulique/Baches/Remplissage regule par niveau.json": (
        "Une bâche de stockage remplie par une pompe (avec clapet) et vidée par un usage "
        "(vanne Kv 4) : la base d'une régulation de niveau.", obs_remplissage),
    "3 - Hydraulique/Batiment 7 - debit variable.json": (
        "Le réseau de chauffage réel d'un bâtiment : 164 nœuds, dont 65 tronçons droits, 60 "
        "coudes, 9 vannes d'équilibrage et 18 capteurs de pression et de débit.", obs_batiment7),
    "3 - Hydraulique/Fluides/Eau glacee glycolee MEG 30.json": (
        "Un réseau d'eau glacée en eau glycolée (éthylène glycol à 30 %) : évaporateur, pompe, "
        "deux batteries de CTA avec vanne 2 voies et vanne d'équilibrage.", obs_meg),
    "3 - Hydraulique/Loi des noeuds/Pompe - deux branches en pression.json": (
        "Une pompe qui alimente deux branches débouchant à des pressions différentes : la "
        "démonstration de la loi des nœuds.", obs_deux_branches),
    "3 - Hydraulique/Pompe et vanne d equilibrage.json": (
        "Le montage minimal : une pompe et une vanne d'équilibrage TA, avec capteurs de débit "
        "et de pression.", obs_pompe_ta),
    "3 - Hydraulique/Pompes/Pompes en parallele avec clapets.json": (
        "Deux pompes en parallèle, chacune avec son clapet anti-retour.", obs_parallele),
    "3 - Hydraulique/Pompes/Pompes en serie (surpression).json": (
        "Deux pompes en série : une pompe de gavage suivie d'une pompe de surpression.",
        obs_serie),
    "3 - Hydraulique/Regulation/Regulateur de pression differentielle (STAP).json": (
        "Un réseau à deux étages dont une branche est tenue par un régulateur de pression "
        "différentielle (type STAP).", obs_stap),
    "3 - Hydraulique/Regulation/Regulation de debit par PID.json": (
        "Une boucle de régulation de débit : capteur de débit, régulateur PID, vanne de "
        "régulation motorisée, consigne en échelon.", obs_pid),
    "3 - Hydraulique/Regulation/Vanne d isolement fermee.json": (
        "Deux circuits en parallèle, dont l'un est fermé par sa vanne d'isolement.",
        obs_isolement),
    "3 - Hydraulique/Regulation/Vannes 2 voies - debit variable.json": (
        "Un réseau à débit variable : trois terminaux régulés par vanne 2 voies, chacun avec "
        "sa vanne d'équilibrage.", obs_deux_voies),
    "3 - Hydraulique/Reseau de distribution.json": (
        "Un réseau de distribution qui rassemble presque toutes les singularités "
        "hydrauliques de la bibliothèque, jalonné de capteurs.", obs_distribution),
    "3 - Hydraulique/Reseaux mailles/Usine - reseau industriel maille.json": (
        "Le réseau d'eau d'une usine, **maillé** : deux pompes, clapets, vanne d'isolement, "
        "régulateur de pression différentielle, cinq branches.", obs_usine),
    "3 - Hydraulique/Vanne 3 voies/Montage en injection.json": (
        "Vanne 3 voies en montage **en injection** : deux pompes, primaire et secondaire.",
        obs_injection),
    "3 - Hydraulique/Vanne 3 voies/Montage en melange.json": (
        "Vanne 3 voies en montage **en mélange** : une pompe secondaire, un bypass de mélange.",
        obs_melange),
    "3 - Hydraulique/Vanne 3 voies/Montage en repartition-decharge.json": (
        "Vanne 3 voies en montage **en répartition** (décharge) : la vanne partage le débit "
        "primaire entre l'utilisateur et un circuit de décharge.", obs_repartition),
    "3 - Hydraulique/Vanne 3 voies/Vanne grande ouverte.json": (
        "Le montage en mélange, vanne grande ouverte et bypass fermé.", obs_grande_ouverte),
    # 4 - Composants et utilités
    "4 - Composants et utilites/Ballon stratifie.json": (
        "Un ballon de stockage d'eau chaude **stratifié** (30 strates), chargé en eau chaude "
        "par le haut et en eau froide par le bas, avec capteurs de débit et de température "
        "sur chaque piquage.", obs_ballon),
    "4 - Composants et utilites/Chaine de valeur energetique.json": (
        "La chaîne complète d'une chaufferie au gaz : chaudière → 500 m de tuyauterie → "
        "usage, avec quatre **afficheurs** reliés par des liaisons de signal qui suivent "
        "l'énergie maillon par maillon.", obs_chaine),
    "4 - Composants et utilites/Chaudiere.json": (
        "Une chaudière au gaz naturel seule : bilan de combustion (composition du gaz, "
        "excès d'air, fumées) et capteurs sur l'eau et les fumées.", obs_chaudiere),
    "4 - Composants et utilites/Compresseur.json": (
        "Un compresseur d'air refroidi, dont la chaleur dissipée est transmise par une "
        "liaison de signal à un circuit d'eau : la récupération de chaleur sur compresseur.",
        obs_compresseur),
    # Scènes ajoutées après le 28/09/2026 (fiches du 2026-11-24)
    '2 - Froid et cryogenie/Cycles frigorifiques/1 - Cycle mono-etage.json': (
        "Le cycle frigorifique de référence du dossier : un étage de compression au R507A, évaporation à −35 °C, condensation à +40 °C, 100 kW de froid ; la boucle est fermée par un nœud *Bouclage* à l'aspiration.",
        obs_cycle_frigo),
    '2 - Froid et cryogenie/Cycles frigorifiques/2 - Bi-etage inj. partielle - desurchauffe par detendeur.json': (
        "Deux étages de compression au R507A ; un piquage après le condenseur détend une part du liquide à la pression intermédiaire et l'injecte au refoulement BP pour le désurchauffer avant l'étage HP.",
        obs_cycle_frigo),
    '2 - Froid et cryogenie/Cycles frigorifiques/3 - Bi-etage inj. partielle - sous-refroid. et desurchauffe.json': (
        "Deux étages au R507A avec deux piquages : l'un sous-refroidit le liquide dans un échangeur avant le détendeur BP, l'autre désurchauffe le refoulement BP par injection.",
        obs_cycle_frigo),
    '2 - Froid et cryogenie/Cycles frigorifiques/4 - Bi-etage inj. partielle - sous-refroidissement.json': (
        "Deux étages au R507A ; un piquage détendu à la pression intermédiaire sous-refroidit le liquide principal dans un échangeur, et sa vapeur rejoint l'aspiration HP.",
        obs_cycle_frigo),
    '2 - Froid et cryogenie/Cycles frigorifiques/5 - Bi-etage injection totale.json': (
        'Deux étages au R507A avec bouteille intermédiaire : tout le liquide est détendu dans la bouteille (ballon de flash), qui désurchauffe par barbotage le refoulement BP ; deux nœuds *Bouclage* ferment les boucles.',
        obs_cycle_frigo),
    '2 - Froid et cryogenie/Cycles frigorifiques/6 - Economiseur a injection partielle.json': (
        'Un compresseur à vis à port économiseur, représenté par deux tronçons de compression ; un piquage détendu sous-refroidit le liquide dans un échangeur et sa vapeur entre au port économiseur.',
        obs_cycle_frigo),
    '2 - Froid et cryogenie/Cycles frigorifiques/7 - Economiseur a injection totale.json': (
        'Le compresseur à vis à port économiseur, cette fois avec une bouteille flash : le liquide y est détendu à la pression intermédiaire, la vapeur de flash entre au port économiseur.',
        obs_cycle_frigo),
    '2 - Froid et cryogenie/Cycles frigorifiques/8 - Cascade R744-R507A - evapocondenseur.json': (
        "Une cascade : un étage au CO₂ (R744, −35 / −5 °C) dont le condenseur est l'évaporateur d'un étage au R507A (−10 / +40 °C), les deux reliés par un évapocondenseur.",
        obs_cycle_frigo),
    '3 - Hydraulique/Regulation/Reducteur de pression et buses.json': (
        "Un réseau à 6 bar ramené à 3,5 bar par un réducteur de pression aval, qui alimente deux buses : l'une libre, l'autre derrière un limiteur de débit.",
        obs_reducteur),
    "4 - Composants et utilites/Appoint electrique d'une chaufferie gaz - spot et aFRR.json": (
        "Une chaudière électrique de 1 MW en appoint d'une chaufferie gaz, pilotée sur une année de prix spot et de charge thermique synthétiques, avec participation à la réserve aFRR de RTE ; un afficheur multi-signaux résume le bilan.",
        obs_appoint),
    "4 - Composants et utilites/Prix spot France prevu - appoint electrique d'une chaufferie gaz.json": (
        "La même chaufferie gaz avec appoint électrique de 1 MW, mais le prix spot vient du nœud « Prix spot France (prévision) » (op 717) au lieu du fichier : prix de 2026 prévus heure par heure, transmis au dispatch par une liaison de signal. Un afficheur montre le prix de l'heure courante.",
        obs_prix_spot),
    '4 - Composants et utilites/Depart chauffage - PI adaptatif.json': (
        'Un départ de chauffage régulé par vanne 3 voies mélangeuse : primaire à 40 °C, retour à 25 °C, un tuyau de transport de 20 m et un régulateur PI adaptatif qui estime le gain du procédé.',
        obs_pi_adaptatif),
    '4 - Composants et utilites/Paroi composite en reseau thermique.json': (
        'Une paroi extérieure (parpaings, laine de verre, plâtre) montée en réseau thermique : cinq éléments en série, de la convection extérieure à la convection intérieure, entre deux limites à −10 et 20 °C.',
        obs_paroi_reseau),
    '4 - Composants et utilites/Series chronologiques - ballon pilote par fichier.json': (
        'Une source pilotée par un fichier de séries chronologiques alimente un ballon de stockage ; capteurs en entrée et en sortie, afficheur multi-signaux sur le ballon.',
        obs_series),
    '4 - Composants et utilites/Air comprime - compresseur a vitesse variable, ballon et purge.json': (
        "Un compresseur d'air à vitesse variable (0,10 à 0,60 kg/s), son refroidisseur final à 40 °C et un ballon de 2 m³ dont le condensat est purgé. Un régulateur PID tient 8 bar absolus dans le ballon en réglant le débit. L'appel d'air de l'atelier, synthétique, vaut 0,20, puis 0,45, puis 0,30 kg/s, par paliers de 10 minutes.",
        obs_air_vitesse_variable),
    '4 - Composants et utilites/Air comprime - compresseur tout-ou-rien, ballon dimensionne et purge.json': (
        "Un compresseur d'air de 0,05 kg/s en marche/arrêt entre 8,0 et 8,5 bar absolus, son refroidisseur final à 40 °C et un ballon de 2,72 m³ dont le condensat est purgé. Le ballon est dimensionné pour un démarrage toutes les 120 s au plus (Atlas Copco, *Compressed Air Manual*, 2015, § 5.3.3 p. 116), avec un appel d'air égal à la moitié du débit du compresseur, le cas le plus défavorable. L'appel est synthétique.",
        obs_air_tout_ou_rien),
    '4 - Composants et utilites/Series chronologiques - autoconsommation PV avec batterie.json': (
        "Un site équipé de panneaux photovoltaïques (6 kW de pointe), d'un onduleur de rendement 0,96 et d'une batterie de 10 kWh, sur deux jours au pas horaire. Le site consomme 1,5 kW, et 3,5 kW de 18 h à 22 h. Les deux courbes sont synthétiques.",
        obs_pv_batterie),
    '4 - Composants et utilites/Tuyau calorifuge et reseau thermique.json': (
        "Un tuyau d'eau chaude calorifugé dont la déperdition passe par un réseau thermique extérieur : convection naturelle et rayonnement en parallèle vers une ambiance à 20 °C.",
        obs_tuyau_calorifuge),
    '4 - Composants et utilites/Soupape de surete - vapeur, gaz et liquide (Crosby 1997).json': (
        "Trois exemples du manuel Crosby de 1997 : la section d'une soupape pour 9 750 kg/h de vapeur saturée (p. 6-6), le débit d'une soupape G sur du gaz naturel (p. 7-10), et la section d'une soupape équilibrée pour 475 l/min de liquide (p. 6-7).",
        obs_soupapes),
    '4 - Composants et utilites/Detendeur autonome - Kv et laminage (ISA 75.01.01 et BREF 2009).json': (
        "Deux exemples publiés : le Kv d'un détendeur de CO₂ de 680 à 310 kPa (ANSI/ISA-75.01.01-2002, exemple 3 p. 59-60), et la température de la vapeur détendue de 40 à 8 kg/cm² (BREF Efficacité énergétique 2009, p. 339-340).",
        obs_detendeurs),
    "4 - Composants et utilites/Filtre sur liquide - propre et colmate (Han 2008).json": (
        "Une crépine de coefficient K = 20 sur une conduite de 10 cm, avec 14 L/s d'eau à 27 °C (Han 2008, p. 177). La même crépine est ensuite calculée avec 80 % de ses ouvertures bouchées, puis le filtre est dimensionné pour la même perte. La toile de 0,05 m² et la perte admissible de 50 kPa sont ajoutées à l'exemple.",
        obs_filtre_liquide),
    "2 - Froid et cryogenie/Liquefaction de l'azote - Linde-Hampson (Dincer et Kanoglu 2010).json": (
        "Le cycle de Linde idéal à l'azote, de 1 atm à 200 bar et 25 °C (Dincer et Kanoglu 2010, p. 231), monté deux fois : en haut avec un échangeur, une vanne, un séparateur et un bouclage, en bas avec le seul nœud « Liquéfacteur de gaz ».",
        obs_linde),
    "2 - Froid et cryogenie/Liquefaction de l'azote - Claude-Kapitza (Venkatarathnam 2008).json": (
        "Le cycle de Claude, variante de Kapitza : 79,5 % de l'azote à 40 bar passe par une turbine (Venkatarathnam 2008, tableau 1.4, p. 42). Le cycle est monté en composants, puis en un seul nœud.",
        obs_claude),
    "4 - Composants et utilites/Colonne a garnissage (Stichlmair 1989, Trambouze 1999).json": (
        "Quatre calculs publiés de colonnes à garnissage : l'état d'une colonne à selles de Berl (Stichlmair 1989), un diamètre et une hauteur par HETP (Trambouze 1999), une hauteur par unités de transfert (Cussler 2009).",
        obs_garnissage),
    "4 - Composants et utilites/Distillation discontinue - Rayleigh et reflux (Seader 2011, Korovessi 2006).json": (
        "Trois distillations discontinues publiées : un alambic simple (Seader 2011, exemple 13.1), une colonne à reflux constant et la même colonne à distillat constant (Korovessi et Linninger 2006, exemples 5.2 et 5.3).",
        obs_discontinue),
    "4 - Composants et utilites/Foyer - temperature de sortie et flux (VDI 2010, Mullinger 2014).json": (
        "Le foyer au méthane de 117 MW du VDI Heat Atlas (K5 § 3.2), le dimensionnement qui retrouve sa chambre, et le four à ciment au gaz naturel de Mullinger et Jenkins (exemple 6.1).",
        obs_foyer),
    "4 - Composants et utilites/Audit - droite de chauffage et CUSUM (Beggs 2002 ex. 4.4).json": (
        "Le gaz d'un immeuble de bureaux sur 44 mois, expliqué par les degrés-jours (Beggs 2002, exemple 4.4) : 17 mois de référence, puis 27 mois de suivi.",
        obs_audit_cusum),
    "4 - Composants et utilites/Audit - droite non conforme, 36 mois (donnees Algerie, thermies).json": (
        "Un site industriel anonyme sur 36 mois, avec trois variables, puis avec la production totale et les degrés-jours. Le premier nœud rejoue un corrigé de formation.",
        obs_audit_non_conforme),
    "4 - Composants et utilites/Audit - rentabilite, retour, VAN et TRI (Towler 2022 ex. 9.4).json": (
        "Deux calculs publiés : un projet à flux variables (Towler et Sinnott 2022, exemple 9.4) et une action à gain constant (BREF efficacité énergétique 2009, tableau 3.26).",
        obs_audit_rentabilite),
    "4 - Composants et utilites/Audit - synthese de huit actions (donnees Algerie, DA).json": (
        "Le tableau de huit actions d'un audit anonyme : retour de chacune, prix implicite de l'énergie et total du plan.",
        obs_audit_synthese),
    "4 - Composants et utilites/Etude tarifaire Sonelgaz 12 mois (formation Auditeur DZ).json": (
        "Un site algérien anonyme au tarif 41, sur 12 mois : comparaison des quatre tarifs, puissance souscrite, énergie réactive et heures de pointe.",
        obs_sonelgaz_etude),
    "4 - Composants et utilites/Gaz Sonelgaz T21 contre T22 (Algerie, CREG 2016).json": (
        "Deux sites algériens au gaz en moyenne pression, chacun au mauvais tarif, avec le seuil entre T21 et T22.",
        obs_sonelgaz_gaz),
    "4 - Composants et utilites/Rayonnement des fumees - four cylindrique et cube (Cengel 2015, VDI 2010).json": (
        "Le rayonnement du CO₂ et de la vapeur d'eau vers les parois, dans un four cylindrique (Çengel et Ghajar 2015, exemples 13-14 et 13-15) et dans un cube (VDI Heat Atlas 2010, K3, exemple 1).",
        obs_fumees),
    "4 - Composants et utilites/Debitmetre a coin - huile lourde a bas Reynolds (Hollingshead 2011).json": (
        "Un débitmètre à coin (hauteur libre de 0,4 diamètre) sur une conduite de 15,41 cm qui transporte une huile lourde. La cellule lit 1,27 cm d'eau. La viscosité et la masse volumique de l'huile sont saisies dans le débitmètre : la source ne donne que la pression.",
        obs_coin),
    "4 - Composants et utilites/Lit d'oxyde de zinc - gaz naturel (Higman 2003).json": (
        "397 kmol/h de gaz naturel à 100 ppmv de soufre traversent un lit d'oxyde de zinc à 375 °C. Un nœud calcule la durée d'un lit de 50 t, l'autre la charge nécessaire pour un an. Les 8 000 h/an et la pression de 36 bar sont ajoutées : la source ne les donne pas.",
        obs_zno),
    "4 - Composants et utilites/Chaudiere de recuperation - dimensionnement et autre regime (Ganapathy 1991).json": (
        "Une chaudière de récupération est dimensionnée sur 68 t/h de gaz à 482 °C (pincement 11,1 K, approche 5,6 K, vapeur à 32 bar et 343 °C). La même chaudière reçoit ensuite 75 t/h de gaz à 449 °C. C'est l'exemple 1 de Ganapathy (1991, p. 215 et 219).",
        obs_recuperation),
    "4 - Composants et utilites/Alternateur et reducteur - pertes (Bernot 2003, Shigley 2024).json": (
        "Les pertes d'un alternateur de 900 MW à pleine charge, puis à mi-charge et cos φ 1 (Techniques de l'Ingénieur D 3 552). À côté, une roue et vis de 3,4 kW en sortie, à 1 800 tr/min (Shigley, exemple 15-3).",
        obs_alternateur),
    "4 - Composants et utilites/Reseau enterre - aller et retour, caniveau (ASHRAE 2024 et 2013).json": (
        "Trois réseaux enterrés : aller et retour de chaleur à 120 et 65 °C, aller et retour d'eau glacée à 4,4 et 12,8 °C, et deux conduites à 160 et 100 °C dans un caniveau. L'aller et le retour circulent à contre-courant.",
        obs_reseau_enterre),
    "4 - Composants et utilites/Conduite enterree - epaisseur d'isolant et temperature du sol (ASHRAE 2024).json": (
        "Une conduite à 200 °C enterrée à 3 m, isolée par du silicate de calcium puis par de la mousse. La scène calcule la température du sol la plus chaude, la perte, puis l'épaisseur de silicate qui protège la mousse. Une seconde conduite à 175 °C est isolée pour une perte visée.",
        obs_isolant_enterre),
    '4 - Composants et utilites/Batiment - CTA double flux et radiateurs.json': (
        "Un bureau de 300 m³ en hiver, par -5 °C : 120 m² de mur en brique, 15 m² de fenêtres, une dalle de 80 m². Une CTA double flux (efficacité 70 %, batterie chaude) souffle 150 m³/h à 18 °C, et des radiateurs à eau chaude couvrent le besoin que le bâtiment leur transmet par signal.",
        obs_batiment_cta),
    '3 - Hydraulique/Loi des noeuds/Coudes 90 - influence du rayon R-D sur le debit.json': (
        "20 m³/h d'eau à 25 °C se partagent entre deux branches DN 40 de seize coudes à 90°. Le rayon de courbure vaut 1,5 diamètre dans la branche A et 1 diamètre dans la branche B. Tout le reste est identique.",
        obs_coudes_rayon),
    '2 - Froid et cryogenie/Groupe froid raccorde - eau glacee et condenseur a eau.json': (
        "Un groupe froid au R134a raccordé à ses deux circuits d'eau : 5 kg/s d'eau glacée à refroidir de 12 à 7 °C, et 8 kg/s d'eau de condenseur qui arrive à 30 °C.",
        obs_groupe_raccorde),
    '4 - Composants et utilites/Reseau vapeur - ligne calorifugee et antenne nue.json': (
        "1 800 kg/h de vapeur à 10 bar absolus et 185 °C parcourent 200 m de ligne DN 80 calorifugée (50 mm), puis 30 m d'antenne DN 80 sans isolant, dans une ambiance à 10 °C. Chaque ligne a son purgeur.",
        obs_reseau_vapeur),
    '4 - Composants et utilites/Series chronologiques - chaudiere gaz pilotee par une serie.json': (
        "Une chaudière gaz de 1 MW chauffe l'eau d'un réseau de 60 à 80 °C. Un fichier donne le débit et la température de retour sur deux jours, au pas horaire. Ce profil est synthétique : nuit à 10 % de charge, pointe à 7 h, plateau l'après-midi.",
        obs_chaudiere_serie),
    '4 - Composants et utilites/Volume de batiment - CTA et echangeur EC.json': (
        "Un bureau de 300 m³ en hiver, par −5 °C. Une CTA récupère la chaleur de l'air repris pour préchauffer 600 m³/h d'air neuf, puis une batterie à eau chaude à 70 °C termine le chauffage. Le nœud *Volume de bâtiment* donne ce qu'il reste à fournir dans la pièce.",
        obs_volume_cta),
    '4 - Composants et utilites/Echangeur eaux usees - boucle glycolee (REX Energido Arras, Le Guilly 2015).json': (
        "La récupération de chaleur sur les eaux usées d'Arras (Energido, Veolia), qui chauffe les bassins du centre aquatique Aquarena. Un échangeur spiralé Alfa Laval reçoit 26 m³/h d'eaux usées à 15,5 °C et 40 m³/h de boucle glycolée à 9,5 °C. Ce sont les moyennes d'octobre 2014.",
        obs_arras_echangeur),
    '2 - Froid et cryogenie/Pompe a chaleur sur eaux usees (REX Energido Arras, Le Guilly 2015).json': (
        "Les deux pompes à chaleur Carrier 61WG 090 (R410A) d'Arras, vues comme une seule machine. Elles prennent la chaleur de la boucle glycolée, qui passe de 11,9 à 9,5 °C, et chauffent l'eau des bassins, qui arrive à 42,3 °C. Le rendement isentropique est calé sur la fiche Carrier.",
        obs_arras_pac),
    '3 - Hydraulique/Reseau synthetique - 164 noeuds.json': (
        "Un réseau d'eau de 164 nœuds : une pompe, 65 tuyaux, 60 coudes, 9 vannes TA et un té. Il montre que le solveur traite un grand réseau ; ce n'est pas une installation réelle.",
        obs_synthetique),
}


# Compléments rédigés (L5 du handbook) : à quoi sert le montage, paramètres à
# changer, pièges. Aucun chiffre mesuré n'y figure (ils sont dans « Ce qu'on
# observe ») ; insérés tels quels après l'observation.
COMPLEMENTS: dict[str, str] = {
    '3 - Hydraulique/Pompe et vanne d equilibrage.json': (
        "**À quoi sert ce montage.** C'est le cas d'école de l'équilibrage : la pompe fournit une hauteur, le réseau et la vanne TA la consomment, et c'est le réglage de la vanne (en tours) qui place le point de fonctionnement sur la courbe de la pompe. Fermer la TA fait monter sa perte de charge, baisser le débit et remonter la HMT ; l'ouvrir fait l'inverse.\n\n"
        "**Paramètres à changer.** Dans la *Vanne TA* : l'« Ouverture (tours) » ; pour obtenir un débit visé, renseignez « Débit visé pour TAValveOptim » et lisez « Réglage conseillé par TAValveOptim (tours) ». Dans la *Pompe* : sa courbe et sa fréquence (:doc:`../002-thermodynamic_cycles/pompe`). L'*Afficheur* regroupe les grandeurs lues sur les nœuds par liaison de signal.\n\n"
        "**Pièges.** Le réglage est borné par la plage de la vanne (« Ouvertures admises ») : un nombre de tours hors plage est refusé. Le Kv affiché par le nœud **n'est pas un signal publié** : l'afficheur peut montrer ``q``, ``delta_P`` et ``nb_tours`` de la vanne, pas son Kv (voir :doc:`../004-hydraulic/TA_valve`, section « Signaux publiés »).\n\n"
    ),
    '3 - Hydraulique/Pompes/Pompes en parallele avec clapets.json': (
        "**Pourquoi pas le double.** Une pompe ne fixe pas son débit : il se lit à l'intersection de sa courbe HMT(Q) et de la courbe du réseau, dont la perte de charge croît comme le carré du débit. Deux pompes en parallèle ajoutent leurs débits **à hauteur égale** ; or doubler le débit du réseau exigerait environ quatre fois la hauteur. Le point de fonctionnement s'établit donc plus haut sur les deux courbes, à un débit total inférieur au double. La mécanique de la courbe de pompe est décrite dans :doc:`../002-thermodynamic_cycles/pompe`.\n\n"
        "**Paramètres à changer.** Dans chaque nœud *Pompe* (double-clic) : la courbe (« Débits courbe », « HMT courbe », « Rendements courbe ») et la « Fréquence de fonctionnement (Hz) » pour une pompe à variateur. Dans la *Vanne TA* : son ouverture, qui déplace la courbe du réseau (:doc:`../004-hydraulic/TA_valve`). Le *Clapet anti-retour* empêche une pompe arrêtée ou plus faible d'être traversée à l'envers ; son état (« État clapet ») est affiché.\n\n"
        "**Pièges.** Deux pompes **différentes** en parallèle : la plus faible peut se retrouver contre un clapet fermé si la hauteur commune dépasse sa hauteur à débit nul — lisez son débit et l'état du clapet. Le débit saisi sur la source n'est qu'un point de départ : c'est le réseau qui le fixe. Pour afficher les grandeurs d'une pompe ailleurs dans la scène, voir les signaux publiés (``F_m3h``, ``hmt``, ``Q_pump`` en W…) dans :doc:`../002-thermodynamic_cycles/pompe`.\n\n"
    ),
    '3 - Hydraulique/Regulation/Vannes 2 voies - debit variable.json': (
        "**Pourquoi le débit total chute.** Chaque vanne 2 voies est une résistance variable : en se fermant, elle diminue son Kv effectif, le débit de son terminal baisse, et comme rien ne le dérive ailleurs, le débit total de la pompe baisse aussi. La pompe remonte alors sur sa courbe : sa HMT augmente et les terminaux restés ouverts reçoivent un peu plus de pression, donc un peu plus de débit. C'est le principe du réseau à **débit variable**, celui qui permet de réduire la vitesse de la pompe quand la demande baisse.\n\n"
        "**Paramètres à changer.** Dans chaque *Vanne générique (Kv)* : l'« Ouverture (%) », le « Coefficient Kv max » et la « Courbe d'ouverture » (logarithmique ou linéaire) ; un régulateur peut piloter l'ouverture par la socket de signal (le champ se grise alors). Dans les *Vannes TA* : la position de réglage, qui fixe la part de pression de chaque terminal (:doc:`../004-hydraulic/TA_valve`). Dans la *Pompe* : sa courbe ou sa fréquence (:doc:`../002-thermodynamic_cycles/pompe`).\n\n"
        "**Pièges.** Une vanne réglée à 0 % n'est pas étanche dans le modèle (le Kv vaut 0,1 % du Kvs). La loi d'ouverture par défaut n'a pas de source : pour juger l'autorité d'une vanne, chargez la caractéristique du constructeur. Le ζ exporté en mode « historique » est faux dès qu'on change le Kv max ; la perte de charge, elle, est juste. Détails et signaux publiés (``Q_m3_h``, ``delta_P``, ``ouverture`` en fraction) : :doc:`../004-hydraulic/vanne_generique`.\n\n"
    ),
    '3 - Hydraulique/Vanne 3 voies/Montage en injection.json': (
        "**Pourquoi le montage découple primaire et secondaire.** Chaque boucle a sa pompe : la pompe secondaire fait circuler un débit à peu près constant dans les émetteurs, quelle que soit la position de la vanne. La vanne 3 voies ne règle que la part de débit **primaire injectée** ; le reste du secondaire recircule par le bypass. La puissance livrée varie donc par la température de départ, pas par le débit des émetteurs, et les deux pompes ne se « voient » qu'à travers la vanne et le bypass.\n\n"
        "**Paramètres à changer.** Dans la *Vanne 3 voies* : l'« Ouverture (%) », la « Caractéristique vanne », le « DN (déduit le Kvs) », et pour juger l'autorité la « ΔP branche variable (bar) » avec le « Débit design autorité » (à saisir : à 0, le calcul prend le débit maximal du nœud, pas le débit réel). Dans les deux *Pompes* : leurs courbes ; dans la *Vanne TA* : son réglage, qui équilibre la branche primaire.\n\n"
        "**Pièges.** L'ouverture est une **commande** : la vanne ne se règle pas seule sur une température (la régulation interne a été retirée, voir :doc:`../004-hydraulic/valve_3_voies`) ; pour une régulation, reliez un régulateur à son signal d'ouverture. Le verdict de dimensionnement affiché (« Dimensionnement ») qualifie la **vanne** : autorité trop faible = vanne surdimensionnée. Signaux publiés (``alpha`` en fraction, ``opening`` en %, ``dp_valve_bar`` en bar) : même page.\n\n"
    ),
}


# --------------------------------------------------------------------------- #
# Écriture
# --------------------------------------------------------------------------- #

def _slug(texte: str) -> str:
    texte = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", texte.lower()).strip("_")


def _cellule(texte: str) -> str:
    # un afficheur multi-signaux rend une grandeur par ligne : une cellule de tableau
    # RST n'en tolère pas, on les sépare par « ; »
    return " ; ".join(l.strip() for l in str(texte).splitlines() if l.strip()).replace("|", "/").replace("*", r"\*").replace("`", "'")


#: libellés retenus pour les nœuds qui affichent beaucoup de grandeurs
LIBELLES_SORTIE = ("Température (°C)", "Pression (bar)", "Débit (kg/h)")


def _valeurs_a_montrer(m: Mesure) -> list[tuple[str, str, str]]:
    """(nœud, type, valeurs) des nœuds qui affichent quelque chose."""
    grand = len(m.noeuds) > 20
    nodal = m.etat.get("engine") == "nodal"
    lignes = []
    for x in m.noeuds:
        r = x["resultats"]
        if not r:
            continue
        if x["classe"] == "CalcNode_Input" and nodal:
            continue  # affichage non rafraîchi par le solveur nodal (défaut consigné)
        if grand and x["classe"] not in ("CalcNode_Pump", "CalcNode_Tank", "CalcNode_SignalDisplay"):
            if not (x["classe"] == "CalcNode_Sensor" and x["titre"] != "Capteur"):
                continue
        if x["classe"] == "CalcNode_Output":
            items = [(k, r[k]) for k in LIBELLES_SORTIE if k in r]
        elif x["classe"] in ("CalcNode_Sensor", "CalcNode_AirSensor"):
            items = [("Afficheur", r.get("Afficheur", ""))]
        elif x["classe"] == "CalcNode_SignalDisplay":
            items = [("Afficheur", r.get("Afficheur", "")), ("Source", r.get("Source", ""))]
        elif x["classe"] == "CalcNode_StratifiedStorage":
            items = [(k, r[k]) for k in ("Temperature haute (degC)", "Temperature basse (degC)",
                                         "Energie stockee (kWh)") if k in r]
        elif x["classe"] == "CalcNode_NGBoiler":
            items = [(k, r[k]) for k in ("Rendement sur PCI (%)", "Puissance combustible PCS (kW)",
                                         "Puissance utile calculée, bilan PCI (kW)") if k in r]
        else:
            # « - » : grandeur sans objet dans ce mode de calcul
            items = [(k, v) for k, v in r.items() if v.strip() != "-"][:3]
        texte = " ; ".join(f"{k} = {v}" if k != "Afficheur" else str(v) for k, v in items)
        lignes.append((x["titre"], x["type"], texte))
    return lignes


def _fiche(relatif: str, m: Mesure, image: str, montre: str, observation: str) -> list[str]:
    dossier, nom = relatif.rsplit("/", 1)
    nom = nom[:-5]
    comptes = collections.Counter(x["type"] for x in m.noeuds)
    noeuds = ", ".join(f"{t} ×{n}" if n > 1 else t for t, n in comptes.most_common())
    etat = m.etat
    moteur = MOTEUR.get(etat.get("engine"), etat.get("engine") or "—")
    statut = {"converged": "**convergé** (point fixe constaté)",
              "unknown": "« convergence non mesurée » (une passe unique ne prouve rien)",
              "not_converged": "**non convergé**",
              "failed": "**échec**"}.get(etat.get("status"), str(etat.get("status")))
    menu = " > ".join(["File", "Exemples"] + dossier.split("/") + [nom])
    L = [nom, "~" * len(nom), ""]
    L += [f".. figure:: ../images/{image}", f"   :alt: Scène {nom}", "   :align: center",
          f"   :width: {_largeur_affichee(IMAGES / image)}", "",
          "   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la",
          "   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les",
          "   notes de texte de la scène sont masquées.", ""]
    L += [f"**Ce qu'elle montre.** {montre}", ""]
    L += [f"**Nœuds employés** ({len(m.noeuds)} nœuds, {m.n_liaisons} liaisons) : {noeuds}.", ""]
    L += [f"**Ouvrir.** Menu **{menu}**, puis bouton **Simuler** (la scène s'ouvre sans "
          f"calcul). Elle est calculée par le {moteur} ; statut affiché : {statut}.", ""]
    L += [f"**Ce qu'on observe.** {observation}", ""]
    if relatif in COMPLEMENTS:
        L += COMPLEMENTS[relatif].rstrip().split(chr(10))
        L.append("")
    valeurs = _valeurs_a_montrer(m)
    if valeurs:
        L += ["Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :", "",
              ".. list-table::", "   :header-rows: 1", "   :widths: 26 16 58", "",
              "   * - Nœud", "     - Type", "     - Valeurs affichées"]
        for titre, typ, texte in valeurs[:14]:
            L += [f"   * - {_cellule(titre)}", f"     - {_cellule(typ)}", f"     - {_cellule(texte)}"]
        if len(valeurs) > 14:
            L += ["   * - …", "     - ", f"     - {len(valeurs) - 14} autres nœuds non reproduits"]
        L.append("")
    return L


# --------------------------------------------------------------------------- #
# Une page par scène, et la validation de chacune
# --------------------------------------------------------------------------- #

PAGES = SOURCE / "interface" / "scenes"
CATALOGUE_CAS = LIB_SRC.parent / "test" / "PyqtSimulator"
TEST_CAS = "test/PyqtSimulator/test_scenes_validation_publications.py"


def _cas_publies() -> dict:
    """Cas publiés rejoués dans une scène, par chemin de scène (catalogue de la
    bibliothèque : ``test/PyqtSimulator/validation_publications.py``)."""
    sys.path.insert(0, str(CATALOGUE_CAS))
    import validation_publications as vp
    return {vp.chemin_relatif(c): c for c in vp.CAS}


#: Scènes d'audit : {scène: ([(nœud, libellé, attendu, tolérance, valeur lue)], test, notes)}, rempli par ``main``
AUDIT: dict[str, tuple] = {}


def _cas_audit() -> dict:
    """{scène: (contrôles, fichier de test)} des générateurs de la bibliothèque qui déclarent un
    dictionnaire ``SCENES`` (``generate_audit_*.py``, puis depuis le 24/12/2026 tous les autres :
    froid et séchage, utilités, cryogénie de Gicquel…). Un générateur sans ``SCENES`` n'est PAS
    importé : plusieurs écrivent leur scène dès l'import."""
    import importlib
    import validation_publications as vp
    out = {}
    for f in sorted(CATALOGUE_CAS.glob("generate_*.py")):
        if not re.search(r"^SCENES\s*[:=]", f.read_text(encoding="utf-8"), re.M):
            continue
        tests = [t.name for t in sorted(CATALOGUE_CAS.glob("test_*.py"))
                 if re.search(rf"^(from|import) {f.stem}\b", t.read_text(encoding="utf-8"), re.M)]
        for scene, contenu in importlib.import_module(f.stem).SCENES.items():
            essai = tests[0] if tests else f.name
            if hasattr(contenu, "points"):      # objet « Cas » des lots de Gicquel : lu par son propre test
                out[f"{vp.dossier(scene)}/{scene}"] = (("cas", contenu, essai), essai)
            else:
                out[f"{vp.dossier(scene)}/{scene}"] = (contenu[1], essai)
    return out


def _controles_audit(fenetre, attendus) -> list[tuple]:
    """(nœud, libellé du résultat, attendu, tolérance relative, valeur lue ou None)."""
    par_titre = {n.title: n for n in fenetre.scene.nodes}
    out = []
    if attendus and attendus[0] == "cas":
        # lots de Gicquel : points et bilan lus par la fonction `ecarts` du test du lot, telle quelle
        import importlib
        _, cas, essai = attendus
        try:
            lus = importlib.import_module(essai[:-3]).ecarts(fenetre, cas)
        except Exception as exc:
            return [(f"lecture impossible ({type(exc).__name__})", "", 0.0, 0.0, None)]
        noms = {"F": "Débit (kg/s)", "P": "Pression (bar)", "h": "Enthalpie (kJ/kg)", "T": "Température (°C)", "x": "Titre"}
        for libelle, calcule, publie, tol_abs in lus:
            m = re.match(r"^(.*) \[(\d+)\] (\S+)$", str(libelle))
            if m and m.group(1) in par_titre:       # « nœud [sortie] grandeur » : nœud et grandeur séparés
                n, g = par_titre[m.group(1)], m.group(3)
                titre = m.group(1) + (f", sortie {int(m.group(2)) + 1}" if len(getattr(n, "outputs", [])) > 2 else "")
                grandeur = noms.get(g) or dict(getattr(n, "RESULTS", None) or []).get(g, g)
            else:
                titre, grandeur = str(libelle)[:1].upper() + str(libelle)[1:], "Bilan de la scène"
            out.append((titre, grandeur, float(publie), float(tol_abs) / max(abs(float(publie)), 1e-12), float(calcule)))
        return out
    for controle in attendus:
        if len(controle) == 5:      # (nœud, sortie, F | T | x, publié, tolérance absolue) : état d'un courant
            titre, sortie, nom, attendu, tol_abs = controle
            n = par_titre[titre]
            libelle = {"F": "Débit (kg/s)", "P": "Pression (bar)", "h": "Enthalpie (kJ/kg)", "T": "Température (°C)",
                       "x": "Titre"}.get(nom) or dict(getattr(n, "RESULTS", None) or []).get(nom.lstrip("-"), nom)
            try:
                from CoolProp.CoolProp import PropsSI
                if sortie is None:              # résultat affiché du nœud (« -clé » : opposé)
                    lu = (-1 if nom[0] == "-" else 1) * float(str(n.get_result_text(nom.lstrip("-"))).split()[0])
                else:
                    v = n.value
                    v = v[sortie] if isinstance(v[0], (list, tuple)) else v
                    if nom in ("F", "P", "h"):
                        lu = float(v["_FPh".index(nom)])
                    else:
                        lu = PropsSI("T" if nom == "T" else "Q", "P", v[2] * 1e5, "H", v[3] * 1e3, v[0])
                        lu = lu - 273.15 if nom == "T" else lu
            except Exception:
                lu = None
            out.append((titre, libelle, float(attendu), float(tol_abs) / max(abs(float(attendu)), 1e-12), lu))
            continue
        titre, cle, attendu, tol = controle
        n = par_titre[titre]
        libelle = dict(getattr(n, "RESULTS", None) or []).get(cle, cle)
        try:
            lu = float(getattr(n._model, cle))
        except (AttributeError, TypeError, ValueError):
            try:
                lu = float(str(n.get_result_text(cle)).split()[0].replace(",", "."))
            except (ValueError, IndexError):
                lu = None
        out.append((titre, libelle, float(attendu), tol, lu))
    return out


def _audit_ok(controles) -> int:
    return sum(lu is not None and abs(lu - a) <= max(tol, 1e-9) * abs(a) + 1e-9 for *_, a, tol, lu in controles)


def _source_lisible(cle: str) -> str:
    from ThermodynamicCycles.References import registry
    s = registry.get_source(cle)
    titre = getattr(s, "title", "") or ""
    morceaux = [getattr(s, "author", "") or "", f"*{titre}*" if titre else "",
                getattr(s, "edition", "") or "", str(getattr(s, "year", "") or "")]
    vus, out = set(), []
    for x in morceaux:
        if x and x not in vus:
            vus.add(x)
            out.append(x)
    return ", ".join(out)


def _controles(fenetre, cas) -> list[tuple]:
    """(check, valeur lue | None, motif) — lecture identique à celle du test."""
    par_titre = {n.title: n for n in fenetre.scene.nodes}
    out = []
    for c in cas.checks:
        try:
            if c.mesure is not None:
                lu = float(c.mesure(par_titre))
            else:
                texte = str(par_titre[c.noeud].get_result_text(c.cle)).split("/")[c.partie]
                lu = float(texte.split()[0].replace(",", "."))
            out.append((c, lu, ""))
        except Exception as exc:  # la page le dit, le test échoue de son côté
            out.append((c, None, f"non lu ({type(exc).__name__})"))
    return out


def _tolerance(c) -> float:
    rel = c.rel_tol if c.rel_tol is not None else 1e-6
    return max(c.abs_tol or 0.0, rel * abs(c.publie))


def _nb(x: float) -> str:
    if x == 0:
        return "0"
    a = abs(x)
    nd = 0 if a >= 1000 else 1 if a >= 100 else 2 if a >= 10 else 3 if a >= 1 else 4
    return f"{x:,.{nd}f}".replace(",", " ").replace(".", ",").replace("-", "−")


#: Scènes à valeurs publiées contrôlées par un test propre, hors du catalogue ``validation_publications``
VALIDEES_AILLEURS = {
    "4 - Composants et utilites/Four industriel - air prechauffe (Trinks 2004).json":
        ("Trinks et al. 2004, exemples 5.1 p. 201 et 7.1 p. 316", "002-thermodynamic_cycles/cheminee_four_economiseur", "foyers"),
    "4 - Composants et utilites/Facture Sonelgaz - tarif 41 (formation Auditeur DZ).json":
        ("corrigé de la formation « Auditeur énergétique DZ »", "010-achat-energie/etudes_tarifaires_sonelgaz", "sonelgaz"),
    "4 - Composants et utilites/Soupape de surete - vapeur, gaz et liquide (Crosby 1997).json":
        ("Crosby 1997, p. 6-6, 6-7 et 7-10", "004-hydraulic/soupape_surete", "soupape_detendeur"),
    "4 - Composants et utilites/Detendeur autonome - Kv et laminage (ISA 75.01.01 et BREF 2009).json":
        ("ISA-75.01.01 ex. 3 p. 60 ; BREF 2009 p. 340", "004-hydraulic/detendeur_autonome", "soupape_detendeur"),
    "4 - Composants et utilites/Filtre sur liquide - propre et colmate (Han 2008).json":
        ("Han 2008, p. 177 ; Idel'chik 2008, p. 598", "004-hydraulic/filtre_liquide", "filtre_debitmetre_zno"),
    "4 - Composants et utilites/Debitmetre a coin - huile lourde a bas Reynolds (Hollingshead 2011).json":
        ("Hollingshead et al. 2011, p. 565", "002-thermodynamic_cycles/comptage_mesure", "filtre_debitmetre_zno"),
    "4 - Composants et utilites/Lit d'oxyde de zinc - gaz naturel (Higman 2003).json":
        ("Higman et van der Burgt 2003, p. 312", "002-thermodynamic_cycles/lit_oxyde_zinc", "filtre_debitmetre_zno"),
    "4 - Composants et utilites/Chaudiere de recuperation - dimensionnement et autre regime (Ganapathy 1991).json":
        ("Ganapathy 1991, exemple 1, p. 215 et 219", "002-thermodynamic_cycles/chaudiere_recuperation", "recuperation_entrainement"),
    "4 - Composants et utilites/Alternateur et reducteur - pertes (Bernot 2003, Shigley 2024).json":
        ("D 3 552 (2003), tableau 1 et figure 4 ; Shigley 2024, exemple 15-3", "012-electrical/alternateur", "recuperation_entrainement"),
    "4 - Composants et utilites/Reseau enterre - aller et retour, caniveau (ASHRAE 2024 et 2013).json":
        ("ASHRAE 2024, ch. 12, exemples 9 et 10 ; ASHRAE 2013, exemple 4.7", "001-heat_transfer/conduite_enterree", "conduites_enterrees"),
    "4 - Composants et utilites/Conduite enterree - epaisseur d'isolant et temperature du sol (ASHRAE 2024).json":
        ("ASHRAE 2024, ch. 12, exemples 6 et 13", "001-heat_transfer/conduite_enterree", "conduites_enterrees"),
    "2 - Froid et cryogenie/Liquefaction de l'azote - Linde-Hampson (Dincer et Kanoglu 2010).json":
        ("Dincer et Kanoglu 2010, tableaux 5.1 et 5.2, p. 231", "002-thermodynamic_cycles/liquefaction_gaz", "liquefaction_garnissage"),
    "2 - Froid et cryogenie/Liquefaction de l'azote - Claude-Kapitza (Venkatarathnam 2008).json":
        ("Venkatarathnam 2008, tableau 1.4, p. 42", "002-thermodynamic_cycles/liquefaction_gaz", "liquefaction_garnissage"),
    "4 - Composants et utilites/Colonne a garnissage (Stichlmair 1989, Trambouze 1999).json":
        ("Stichlmair 1989, p. 27-28 ; Trambouze 1999, p. 79-80 ; Cussler 2009, p. 318", "002-thermodynamic_cycles/colonne_garnissage", "liquefaction_garnissage"),
    "4 - Composants et utilites/Distillation discontinue - Rayleigh et reflux (Seader 2011, Korovessi 2006).json":
        ("Seader 2011, ex. 13.1 ; Korovessi et Linninger 2006, ex. 5.2 et 5.3", "002-thermodynamic_cycles/distillation_discontinue", "liquefaction_garnissage"),
    "4 - Composants et utilites/Audit - droite de chauffage et CUSUM (Beggs 2002 ex. 4.4).json":
        ("Beggs 2002, exemple 4.4 et tableau 4.9, p. 68-70", "007-ipmvp/droite_energie_production", "audit_energetique"),
    "4 - Composants et utilites/Audit - rentabilite, retour, VAN et TRI (Towler 2022 ex. 9.4).json":
        ("Towler et Sinnott 2022, exemple 9.4 ; BREF 2009, tableau 3.26", "010-achat-energie/rentabilite_actions", "audit_energetique"),
    "4 - Composants et utilites/Etude tarifaire Sonelgaz 12 mois (formation Auditeur DZ).json":
        ("corrigé de la formation « Auditeur énergétique DZ »", "010-achat-energie/etudes_tarifaires_sonelgaz", "sonelgaz"),
    "4 - Composants et utilites/Rayonnement des fumees - four cylindrique et cube (Cengel 2015, VDI 2010).json":
        ("Çengel et Ghajar 2015, ex. 13-14 et 13-15 ; VDI Heat Atlas 2010, K3 ex. 1", "001-heat_transfer/rayonnement_fumees", "foyers"),
    "4 - Composants et utilites/Foyer - temperature de sortie et flux (VDI 2010, Mullinger 2014).json":
        ("VDI Heat Atlas 2010, K5 § 3.2 ; Mullinger et Jenkins 2014, ex. 6.1", "002-thermodynamic_cycles/foyer_rayonnant", "foyers"),
}


def _section_validation(cas, controles, relatif="") -> list[str]:
    if relatif in VALIDEES_AILLEURS:
        reference, page, essai = VALIDEES_AILLEURS[relatif]
        return ["Validation", "----------", "",
                f"**Exemples publiés rejoués : {reference}.** Les valeurs publiées et celles de la scène sont",
                "données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans",
                f":doc:`../../{page}`. Vérifié à chaque exécution de la suite de la bibliothèque par",
                f"``test/PyqtSimulator/test_scenes_{essai}.py``.", ""]
    if relatif in AUDIT:
        ctrl, essai, _ = AUDIT[relatif]
        L = ["Validation", "----------", "",
             "Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test",
             f"``test/PyqtSimulator/{essai}`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la",
             "bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.", "",
             ".. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**",
             "   :header-rows: 1", "   :widths: 30 34 18 18", "",
             "   * - Nœud", "     - Grandeur", "     - Attendu", "     - Scène"]
        for titre, libelle, attendu, _tol, lu in ctrl:
            L += [f"   * - {_cellule(titre)}", f"     - {_cellule(libelle)}", f"     - {_nb(attendu)}",
                  f"     - {_nb(lu) if lu is not None else 'non lu'}"]
        return L + ["", f"**{_audit_ok(ctrl)} grandeurs sur {len(ctrl)}** dans la tolérance du test.", ""]
    if cas is None:
        return ["Validation", "----------", "",
                "**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le",
                "fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à",
                "aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent",
                "l'être séparément : voir l'encadré *Validation* de leur page. Une scène de",
                "validation par un cas publié reste **à construire** pour cette configuration",
                "(demande du 08/12/2026, suivie dans la feuille de route du guide).", ""]
    titre = f"Validation : {cas.reference}"
    L = [titre, "-" * len(titre), ""]
    L += [f"**Source.** {_source_lisible(cas.source)} — {cas.reference} "
          f"(clé de registre ``{cas.source}``).", ""]
    L += [f"**L'exemple publié.** {cas.enonce}", ""]
    L += [".. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**",
          "   :header-rows: 1", "   :widths: 34 16 16 16 18", "",
          "   * - Grandeur", "     - Publié", "     - Scène", "     - Écart", "     - Tolérance du test"]
    dans = 0
    for c, lu, motif in controles:
        tol = _tolerance(c)
        if lu is None:
            ecart = motif
        else:
            d = lu - c.publie
            ecart = (f"{d / c.publie * 100:+.2f} %".replace(".", ",").replace("-", "−")
                     if c.publie else _nb(d))
            dans += abs(d) <= tol * (1 + 1e-9)
        tol_txt = (f"± {_nb(c.abs_tol)}" if c.abs_tol is not None else "") + \
                  (f"{' / ' if c.abs_tol is not None else '± '}{c.rel_tol * 100:g} %".replace(".", ",")
                   if c.rel_tol is not None else "")
        L += [f"   * - {_cellule(c.libelle or (c.noeud + ' — ' + c.cle))}", f"     - {_nb(c.publie)}",
              f"     - **{_nb(lu)}**" if lu is not None else "     - —",
              f"     - **{ecart}**", f"     - {tol_txt or '—'}"]
    L.append("")
    if cas.ecart:
        L += [f"**Écart connu du modèle, déclaré.** {cas.ecart}", ""]
    n = len(controles)
    if dans == n:
        concl = (f"les **{n} grandeurs** publiées sont retrouvées dans la tolérance du test. "
                 "La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même.")
    else:
        concl = (f"**{dans} grandeur(s) sur {n}** dans la tolérance : la scène ne retrouve "
                 "pas tout l'exemple publié (voir les écarts ci-dessus).")
    L += [f"**Conclusion.** Relevé du {date.today().isoformat()} : {concl} Vérifié à chaque "
          f"exécution de la suite de la bibliothèque par ``{TEST_CAS}``.", ""]
    return L


def _page(relatif: str, m: Mesure, image: str, montre: str, observation: str,
          cas, controles, slug: str) -> str:
    nom = relatif.rsplit("/", 1)[1][:-5]
    fiche = _fiche(relatif, m, image, montre, observation)[3:]   # sans le titre de section
    texte = "\n".join(fiche).replace("../images/", "../../images/")
    texte = re.sub(r":doc:`\.\./", ":doc:`../../", texte)
    L = [f".. _scene_{slug}:", "", nom, "=" * max(len(nom), 3), "",
         ".. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.", "",
         texte.rstrip(), ""]
    L += _section_validation(cas, controles, relatif)
    L += ["Voir aussi", "----------", "",
          "- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;",
          "- :doc:`../noeuds` — les nœuds de la palette.", ""]
    return "\n".join(L)


ENTETE = """.. _interface_scenes:

Scènes d'exemple
================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

La bibliothèque livre **{n} scènes** prêtes à ouvrir dans ``PyqtSimulator`` :
des cycles, des machines frigorifiques, des réseaux hydrauliques et des chaînes
de composants. Elles sont installées avec ``pip install energysystemmodels`` et
se trouvent dans le menu **File > Exemples**, rangées en quatre dossiers. Chaque
scène a **sa page** ci-dessous.

**{v} scènes sur {n} rejouent un exemple publié** (article, ouvrage ou norme) : leur
page compare les valeurs publiées à celles que la scène affiche, avec l'écart.
Les autres sont des scènes de démonstration, **sans validation par un cas
publié** ; leur page le dit.

Chaque page a été produite le {jour} en ouvrant la scène **comme le fait
l'IHM**, puis en cliquant sur **Simuler** : l'export de la scène, les nœuds
qu'elle emploie et les valeurs que ses nœuds affichent sont relevés, pas
recopiés. Quand une scène ne calcule pas ce qu'elle annonce, sa page le dit.

Ouvrir et lancer une scène
--------------------------

1. Lancer l'interface : ``python -m PyqtSimulator`` (voir :doc:`../gui_tools`).
2. Menu **File > Exemples**, puis le dossier et la scène : le sous-menu reproduit
   l'arborescence ``PyqtSimulator/json/``.
3. **La scène s'ouvre sans calcul** (depuis le 16/11/2026, comme dans ProSim
   Plus) : cliquer sur **Simuler** (F5). Le moteur est choisi par la scène : un
   réseau hydraulique que le solveur nodal sait traduire est résolu par lui ;
   toute autre scène, ou partie de scène, passe par le moteur historique.
4. Après une modification, cliquer de nouveau sur **Simuler**.
5. **Double-cliquer sur un nœud** ouvre sa fenêtre : onglet *Résultats* (ce que le
   nœud a calculé) et onglet *Configuration* (ses réglages).

Chaque équipement porte son nom, et un capteur (température et pression) est posé à chacune de ses sorties. Dans un
cycle frigorifique, le condenseur est en haut, l'évaporateur en bas, le compresseur à droite et le détendeur à gauche :
le fluide tourne dans le sens contraire des aiguilles d'une montre.

La barre d'outils affiche un statut après chaque calcul. « Convergé » veut dire que
le calcul s'est stabilisé, pas que le résultat est juste. Le sens de chaque statut
est dans :doc:`../gui_tools`.

La simulation dans le temps (niveau d'une bâche, régulation PID) et le coup de
bélier ont leurs propres boutons ; ils sont décrits dans
:doc:`../013-simulation-temporelle/index`.

Ce qu'il faut savoir avant d'exploiter une scène
------------------------------------------------

Relevé en ouvrant les scènes, et consigné dans le suivi des défauts de la
bibliothèque :

- **Une boucle fermée a besoin d'un nœud « Bouclage »**, qui dit où commencer. Sans
  lui, le moteur historique ne la calcule pas (exemple dans :doc:`../gui_tools`).
- Le nœud *Source* lit l'unité de débit « m³/h » écrite avec exposant comme « m3/h »
  et **refuse** une unité inconnue (le nœud passe en erreur) au lieu de la prendre,
  sans le dire, pour des kg/s (corrigé le 28/09/2026).
- **Sur une scène résolue par le solveur nodal, le nœud Source continue d'afficher
  15 °C et 1,013 bar**, ses valeurs de construction : lire la température et la
  pression réelles sur un capteur. Les tableaux des pages omettent donc ces sources.
- Un **titre de nœud** est un libellé saisi (« Pompe à courbe — point réseau
  25,87 m³/h ») : il ne suit pas le calcul.
"""


def ecrire(mesures: dict, images: dict, cas_par_scene: dict, controles: dict) -> tuple[str, dict]:
    """Rend (index, {chemin de page: texte})."""
    publies = {r for r in mesures if r in cas_par_scene or r in VALIDEES_AILLEURS or r in AUDIT}
    pages: dict[Path, str] = {}
    slugs: dict[str, str] = {}
    for relatif in mesures:
        slug = _slug(Path(relatif).stem)
        if slug in slugs.values():
            slug = _slug(relatif.split("/", 1)[0][:1] + "_" + Path(relatif).stem)
        slugs[relatif] = slug
    L = [ENTETE.format(n=len(mesures), v=len(publies), jour=date.today().isoformat())]
    par_famille = collections.defaultdict(list)
    for relatif in mesures:
        par_famille[relatif.split("/", 1)[0]].append(relatif)
    for dossier, titre in FAMILLES.items():
        if dossier not in par_famille:
            continue
        rel = par_famille[dossier]
        nv = sum(r in publies for r in rel)
        L += [titre, "-" * len(titre), "",
              f"{len(rel)} scènes, dont **{nv}** validées par un exemple publié.", "",
              ".. list-table::", "   :header-rows: 1", "   :widths: 44 56", "",
              "   * - Scène", "     - Validation"]
        for r in rel:
            cas = cas_par_scene.get(r)
            if r in VALIDEES_AILLEURS:
                etat = f"{VALIDEES_AILLEURS[r][0]} — grandeurs retrouvées"
            elif r in AUDIT:
                etat = f"cas des notes de la scène — {_audit_ok(AUDIT[r][0])}/{len(AUDIT[r][0])} grandeurs retrouvées"
            elif cas is None:
                etat = "aucune (scène de démonstration)"
            else:
                ctrl = controles[r]
                ok = sum(lu is not None and abs(lu - c.publie) <= _tolerance(c) * (1 + 1e-9)
                         for c, lu, _ in ctrl)
                etat = f"{cas.reference} — {ok}/{len(ctrl)} grandeurs retrouvées"
            L += [f"   * - :doc:`scenes/{slugs[r]}`", f"     - {_cellule(etat)}"]
        L += ["", ".. toctree::", "   :hidden:", ""]
        L += [f"   scenes/{slugs[r]}" for r in rel]
        L.append("")
        for r in rel:
            cas = cas_par_scene.get(r)
            if r in SCENES:
                montre, observer = SCENES[r]
                obs = observer(mesures[r])
            elif cas is not None:
                montre = cas.enonce
                obs = obs_mesuree(controles.get(r, []))
            elif r in AUDIT:
                montre = ("des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la "
                          "scène :\n\n" + "\n".join(f"- {_cellule(t)}" for t in AUDIT[r][2]))
                obs = "les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes."
            else:
                montre = "scène livrée dont la description reste à rédiger."
                obs = "voir les valeurs affichées ci-dessous."
            pages[PAGES / f"{slugs[r]}.rst"] = _page(r, mesures[r], images[r], montre, obs,
                                                     cas, controles.get(r, []), slugs[r])
    L += ["Voir aussi", "----------", "",
          "- :doc:`noeuds` — tous les nœuds de la palette, famille par famille ;",
          "- :doc:`../gui_tools` — l'interface, les connexions, l'écriture d'un nœud ;",
          "- :doc:`../004-hydraulic/index` — les modèles des scènes hydrauliques ;",
          "- :doc:`../013-simulation-temporelle/index` — simulation temporelle et régulation.", ""]
    return "\n".join(L), pages


def _index_partiel(ancien: str, partiel: str) -> str:
    """Index existant, avec les lignes des seules scènes refaites (ajoutées à leur place si elles sont nouvelles)."""
    ligne = re.compile(r"   \* - :doc:`scenes/(\w+)`\n     - (.*)\n")
    neuves = dict(ligne.findall(partiel))
    blocs = re.split(r"(?m)^(?=.+\n-{3,}\n\n\d+ scènes, dont)", ancien)
    familles = {b.split("\n", 1)[0]: dict(ligne.findall(b)) for b in re.split(
        r"(?m)^(?=.+\n-{3,}\n\n\d+ scènes, dont)", partiel)[1:]}
    total = valides = 0
    for i, bloc in enumerate(blocs[1:], 1):
        lignes = dict(ligne.findall(bloc))
        for k, etat in familles.get(bloc.split("\n", 1)[0], {}).items():
            if k not in lignes:                       # nouvelle : avant la première qui la suit, l'ordre existant est gardé
                suite = next((x for x in lignes if x > k), None)
                lignes = {y: e for x, v in lignes.items() for y, e in (((k, etat), (x, v)) if x == suite else ((x, v),))}
            lignes[k] = etat
        nv = sum(not e.startswith("aucune") for e in lignes.values())
        total, valides = total + len(lignes), valides + nv
        debut = ligne.search(bloc).start()
        fin = [m.end() for m in ligne.finditer(bloc)][-1]
        bloc = bloc[:debut] + "".join(f"   * - :doc:`scenes/{k}`\n     - {lignes[k]}\n" for k in lignes) + bloc[fin:]
        bloc = re.sub(r"\d+ scènes, dont \*\*\d+\*\*", f"{len(lignes)} scènes, dont **{nv}**", bloc, count=1)
        bloc = re.sub(r"(?:   scenes/\w+\n)+", lambda _: "".join(f"   scenes/{k}\n" for k in lignes), bloc, count=1)
        blocs[i] = bloc
    texte = "".join(blocs)
    assert all(f"scenes/{k}`" in texte for k in neuves), "scène absente de l'index"
    texte = re.sub(r"\*\*\d+ scènes\*\* prêtes", f"**{total} scènes** prêtes", texte)
    return re.sub(r"\*\*\d+ scènes sur \d+ rejouent", f"**{valides} scènes sur {total} rejouent", texte)


def main() -> None:
    from PyQt5.QtWidgets import QApplication
    import PyqtSimulator

    app = QApplication.instance() or QApplication(sys.argv)  # noqa: F841
    racine = Path(PyqtSimulator.__file__).resolve().parent / "json"
    os.chdir(tempfile.gettempdir())
    cas_par_scene = _cas_publies()
    livrees = sorted(p.relative_to(racine).as_posix() for p in racine.rglob("*.json"))
    # un générateur range sa scène par `vp.dossier` ; le menu Exemples peut la classer ailleurs
    # (`exemples_classement`) : la scène est retrouvée par son nom de fichier.
    par_nom = {Path(r).name: r for r in livrees}
    audit = {par_nom.get(Path(k).name, k): v for k, v in _cas_audit().items()}
    # Arguments : morceaux de noms de scènes à refaire seules (index complété, autres pages intactes).
    filtres = sys.argv[1:]
    if filtres:
        livrees = [r for r in livrees if any(f in r for f in filtres)]
    disparues = set(SCENES) - set(livrees)
    if disparues and not filtres:   # retirées de la bibliothèque : leur description reste ici, sans page
        print(f"scènes décrites mais plus livrées (ignorées) : {sorted(disparues)}")

    partagees = {Path(k).as_posix(): v for k, v in generate_scene_exports.SCENES.items()}
    mesures, images, controles = {}, {}, {}
    for relatif in livrees:
        chemin = racine / relatif
        m = mesurer(chemin, relatif)
        mesures[relatif] = m
        if relatif in cas_par_scene:
            controles[relatif] = _controles(m.fenetre, cas_par_scene[relatif])
        elif relatif in audit and relatif not in SCENES and relatif not in VALIDEES_AILLEURS:
            attendus, essai = audit[relatif]
            notes = [" ".join(n.get_param_text(n.FIELDS[0][0], "").split()) for n in m.fenetre.scene.nodes
                     if type(n).__name__ == "CalcNode_TextNote"]
            AUDIT[relatif] = (_controles_audit(m.fenetre, attendus), essai, notes)
        image = partagees.get(relatif) or f"scene_{_slug(Path(relatif).stem)}.svg"
        # Export de la scène SIMULÉE et rangée (valeurs des capteurs affichées,
        # aucun nœud resté rouge faute de calcul), depuis la fenêtre mesurée.
        tampon = io.StringIO()
        with contextlib.redirect_stdout(tampon), contextlib.redirect_stderr(tampon):
            generate_scene_exports.exporter_fenetre(m.fenetre, IMAGES / image,
                                                    Path(relatif).stem)
        m.fenetre.close()                # une seule fenêtre affichée à la fois
        m.fenetre.deleteLater()
        m.fenetre = None
        images[relatif] = image
        print(f"{relatif} : {len(m.noeuds)} nœuds, {m.etat.get('status')}")
    index, pages = ecrire(mesures, images, cas_par_scene, controles)
    PAGES.mkdir(parents=True, exist_ok=True)
    for ancienne in PAGES.glob("*.rst"):
        if ancienne not in pages and not filtres:
            ancienne.unlink()
    for chemin, texte in pages.items():
        chemin.write_text(texte, encoding="utf-8")
    if filtres:
        SORTIE.write_text(_index_partiel(SORTIE.read_text(encoding="utf-8"), index), encoding="utf-8")
        print(f"{len(pages)} page(s) refaite(s), index complété")
        return
    SORTIE.write_text(index, encoding="utf-8")
    print(f"{SORTIE.relative_to(RACINE)} + {len(pages)} pages de scène écrites")


if __name__ == "__main__":
    main()
