# -*- coding: utf-8 -*-
"""Figures des chapitres de 006-pinch_analysis (méthodes HEN).

Deux familles, toutes deux calculées par la librairie (aucune valeur saisie) :

* ``006_hen_plot_*``  : sorties réelles des fonctions de tracé de la librairie
  (``HEN.plot_network``, ``draw_hen_from_df``, ``plot_streams_and_temperature_intervals``) ;
* ``006_hen_schema_*`` : schémas de principe dessinés ici, mais alimentés par les
  résultats de la librairie (charges, appariements, positions, coûts).

    python docs/figures_pinch_hen.py            (depuis la racine du dépôt doc)
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

ICI = Path(__file__).resolve().parent
IMAGES = ICI / "source" / "images"
sys.path.insert(0, str(ICI.parents[1] / "EnergySystemModels" / "src"))

import pandas as pd  # noqa: E402

from PinchAnalysis import HEN, PinchAnalysis  # noqa: E402
from PinchAnalysis.functions.calculation_hen_methods import hen_case_from_object  # noqa: E402
from PinchAnalysis.functions.calculation_optimal_HEN import HenCostModel  # noqa: E402
from PinchAnalysis.HEN.network import Exchanger  # noqa: E402
from PinchAnalysis.HEN.transshipment import cold_utility, hot_utility, process_stream as P  # noqa: E402

CHAUD, FROID, UTIL, GRIS = "#c0392b", "#2471a3", "#7d3c98", "#555555"


def _sauver_courante(nom):
    fig = plt.gcf()
    fig.savefig(IMAGES / nom, format="svg", bbox_inches="tight")
    plt.close("all")
    print("écrit", nom)


def _sauver(fig, nom):
    fig.savefig(IMAGES / nom, format="svg", bbox_inches="tight")
    plt.close("all")
    print("écrit", nom)


# Les fonctions historiques appellent plt.show() : on enregistre à la place.
plt.show = lambda *a, **k: None

FORMATION = pd.DataFrame({
    'id': [1, 2, 3, 4], 'name': ['H1', 'H2', 'C1', 'C2'],
    'Ti': [200, 125, 50, 45], 'To': [50, 45, 250, 195],
    'mCp': [3.0, 2.5, 2.0, 4.0], 'dTmin2': [5, 5, 5, 5], 'integration': [True] * 4,
})
QUATRE = pd.DataFrame([
    {"id": 1, "name": "C1", "mCp": 2.0, "Ti": 20.0, "To": 135.0, "dTmin2": 5.0},
    {"id": 2, "name": "H1", "mCp": 3.0, "Ti": 170.0, "To": 60.0, "dTmin2": 5.0},
    {"id": 3, "name": "C2", "mCp": 4.0, "Ti": 80.0, "To": 140.0, "dTmin2": 5.0},
    {"id": 4, "name": "H2", "mCp": 1.5, "Ti": 150.0, "To": 30.0, "dTmin2": 5.0},
])
TOPO = [("H1", "C1", 1), ("H1", "C2", 2), ("H2", "C1", 2)]
POS = {"H1": (0, 0, 0), "H2": (0, 30, 0), "C1": (50, 0, 0), "C2": (50, 30, 0),
       "HU": (-20, 0, 0), "CU": (80, 0, 0)}


# --------------------------------------------------------------------------- ch. 1
def ch1_intervalles():
    pinch = PinchAnalysis.Object(FORMATION)
    pinch.plot_streams_and_temperature_intervals()
    _sauver_courante("006_hen_plot_intervalles.svg")


# --------------------------------------------------------------------------- ch. 2
def ch2_regles():
    """Schéma : flux sur l'échelle de T décalée, coupés au pincement, avec les 3 règles."""
    pinch = PinchAnalysis.Object(FORMATION)
    tp = float(pinch.Pinch_Temperature)
    sl = pinch.stream_list
    fig, ax = plt.subplots(figsize=(9, 5.2))
    for i, r in enumerate(sl.itertuples()):
        x = i + 1
        chaud = r.StreamType == "HS"
        col = CHAUD if chaud else FROID
        ax.annotate("", xy=(x, r.STo), xytext=(x, r.STi),
                    arrowprops=dict(arrowstyle="-|>", lw=3, color=col))
        ax.text(x, max(r.STi, r.STo) + 6, f"{r.name}\nmCp {r.mCp:g}", ha="center", va="bottom",
                color=col, fontsize=9)
    ax.axhline(tp, color=GRIS, ls="--", lw=1.5)
    ax.text(0.5, tp + 3, f"pincement {tp:g} °C (décalée) — aucun échange à travers",
            fontsize=9, color=GRIS)
    ax.add_patch(Rectangle((0.4, tp), 4.3, 275 - tp, color="#fdebd0", zorder=-2))
    ax.add_patch(Rectangle((0.4, 12), 4.3, tp - 12, color="#d6eaf8", zorder=-2))
    ax.text(4.85, 200,
            f"AU-DESSUS : puits de chaleur\npas d'utilité froide\nQh,min = {pinch.Heating_duty:g} kW",
            fontsize=9, va="center")
    ax.text(4.85, 36,
            f"EN DESSOUS : source de chaleur\npas d'utilité chaude\nQc,min = {pinch.Cooling_duty:g} kW",
            fontsize=9, va="center")
    ax.set_xlim(0.4, 7.2)
    ax.set_ylim(12, 285)
    ax.set_xticks([])
    ax.set_ylabel("Température décalée [°C]")
    ax.set_title("Les trois règles du pincement (exemple de formation, ΔTmin = 10 °C)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    _sauver(fig, "006_hen_schema_regles_pincement.svg")


# --------------------------------------------------------------------------- ch. 3
def ch3_transbordement():
    """Schéma : appariements du MILP (P2) par sous-réseau, problème 4SP1 publié."""
    flux = [P("C1", 60, 160, 7.62), P("H2", 160, 93, 8.79), P("C3", 116, 260, 6.08),
            P("H4", 249, 138, 10.55), hot_utility("S", 270), cold_utility("W", 38, 82)]
    r = HEN.transshipment(flux, 10.0)
    chauds = ["S", "H4", "H2"]
    froids = ["C3", "C1", "W"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6))
    titres = {0: "Sous-réseau 0 : au-dessus du pincement", 1: "Sous-réseau 1 : en dessous"}
    for k, ax in enumerate(axes):
        m = r.df_matches[r.df_matches.subnetwork == k]
        yc = {n: 3 - i for i, n in enumerate(chauds)}
        yf = {n: 3 - i for i, n in enumerate(froids)}
        for n, y in yc.items():
            ax.add_patch(FancyBboxPatch((0, y - 0.25), 1.1, 0.5, boxstyle="round,pad=0.02",
                                        color=UTIL if n == "S" else CHAUD, alpha=0.85))
            ax.text(0.55, y, n, ha="center", va="center", color="white", weight="bold")
        for n, y in yf.items():
            ax.add_patch(FancyBboxPatch((3, y - 0.25), 1.1, 0.5, boxstyle="round,pad=0.02",
                                        color=UTIL if n == "W" else FROID, alpha=0.85))
            ax.text(3.55, y, n, ha="center", va="center", color="white", weight="bold")
        for row in m.itertuples():
            y1, y2 = yc[row.hot], yf[row.cold]
            ax.add_patch(FancyArrowPatch((1.15, y1), (2.95, y2), arrowstyle="-|>",
                                         mutation_scale=14, lw=1 + row.Q / 250, color=GRIS))
            ax.text(2.05, (y1 + y2) / 2 + 0.12, f"{row.Q:.0f} kW", ha="center", fontsize=9,
                    bbox=dict(fc="white", ec="none", pad=0.5))
        ax.set_title(f"{titres[k]} — {len(m)} unités", fontsize=10)
        ax.set_xlim(-0.2, 4.3)
        ax.set_ylim(0.4, 3.6)
        ax.axis("off")
    fig.suptitle(f"Transbordement, 4SP1 (Papoulias & Grossmann 1983) : S = {r.utilities['S']:.0f} kW, "
                 f"W = {r.utilities['W']:.0f} kW, {r.n_units} unités au minimum", fontsize=11)
    _sauver(fig, "006_hen_schema_transbordement.svg")


