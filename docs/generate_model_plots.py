"""Generate documentation figures by executing EnergySystemModels plot methods.

Use this script for plots that already exist in the library API. It deliberately
calls the real methods, for example ``ch.plot()``, then saves the Matplotlib
figure for Sphinx/ReadTheDocs.
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parent.parent / "EnergySystemModels"
IMAGES = ROOT / "source" / "images"

if str(REPO_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "src"))


def generate_chiller_plots() -> None:
    from ThermodynamicCycles.Chiller import Object as Chiller

    ch = Chiller(
        fluid="R134a",
        evap_params={"Ti_degC": 5, "surchauff": 5, "F": 1.0},
        comp_params={"Tcond_degC": 40, "eta_is": 0.75, "Tdischarge_target": 90},
        cond_params={"subcooling": 3},
    )
    ch.calculate_cycle()

    plt.close("all")
    ch.plot()
    plt.gcf().savefig(IMAGES / "002_chiller_plot_ts.svg", format="svg", bbox_inches="tight")
    plt.close("all")

    Chiller.parametric_study(
        fluid="R134a",
        T_source_range=[0, 5, 10],
        T_cible_range=[35, 40, 45, 50],
        superheat=5,
        subcool=3,
        eta_is=0.78,
        save_fig=str(IMAGES / "002_chiller_plot_parametric.svg"),
    )
    plt.close("all")


def _save_current_figure(path: Path) -> None:
    plt.gcf().savefig(path, format="svg", bbox_inches="tight")
    plt.close("all")


def _turpe_calculator(contrat_kwargs: dict, tarif_kwargs: dict, facture_kwargs: dict):
    from Facture.TURPE import TurpeCalculator, input_Contrat, input_Facture, input_Tarif

    contrat = input_Contrat(**contrat_kwargs)
    tarif = input_Tarif(**tarif_kwargs)
    facture = input_Facture(**facture_kwargs)
    calc = TurpeCalculator(contrat, tarif, facture)
    calc.calculate_turpe()
    return calc


def generate_turpe_plots() -> None:
    examples = {
        "010_turpe_bt_m36_cu4": (
            {
                "domaine_tension": "BT < 36 kVA",
                "PS_pointe": 12,
                "PS_HPH": 12,
                "PS_HCH": 12,
                "PS_HPB": 12,
                "PS_HCB": 12,
                "version_utilisation": "CU4",
                "pourcentage_ENR": 0,
            },
            {
                "c_euro_kWh_pointe": 0.18,
                "c_euro_kWh_HPH": 0.17,
                "c_euro_kWh_HCH": 0.14,
                "c_euro_kWh_HPB": 0.16,
                "c_euro_kWh_HCB": 0.13,
                "c_euro_kwh_CSPE_TICFE": 0.03370,
            },
            {
                "start": "2025-02-01",
                "end": "2025-02-28",
                "kWh_pointe": 0,
                "kWh_HPH": 570,
                "kWh_HCH": 380,
                "kWh_HPB": 0,
                "kWh_HCB": 0,
            },
        ),
        "010_turpe_bt_p36_cu": (
            {
                "domaine_tension": "BT > 36 kVA",
                "PS_pointe": 0,
                "PS_HPH": 80,
                "PS_HCH": 80,
                "PS_HPB": 80,
                "PS_HCB": 80,
                "version_utilisation": "CU",
                "pourcentage_ENR": 0,
            },
            {
                "c_euro_kWh_HPH": 0.15,
                "c_euro_kWh_HCH": 0.13,
                "c_euro_kWh_HPB": 0.14,
                "c_euro_kWh_HCB": 0.12,
                "c_euro_kwh_CSPE_TICFE": 0.02050,
            },
            {
                "start": "2025-01-01",
                "end": "2025-01-31",
                "kWh_HPH": 8500,
                "kWh_HCH": 6200,
                "kWh_HPB": 0,
                "kWh_HCB": 0,
            },
        ),
        "010_turpe_hta_cu_pf": (
            {
                "domaine_tension": "HTA",
                "PS_pointe": 500,
                "PS_HPH": 500,
                "PS_HCH": 500,
                "PS_HPB": 500,
                "PS_HCB": 500,
                "version_utilisation": "CU_pf",
                "pourcentage_ENR": 100,
            },
            {
                "c_euro_kWh_pointe": 0.13,
                "c_euro_kWh_HPH": 0.12,
                "c_euro_kWh_HCH": 0.10,
                "c_euro_kWh_HPB": 0.11,
                "c_euro_kWh_HCB": 0.09,
                "c_euro_kWh_certif_capacite_pointe": 0.001,
                "c_euro_kWh_certif_capacite_HPH": 0.001,
                "c_euro_kWh_certif_capacite_HCH": 0.001,
                "c_euro_kWh_certif_capacite_HPB": 0.001,
                "c_euro_kWh_certif_capacite_HCB": 0.001,
                "c_euro_kWh_ENR": 0.01,
                "c_euro_kWh_ARENH": 0.042,
                "c_euro_kwh_CSPE_TICFE": 0.02250,
            },
            {
                "start": "2025-02-01",
                "end": "2025-02-28",
                "kWh_pointe": 30000,
                "kWh_HPH": 60000,
                "kWh_HCH": 50000,
                "kWh_HPB": 60000,
                "kWh_HCB": 50000,
            },
        ),
        "010_turpe_hta_cu_pm": (
            {
                "domaine_tension": "HTA",
                "PS_pointe": 300,
                "PS_HPH": 300,
                "PS_HCH": 300,
                "PS_HPB": 300,
                "PS_HCB": 300,
                "version_utilisation": "CU_pm",
                "pourcentage_ENR": 0,
            },
            {
                "c_euro_kWh_pointe": 0.13,
                "c_euro_kWh_HPH": 0.12,
                "c_euro_kWh_HCH": 0.10,
                "c_euro_kWh_HPB": 0.11,
                "c_euro_kWh_HCB": 0.09,
                "c_euro_kwh_CSPE_TICFE": 0.02250,
            },
            {
                "start": "2025-03-01",
                "end": "2025-03-31",
                "kWh_pointe": 15000,
                "kWh_HPH": 40000,
                "kWh_HCH": 30000,
                "kWh_HPB": 35000,
                "kWh_HCB": 25000,
            },
        ),
        "010_turpe_hta_lu_pf": (
            {
                "domaine_tension": "HTA",
                "PS_pointe": 500,
                "PS_HPH": 500,
                "PS_HCH": 500,
                "PS_HPB": 500,
                "PS_HCB": 500,
                "version_utilisation": "LU_pf",
                "pourcentage_ENR": 0,
            },
            {
                "c_euro_kWh_pointe": 0.13,
                "c_euro_kWh_HPB": 0.11,
                "c_euro_kWh_HCB": 0.09,
                "c_euro_kWh_HPH": 0.12,
                "c_euro_kWh_HCH": 0.10,
                "c_euro_kwh_CSPE_TICFE": 0.02250,
                "c_euro_kWh_certif_capacite_pointe": 0.001,
                "c_euro_kWh_certif_capacite_HPH": 0.001,
                "c_euro_kWh_certif_capacite_HCH": 0.001,
                "c_euro_kWh_certif_capacite_HPB": 0.001,
                "c_euro_kWh_certif_capacite_HCB": 0.001,
                "c_euro_kWh_ENR": 0.01,
                "c_euro_kWh_ARENH": 0.042,
            },
            {
                "start": "2025-02-01",
                "end": "2025-02-28",
                "heures_depassement": 0,
                "depassement_PS_HPB": 10,
                "kWh_pointe": 0,
                "kWh_HPH": 10,
                "kWh_HCH": 10,
                "kWh_HPB": 10,
                "kWh_HCB": 10,
            },
        ),
        "010_turpe_hta_lu_pm": (
            {
                "domaine_tension": "HTA",
                "PS_pointe": 500,
                "PS_HPH": 500,
                "PS_HCH": 500,
                "PS_HPB": 500,
                "PS_HCB": 500,
                "version_utilisation": "LU_pm",
                "pourcentage_ENR": 0,
            },
            {
                "c_euro_kWh_pointe": 0.13,
                "c_euro_kWh_HPH": 0.12,
                "c_euro_kWh_HCH": 0.10,
                "c_euro_kWh_HPB": 0.11,
                "c_euro_kWh_HCB": 0.09,
                "c_euro_kWh_ARENH": 0.042,
                "c_euro_kwh_CSPE_TICFE": 0.02250,
            },
            {
                "start": "2025-02-01",
                "end": "2025-02-28",
                "kWh_pointe": 40000,
                "kWh_HPH": 80000,
                "kWh_HCH": 70000,
                "kWh_HPB": 85000,
                "kWh_HCB": 75000,
            },
        ),
    }

    for name, (contrat, tarif, facture) in examples.items():
        calc = _turpe_calculator(contrat, tarif, facture)

        plt.close("all")
        calc.plot()
        _save_current_figure(IMAGES / f"{name}_plot.svg")

        plt.close("all")
        calc.plot_detail()
        _save_current_figure(IMAGES / f"{name}_plot_detail.svg")


def generate_hydraulic_singularity_plots() -> None:
    """Courbes de réseau des singularités de ``coudes_tes_singularites.rst``.

    Chaque modèle est monté avec les entrées de son schéma d'assemblage
    (``assemblage_*.svg``). La figure est rendue par le chemin même de l'IHM
    PyqtSimulator (``esm_node_helpers.py``) : ``compute_network_curve(model,
    **model.network_plot_kwargs())`` puis ``render_network_figure``. La méthode
    ``Plot()`` des modèles n'est pas employée : pour 10 modèles hydrauliques elle
    lève ``TypeError`` (``BUGS_LIB.md``, 2026-09-28).
    """
    from ThermodynamicCycles.Hydraulic.network_plot import (compute_network_curve,
                                                            render_network_figure)
    import math

    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic import (ConvergingTee, CurvedBend, DivergingTee,
                                               EdgedBend, SuddenContraction, SuddenExpansion)
    from ThermodynamicCycles.Source import Source

    def source(F, Ti_degC=15):
        s = Source.Object()
        s.fluid = "water"
        s.Pi_bar = 3.0
        s.Ti_degC = Ti_degC
        s.F = F
        s.calculate()
        return s

    def enregistrer(modele, nom):
        plt.close("all")
        fig = render_network_figure(compute_network_curve(modele, **modele.network_plot_kwargs()))
        fig.savefig(IMAGES / nom, format="svg", bbox_inches="tight")
        plt.close("all")

    coude = CurvedBend.Object()
    Fluid_connect(coude.Inlet, source(2.0, Ti_degC=60).Outlet)
    coude.d_hyd = 0.05
    coude.R_0 = 1.5 * coude.d_hyd
    coude.delta = math.radians(90)
    coude.K = 0.045e-3
    coude.calculate()
    enregistrer(coude, "004_curvedbend_courbe_reseau.svg")

    for module, nom in ((EdgedBend, "004_edgedbend_courbe_reseau.svg"),
                        (SuddenContraction, "004_suddencontraction_courbe_reseau.svg"),
                        (SuddenExpansion, "004_suddenexpansion_courbe_reseau.svg")):
        m = module.Object()
        Fluid_connect(m.Inlet, source(1.0).Outlet)
        m.calculate()
        enregistrer(m, nom)

    te = ConvergingTee.Object()
    Fluid_connect(te.Inlet_St, source(1.0).Outlet)
    Fluid_connect(te.Inlet_S, source(0.5).Outlet)
    te.calculate()
    enregistrer(te, "004_convergingtee_courbe_reseau.svg")

    te = DivergingTee.Object()
    Fluid_connect(te.Inlet, source(1.5).Outlet)
    te.Outlet_S.F = 0.5
    te.calculate()
    enregistrer(te, "004_divergingtee_courbe_reseau.svg")


def generate_general_valve_plot() -> None:
    """Courbe de la vanne générique, par sa propre méthode ``Plot()``.

    Même montage que l'exemple minimal de ``004-hydraulic/vanne_generique.rst``.
    """
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic import GeneralValve
    from ThermodynamicCycles.Source import Source

    s = Source.Object()
    s.fluid = "water"
    s.Pi_bar = 10.0
    s.Ti_degC = 20
    s.F = 0.5
    s.calculate()
    v = GeneralValve.Object()
    Fluid_connect(v.Inlet, s.Outlet)
    v.Kvs = 4.0
    v.ouverture = 1.0
    v.D_mm = 25
    v.calculate()
    plt.close("all")
    fig = v.Plot()
    fig.savefig(IMAGES / "004_generalvalve_courbe.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_fuel_oil_boiler_plot() -> None:
    """Bilan PCS de la chaudière fioul, par sa propre méthode ``plot()``.

    Même cas que l'exemple nominal de ``002-thermodynamic_cycles/chaudiere_fioul.rst``
    (cas fourni avec le classeur, 69 MW, tubes d'eau).
    """
    from ThermodynamicCycles.Combustion.FuelOil_Boiler_Efficiency_EN1295X import (
        FuelOil_Boiler_Efficiency,
    )

    b = FuelOil_Boiler_Efficiency(
        fuel_composition={"C": 0.8571, "H": 0.1387, "O": 0.0010, "N": 0.0009, "S": 0.0023},
        fuel_LHV_kWh_kg=11.818, fuel_flow_l_h=6800, fuel_density_kg_l=0.81774,
        fuel_temperature_C=140, fuel_cp_kJ_kgK=2.0,
        flue_gas_temperature_C=140, O2_measured=0.03, CO_ppm=40,
        ambient_temperature_C=27, ambient_RH=0.35, air_temperature_C=60,
        boiler_type="water_tube", design_useful_heat_kW=69000,
    )
    b.calculate()
    plt.close("all")
    fig, _ = b.plot(basis="PCS", show=False)
    fig.savefig(IMAGES / "002_chaudiere_fioul_bilan.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_solid_fuel_boiler_plot() -> None:
    """Bilan PCS de la chaudière biomasse, par sa propre méthode ``plot()``.

    Même cas que l'exemple nominal de ``002-thermodynamic_cycles/chaudiere_biomasse.rst``
    (cas fourni avec le classeur, 100 MW, plaquette à 30 % d'humidité).
    """
    from ThermodynamicCycles.Combustion.SolidFuel_Boiler_Efficiency_EN1295X import (
        SolidFuel_Boiler_Efficiency,
    )

    b = SolidFuel_Boiler_Efficiency(
        fuel_composition_dry={"C": 0.461985, "H": 0.06175, "O": 0.4184275, "N": 0.00665,
                              "S": 0.00076, "Cl": 0.00038, "F": 0.0000475, "ash": 0.05},
        fuel_moisture=0.30, fuel_LHV_ar_kJ_kg=12000,
        fuel_temperature_C=25, fuel_cp_daf_kJ_kgK=1.03,
        flue_gas_temperature_C=40, O2_measured=0.03415, O2_basis="dry", CO_mg_Nm3_dry=100,
        ambient_temperature_C=25, ambient_RH=0.6,
        air_streams=[(0.40, 70), (0.5615, 70), (0.0385, 70)],
        ash_split={"bottom": 0.15, "under_exchanger": 0.10, "fly": 0.75},
        ash_unburned={"bottom": 0.01, "under_exchanger": 0.06, "fly": 0.06},
        ash_temperature_C={"bottom": 830, "under_exchanger": 200},
        radiation_constant="water_tube_brown_coal_fluidized_bed",
        design_useful_heat_kW=100000, useful_heat_kW=87362.88, blowdown_heat_kW=433.73,
    )
    b.calculate()
    plt.close("all")
    fig, _ = b.plot(basis="PCS", show=False)
    fig.savefig(IMAGES / "002_chaudiere_biomasse_bilan.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_balancing_plot() -> None:
    """Page 004-hydraulic/equilibrage_reseau : le réseau est celui du premier
    bloc de la page, exécuté tel quel (une seule définition)."""
    import re
    import textwrap

    from ThermodynamicCycles.Hydraulic.TAValveOptim import TAValveOptim

    page = (ROOT / "source" / "004-hydraulic" / "equilibrage_reseau.rst").read_text(encoding="utf-8")
    bloc = re.search(r"\.\. code-block:: python\n\n((?:   .*\n|\n)+)", page).group(1)
    ns: dict = {}
    exec(textwrap.dedent(bloc), ns)
    reseau = ns["reseau"]

    net, cibles, _, _ = reseau()
    seules = TAValveOptim(net, cibles).optimize()
    net2, cibles2, principale, _ = reseau(vanne_principale=True)
    avec = TAValveOptim(net2, cibles2, partner=principale).optimize()
    net3, cibles3, _, pompe = reseau()
    variable = TAValveOptim(net3, cibles3, speed_pumps=[pompe], speed_range=(0.4, 1.0)).optimize()

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.8))
    noms = list(seules["valves"])
    for k, (cle, libelle, couleur) in enumerate((
            ("current_flow", "vannes ouvertes", "#c9a26b"), ("flow", "vannes réglées", "#2a6f97"))):
        y = [seules["valves"][n][cle] / net.rho * 3600 for n in noms]
        g.bar([i + 0.36 * k - 0.18 for i in range(len(noms))], y, 0.34, label=libelle, color=couleur)
    for i, n in enumerate(noms):
        q = seules["valves"][n]["target"] / net.rho * 3600
        g.plot([i - 0.4, i + 0.4], [q, q], color="black", lw=1.8, label="débit visé" if i == 0 else None)
    g.set_xticks(range(len(noms)), noms)
    g.set_ylabel("Débit (m³/h)")
    g.set_ylim(0, 9.5)
    g.legend(frameon=False, ncol=3, fontsize=8, loc="upper center")
    watts = [r["energy"]["recommended"]["pump_shaft_W"] for r in (seules, avec, variable)]
    barres = d.bar(["vannes\nseules", "vanne\nprincipale", "vitesse\nvariable"], watts, 0.55, color="#2a6f97")
    d.bar_label(barres, fmt="%.0f W", padding=2)
    d.set_ylim(0, 760)
    d.set_ylabel("Puissance à l'arbre de la pompe (W)")
    for ax in (g, d):
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "004_equilibrage_reseau.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_multi_effect_evaporator_plot() -> None:
    """Page 002-thermodynamic_cycles/dessalement_evaporation : le cas du premier
    exemple (1 kg/s, 12 -> 60 %), calculé par ``MultiEffectEvaporator`` pour 1 à
    6 effets ; vapeur vive et ESC lus sur l'objet."""
    from ThermodynamicCycles.MultiEffectEvaporator import MultiEffectEvaporator

    effets = list(range(1, 7))
    vapeur, esc = [], []
    for n in effets:
        evap = MultiEffectEvaporator.Object()
        evap.mdot_feed, evap.x_in, evap.x_out, evap.n_effects = 1.0, 0.12, 0.60, n
        evap.calculate()
        vapeur.append(evap.mdot_steam)
        esc.append(evap.ESC_kWh_per_t)

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    barres = g.bar(effets, vapeur, 0.6, color="#2a6f97")
    g.bar_label(barres, fmt="%.2f", padding=2, fontsize=8)
    g.set_xlabel("Nombre d'effets")
    g.set_ylabel("Vapeur vive (kg/s)")
    g.set_title("0,8 kg/s d'eau évaporée", fontsize=9)
    d.plot(effets, esc, marker="o", color="#c9a26b")
    for n, e in zip(effets, esc):
        d.annotate(f"{e:.0f}", (n, e), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8)
    d.set_xlabel("Nombre d'effets")
    d.set_ylabel("ESC (kWh/t d'eau évaporée)")
    d.set_ylim(0, max(esc) * 1.18)
    for ax in (g, d):
        ax.set_xticks(effets)
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_evaporateur_multi_effets.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_mvr_plot() -> None:
    """Page 002-thermodynamic_cycles/dessalement_evaporation, section MVR : le cas
    de l'exemple (eau, 1 bar, eta_is 0,75) pour un relevement de 2 a 30 K ;
    energie specifique et surchauffe au refoulement lues sur l'objet ``MVR``."""
    from ThermodynamicCycles.MVR import MVR

    releves = list(range(2, 31, 2))
    w_spec, surchauffe = [], []
    for dt in releves:
        mvr = MVR.Object()
        mvr.mdot_vapor, mvr.P_evap_bar, mvr.dT_lift_degC, mvr.eta_is = 0.5, 1.0, dt, 0.75
        mvr.calculate()
        w_spec.append(mvr.W_specific_kWh_per_t)
        surchauffe.append(mvr.Overheat_discharge_K)

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(releves, w_spec, marker="o", color="#2a6f97")
    g.set_xlabel("Relèvement de saturation dT_lift (K)")
    g.set_ylabel("Électricité (kWh/t de vapeur)")
    d.plot(releves, surchauffe, marker="o", color="#c9a26b")
    d.set_xlabel("Relèvement de saturation dT_lift (K)")
    d.set_ylabel("Surchauffe au refoulement (K)")
    for ax in (g, d):
        ax.set_ylim(bottom=0)
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_mvr_releve.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_reverse_osmosis_plot() -> None:
    """Page 002-thermodynamic_cycles/dessalement_evaporation, section « Choisir
    le taux de conversion » : meme montage que le bloc de la page (eau de mer
    35 g/L, 1 kg/s de permeat, 65 bar, pompe 85 %, turbine supposee 80 %), pour
    une conversion de 10 a 60 % ; consommation lue sur ``ReverseOsmosis``,
    saumure par bilan de sel et ``osmotic_pressure``."""
    from ThermodynamicCycles.ReverseOsmosis import ReverseOsmosis

    conversions = [c / 100 for c in range(10, 61, 5)]
    seule, turbine, pi_saumure = [], [], []
    for c in conversions:
        ro = ReverseOsmosis.Object()
        ro.mdot_permeate, ro.recovery, ro.dP_bar, ro.eta_pump = 1.0, c, 65.0, 0.85
        ro.calculate()
        s = (ro.salinity_feed_g_L - c * ro.salinity_permeate_g_L) / (1 - c)
        pi_saumure.append(ReverseOsmosis.osmotic_pressure(s, ro.T_degC, ro.i_vant_hoff) / 1e5)
        recup_kW = 0.80 * ro.dP_bar * 1e5 * ro.mdot_brine / ro.rho / 1000
        seule.append(ro.W_specific_kWh_per_m3)
        turbine.append((ro.W_comp_kW - recup_kW) / 3.6)

    x = [100 * c for c in conversions]
    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(x, seule, marker="o", color="#2a6f97", label="sans récupération")
    g.plot(x, turbine, marker="s", color="#c9a26b", label="turbine sur la saumure (80 %)")
    g.set_xlabel("Taux de conversion (%)")
    g.set_ylabel("Électricité (kWh/m³ d'eau douce)")
    g.set_ylim(bottom=0)
    g.legend(frameon=False, fontsize=8)
    d.plot(x, pi_saumure, marker="o", color="#2a6f97", label="pression osmotique de la saumure")
    d.axhline(65.0, color="#b03a2e", lw=1.4, ls="--", label="pression de la pompe (65 bar)")
    d.set_xlabel("Taux de conversion (%)")
    d.set_ylabel("Pression (bar)")
    d.set_ylim(bottom=0)
    d.legend(frameon=False, fontsize=8, loc="upper left")
    for ax in (g, d):
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_osmose_conversion.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_msf_plot() -> None:
    """Page 002-thermodynamic_cycles/dessalement_evaporation, section MSF : le
    cas de l'exemple (1 kg/s de distillat, 90 -> 40 degC), vapeur vive selon le
    nombre d'etages et saumure recirculee selon la temperature de tete, lues sur
    l'objet ``MSF``."""
    from ThermodynamicCycles.MSF import MSF

    etages = [1, 2, 3, 4, 6, 8, 12, 16, 20, 24]
    vapeur = []
    for n in etages:
        msf = MSF.Object()
        msf.n_stages = n
        msf.calculate()
        vapeur.append(msf.mdot_steam)
    tetes = [70, 75, 80, 85, 90, 95, 100, 105, 110]
    recycle = []
    for tt in tetes:
        msf = MSF.Object()
        msf.T_top_degC = tt
        msf.calculate()
        recycle.append(msf.mdot_brine_recycle)

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(etages, vapeur, marker="o", color="#2a6f97")
    g.set_xlabel("Nombre d'étages")
    g.set_ylabel("Vapeur vive (kg/s pour 1 kg/s d'eau douce)")
    d.plot(tetes, recycle, marker="o", color="#c9a26b")
    d.set_xlabel("Température de tête T_top (°C), bas à 40 °C")
    d.set_ylabel("Saumure recirculée (kg/s)")
    for ax in (g, d):
        ax.set_ylim(bottom=0)
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_msf_etages_tete.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_spray_dryer_plot() -> None:
    """Page 002-thermodynamic_cycles/dessalement_evaporation, section SprayDryer :
    le lait de l'exemple (121,1 g/s, 39,42 -> 94,2 %, air a 160 degC), debit d'air
    sec de 1,45 a 4 kg/s ; temperature, humidite relative et consommation
    specifique lues sur l'objet ``SprayDryer``. Sous 1,443 kg/s l'air sortirait
    sursature : le modele refuse (erreur CoolProp)."""
    from ThermodynamicCycles.SprayDryer import SprayDryer

    debits = [1.45, 1.5, 1.6, 1.75, 2.0, 2.25, 2.471, 2.75, 3.0, 3.5, 4.0]
    t_out, hr, conso = [], [], []
    for a in debits:
        dryer = SprayDryer.Object()
        dryer.mdot_product_in, dryer.x_in, dryer.x_out = 0.1211, 0.3942, 0.942
        dryer.T_product_in_degC, dryer.mdot_dry_air = 25.0, a
        dryer.w_in, dryer.T_air_in_degC = 0.008, 160.0
        dryer.calculate()
        t_out.append(dryer.T_air_out_degC)
        hr.append(dryer.RH_out_pct)
        conso.append(dryer.specific_consumption_kJ_kg)

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(debits, t_out, marker="o", color="#2a6f97", label="température de sortie (°C)")
    g.plot(debits, hr, marker="s", color="#c9a26b", label="humidité relative de sortie (%)")
    for ax in (g, d):
        ax.axvspan(1.0, 1.443, color="#b03a2e", alpha=0.12)
        ax.set_xlim(1.0, 4.1)
        ax.set_xlabel("Débit d'air sec (kg/s)")
        ax.spines[["top", "right"]].set_visible(False)
    g.text(1.04, 105, "air sursaturé :\nrefus", fontsize=8, color="#b03a2e")
    g.set_ylim(0, 125)
    g.legend(frameon=False, fontsize=8, loc="center right")
    d.plot(debits, conso, marker="o", color="#2a6f97")
    d.set_ylabel("Conso. spécifique (kJ/kg évaporé)")
    fig.tight_layout()
    fig.savefig(IMAGES / "002_sechoir_debit_air.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_electrolyzer_plot() -> None:
    """Page 002-thermodynamic_cycles/hydrogene_piles, section Electrolyzer :
    1 MW electrique, rendement faradique 0,98, tension de cellule de 1,5 a 2,2 V ;
    energie specifique et chaleur fatale lues sur l'objet ``Electrolyzer``."""
    from ThermodynamicCycles.Electrolyzer import Electrolyzer

    tensions = [1.5, 1.6, 1.7, 1.8, 1.85, 1.9, 2.0, 2.1, 2.2]
    kwh, chaleur = [], []
    for v in tensions:
        ez = Electrolyzer.Object()
        ez.P_el_W, ez.V_cell, ez.eta_faraday = 1.0e6, v, 0.98
        ez.calculate()
        kwh.append(ez.spec_energy_kWh_per_kg)
        chaleur.append(ez.Q_waste / 1000)

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(tensions, kwh, marker="o", color="#2a6f97")
    g.set_ylabel("Énergie spécifique (kWh/kg H2)")
    d.plot(tensions, chaleur, marker="o", color="#c9a26b")
    d.set_ylabel("Chaleur fatale (kW pour 1 MW)")
    for ax in (g, d):
        ax.axvline(1.85, color="#888888", linestyle="--", linewidth=1)
        ax.set_xlabel("Tension de cellule (V)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_electrolyseur_tension.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_fuel_cell_plot() -> None:
    """Page 002-thermodynamic_cycles/hydrogene_piles, section FuelCell :
    500 kW electriques vises, tension de cellule de 0,55 a 0,85 V ; debit
    d'hydrogene et chaleur de cogeneration lus sur l'objet ``FuelCell``."""
    from ThermodynamicCycles.FuelCell import FuelCell

    tensions = [0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85]
    h2, chaleur = [], []
    for v in tensions:
        fc = FuelCell.Object()
        fc.P_el_target_W, fc.V_cell = 500e3, v
        fc.calculate()
        h2.append(fc.mdot_H2 * 3600)
        chaleur.append(fc.Q_waste / 1000)

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(tensions, h2, marker="o", color="#2a6f97")
    g.set_ylabel("Hydrogène consommé (kg/h)")
    d.plot(tensions, chaleur, marker="o", color="#c9a26b")
    d.set_ylabel("Chaleur de cogénération (kW)")
    for ax in (g, d):
        ax.axvspan(0.6, 0.7, color="#888888", alpha=0.12)
        ax.set_xlabel("Tension de cellule (V)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_pile_tension.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_reformer_plot() -> None:
    """Page 002-thermodynamic_cycles/hydrogene_piles, section Reformer : 1 mol/s de
    methane, 3 de vapeur, 600 a 1 000 degC a 1 et 20 bar. Conversion a l'equilibre
    par ``GibbsReactor``, puis H2 par CH4 lu sur ``Reformer`` (shift exact), comme
    dans la variante de la page."""
    from ThermodynamicCycles.GibbsReactor import GibbsReactor
    from ThermodynamicCycles.Reformer import Reformer

    especes = ["CH4", "H2O", "CO", "H2", "CO2"]
    temperatures = list(range(600, 1001, 50))
    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    for bar, couleur in ((1, "#2a6f97"), (20, "#c9a26b")):
        conv, h2 = [], []
        for T in temperatures:
            eq = GibbsReactor.Object(species=especes)
            eq.Inlet.set_composition({"CH4": 1.0, "H2O": 3.0}, basis="mole", P=bar * 1e5, F=1.0)
            eq.mode, eq.T_out_K = "TP", T + 273.15
            eq.calculate()
            y = eq.composition_out
            X = (y["CO"] + y["CO2"]) / (y["CH4"] + y["CO"] + y["CO2"])
            rf = Reformer.Object()
            rf.n_CH4_in, rf.steam_carbon_ratio, rf.T_reactor_degC = 1.0, 3.0, T
            rf.X_reform, rf.use_wgs_equilibrium = X, True
            rf.wgs_method, rf.wgs_Kp_method = "exact", "cantera"
            rf.calculate()
            conv.append(100 * X)
            h2.append(rf.H2_yield)
        g.plot(temperatures, conv, marker="o", color=couleur, label=f"{bar} bar")
        d.plot(temperatures, h2, marker="o", color=couleur, label=f"{bar} bar")
    g.set_ylabel("Méthane reformé (%)")
    d.set_ylabel("H2 produit (mol par mol CH4)")
    for ax in (g, d):
        ax.set_xlabel("Température du réacteur (°C)")
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_reformeur_equilibre.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_gasifier_plot() -> None:
    """Page 002-thermodynamic_cycles/hydrogene_piles, section Gasifier : cellulose
    a 50 % d'humidite, 900 degC, facteur d'air de 0,2 a 0,5 ; efficacite gaz
    froid, PCI du gaz sec et composition lus sur l'objet ``Gasifier``."""
    from ThermodynamicCycles.Gasifier import Gasifier

    facteurs = [0.2, 0.25, 0.3, 0.33, 0.35, 0.4, 0.45, 0.5]
    rendement, pci, comp = [], [], {e: [] for e in ("H2", "CO", "CO2", "N2")}
    for er in facteurs:
        gz = Gasifier.Object()
        gz.moisture, gz.equivalence_ratio = 0.5, er
        gz.calculate()
        rendement.append(100 * gz.cold_gas_efficiency)
        pci.append(gz.LHV_syngas_dry_MJNm3)
        for e in comp:
            comp[e].append(gz.syngas_vol_dry[e])

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(facteurs, rendement, marker="o", color="#2a6f97", label="efficacité gaz froid (%)")
    g.plot(facteurs, [10 * x for x in pci], marker="s", color="#c9a26b",
           label="PCI du gaz sec (MJ/Nm³) × 10")
    g.legend(frameon=False, fontsize=8)
    couleurs = {"H2": "#2a6f97", "CO": "#c9a26b", "CO2": "#7a7a7a", "N2": "#b03a2e"}
    for e, valeurs in comp.items():
        d.plot(facteurs, valeurs, marker="o", color=couleurs[e], label=e)
    d.set_ylabel("Gaz sec (% vol)")
    d.legend(frameon=False, fontsize=8)
    for ax in (g, d):
        ax.axvline(0.33, color="#888888", linestyle="--", linewidth=1)
        ax.set_xlabel("Facteur d'air λ")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_gazeifieur_facteur_air.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_nodal_split_plot() -> None:
    """Page 004-hydraulic/resolution_circuit, variante du solveur nodal : deux
    departs (8 et 25 kPa a 1,5 m3/h) sur un collecteur de 3 m3/h ; debits et
    pression du collecteur lus sur ``HydraulicNetwork.solve()`` selon le Kv de
    la vanne d'equilibrage du depart proche (20 a 2)."""
    from ThermodynamicCycles.Hydraulic.network import HydraulicNetwork, KvElement

    q_total = 3.0 / 3.6
    kvs = [20, 15, 10, 8, 6, 5, 4.5, 4, 3.64, 3.3, 3, 2.5, 2]
    proche, eloigne, dp = [], [], []
    for kv in kvs:
        net = HydraulicNetwork(fluid="water", T_K=293.15)
        net.add_node("depart", demand=-q_total)
        net.add_node("retour", fixed_pressure=3.0e5)
        net.add_branch("proche", "depart", "retour",
                       [KvElement(1.5 / 0.08 ** 0.5), KvElement(kv)])
        net.add_branch("eloigne", "depart", "retour", [KvElement(1.5 / 0.25 ** 0.5)])
        r = net.solve()
        proche.append(r.flows["proche"] * 3.6)
        eloigne.append(r.flows["eloigne"] * 3.6)
        dp.append(r.branch_dp["eloigne"] / 1000)

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(kvs, proche, marker="o", color="#2a6f97", label="départ proche")
    g.plot(kvs, eloigne, marker="s", color="#c9a26b", label="départ éloigné")
    g.axhline(1.5, color="#888888", linewidth=1)
    g.set_ylabel("Débit (m³/h)")
    g.legend(frameon=False, fontsize=8)
    d.plot(kvs, dp, marker="o", color="#2a6f97")
    d.set_ylabel("Pression du collecteur (kPa)")
    for ax in (g, d):
        ax.axvline(3.64, color="#888888", linestyle="--", linewidth=1)
        ax.set_xscale("log")
        ax.set_xticks([2, 3, 4, 6, 10, 20])
        ax.set_xticklabels(["2", "3", "4", "6", "10", "20"])
        ax.invert_xaxis()
        ax.set_xlabel("Kv de la vanne du départ proche (vanne qui se ferme →)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "004_solveur_nodal_equilibrage.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_insulated_pipe_plot() -> None:
    """Page 001-heat_transfer/reseau_thermique, variante tuyau calorifuge : DN50,
    eau a 80 degC, air a 20 degC, 30 m, laine de 5 a 100 mm ; deperdition
    (convection naturelle et rayonnement) et surface de l'isolant lues sur le
    reseau ``ThermalNetwork``."""
    from HeatTransfer.ThermalNetwork import (
        ThermalNetwork, FixedTemperature, Convection, Heat_connect, CylindricalLayer,
        Radiation, NaturalConvectionHorizontalCylinder)

    epaisseurs = [5, 10, 20, 30, 40, 60, 80, 100]
    q_conv, q_ray, t_surf = [], [], []
    for e in epaisseurs:
        d_ext = 0.0603 + 2 * e / 1000
        eau, air = FixedTemperature(80), FixedTemperature(20)
        film = Convection(3780.7, 0.1649 * 30)
        tube = CylindricalLayer(0.0525, 0.0603, 50.0, 30)
        laine = CylindricalLayer(0.0603, d_ext, 0.04, 30)
        conv = NaturalConvectionHorizontalCylinder(d_ext, 30, RH=40)
        ray = Radiation(0.9, 3.1416 * d_ext * 30)
        for a, b in ((eau.port, film.port_a), (film.port_b, tube.port_a),
                     (tube.port_b, laine.port_a)):
            Heat_connect(a, b)
        for x in (conv, ray):
            Heat_connect(laine.port_b, x.port_a)
            Heat_connect(x.port_b, air.port)
        ThermalNetwork(eau).solve()
        q_conv.append(conv.Q_W)
        q_ray.append(ray.Q_W)
        t_surf.append(laine.Tb_degC)

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.stackplot(epaisseurs, q_conv, q_ray, colors=["#2a6f97", "#c9a26b"],
                labels=["convection naturelle", "rayonnement"])
    g.set_ylabel("Déperdition des 30 m (W)")
    g.legend(frameon=False, fontsize=8)
    d.plot(epaisseurs, t_surf, marker="o", color="#2a6f97")
    d.set_ylabel("Surface de l'isolant (°C)")
    for ax in (g, d):
        ax.axvline(30, color="#888888", linestyle="--", linewidth=1)
        ax.set_xlabel("Épaisseur de laine (mm)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "001_tuyau_calorifuge_epaisseur.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_radiation_exchange_plot() -> None:
    """Page 001-heat_transfer/reseau_thermique, section rayonnement entre deux
    surfaces finies : plaques paralleles a 800 K et 500 K (Cengel ex. 13-7),
    emissivite de la plaque chaude de 0,05 a 1, plaque froide a 0,7 puis 0,2 ;
    flux net lu sur ``RadiationExchange``."""
    from HeatTransfer.ThermalNetwork import (
        ThermalNetwork, FixedTemperature, Heat_connect, RadiationExchange)

    emissivites = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
    plt.close("all")
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    for eps2, couleur in ((0.7, "#2a6f97"), (0.2, "#c9a26b")):
        flux = []
        for eps1 in emissivites:
            chaude, froide = FixedTemperature(800 - 273.15), FixedTemperature(500 - 273.15)
            plaques = RadiationExchange(eps1, 1.0, eps2, 1.0, view_factor=1.0)
            Heat_connect(chaude.port, plaques.port_a)
            Heat_connect(plaques.port_b, froide.port)
            ThermalNetwork(chaude).solve()
            flux.append(plaques.Q_W / 1000)
        ax.plot(emissivites, flux, marker="o", color=couleur,
                label=f"plaque froide ε = {eps2:.1f}".replace(".", ","))
    ax.plot([0.2], [3.626], marker="o", markersize=10, fillstyle="none", color="#b03a2e")
    ax.annotate("exemple : 3 626 W/m²", (0.2, 3.626), (0.3, 1.0), fontsize=8, color="#b03a2e",
                arrowprops=dict(arrowstyle="-", color="#b03a2e"))
    ax.set_xlabel("Émissivité de la plaque chaude")
    ax.set_ylabel("Flux net (kW/m²)")
    ax.legend(frameon=False, fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "001_rayonnement_emissivite.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_thermal_element_plot() -> None:
    """Page 001-heat_transfer/reseau_thermique, variante ``ThermalElement`` :
    contact Q = 2 (Ta - Tb)^1,25 en serie avec un film de 10 W/K vers 20 degC,
    source chaude de 30 a 150 degC ; flux et resistance secante lus sur le
    reseau resolu."""
    from HeatTransfer.ThermalNetwork import (
        FixedTemperature, Convection, Heat_connect, ThermalElement, ThermalNetwork)

    class ContactNonLineaire(ThermalElement):
        def __init__(self, C):
            super().__init__()
            self.C = C

        def heat_flow(self, Ta, Tb):
            dT = Ta - Tb
            s = 1.0 if dT >= 0 else -1.0
            dQ = 1.25 * self.C * abs(dT) ** 0.25
            return s * self.C * abs(dT) ** 1.25, dQ, -dQ

    t_chaud = [30, 40, 50, 60, 80, 100, 120, 150]
    flux, r_sec = [], []
    for T in t_chaud:
        chaud, froid = FixedTemperature(T), FixedTemperature(20)
        contact, film = ContactNonLineaire(C=2.0), Convection(10, 1.0)
        Heat_connect(chaud.port, contact.port_a)
        Heat_connect(contact.port_b, film.port_a)
        Heat_connect(film.port_b, froid.port)
        ThermalNetwork(chaud).solve()
        flux.append(contact.Q_W)
        r_sec.append(contact.R_K_W)

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(t_chaud, flux, marker="o", color="#2a6f97")
    g.set_ylabel("Flux (W)")
    d.plot(t_chaud, r_sec, marker="o", color="#c9a26b")
    d.set_ylabel("Résistance sécante du contact (K/W)")
    for ax in (g, d):
        ax.axvline(80, color="#888888", linestyle="--", linewidth=1)
        ax.set_xlabel("Température de la source chaude (°C)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "001_element_non_lineaire.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_ejector_plot() -> None:
    """Page 002-thermodynamic_cycles/ejecteur_tour_refroidissement, section
    Ejector : chaine Nozzle -> Mixing_Chamber -> Diffuser de l'exemple (R134a,
    liquide sature a 10 bar, secondaire vapeur saturee a 3 bar), debit aspire
    de 0,005 a 0,08 kg/s ; taux d'entrainement et de compression lus sur les
    trois objets."""
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Ejector.Nozzle import Object as Nozzle
    from ThermodynamicCycles.Ejector.Mixing_Chamber import Object as Mixing_Chamber
    from ThermodynamicCycles.Ejector.Diffuser import Object as Diffuser

    fluide, p_cond, p_evap = "R134a", 10e5, 3e5
    tuyere = Nozzle()
    tuyere.Inlet.fluid, tuyere.Inlet.P = fluide, p_cond
    tuyere.Inlet.h = PropsSI("H", "P", p_cond, "Q", 0, fluide)
    tuyere.Outlet.P, tuyere.epsilon_s, tuyere.A = p_evap, 0.7, 1e-5
    tuyere.calculate()

    debits = [0.005, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08]
    entrainement, compression = [], []
    for f in debits:
        chambre = Mixing_Chamber()
        chambre.Inlet_primary.fluid = fluide
        chambre.Inlet_primary.h, chambre.Inlet_primary.F = tuyere.Outlet.h, tuyere.Outlet.F
        chambre.Inlet_secondary.fluid, chambre.Inlet_secondary.P = fluide, p_evap
        chambre.Inlet_secondary.h = PropsSI("H", "P", p_evap, "Q", 1, fluide)
        chambre.Inlet_secondary.F = f
        chambre.v_1, chambre.epsilon_m = tuyere.v_1, 0.8
        chambre.calculate()
        diffuseur = Diffuser()
        diffuseur.Inlet.fluid, diffuseur.Inlet.P = fluide, chambre.Outlet.P
        diffuseur.Inlet.h, diffuseur.Inlet.F = chambre.Outlet.h, chambre.Outlet.F
        diffuseur.v_3, diffuseur.epsilon_d = chambre.v_3, 0.7
        diffuseur.calculate()
        entrainement.append(f / tuyere.m_flow)
        compression.append(diffuseur.P_out / p_evap)

    plt.close("all")
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    ax.plot(entrainement, compression, marker="o", color="#2a6f97")
    for f, x, y in zip(debits, entrainement, compression):
        if f in (0.02, 0.04):
            ax.annotate(f"{f:.2f} kg/s".replace(".", ","), (x, y), (6, 6),
                        textcoords="offset points", fontsize=8, color="#b03a2e")
    ax.set_xlabel("Taux d'entraînement (aspiré / primaire)")
    ax.set_ylabel("Taux de compression (P sortie / P aspiration)")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_ejecteur_entrainement.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_exergy_plant_plot() -> None:
    """Page 002-thermodynamic_cycles/exergie, section Installation : compresseur
    d'air (1 -> 8 bar, eta_is 0,75) puis laminage a 6 bar, etat mort 20 degC.
    Barre de Grassmann tracee par ``PlantExergyAnalysis.plot_grassmann`` (la
    bibliotheque), pas redessinee."""
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Compressor import Compressor
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Exergy import Environment
    from ThermodynamicCycles.Exergy.ExergyBalance import ControlRegion, PlantExergyAnalysis
    from ThermodynamicCycles.FluidPort.FluidPort import FluidPort

    source = Source.Object()
    source.fluid, source.Pi_bar, source.Ti_degC, source.F = "air", 1.01325, 20, 1.0
    source.calculate()
    comp = Compressor.Object()
    Fluid_connect(comp.Inlet, source.Outlet)
    comp.HP_bar, comp.eta_is = 8, 0.75
    comp.calculate()

    env = Environment(T0=293.15)
    bilan = ControlRegion("compresseur", env)
    bilan.add_inlet(comp.Inlet, "in")
    bilan.add_outlet(comp.Outlet, "out")
    bilan.add_work_input(comp.Q_comp, "arbre")
    bilan.set_product(["in", "out"])
    bilan.calculate()

    aval = FluidPort()
    aval.fluid, aval.P, aval.h, aval.F = "air", 6e5, comp.Outlet.h, comp.Outlet.F
    vanne = ControlRegion("vanne", env)
    vanne.add_inlet(comp.Outlet, "in")
    vanne.add_outlet(aval, "out")
    vanne.calculate()

    usine = PlantExergyAnalysis("air comprime", env)
    usine.add_region(bilan).add_region(vanne)
    usine.set_plant_fuel(comp.Q_comp)
    usine.calculate()

    plt.close("all")
    usine.plot_grassmann()
    plt.savefig(IMAGES / "002_exergie_grassmann.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_steam_line_plot() -> None:
    """Page 004-hydraulic/perte_pression_lineaire, section SteamLine : 100 m de
    DN80, vapeur saturee 10 bar, 0,5 kg/s, ambiance 10 degC, laine lambda 0,04
    de 0 a 100 mm ; energie perdue sur 8 760 h et condensat lus sur
    ``SteamLine.Object``."""
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Hydraulic import SteamLine as SL

    epaisseurs = [0, 10, 20, 25, 30, 40, 50, 60, 80, 100]
    mwh, condensat = [], []
    for e in epaisseurs:
        ligne = SL.Object()
        ligne.Inlet.fluid, ligne.Inlet.P, ligne.Inlet.F = "Water", 10e5, 0.5
        ligne.Inlet.h = PropsSI("H", "P", 10e5, "Q", 1, "Water")
        ligne.d_i, ligne.d_o, ligne.L, ligne.k_pipe = 0.0779, 0.0889, 100.0, 50.0
        ligne.insulation_thickness, ligne.k_insulation = e / 1000, 0.04
        ligne.T_amb_C, ligne.drain = 10.0, True
        ligne.calculate()
        mwh.append(ligne.Q_loss_W * 8760 / 1e6)
        condensat.append(ligne.condensate_flow * 3600)

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(epaisseurs, mwh, marker="o", color="#2a6f97")
    g.set_yscale("log")
    g.set_ylabel("Énergie perdue sur 8 760 h (MWh, échelle log)")
    d.plot(epaisseurs, condensat, marker="o", color="#c9a26b")
    d.set_yscale("log")
    d.set_ylabel("Condensat aux purgeurs (kg/h, échelle log)")
    for ax in (g, d):
        ax.axvline(50, color="#888888", linestyle="--", linewidth=1)
        ax.set_xlabel("Épaisseur de laine (mm)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "004_ligne_vapeur_isolant.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def main() -> None:
    IMAGES.mkdir(parents=True, exist_ok=True)
    generate_chiller_plots()
    generate_turpe_plots()
    generate_hydraulic_singularity_plots()
    generate_general_valve_plot()
    generate_fuel_oil_boiler_plot()
    generate_solid_fuel_boiler_plot()
    generate_balancing_plot()
    generate_multi_effect_evaporator_plot()
    generate_mvr_plot()
    generate_reverse_osmosis_plot()
    generate_msf_plot()
    generate_spray_dryer_plot()
    generate_electrolyzer_plot()
    generate_fuel_cell_plot()
    generate_reformer_plot()
    generate_gasifier_plot()
    generate_nodal_split_plot()
    generate_insulated_pipe_plot()
    generate_radiation_exchange_plot()
    generate_thermal_element_plot()
    generate_ejector_plot()
    generate_exergy_plant_plot()
    generate_steam_line_plot()
    print("generated real model plots")


if __name__ == "__main__":
    main()