def ch3_cascade():
    """Schéma : le modèle de transbordement = cascade d'intervalles (table du problème)."""
    pinch = PinchAnalysis.Object(FORMATION)
    cas = pinch.df_surplus_deficit
    fig, ax = plt.subplots(figsize=(8, 5.4))
    n = len(cas)
    ax.text(1.5, n + 0.55, f"utilité chaude {pinch.Heating_duty:g} kW", ha="center", color=UTIL,
            weight="bold")
    ax.annotate("", xy=(1.5, n - 0.05), xytext=(1.5, n + 0.4),
                arrowprops=dict(arrowstyle="-|>", color=UTIL, lw=2))
    for i, row in enumerate(cas.itertuples()):
        y = n - 1 - i
        ax.add_patch(FancyBboxPatch((0.5, y + 0.22), 2, 0.56, boxstyle="round,pad=0.02",
                                    fc="#f2f3f4", ec=GRIS))
        ax.text(1.5, y + 0.5, f"{row.IntervalName} °C : {row.delta_H:+g} kW", ha="center",
                va="center", fontsize=8.5)
        residu = pinch.Heating_duty + row.cumulative_delta_H
        if i < n - 1:
            ax.annotate("", xy=(1.5, y - 0.2), xytext=(1.5, y + 0.2),
                        arrowprops=dict(arrowstyle="-|>", color=GRIS))
            nul = abs(residu) < 1e-6
            ax.text(1.62, y, f"R = {residu:g} kW" + ("  ← pincement" if nul else ""),
                    fontsize=8.5, va="center", color=CHAUD if nul else GRIS,
                    weight="bold" if nul else "normal")
    ax.text(2.65, n - 0.5, "bilan < 0 : déficit\n(il faut de la chaleur)", fontsize=8, color=GRIS, va="top")
    ax.text(1.5, -0.25, f"utilité froide {pinch.Cooling_duty:g} kW", ha="center", color=UTIL,
            weight="bold")
    ax.set_xlim(0, 4.2)
    ax.set_ylim(-0.7, n + 0.8)
    ax.axis("off")
    ax.set_title("Cascade d'intervalles du transbordement (exemple de formation)", fontsize=10)
    _sauver(fig, "006_hen_schema_cascade.svg")


# --------------------------------------------------------------------------- ch. 4
def ch4_schema_superstructure():
    """Schéma : superstructure étagée de Yee & Grossmann, 2 chauds × 2 froids, 2 étages."""
    fig, ax = plt.subplots(figsize=(10, 4.8))
    yh = {"H1": 3.2, "H2": 2.4}
    yc = {"C1": 1.2, "C2": 0.4}
    xs = [0, 1, 2]
    for n, y in yh.items():
        ax.annotate("", xy=(3.3, y), xytext=(-0.5, y), arrowprops=dict(arrowstyle="-|>", color=CHAUD, lw=2))
        ax.text(-0.6, y, n, ha="right", va="center", color=CHAUD, weight="bold")
        ax.add_patch(plt.Circle((3.0, y), 0.09, color=UTIL))
    for n, y in yc.items():
        ax.annotate("", xy=(-0.5, y), xytext=(3.3, y), arrowprops=dict(arrowstyle="-|>", color=FROID, lw=2))
        ax.text(3.4, y, n, ha="left", va="center", color=FROID, weight="bold")
        ax.add_patch(plt.Circle((-0.2, y), 0.09, color=UTIL))
    for x in xs:
        ax.axvline(x, color=GRIS, ls=":", lw=1)
        ax.text(x, 3.75, f"T(k={x + 1})", ha="center", fontsize=8.5, color=GRIS)
    for e, x0 in enumerate([0, 1]):
        ax.text(x0 + 0.5, 3.95, f"étage {e + 1}", ha="center", weight="bold")
        for i, (h, y1) in enumerate(yh.items()):
            for j, (c, y2) in enumerate(yc.items()):
                x = x0 + 0.3 + 0.13 * (2 * i + j)
                ax.plot([x, x], [y2, y1], color=GRIS, lw=0.8)
                ax.add_patch(plt.Circle((x, y1), 0.05, color=CHAUD))
                ax.add_patch(plt.Circle((x, y2), 0.05, color=FROID))
    ax.text(3.0, 3.55, "refroidisseur", ha="center", fontsize=8, color=UTIL)
    ax.text(-0.2, 1.55, "chauffeur", ha="center", fontsize=8, color=UTIL)
    ax.text(1.5, -0.25, "Dans chaque étage, chaque courant chaud se divise vers chaque courant froid "
            "(un échangeur possible par paire), puis les branches se remélangent.\n"
            "Les utilités sont aux extrémités. Le NLP choisit les charges ; une charge nulle supprime l'échangeur.",
            ha="center", fontsize=8.5, va="top")
    ax.set_xlim(-1.1, 4.0)
    ax.set_ylim(-0.9, 4.2)
    ax.axis("off")
    ax.set_title("Superstructure étagée (Yee & Grossmann 1990, Fig. 2)", fontsize=10)
    _sauver(fig, "006_hen_schema_superstructure.svg")


def ch4_plot_superstructure():
    pinch = PinchAnalysis.Object(FORMATION)
    modele = HenCostModel.yee_grossmann_1990_table1(dTmin=10.0)
    res = pinch.optimal_hen_design(modele)
    exs = [Exchanger("process", r.HS_name, r.CS_name, r.HeatExchanged, r.ExchangeArea, r.HS_Ti, r.HS_To,
                     r.CS_Ti, r.CS_To, int(r._1) + 1) for r in res.df_exchangers.itertuples()]
    mcp = dict(zip(FORMATION.name, FORMATION.mCp))
    fin = dict(zip(FORMATION.name, FORMATION.To))
    for u in res.df_utilities.itertuples():
        if u.type == "chauffeur":
            exs.append(Exchanger("heater", "HU", u.courant, u.duty_kW, 0.0, u.t_in_C, u.t_out_C,
                                 fin[u.courant] - u.duty_kW / mcp[u.courant], fin[u.courant]))
        else:
            exs.append(Exchanger("cooler", u.courant, "CU", u.duty_kW, 0.0,
                                 fin[u.courant] + u.duty_kW / mcp[u.courant], fin[u.courant], u.t_in_C, u.t_out_C))
    fig = HEN.plot_network(exs, hen_case_from_object(pinch, modele), show_area=True,
                           title=f"Superstructure étagée (Yee & Grossmann 1990), exemple de formation : "
                                 f"TAC {res.tac:,.0f} $/an".replace(",", " "))
    _sauver(fig, "006_hen_plot_superstructure.svg")


# --------------------------------------------------------------------------- ch. 5
def ch5_schema_yang():
    fig, ax = plt.subplots(figsize=(10, 3.6))
    boites = [
        (0.0, "Algorithme génétique\n(pymoo)\nindividu = appariements\n(chaud, froid, étage)\n+ utilité extrême", CHAUD),
        (3.4, "NLP de la topologie\n(IPOPT / gekko)\ndébits des branches,\ntempératures, charges,\nutilités placées", FROID),
        (6.8, "TAC de l'individu\nutilités + unités + surface\nbilans contrôlés\n(refus si non fermés)", UTIL),
    ]
    for x, txt, col in boites:
        ax.add_patch(FancyBboxPatch((x, 0.4), 2.6, 2.0, boxstyle="round,pad=0.05", fc="white", ec=col, lw=2))
        ax.text(x + 1.3, 1.4, txt, ha="center", va="center", fontsize=9)
    for x in (2.7, 6.1):
        ax.add_patch(FancyArrowPatch((x, 1.4), (x + 0.65, 1.4), arrowstyle="-|>", mutation_scale=16, color=GRIS))
    ax.add_patch(FancyArrowPatch((8.1, 0.35), (1.3, 0.35), connectionstyle="arc3,rad=-0.25",
                                 arrowstyle="-|>", mutation_scale=16, color=GRIS))
    ax.text(4.7, -0.55, "sélection, croisement, mutation → génération suivante", ha="center", fontsize=9, color=GRIS)
    ax.set_xlim(-0.2, 9.6)
    ax.set_ylim(-0.9, 2.7)
    ax.axis("off")
    ax.set_title("Méthode hybride de Yang et al. (2025) : deux niveaux", fontsize=10)
    _sauver(fig, "006_hen_schema_yang2025.svg")


def ch5_plots():
    cas = HEN.load_case("yang2025_ex2")
    r = HEN.solve_yang2025(cas, 3, topology=[("H2", "C1", 1), ("H1", "C2", 1), ("H1", "C3", 1)],
                           extreme_utility={"H1": "CW"})
    _sauver(HEN.plot_network(r, cas, show_area=True), "006_hen_plot_yang2025_ex2.svg")
    etude = PinchAnalysis.Object(QUATRE)
    modele = HenCostModel.yee_grossmann_1990_table1(dTmin=10.0)
    r4 = etude.hen_design(method="yang2025", model=modele, n_stages=2, topology=TOPO)
    _sauver(HEN.plot_network(r4, hen_case_from_object(etude, modele)), "006_hen_plot_yang2025_quatre_flux.svg")


# --------------------------------------------------------------------------- ch. 6
def ch6_plan():
    """Schéma : vue en plan de l'implantation, lignes en distance de Manhattan."""
    etude = PinchAnalysis.Object(QUATRE)
    modele = HenCostModel.yee_grossmann_1990_table1(dTmin=10.0)
    rl = etude.hen_design(method="layout", model=modele, n_stages=2, topology=TOPO, positions=POS)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    couleurs = {"H1": CHAUD, "H2": CHAUD, "C1": FROID, "C2": FROID, "HU": UTIL, "CU": UTIL}
    lignes = []
    k = 0
    for e in rl.exchangers:
        if e.q_kW < 0.5:
            continue
        k += 1
        a, b = POS[e.hot][:2], POS[e.cold][:2]
        dec = 1.2 * (k - 3)
        ax.plot([a[0], b[0] + dec, b[0] + dec], [a[1] + dec, a[1] + dec, b[1]], color=GRIS,
                lw=1 + e.q_kW / 60, alpha=0.7)
        ax.text(b[0] + dec + 0.8, (a[1] + b[1]) / 2 + dec, str(k), fontsize=9, weight="bold")
        d = abs(a[0] - b[0]) + abs(a[1] - b[1])
        lignes.append(f"{k}  {e.hot} → {e.cold} : {e.q_kW:.0f} kW, {d:.0f} m")
    ax.text(1.02, 0.98, "Lignes (aller simple, Manhattan)\n" + "\n".join(lignes), transform=ax.transAxes,
            va="top", fontsize=8.5, family="monospace")
    for n, (x, y, _) in POS.items():
        ax.add_patch(Rectangle((x - 3, y - 2.5), 6, 5, color=couleurs[n]))
        ax.text(x, y, n, ha="center", va="center", color="white", weight="bold")
    ax.set_aspect("equal")
    ax.set_xlim(-28, 90)
    ax.set_ylim(-8, 38)
    ax.set_xlabel("x [m]")
    ax.set_ylabel("y [m]")
    ax.set_title(f"Implantation : TAC {rl.tac:,.0f} + lignes {rl.layout_annual:,.0f} = "
                 f"{rl.tac_with_layout:,.0f} $/an".replace(",", " "), fontsize=10)
    ax.grid(alpha=0.3)
    _sauver(fig, "006_hen_schema_implantation.svg")


def ch6_rathjens():
    r = HEN.published_network_tac("rathjens2019_10sp1")
    _sauver(HEN.plot_network(r), "006_hen_plot_rathjens2019.svg")


def ch6_avant_apres():
    """Point de base de l'article (Ex1, λ = 1, 200 $/m, physics="esm", graine 1) : optimum
    aveugle et optimum avec implantation, tracés par plot_hen (plusieurs minutes)."""
    cas = HEN.load_case("yang2025_ex1")
    plan = HEN.synthetic_layout(cas, 1.0, pipe_cost_per_m=200.0, physics="esm", insulation_thickness=0.04)
    aveugle = HEN.solve_yang2025(cas, n_stages=8, pop_size=10, max_gen=4, seed=1)
    avec = HEN.solve_layout_aware(cas, plan, n_stages=8, pop_size=10, max_gen=4, seed=1)
    lay_aveugle = HEN.network_layout_cost(aveugle.exchangers, plan).total_annual
    etude = PinchAnalysis.Object(HEN.case_to_dataframe(cas))
    t_a = aveugle.tac + lay_aveugle
    t_b = avec.tac_with_layout
    print("aveugle", round(aveugle.tac), round(lay_aveugle), round(t_a), aveugle.n_units)
    print("avec", round(avec.tac), round(avec.layout_annual), round(t_b), avec.n_units,
          f"gain {100 * (1 - t_b / t_a):.2f} %")
    _sauver(etude.plot_hen(aveugle, title=(
        f"Optimum aveugle (Yang 2025) : TAC {aveugle.tac:,.0f} + lignes {lay_aveugle:,.0f} = "
        f"{t_a:,.0f} $/an, {aveugle.n_units} unités").replace(",", " ")),
        "006_hen_plot_implantation_aveugle.svg")
    _sauver(etude.plot_hen(avec, title=(
        f"Optimum avec implantation : TAC {avec.tac:,.0f} + lignes {avec.layout_annual:,.0f} = "
        f"{t_b:,.0f} $/an, {avec.n_units} unités").replace(",", " ")),
        "006_hen_plot_implantation_avec.svg")



def annexe_publies():
    """Annexe A : réseaux publiés rejoués par solve_published (topologie de la figure,
    départ d'IPOPT aux charges publiées), tracés par plot_hen."""
    for nom, fichier in (("yee_grossmann1990_ex1", "006_hen_plot_publie_yee1990.svg"),
                         ("huang2012_ex1", "006_hen_plot_publie_huang2012_ex1.svg")):
        cas = HEN.load_case(nom)
        r = HEN.solve_published(cas)
        print(nom, r.status, round(r.tac_exact), r.n_units)
        etude = PinchAnalysis.Object(HEN.case_to_dataframe(cas))
        _sauver(etude.plot_hen(r, title=(
            f"{nom} : réseau publié rejoué, TAC exact {r.tac_exact:,.0f} $/an, {r.n_units} unités").replace(",", " ")),
            fichier)

if __name__ == "__main__":
    TOUTES = (ch1_intervalles, ch2_regles, ch3_transbordement, ch3_cascade, ch4_schema_superstructure,
              ch4_plot_superstructure, ch5_schema_yang, ch5_plots, ch6_plan, ch6_rathjens, ch6_avant_apres, annexe_publies)
    choix = sys.argv[1:]
    for f in TOUTES:
        if not choix or f.__name__ in choix:
            f()
