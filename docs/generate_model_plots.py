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


def generate_pompe_reseau_plot() -> None:
    """Page 004-hydraulic/pompe_reseau, section « Exemple : la même pompe,
    décrite de cinq façons » : la courbe constructeur (0-40 m³/h, 12 -> 5 m)
    décrite par ``PiecewisePumpElement`` (5 points), ``PowerCurvePumpElement``
    (3 points puis 1 point) et ``ConstantPowerPumpElement`` (650 W), eau à
    60 °C, réseau de Kv 35. Hauteur H(Q) lue par ``head()`` de chaque pompe
    (après résolution, pour que la pompe à puissance constante connaisse rho),
    courbe du réseau lue par ``KvElement.dp``, points de fonctionnement résolus
    par ``HydraulicNetwork.solve``. Droite : puissance hydraulique
    rho . g . Q . H(Q) le long de chaque courbe."""
    from ThermodynamicCycles.Hydraulic.network import (
        G, ConstantPowerPumpElement, HydraulicNetwork, KvElement,
        PiecewisePumpElement, PowerCurvePumpElement)

    debits = [0, 10, 20, 30, 40]
    hauteurs = [12.0, 11.6, 10.4, 8.2, 5.0]
    modeles = (
        ("par morceaux, 5 points", PiecewisePumpElement(debits, hauteurs), "#2a6f97", "-"),
        ("puissance, 3 points", PowerCurvePumpElement([0, 20, 40], [12.0, 10.4, 5.0]), "#c9a26b", "-"),
        ("puissance, 1 point", PowerCurvePumpElement([30], [8.2]), "#c9a26b", "--"),
        ("puissance constante 650 W", ConstantPowerPumpElement(650.0), "#b03a2e", "-"),
    )

    points = []
    for nom, pompe, _, _ in modeles:
        net = HydraulicNetwork(fluid="water", T_K=333.15)
        net.add_node("retour", fixed_pressure=2.0e5)
        net.add_node("depart")
        net.add_branch("pompe 1", "retour", "depart", [pompe])
        kv = KvElement(35.0)
        net.add_branch("reseau", "depart", "retour", [kv])
        r = net.solve()
        q = r.flows["reseau"] / net.rho * 3600
        points.append((q, pompe.head_m, pompe.hydraulic_power_W))
        print(f"{nom:26s} réseau {q:5.2f} m³/h   hauteur {pompe.head_m:5.2f} m   "
              f"puissance hydraulique {pompe.hydraulic_power_W:4.0f} W")
    rho = net.rho

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    for (nom, pompe, couleur, style), (q0, h0, p0) in zip(modeles, points):
        qmin = 3.0 if isinstance(pompe, ConstantPowerPumpElement) else 0.0
        qs = [qmin + i * (45.0 - qmin) / 180 for i in range(181)]
        hs = [pompe.head(q) for q in qs]
        ps = [rho * G * q / 3600 * h for q, h in zip(qs, hs)]
        g.plot(qs, hs, color=couleur, linestyle=style, label=nom)
        d.plot(qs, ps, color=couleur, linestyle=style, label=nom)
        g.plot(q0, h0, "o", color=couleur, markersize=5)
        d.plot(q0, p0, "o", color=couleur, markersize=5)
    g.plot(debits, hauteurs, "s", color="#888888", markersize=4, label="points constructeur")
    qr = [i * 0.25 for i in range(181)]
    hr = [(q / 35.0) ** 2 * 1e5 / (rho * G) for q in qr]   # KvElement : dP = (Q/Kv)² bar
    g.plot(qr, hr, color="#888888", linewidth=1, label="réseau Kv 35")
    g.set_ylim(0, 16)
    g.set_ylabel("Hauteur (m)")
    d.set_ylim(0, 800)
    d.set_ylabel("Puissance hydraulique (W)")
    g.legend(frameon=False, fontsize=8, loc="lower left")
    for ax in (g, d):
        ax.set_xlim(0, 45)
        ax.axvspan(40, 45, color="#888888", alpha=0.10)
        ax.set_xlabel("Débit (m³/h)")
        ax.spines[["top", "right"]].set_visible(False)
    d.text(40.5, 60, "hors\ncourbe", fontsize=8, color="#888888")
    fig.tight_layout()
    fig.savefig(IMAGES / "004_pompe_reseau_quatre_courbes.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_vannes_regulation_plot() -> None:
    """Page 004-hydraulic/vannes_regulation_reseau, section « Variante : autres vannes,
    limites du reducteur, fuite » : la rampe de lavage de l'exemple (100 m de conduite
    de 50 mm, 10 buses de K = 20 en ``EmitterElement``), pression d'alimentation de
    1 a 10 bar relatifs ; sans vanne, avec ``ControlledValveElement("PRV")`` a 3 bar,
    ``PressureBreakerElement`` de 2 bar et ``HeadLossCurveElement`` [0, 20, 40] m3/h /
    [0, 5, 20] m. Pression de rampe et debit lus sur le resultat du solveur."""
    from ThermodynamicCycles.Hydraulic.network import (
        ControlledValveElement, EmitterElement, HeadLossCurveElement, HydraulicNetwork,
        PipeElement, PressureBreakerElement)

    atm = 101325.0

    def lavage(vanne, alimentation):
        net = HydraulicNetwork(fluid="water", T_K=288.15)
        net.add_node("arrivee", fixed_pressure=atm + alimentation * 1e5)
        net.add_node("rampe")
        net.add_node("air", fixed_pressure=atm)
        net.add_branch("conduite", "arrivee", "rampe", [PipeElement(100, 0.05)] + ([vanne] if vanne else []))
        net.add_branch("buses", "rampe", "air", [EmitterElement.k_factor(20 * 10)])
        r = net.solve()
        assert r.converged
        return r.flows["conduite"] / net.rho * 3600, (r.pressures["rampe"] - atm) / 1e5

    cas = [
        ("sans vanne", lambda: None, "#888888", "o"),
        ("réducteur PRV à 3 bar", lambda: ControlledValveElement("PRV", atm + 3e5, kv_max=30), "#2a6f97", "s"),
        ("brise-charge de 2 bar", lambda: PressureBreakerElement(2e5, kv_max=30), "#c9a26b", "^"),
        ("courbe de perte", lambda: HeadLossCurveElement([0, 20, 40], [0, 5, 20]), "#b03a2e", "D"),
    ]
    alims = [1.0, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0]
    resultats = {}
    for nom, fabrique, _, _ in cas:
        resultats[nom] = [lavage(fabrique(), a) for a in alims]
        q7, p7 = resultats[nom][alims.index(7.0)]
        print(f"{nom:24s} 7 bar : {q7:5.1f} m3/h  rampe {p7:4.2f} bar")
    q25, p25 = resultats["réducteur PRV à 3 bar"][alims.index(2.5)]
    print(f"PRV a 2,5 bar : {q25:.1f} m3/h  rampe {p25:.2f} bar")

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    for nom, _, couleur, marque in cas:
        q = [x[0] for x in resultats[nom]]
        p = [x[1] for x in resultats[nom]]
        g.plot(alims, p, marker=marque, ms=4, color=couleur, label=nom)
        d.plot(alims, q, marker=marque, ms=4, color=couleur, label=nom)
    for ax in (g, d):
        ax.axvline(7.0, color="#888888", lw=0.8, ls=":")
        ax.set_xlabel("Pression d'alimentation (bar relatifs)")
        ax.spines[["top", "right"]].set_visible(False)
    g.set_ylabel("Pression de la rampe (bar relatifs)")
    d.set_ylabel("Débit des buses (m³/h)")
    g.legend(frameon=False, fontsize=8, loc="upper left")
    fig.tight_layout()
    fig.savefig(IMAGES / "004_vannes_pression_alimentation.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_reseau_transitoire_plot() -> None:
    """Page 001-heat_transfer/reseau_transitoire, section « Exemple : une chambre
    froide en panne » : chambre froide de l'exemple (UA 30 W/K, 2000 kg de
    produits a 3600 J/kg.K, dalle 20 m2 x 10 cm de beton, 30 degC dehors), pas
    d'une heure sur 72 h. A gauche, produits et dalle avec ``ReseauTransitoire`` ;
    les marqueurs refont le cas avec ``Building.enveloppe.ReseauRC`` et des
    capacites passees par ``CapaciteThermique(...).capacite_J_K``. A droite, la
    temperature des produits pour les variantes de la section « Variante »."""
    from Building.enveloppe import ReseauRC
    from HeatTransfer.TransientNetwork import CapaciteThermique, ReseauTransitoire

    def chambre(UA=30.0, produits_kg=2000.0, classe=ReseauTransitoire, capacite=float):
        r = classe(nb_entrees=2)
        air = r.noeud()
        produits = r.noeud(capacite(produits_kg * 3600))
        dalle = r.noeud(capacite(20 * 0.10 * 2300 * 880))
        r.borne(air, 0, UA)
        r.lien(air, produits, 480.0)
        r.lien(air, dalle, 120.0)
        r.flux(air, 1)
        return r

    def profil(reseau, T_ext=30.0, puissance=0.0, duree_h=72):
        etat, prod, dalle = [3.0, 3.0], [3.0], [3.0]
        for _ in range(duree_h):
            etat = reseau.avancer(etat, 3600, [T_ext, puissance])
            prod.append(etat[0])
            dalle.append(etat[1])
        return prod, dalle

    heures = list(range(73))
    prod, dalle = profil(chambre())
    prod_rc, dalle_rc = profil(chambre(classe=ReseauRC,
                                       capacite=lambda c: CapaciteThermique(c).capacite_J_K))
    depasse = next(h for h in heures if prod[h] > 8.0)

    variantes = (
        ("cas de base", chambre(), {}, "#2a6f97", "-"),
        ("moitié moins de produits", chambre(produits_kg=1000), {}, "#b03a2e", "-"),
        ("parois deux fois plus isolantes", chambre(UA=15), {}, "#c9a26b", "-"),
        ("éclairage resté allumé, 200 W", chambre(), dict(puissance=200.0), "#b03a2e", "--"),
        ("groupe de secours, 700 W de froid", chambre(), dict(puissance=-700.0), "#888888", "-"),
    )

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(heures, prod, color="#2a6f97", label="produits (ReseauTransitoire)")
    g.plot(heures, dalle, color="#c9a26b", label="dalle (ReseauTransitoire)")
    g.plot(heures[::6], prod_rc[::6], "o", color="#2a6f97", markerfacecolor="none",
           label="ReseauRC + CapaciteThermique")
    g.plot(heures[::6], dalle_rc[::6], "s", color="#c9a26b", markerfacecolor="none")
    g.plot([depasse], [prod[depasse]], "o", color="#b03a2e")
    g.annotate(f"{depasse} h : {prod[depasse]:.1f} °C", (depasse, prod[depasse]),
               xytext=(depasse + 4, prod[depasse] - 2.5), fontsize=8, color="#b03a2e")
    g.legend(frameon=False, fontsize=8, loc="lower right")
    for nom, reseau, options, couleur, style in variantes:
        d.plot(heures, profil(reseau, **options)[0], color=couleur, linestyle=style, label=nom)
    d.legend(frameon=False, fontsize=7, loc="upper left")
    for ax in (g, d):
        ax.axhline(8.0, color="#b03a2e", linestyle=":", linewidth=1)
        ax.set_xlim(0, 72)
        ax.set_xticks(range(0, 73, 12))
        ax.set_xlabel("Durée de la panne (h)")
        ax.set_ylabel("Température (°C)")
        ax.spines[["top", "right"]].set_visible(False)
    d.set_ylabel("Température des produits (°C)")
    fig.tight_layout()
    fig.savefig(IMAGES / "001_chambre_froide_panne_temperatures.svg", format="svg", bbox_inches="tight")
    plt.close("all")

    for h in (6, 12, 18, 24):
        print(f"{h:2d} h : produits {prod[h]:.1f} °C, dalle {dalle[h]:.1f} °C ; ecart RC "
              f"{max(abs(prod[h] - prod_rc[h]), abs(dalle[h] - dalle_rc[h])):.1e}")
    print("depasse a", depasse, "h ; 72 h :", round(prod[72], 1), round(dalle[72], 1))
    for nom, reseau, options, _, _ in variantes:
        p = profil(reseau, **options)[0]
        print(nom, next((h for h in heures if p[h] > 8.0), None), round(p[72], 1))


def generate_segmented_tube_plots() -> None:
    """Page 002-thermodynamic_cycles/echangeur_tubes_segmentes, section Variante
    (SegmentedTubeCondenser, SegmentedTubeEvaporator) : condenseur de l'exemple
    (R134a 40 degC, vapeur a 60 degC, 0,03 kg/s, 4 tubes 8/9,52 mm x 7 m, eau a
    30 degC 0,3 kg/s, h_o 3000, N 40, cavallini) et evaporateur de la variante
    (2 degC, titre 0,2, 4 m, eau a 12 degC, gungor_winterton). Profils par cellule
    lus sur les objets : ``x_profile``, ``h_i_profile`` (etat moyen de la cellule,
    centre de cellule) et ``T_ref_profile_degC`` (noeuds).
    Seconde figure, section Pieges (SaturationProperties) : R134a sature de -10 a
    60 degC, h_lv et P/P_crit lus sur ``SaturationProperties`` ; le point a 5 degC
    redonne la sortie de la page (194,7 kJ/kg ; 0,086)."""
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.HEX import SegmentedTubeCondenser, SegmentedTubeEvaporator

    def remplir(port, fluide, P, h, debit):
        port.fluid, port.P, port.h, port.F = fluide, P, h, debit

    c = SegmentedTubeCondenser.Object()
    c.d_i, c.d_o, c.L, c.n_tubes = 0.008, 0.00952, 7.0, 4
    c.lambda_wall, c.h_o = 380.0, 3000.0
    c.N, c.correlation = 40, "cavallini"
    P = PropsSI("P", "T", 313.15, "Q", 1, "R134a")
    remplir(c.Refrigerant_Inlet, "R134a", P, PropsSI("H", "P", P, "T", 333.15, "R134a"), 0.03)
    remplir(c.Secondary_Inlet, "Water", 3e5, PropsSI("H", "P", 3e5, "T", 303.15, "Water"), 0.3)
    c.calculate()

    e = SegmentedTubeEvaporator.Object()
    e.d_i, e.d_o, e.L, e.n_tubes = 0.008, 0.00952, 4.0, 4
    e.lambda_wall, e.h_o, e.N, e.correlation = 380.0, 3000.0, 40, "gungor_winterton"
    P = PropsSI("P", "T", 275.15, "Q", 1, "R134a")
    remplir(e.Refrigerant_Inlet, "R134a", P, PropsSI("H", "P", P, "Q", 0.2, "R134a"), 0.03)
    remplir(e.Secondary_Inlet, "Water", 3e5, PropsSI("H", "P", 3e5, "T", 285.15, "Water"), 0.3)
    e.calculate()

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    for ax, obj, titre in ((g, c, "Condenseur, 7 m"), (d, e, "Évaporateur, 4 m")):
        n = obj.N_used
        z = [(i + 0.5) * obj.L / n for i in range(n)]
        ax.plot(z, obj.h_i_profile, marker="o", markersize=3, color="#2a6f97",
                label="échange intérieur h_i")
        ax.set_ylim(0, 4000)
        ax.set_xlim(0, obj.L)
        ax.set_xlabel("Position depuis l'entrée du R134a (m)")
        ax.set_ylabel("h_i (W/(m².K))", color="#2a6f97")
        ax.set_title(titre, fontsize=10)
        ax.spines[["top"]].set_visible(False)
        ax2 = ax.twinx()
        ax2.plot(z, obj.x_profile, color="#c9a26b", linewidth=1.8, label="titre x")
        ax2.axhline(0, color="#888888", linewidth=0.8, linestyle=":")
        ax2.axhline(1, color="#888888", linewidth=0.8, linestyle=":")
        ax2.set_ylim(-0.2, 1.2)
        ax2.set_ylabel("Titre de vapeur (-)", color="#c9a26b")
        ax2.spines[["top"]].set_visible(False)
        # zones monophasiques : cellules à x >= 1 ou x <= 0
        for i, x in enumerate(obj.x_profile):
            if x >= 1 or x <= 0:
                ax.axvspan(i * obj.L / n, (i + 1) * obj.L / n, color="#b03a2e", alpha=0.10, linewidth=0)
        t_out = obj.T_ref_profile_degC[-1]
        ax.text(0.5, 0.04, f"sortie R134a {t_out:.1f} °C", transform=ax.transAxes,
                ha="center", fontsize=8, color="#555555")
    fig.tight_layout()
    fig.savefig(IMAGES / "002_tubes_segmentes_profils.svg", format="svg", bbox_inches="tight")
    plt.close("all")

    # SaturationProperties : R134a saturé de -10 à 60 °C (section Pièges)
    from HeatTransfer.FlowBoiling import SaturationProperties

    temps = list(range(-10, 61, 5))
    h_lv, p_red = [], []
    for t in temps:
        s = SaturationProperties("R134a", PropsSI("P", "T", 273.15 + t, "Q", 0, "R134a"))
        h_lv.append(s.h_lv / 1000)
        p_red.append(s.P / s.P_crit)
    i5 = temps.index(5)

    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(temps, h_lv, marker="o", color="#2a6f97")
    g.plot([5], [h_lv[i5]], marker="o", markersize=9, color="#b03a2e")
    g.annotate(f"5 °C : {h_lv[i5]:.1f} kJ/kg", (5, h_lv[i5]), xytext=(12, 8),
               textcoords="offset points", fontsize=8, color="#b03a2e")
    g.set_ylabel("Chaleur latente h_lv (kJ/kg)")
    d.plot(temps, p_red, marker="o", color="#c9a26b")
    d.plot([5], [p_red[i5]], marker="o", markersize=9, color="#b03a2e")
    d.annotate(f"5 °C : {p_red[i5]:.3f}", (5, p_red[i5]), xytext=(-20, 16),
               textcoords="offset points", fontsize=8, color="#b03a2e")
    d.axhline(0.69, color="#888888", linestyle="--", linewidth=1)
    d.text(-10, 0.66, "limite de Kim & Mudawar : 0,69", fontsize=8, color="#888888", va="top")
    d.set_ylim(0, 0.75)
    d.set_ylabel("Pression réduite P/P_crit (-)")
    for ax in (g, d):
        ax.set_xlabel("Température de saturation du R134a (°C)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_r134a_proprietes_saturation.svg", format="svg", bbox_inches="tight")
    plt.close("all")
    print("sat:", [(t, round(a, 1), round(b, 3)) for t, a, b in zip(temps, h_lv, p_red)])

    # contrôle : valeurs imprimées par la page
    for i in (0, 10, 20, 30, 39):
        print(f"cond cellule {i + 1:2d} : x {c.x_profile[i]:5.2f}, h_i {c.h_i_profile[i]:5.0f}")
    print(f"cond Q {c.Q_W:.1f} W, sortie {c.T_ref_profile_degC[-1]:.2f} °C, N_used {c.N_used}")
    print(f"evap Q {e.Q_W:.1f} W, sortie {e.T_ref_profile_degC[-1]:.2f} °C, N_used {e.N_used}, "
          f"h_i max {max(e.h_i_profile):.0f}, x max cell {max(e.x_profile):.3f}")
    print("evap x>=1 cells:", sum(1 for x in e.x_profile if x >= 1),
          "first:", next((i for i, x in enumerate(e.x_profile) if x >= 1), None))
    print("cond x>=1 cells:", sum(1 for x in c.x_profile if x >= 1),
          "x<=0 cells:", sum(1 for x in c.x_profile if x <= 0),
          "h_i max", max(c.h_i_profile))


def generate_convection_vent_plot() -> None:
    """Page 001-heat_transfer/convection_vent, deux figures.

    1. Section « Exemple : tôle nue et bardage isolé » (ExteriorSurfaceConvection,
       Resistance) : le montage ``paroi`` de la page (100 m², 18 °C dedans, 0 °C
       dehors, mur vertical moyennement lisse, campagne plate, rayonnement 0,9),
       vent météo de 0 à 10 m/s ; ``h`` lu sur ``ExteriorSurfaceConvection`` et
       perte lue sur ``FixedTemperature.Q_W``, rapportée à la perte sans vent.
    2. Section « Variante : exposition, puis une année complète » (ConvectionDOE2,
       ParoiOrientee) : la fonction ``annee`` de la page (quatre murs de 60 m²,
       isolant 1 et 10 cm, vent d'ouest constant, h_rad 5 W/m².K), vent de 0 à
       8 m/s ; besoin annuel de ``BuildingRC.simuler_annee`` rapporté à celui
       calculé avec le coefficient constant de 25 W/m².K.
    """
    import math

    import numpy as np
    from Building.BuildingRC import BuildingRC
    from Building.convection_exterieure import ConvectionDOE2
    from Building.enveloppe import ParoiOrientee
    from HeatTransfer.CompositeWall import Object as CompositeWall
    from HeatTransfer.ExteriorConvection import vitesse_locale
    from HeatTransfer.ThermalNetwork import (Convection, ExteriorSurfaceConvection, FixedTemperature, Heat_connect,
                                             Radiation, Resistance, ThermalNetwork)

    # --- figure 1 : une paroi, réseau thermique -------------------------------
    def paroi(vent_meteo, R=0.0001, surface=100.0):
        vent = float(vitesse_locale(vent_meteo, 3.0, "campagne_plate"))
        dehors, dedans = FixedTemperature(0), FixedTemperature(18)
        air = ExteriorSurfaceConvection(surface, vent, "moyennement_lisse", 90, leeward=False)
        rayonnement = Radiation(0.9, surface)
        mur, interieur = Resistance(R / surface), Convection(7.7, surface)
        Heat_connect(dehors.port, air.port_b)
        Heat_connect(dehors.port, rayonnement.port_b)
        Heat_connect(air.port_a, mur.port_a)
        Heat_connect(rayonnement.port_a, mur.port_a)
        Heat_connect(mur.port_b, interieur.port_a)
        Heat_connect(interieur.port_b, dedans.port)
        assert ThermalNetwork(dehors).solve().status == "converged"
        return dedans.Q_W / surface, float(air.h)

    vents = [0, 0.5, 1, 1.5, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    res = {"tôle nue": [paroi(v) for v in vents], "bardage isolé, R = 4": [paroi(v, R=4.0) for v in vents]}
    for nom, lignes in res.items():
        print(nom, [(v, round(q, 2), round(h, 1)) for v, (q, h) in zip(vents, lignes)])

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    for (nom, lignes), couleur, marque in zip(res.items(), ("#2a6f97", "#c9a26b"), ("o", "s")):
        g.plot(vents, [h for _, h in lignes], marker=marque, color=couleur, label=nom)
        q0 = lignes[0][0]
        d.plot(vents, [100 * (q / q0 - 1) for q, _ in lignes], marker=marque, color=couleur, label=nom)
    h4 = res["tôle nue"][vents.index(4)][1]
    g.annotate(f"{h4:.1f} W/m².K à 4 m/s", (4, h4), xytext=(5, 6), fontsize=8, color="#b03a2e",
               arrowprops=dict(arrowstyle="->", color="#b03a2e"))
    g.set_ylabel("h vent seul (W/m².K)")
    g.legend(frameon=False, fontsize=8)
    d.set_ylabel("Perte en plus du calme (%)")
    for ax in (g, d):
        ax.set_xlabel("Vent météo, à 10 m (m/s)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "001_convection_vent_paroi.svg", format="svg", bbox_inches="tight")
    plt.close("all")

    # --- figure 2 : une année, bâtiment ---------------------------------------
    T_ext = np.array([10 + 10 * math.sin(2 * math.pi * (h / 8760 - 0.25)) for h in range(8760)])

    def annee(isolant_m, vent=None):
        murs = []
        for azimut in (0, 90, 180, 270):
            mur = CompositeWall(he=25.0, hi=7.7, Ti=18, Te=0, A=60.0)
            mur.add_layer(thickness=isolant_m, conductivity=0.04, capacite_volumique=5e4)
            murs.append(ParoiOrientee(mur=mur, azimut_deg=azimut, inclinaison_deg=90.0, absorptance=0.0,
                                      emissivite=0.0, rugosite="moyennement_lisse", hauteur_centre_m=3.0))
        convection = None if vent is None else ConvectionDOE2(
            vitesse_vent_m_s=np.full(8760, vent), direction_vent_deg=np.full(8760, 270.0), pluie=np.zeros(8760),
            t_humide_C=T_ext - 2, terrain="campagne_plate", h_rad_ext_W_m2K=5.0)
        zone = BuildingRC(volume_m3=1200, t_ext_C=0.0, debit_renouv_m3h=0.0, t_consigne_C=18.0, parois=murs,
                          convection_exterieure=convection)
        return zone.simuler_annee(t_ext_horaire_C=T_ext)

    vents2 = [0, 1, 2, 3, 4, 6, 8]
    plt.close("all")
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    for isolant, couleur, marque in ((0.01, "#2a6f97", "o"), (0.10, "#c9a26b", "s")):
        constant = annee(isolant)
        besoins = [annee(isolant, v) for v in vents2]
        print(f"isolant {isolant}: constant {constant:.0f}", [(v, round(b)) for v, b in zip(vents2, besoins)])
        ax.plot(vents2, [100 * (b / constant - 1) for b in besoins], marker=marque, color=couleur,
                label=f"isolant {isolant * 100:.0f} cm (constant : {constant:.0f} kWh/an)")
    ax.axhline(0, color="#888888", linestyle="--", linewidth=1)
    ax.set_xlabel("Vent météo constant, à 10 m (m/s)")
    ax.set_ylabel("Écart au coefficient constant (%)")
    ax.legend(frameon=False, fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "001_convection_vent_annee.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_coolingcoil_sensible_plot() -> None:
    """Page 003-ahu_modules/batteries, section CoolingCoil_Sensible :
    air neuf de l'exemple (30 degC / 60 % HR, 5000 m3/h), consigne To_target
    de 14 a 36 degC ; puissance Q_th et HR de sortie RH_out lues sur l'objet
    ``CoolingCoil_Sensible.Object``. Le point 24 degC redonne l'exemple
    (-9,8 kW, 85,3 %). La trace print de calculate() est masquee."""
    import contextlib
    import io

    from AHU.Coil import CoolingCoil_Sensible
    from AHU.Connect import Air_connect
    from AHU.FreshAir import FreshAir

    AN = FreshAir.Object()
    AN.T = 30; AN.RH = 60; AN.F_m3h = 5000
    AN.calculate()

    consignes = [14, 16, 18, 20, 21, 22, 24, 26, 28, 30, 32, 34, 36]
    q, hr = [], []
    for t in consignes:
        cs = CoolingCoil_Sensible.Object()
        cs.To_target = t
        Air_connect(cs.Inlet, AN.Outlet)
        with contextlib.redirect_stdout(io.StringIO()):
            cs.calculate()
        q.append(cs.Q_th)
        hr.append(cs.RH_out)
        if t == 24:
            print(f"To_target = 24 : Q_th = {cs.Q_th:.1f} kW, RH_out = {cs.RH_out:.1f} %")
    for t, a, b in zip(consignes, q, hr):
        print(f"{t:3d} °C  {a:7.1f} kW  {b:6.1f} %")

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(consignes, q, marker="o", color="#2a6f97")
    g.axhline(0, color="#888888", linewidth=1)
    g.set_ylabel("Puissance Q_th (kW)")
    d.plot(consignes, hr, marker="o", color="#c9a26b")
    d.axhline(100, color="#b03a2e", linestyle="--", linewidth=1)
    d.text(30.5, 103, "100 % HR", fontsize=8, color="#b03a2e")
    d.set_ylabel("Humidité relative de sortie (%)")
    for ax in (g, d):
        ax.axvline(24, color="#888888", linestyle=":", linewidth=1)
        ax.set_xlabel("Consigne To_target (°C)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "003_batterie_sensible_consigne.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_heatingcoil_nut_plot() -> None:
    """Page 003-ahu_modules/batteries, section HeatingCoilNUT :
    montage de l'exemple (air 5 degC / 90 % HR, 5000 m3/h ; eau 80 degC, 3 bar ;
    S = 10 m2, U = 50 W/m2.K, options crossflow_both_unmixed et liquid),
    debit d'eau de 0,25 a 3 m3/h ; Q_th, temperature de sortie d'air
    (Outlet.T) et d'eau (T_water_out) lues sur l'objet ``HeatingCoilNUT``.
    Le point 1 m3/h redonne l'exemple (27,1 kW, 20,4 degC, 56,0 degC)."""
    from AHU.Coil.HeatingCoilNUT import HeatingCoilNUT
    from AHU.Connect import Air_connect
    from AHU.FreshAir import FreshAir
    from ThermodynamicCycles.Source import Source

    AN = FreshAir.Object()
    AN.T = 5; AN.RH = 90; AN.F_m3h = 5000
    AN.calculate()

    debits = [0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0]
    q, t_air, t_eau = [], [], []
    for f in debits:
        water = Source.Object()
        water.fluid = "Water"; water.Ti_degC = 80; water.Pi_bar = 3; water.F_m3h = f
        water.calculate()
        hc = HeatingCoilNUT()
        hc.S = 10; hc.U = 50; hc.To_target = 20
        hc.arrangement = "crossflow_both_unmixed"
        hc.cp_water_model = "liquid"
        Air_connect(hc.Inlet, AN.Outlet)
        hc.Water_Inlet = water.Outlet
        hc.calculate()
        q.append(hc.Q_th)
        t_air.append(hc.Outlet.T)
        t_eau.append(hc.T_water_out)
    for f, a, b, c in zip(debits, q, t_air, t_eau):
        print(f"{f:5.2f} m3/h  {a:6.1f} kW  air {b:5.1f} °C  eau {c:5.1f} °C")

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(debits, q, marker="o", color="#2a6f97")
    g.set_ylabel("Puissance Q_th (kW)")
    d.plot(debits, t_air, marker="o", color="#2a6f97", label="air en sortie")
    d.plot(debits, t_eau, marker="s", color="#c9a26b", label="eau en sortie")
    d.axhline(20, color="#b03a2e", linestyle="--", linewidth=1, label="To_target = 20 °C")
    d.set_ylabel("Température (°C)")
    d.legend(frameon=False, fontsize=8, loc="center right")
    for ax in (g, d):
        ax.axvline(1.0, color="#888888", linestyle=":", linewidth=1)
        ax.set_xlabel("Débit d'eau (m³/h)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "003_batterie_nut_debit_eau.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_equilibrage_point_fonctionnement_plot() -> None:
    """Page 004-hydraulic/equilibrage_reseau, section « Exemple : trois circuits
    de chauffage » : même réseau (``PumpElement`` 50 Hz, chaudière Kv 40, trois
    circuits ``PipeElement`` + Kv + ``TAValveElement`` STAD-DN40, cibles
    ``ValveTarget``). Courbe de la pompe lue sur ``PumpElement.head`` ; courbe du
    réseau obtenue en faisant varier la vitesse de la pompe (0,3 à 1,15 x 50 Hz)
    avec les vannes à 4 tours, puis aux tours conseillés par ``TAValveOptim``.
    Points de fonctionnement : ``rapport['current_result'].pumps`` et
    ``rapport['result'].pumps``."""
    import numpy as np
    from ThermodynamicCycles.Hydraulic.network import (
        HydraulicNetwork, KvElement, PipeElement, PumpElement, TAValveElement)
    from ThermodynamicCycles.Hydraulic.TAValveOptim import TAValveOptim, ValveTarget

    circuits = {"Bureaux": (30.0, 4.0, 10.0), "Atelier": (80.0, 6.0, 14.0),
                "Vestiaires": (150.0, 3.0, 8.0)}
    net = HydraulicNetwork(fluid="water", T_K=273.15 + 60, P_ref=2e5)
    net.add_node("retour", fixed_pressure=2e5)
    net.add_node("départ")
    pompe = PumpElement([2, 13, 26], [14.0, 13.0, 10.0], Y_eta=[0.35, 0.70, 0.60],
                        omega=50.0, omega_ref=50.0)
    net.add_branch("tête", "retour", "départ", [pompe, KvElement(40.0, name="chaudière")])
    cibles, vannes = [], {}
    for nom, (distance, debit, kv) in circuits.items():
        vanne = TAValveElement("STAD-DN40", 4.0)
        vannes[nom] = vanne
        net.add_branch(nom, "départ", "retour", [
            PipeElement(2 * distance, 0.0418, 0.046e-3), KvElement(kv), vanne])
        cibles.append(ValveTarget(nom, nom, vanne, debit / 3600 * net.rho))
    rapport = TAValveOptim(net, cibles).optimize()
    avant = rapport["current_result"].pumps[0]
    apres = rapport["result"].pumps[0]
    tours = {nom: v["turns"] for nom, v in rapport["valves"].items()}

    def courbe_reseau(reglage):
        for nom, t in reglage.items():
            vannes[nom].set_turns(t)
        q, h = [], []
        for ratio in np.linspace(0.3, 1.15, 18):
            pompe.set_speed_ratio(ratio)
            p = net.solve().pumps[0]
            q.append(p["Q_m3h"])
            h.append(p["head_m"])
        pompe.set_speed_ratio(1.0)
        return q, h

    q_av, h_av = courbe_reseau({nom: 4.0 for nom in vannes})
    q_ap, h_ap = courbe_reseau(tours)
    # contrôle : le réglage conseillé, recalculé à 50 Hz, redonne le point « après »
    controle = net.solve().pumps[0]
    assert abs(controle["Q_m3h"] - apres["Q_m3h"]) < 1e-6
    for nom in vannes:
        vannes[nom].set_turns(4.0)

    q_pompe = np.linspace(0.0, 24.0, 100)
    plt.close("all")
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    ax.plot(q_pompe, [pompe.head(q) for q in q_pompe], color="#888888",
            label="pompe à 50 Hz")
    ax.plot(q_av, h_av, color="#b03a2e", label="réseau, vannes à 4 tours")
    ax.plot(q_ap, h_ap, color="#2a6f97", label="réseau, tours conseillés")
    ax.plot(avant["Q_m3h"], avant["head_m"], "o", color="#b03a2e")
    ax.plot(apres["Q_m3h"], apres["head_m"], "o", color="#2a6f97")
    ax.annotate(f"avant : {avant['Q_m3h']:.2f} m³/h, {avant['head_m']:.2f} m\n"
                f"arbre {avant['shaft_power_W']:.0f} W",
                (avant["Q_m3h"], avant["head_m"]), xytext=(10, -40),
                textcoords="offset points", fontsize=8, color="#b03a2e")
    ax.annotate(f"après : {apres['Q_m3h']:.2f} m³/h, {apres['head_m']:.2f} m\n"
                f"arbre {apres['shaft_power_W']:.0f} W",
                (apres["Q_m3h"], apres["head_m"]), xytext=(-125, 12),
                textcoords="offset points", fontsize=8, color="#2a6f97")
    ax.set_xlim(0, 24)
    ax.set_ylim(0, 16)
    ax.set_xlabel("Débit total (m³/h)")
    ax.set_ylabel("Hauteur de la pompe (m)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=8, loc="lower left")
    fig.tight_layout()
    fig.savefig(IMAGES / "004_equilibrage_point_fonctionnement.svg", format="svg",
                bbox_inches="tight")
    plt.close("all")
    print(f"avant {avant['Q_m3h']:.3f} m3/h {avant['head_m']:.3f} m {avant['shaft_power_W']:.1f} W")
    print(f"après {apres['Q_m3h']:.3f} m3/h {apres['head_m']:.3f} m {apres['shaft_power_W']:.1f} W")
    print("tours", tours, "excès", rapport["excess_head_Pa"])
    print("réseau avant", [round(x, 2) for x in q_av], [round(x, 2) for x in h_av])
    print("débits avant/après", {n: (v["current_flow"] / net.rho * 3600, v["flow"] / net.rho * 3600)
                                 for n, v in rapport["valves"].items()})


def generate_onoff_controller_plot() -> None:
    """Page 002-thermodynamic_cycles/capteur_signaux, section OnOffController :
    les deux exemples de la page rejoues pas a pas (pas de 60 s). A gauche le
    thermostat 19 / 21 degC (action inverse) : mesure et sortie ``output`` lue sur
    l'objet. A droite le compresseur 8 / 6 bar (action directe, marche a vide
    180 s, fraction a vide 0,25) : pression et ``power_fraction`` lue sur l'objet."""
    from ThermodynamicCycles.Signals import OnOffController as OO

    # Thermostat de chauffage (premier exemple de la page)
    c = OO.Object()
    c.on_threshold, c.off_threshold = 19.0, 21.0
    c.reverse_action = True
    mes_c = [20.0, 19.5, 19.0, 18.6, 19.4, 20.2, 21.0, 21.4, 20.6, 19.8, 19.2, 18.8]
    t_c, sortie_c = [], []
    for k, m in enumerate(mes_c):
        c.Timestamp = float(k * 60)
        c.measurement = m
        c.calculate()
        t_c.append(c.Timestamp)
        sortie_c.append(c.output)

    # Compresseur avec marche a vide (second exemple de la page)
    d = OO.Object()
    d.on_threshold, d.off_threshold = 8.0, 6.0
    d.reverse_action = False
    d.idle_time_s = 180.0
    d.idle_power_fraction = 0.25
    d.full_load_power_W = 45e3
    mes_d = [7.0, 8.5, 9.0, 8.2, 7.0, 5.5, 6.5, 8.5, 9.0, 8.0, 5.5, 7.5]
    t_d, frac_d = [], []
    for k, m in enumerate(mes_d):
        d.Timestamp = float(k * 60)
        d.measurement = m
        d.calculate()
        t_d.append(d.Timestamp)
        frac_d.append(d.power_fraction)
    print("thermostat : demarrages", c.starts, "sorties", sortie_c)
    print("compresseur : moteur", d.motor_starts, "vide cumule", d.idle_time_total_s,
          "s, energie", d.energy_J / 3.6e6, "kWh, fractions", frac_d)

    plt.close("all")
    fig, (g, dr) = plt.subplots(1, 2, figsize=(10, 3.6))

    g.plot(t_c, mes_c, marker="o", color="#2a6f97", label="mesure (°C)")
    g.axhspan(19.0, 21.0, color="#888888", alpha=0.12)
    g.axhline(19.0, color="#888888", linestyle="--", linewidth=1)
    g.axhline(21.0, color="#888888", linestyle="--", linewidth=1)
    g.text(690, 19.0, "marche\n19 °C", fontsize=8, color="#888888", va="center")
    g.text(690, 21.0, "arrêt\n21 °C", fontsize=8, color="#888888", va="center")
    g.set_ylabel("Température mesurée (°C)")
    g.set_ylim(18.0, 22.0)
    g2 = g.twinx()
    g2.step(t_c + [720.0], sortie_c + sortie_c[-1:], where="post", color="#c9a26b", linewidth=2, label="sortie output")
    g2.set_ylim(-0.1, 3.0)
    g2.set_yticks([0, 1])
    g2.set_ylabel("Sortie (0 = arrêt, 1 = marche)")
    g.set_title("Thermostat 19 / 21 °C (action inverse)", fontsize=9)
    for x in (240, 540):
        g.annotate("état conservé", xy=(x, mes_c[x // 60]), xytext=(x - 40, 21.6),
                   fontsize=7, color="#b03a2e",
                   arrowprops=dict(arrowstyle="->", color="#b03a2e", linewidth=0.8))

    dr.plot(t_d, mes_d, marker="o", color="#2a6f97", label="pression (bar)")
    dr.axhspan(6.0, 8.0, color="#888888", alpha=0.12)
    dr.axhline(8.0, color="#888888", linestyle="--", linewidth=1)
    dr.axhline(6.0, color="#888888", linestyle="--", linewidth=1)
    dr.text(690, 8.0, "charge\n8 bar", fontsize=8, color="#888888", va="center")
    dr.text(690, 6.0, "vide\n6 bar", fontsize=8, color="#888888", va="center")
    dr.set_ylabel("Pression mesurée (bar)")
    dr.set_ylim(4.0, 10.0)
    d2 = dr.twinx()
    d2.step(t_d + [720.0], frac_d + frac_d[-1:], where="post", color="#c9a26b", linewidth=2)
    d2.set_ylim(-0.05, 1.6)
    d2.set_yticks([0, 0.25, 1])
    d2.set_ylabel("Fraction de puissance (-)")
    dr.set_title("Compresseur 8 / 6 bar, marche à vide 180 s", fontsize=9)

    for ax in (g, dr):
        ax.set_xlabel("Temps (s)")
        ax.set_xlim(-30, 790)
        ax.spines[["top"]].set_visible(False)
    for ax in (g2, d2):
        ax.spines[["top"]].set_visible(False)
    g.legend(handles=g.get_lines()[:1] + g2.get_lines(), frameon=False, fontsize=8,
             loc="lower left")
    fig.tight_layout()
    fig.savefig(IMAGES / "002_tout_ou_rien_hysteresis.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_groupe_froid_charge_partielle_plot() -> None:
    """Page 002-thermodynamic_cycles/groupe_froid_charge_partielle, section
    « Exemple : un groupe a vis de 1 000 kW » (GroupeFroidChargePartielle) :
    meme courbe (9 points ASHRAE, coupure 0,10), EER nominal 5, auxiliaires
    8 + 12 kW, capacite 1 000 kW ; demande de 110 a 1 000 kW. EER compresseur
    (``eer_reel``), EER avec auxiliaires (q_froid / w_total) et puissance
    electrique lus sur le resultat de ``calculer``. Les points 150, 250, 500,
    750 et 1 000 kW redonnent le tableau de la page."""
    from ThermodynamicCycles.ChillerPerf.part_load import CourbePLR, GroupeFroidChargePartielle

    releve = [(15, 23.9), (25, 29.7), (35, 36.1), (45, 42.6), (55, 51.3),
              (65, 60.7), (75, 71.4), (85, 82.3), (100, 100.0)]
    courbe = CourbePLR([(q / 100, q / w) for q, w in releve], plr_coupure=0.10)
    groupe = GroupeFroidChargePartielle(eer_nominal=5.0, courbe=courbe,
                                        puissance_aux_fixe_kW=8.0, puissance_aux_variable_kW=12.0)
    capacite = 1000.0
    demandes = list(range(110, 1001, 10))
    charge, eer_comp, eer_tot, w_comp, w_tot = [], [], [], [], []
    for q in demandes:
        r = groupe.calculer(float(q), capacite)
        charge.append(100 * r["plr"])
        eer_comp.append(r["eer_reel"])
        eer_tot.append(r["q_froid_kW"] / r["w_total_kW"])
        w_comp.append(r["w_comp_kW"])
        w_tot.append(r["w_total_kW"])
    page = [150, 250, 500, 750, 1000]
    rp = [groupe.calculer(float(q), capacite) for q in page]
    for q, r in zip(page, rp):
        print(f"{q:5d} kW  EER comp {r['eer_reel']:.2f}  W {r['w_total_kW']:.1f}  EER tot {r['q_froid_kW'] / r['w_total_kW']:.2f}")
    i = max(range(len(eer_comp)), key=eer_comp.__getitem__)
    j = max(range(len(eer_tot)), key=eer_tot.__getitem__)
    print(f"max EER comp {eer_comp[i]:.2f} a {charge[i]:.0f} % ; max EER tot {eer_tot[j]:.2f} a {charge[j]:.0f} %")

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(charge, eer_comp, color="#2a6f97", label="EER compresseur")
    g.plot(charge, eer_tot, color="#c9a26b", label="EER avec auxiliaires")
    g.plot([q / 10 for q in page], [r["eer_reel"] for r in rp], "o", color="#2a6f97")
    g.plot([q / 10 for q in page], [r["q_froid_kW"] / r["w_total_kW"] for r in rp], "s", color="#c9a26b")
    g.axhline(5.0, color="#888888", linestyle="--", linewidth=1)
    g.text(60, 5.06, "EER nominal 5", fontsize=8, color="#888888")
    g.set_ylabel("EER (-)")
    g.legend(frameon=False, fontsize=8, loc="lower right")
    d.plot(charge, w_tot, color="#2a6f97", label="électricité totale")
    d.plot(charge, w_comp, color="#c9a26b", label="compresseur seul")
    d.plot([q / 10 for q in page], [r["w_total_kW"] for r in rp], "o", color="#2a6f97")
    d.plot([0, 100], [0, capacite / 5.0], color="#888888", linestyle="--", linewidth=1,
           label="à EER nominal constant")
    d.set_ylabel("Puissance électrique (kW)")
    d.legend(frameon=False, fontsize=8, loc="upper left")
    for ax in (g, d):
        ax.axvspan(10, 15, color="#b03a2e", alpha=0.12)
        ax.set_xlim(0, 102)
        ax.set_xlabel("Taux de charge (% de 1 000 kW)")
        ax.spines[["top", "right"]].set_visible(False)
    g.text(1, 2.3, "arrêt\n≤ 10 %", fontsize=8, color="#b03a2e")
    d.axvspan(0, 10, color="#888888", alpha=0.08)
    g.axvspan(0, 10, color="#888888", alpha=0.08)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_groupe_froid_eer_charge.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_pertes_cycle_plot() -> None:
    """Page 002-thermodynamic_cycles/pertes_cycle, section « Exemple — chaudiere
    deux allures surdimensionnee » (CyclingLosses) : meme chaudiere (1 000 kW,
    1re allure 60 %, rendement etabli 80 %), 2, 4 et 8 cycles/h imposes, charge
    moyenne de 50 a 590 kW (sous la 1re allure). Rendement corrige et pertes
    journalieres lues dans le ``df`` de ``CyclingLosses.Object``. A 300 kW, les
    trois courbes redonnent 76,53 / 74,73 / 71,38 % de la page."""
    from ThermodynamicCycles.Combustion.CyclingLosses import Object as Cycle

    charges = list(range(50, 600, 10))

    def bilan(n, kW):
        c = Cycle()
        c.puissance_nominale_kW, c.charge_moyenne_kW, c.rendement_etabli = 1000.0, float(kW), 0.80
        c.type_bruteur, c.p_min_fraction = '2_allures', 0.60
        c.cycles_par_heure, c.duree_cycle_s = n, 3600.0 / n
        return c.calculate()["Pertes de cycle"]

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    for n, coul in ((2.0, "#2a6f97"), (4.0, "#c9a26b"), (8.0, "#b03a2e")):
        eta = [bilan(n, kW)["rendement corrige (%)"] for kW in charges]
        g.plot([k / 10 for k in charges], eta, color=coul, label=f"{n:.0f} cycles/h")
        p = bilan(n, 300.0)["rendement corrige (%)"]
        g.plot([30], [p], "o", color=coul)
        print(f"{n} cycles/h : 5 % -> {eta[0]:.2f} ; 30 % -> {p:.2f} ; 59 % -> {eta[-1]:.2f}")
    g.axhline(80.0, color="#888888", linestyle="--", linewidth=1)
    g.text(1, 80.4, "rendement établi 80 %", fontsize=8, color="#888888")
    g.set_ylabel("Rendement corrigé (%)")
    g.legend(frameon=False, fontsize=8, loc="lower right")

    r4 = [bilan(4.0, kW) for kW in charges]
    bal = [r["perte balayages (kWh/j)"] for r in r4]
    ref = [r["perte refroidissement (kWh/j)"] for r in r4]
    d.stackplot([k / 10 for k in charges], bal, ref, colors=["#2a6f97", "#c9a26b"],
                labels=["balayages", "refroidissement à l'arrêt"], alpha=0.85)
    r30 = bilan(4.0, 300.0)
    d.plot([30], [r30["perte totale cycle (kWh/j)"]], "o", color="#b03a2e")
    print(f"4 cycles/h, 30 % : bal {r30['perte balayages (kWh/j)']:.1f} ref {r30['perte refroidissement (kWh/j)']:.1f}")
    print(f"4 cycles/h, 5 % : bal {bal[0]:.1f} ref {ref[0]:.1f} ; 59 % : ref {ref[-1]:.1f}")
    d.set_ylabel("Pertes de cycle à 4 cycles/h (kWh/j)")
    d.legend(frameon=False, fontsize=8, loc="upper right")
    for ax in (g, d):
        ax.set_xlim(0, 62)
        ax.set_xlabel("Charge moyenne (% du nominal)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_pertes_cycle_charge.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_condenseur_calandre_plot() -> None:
    """Page 002-thermodynamic_cycles/condenseur_calandre, section Exemple :
    le condenseur de R-134a de l'exemple (40 tubes lisses de 19 mm, eau a 30 degC
    et 3 kg/s, 0,40 kg/s condenses a 45 degC, Cavallini 2006), longueur de tube
    de 1,2 a 3,6 m ; puissance, h_condensation et U_global lus sur l'objet
    ``CondensationCalandreDesign``, UA disponible contre UA necessaire calcules
    comme dans la fonction ``condenseur`` de la page."""
    import math
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.HEX.CondensationCalandre import CondensationCalandreDesign
    from ThermodynamicCycles.HEX.ShellAndTubeDesignHEX import EchangeurCalandreDesignHEX
    from ThermodynamicCycles.Source import Source

    def eau(T_degC, debit):
        s = Source.Object()
        s.fluid, s.Ti_degC, s.Pi_bar, s.F = "water", T_degC, 3.0, debit
        s.calculate()
        return s.Outlet

    longueurs = [1.2, 1.5, 1.8, 2.1, 2.4, 2.7, 3.0, 3.3, 3.6]
    dispo, besoin, h_cond = [], [], []
    P = PropsSI("P", "T", 45.0 + 273.15, "Q", 0, "R134a")
    for L in longueurs:
        geo = EchangeurCalandreDesignHEX(nb_tubes=40, d_ext=0.019, epaisseur_tube=0.001, L_tube=L,
                                         materiau="cuivre", E_h=1.0)
        Fluid_connect(geo.Tube_Inlet, eau(30.0, 3.0))
        Fluid_connect(geo.Shell_Inlet, eau(30.0, 5.0))
        geo.coefficients()
        ecart = 5.0
        for _ in range(30):
            c = CondensationCalandreDesign(geo, "R134a", P, 0.40, x_entree=0.99, x_sortie=0.01,
                                           correlation="cavallini_2006", delta_T=ecart).calculer()
            ecart = c.puissance / geo.A_echange / c.h_condensation
        T_eau = geo.Tube_Inlet.T - 273.15
        T_sortie = T_eau + c.puissance / (geo.Tube_Inlet.F * 4180)
        a, b = 45.0 - T_eau, 45.0 - T_sortie
        besoin.append(c.puissance / ((a - b) / math.log(a / b)) / 1000)
        dispo.append(geo.A_echange * c.U_global / 1000)
        h_cond.append(c.h_condensation)
        print(f"L {L:.1f} m  P {c.puissance/1000:.1f} kW  h {c.h_condensation:.0f}  "
              f"UA {dispo[-1]:.2f} pour {besoin[-1]:.2f}")

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(longueurs, dispo, marker="o", color="#2a6f97", label="UA disponible")
    g.plot(longueurs, besoin, color="#b03a2e", linestyle="--", label="UA nécessaire")
    g.set_ylabel("Conductance UA (kW/K)")
    g.legend(frameon=False, fontsize=8, loc="upper left")
    d.plot(longueurs, h_cond, marker="o", color="#c9a26b")
    d.set_ylabel("h de condensation (W/m².K)")
    for ax in (g, d):
        ax.axvline(2.4, color="#888888", linestyle="--", linewidth=1)
        ax.set_xlabel("Longueur des tubes (m)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_condenseur_calandre_longueur.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_nh3_lino3_equilibre_plot() -> None:
    """Page 002-thermodynamic_cycles/absorption_froid_negatif, section Exemple :
    couple ``NH3LiNO3Pair`` (Infante Ferreira 1984, via ``get_pair``). A gauche,
    pression d'equilibre de la solution en fonction de la temperature pour
    plusieurs fractions massiques d'ammoniac : obtenue en inversant ``w_rich``
    (brentq sur P), avec les pressions de l'exemple (evaporation a -10 degC,
    condensation a 30 degC). A droite, fraction d'ammoniac a l'equilibre lue par
    ``w_rich`` (meme equilibre que ``w_poor``) sous ces deux pressions : solution riche a 30 degC
    (0,483) et source minimale (73 degC) de la page."""
    from scipy.optimize import brentq
    from ThermodynamicCycles.AbsorptionChiller.WorkingPairs import get_pair

    couple = get_pair("NH3-LiNO3 (Infante Ferreira 1984)")
    P_bas, P_haut = couple.P_evap(-10), couple.P_cond(30)

    temperatures = list(range(20, 131, 5))
    fractions = [0.35, 0.40, 0.45, 0.50, 0.55]
    pressions = {}
    grille = [10 ** (i / 50) for i in range(0, 226)]          # 1 kPa a 32 MPa

    def pression(T, w):
        """P telle que l'equilibre a T redonne la fraction w ; encadrement pris
        sur les pressions que ``w_rich`` accepte (il refuse hors equilibre)."""
        valides = []
        for P in grille:
            try:
                valides.append((P, couple.w_rich(T, P) - w))
            except ValueError:
                pass
        for (P1, f1), (P2, f2) in zip(valides, valides[1:]):
            if f1 * f2 <= 0:
                return brentq(lambda P: couple.w_rich(T, P) - w, P1, P2)
        raise ValueError(f"pas d'equilibre a {T} degC pour w = {w}")

    for w in fractions:
        pressions[w] = [pression(T, w) for T in temperatures]

    def equilibre(T, P):
        """Fraction d'ammoniac a l'equilibre ; nan la ou ``w_rich`` refuse
        (aucune solution : l'ammoniac pur se condenserait)."""
        try:
            return couple.w_rich(T, P)
        except ValueError:
            return float("nan")

    T_fin = [20 + 0.5 * i for i in range(201)]
    w_bas = [equilibre(T, P_bas) for T in T_fin]
    w_haut = [equilibre(T, P_haut) for T in T_fin]
    print("premiere temperature avec equilibre sous P_haut :",
          next(T for T, w in zip(T_fin, w_haut) if w == w))
    riche = couple.w_rich(30, P_bas)
    T_min = brentq(lambda T: couple.w_poor(T, P_haut) - riche, 35, 130)
    pauvre_100 = couple.w_poor(100, P_haut)
    print(f"P_bas {P_bas:.1f} kPa  P_haut {P_haut:.1f} kPa  riche {riche:.3f}  "
          f"source minimale {T_min:.1f} degC  pauvre a 100 degC {pauvre_100:.3f}  "
          f"circulation {(1 - pauvre_100) / (riche - pauvre_100):.2f}  pauvre a 70 degC {couple.w_poor(70, P_haut):.3f}")

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    teintes = ["#c9a26b", "#b08a55", "#888888", "#4d7f9e", "#2a6f97"]
    for w, teinte in zip(fractions, teintes):
        g.plot(temperatures, pressions[w], color=teinte, label=f"{100 * w:.0f} % NH3")
    g.axhline(P_bas, color="#b03a2e", linestyle="--", linewidth=1)
    g.axhline(P_haut, color="#b03a2e", linestyle="--", linewidth=1)
    g.text(122, P_bas * 1.12, "évap. −10 °C", fontsize=8, color="#b03a2e", ha="right")
    g.text(122, P_haut * 1.12, "cond. 30 °C", fontsize=8, color="#b03a2e", ha="right")
    g.set_yscale("log")
    g.set_ylabel("Pression d'équilibre (kPa)")
    g.legend(frameon=False, fontsize=7, loc="upper left")

    d.plot(T_fin, [100 * w for w in w_bas], color="#2a6f97", label=f"sous {P_bas:.0f} kPa (évap. −10 °C)")
    d.plot(T_fin, [100 * w for w in w_haut], color="#c9a26b", label=f"sous {P_haut:.0f} kPa (cond. 30 °C)")
    d.axhline(100 * riche, color="#888888", linestyle="--", linewidth=1)
    d.plot([30], [100 * riche], marker="o", color="#2a6f97")
    d.plot([T_min], [100 * riche], marker="o", color="#b03a2e")
    d.annotate(f"absorbeur 30 °C : {100 * riche:.1f} %", (30, 100 * riche), (36, 100 * riche + 6), fontsize=8)
    d.annotate(f"source minimale {T_min:.0f} °C", (T_min, 100 * riche), (T_min + 5, 100 * riche + 3),
               fontsize=8, color="#b03a2e")
    d.set_ylim(20, 70)
    d.set_ylabel("Fraction massique de NH3 (%)")
    d.legend(frameon=False, fontsize=7, loc="lower left")
    for ax in (g, d):
        ax.set_xlabel("Température de la solution (°C)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_nh3_lino3_equilibre.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_echangeur_givrant_plot() -> None:
    """Page 002-thermodynamic_cycles/condenseur_evaporateur, section Frost,
    sous-section FrostedFinnedTubeHEX : la batterie de l'exemple (air a 5 degC,
    80 % HR, 0,60 kg/s ; Temper -55 a -25 degC, 0,5 kg/s ; pas de 60 s),
    prolongee a 60 min. Epaisseur et masse de givre, puissances sensible,
    latente et totale lues a chaque pas sur l'objet ``FrostedFinnedTubeHEX``."""
    from ThermodynamicCycles.Frost.FrostedFinnedTubeHEX import Object as FrostedHEX

    hx = FrostedHEX()
    hx.T_in_air, hx.HR_in, hx.m_a = 278.15, 0.80, 0.60
    hx.fluid_ref, hx.T_in_ref, hx.m_ref = "INCOMP::AS55", 248.15, 0.5
    hx.t = 60.0

    minutes, epaisseur, masse, q_tot, q_sens, q_lat = [], [], [], [], [], []
    for i in range(60):
        hx.calculate()
        minutes.append(i + 1)
        epaisseur.append(hx.delta_f * 1000)
        masse.append(hx.Frost * 1000)
        q_tot.append(hx.Q_total / 1000)
        q_sens.append(hx.Q_sens / 1000)
        q_lat.append(hx.Q_lat / 1000)
    for m in (1, 30, 60):
        k = m - 1
        print(f"{m:2d} min  givre {epaisseur[k]:.3f} mm  {masse[k]:.0f} g  "
              f"Q {q_tot[k]:.3f} kW (sens {q_sens[k]:.3f}, lat {q_lat[k]:.3f})")

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(minutes, epaisseur, color="#2a6f97")
    g.set_ylabel("Épaisseur de givre (mm)", color="#2a6f97")
    g2 = g.twinx()
    g2.plot(minutes, masse, color="#c9a26b", linestyle="--")
    g2.set_ylabel("Masse de givre (g)", color="#c9a26b")
    g2.spines[["top"]].set_visible(False)
    d.plot(minutes, q_tot, color="#2a6f97", label="totale")
    d.plot(minutes, q_sens, color="#c9a26b", label="sensible (air)")
    d.plot(minutes, q_lat, color="#b03a2e", label="latente (givre)")
    d.set_ylim(0, None)
    d.set_ylabel("Puissance (kW)")
    d.legend(frameon=False, fontsize=8, loc="center right")
    for ax in (g, d):
        ax.axvline(30, color="#888888", linestyle="--", linewidth=1)
        ax.set_xlabel("Durée de givrage (min)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_echangeur_givrant_temps.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_masse_interne_plot() -> None:
    """Page 003-batiment/enveloppe_orientee, section « Variante : orientation, couleur,
    inertie » (classe ``MasseInterne``) : l'atelier en bardage de l'exemple, vitrage au
    sud, avec 0 a 300 m2 de murs interieurs en beton de 20 cm (``deux_faces=True``) ;
    besoin de froid annuel (climatise) et temperature la plus haute de l'annee (sans
    climatisation) lus sur l'objet ``BuildingRC``. A 0 et 150 m2, la page imprime
    849 kWh / 29,2 degC et 480 kWh / 27,8 degC."""
    import numpy as np
    import pandas as pd
    import pvlib
    from Building.BuildingRC import BuildingRC, Fenetre
    from Building.enveloppe import MasseInterne, ParoiOrientee
    from Building.meteo import TemperatureExterieure
    from HeatTransfer.CompositeWall import Object as CompositeWall

    heures = pd.date_range("2025-01-01", periods=8760, freq="h", tz="Etc/GMT-1")
    milieu = heures + pd.Timedelta(minutes=30)
    t_ext = np.array(TemperatureExterieure(0.5, 7.0, 15.0, 27.0).t_horaire_C)
    lieu = pvlib.location.Location(45.7, 4.9, "Etc/GMT-1", 200.0)
    ghi = 0.6 * lieu.get_clearsky(milieu, model="haurwitz")["ghi"].to_numpy()
    soleil = pvlib.irradiance.erbs(ghi, lieu.get_solarposition(milieu)["zenith"].to_numpy(), milieu.dayofyear)
    meteo = pd.DataFrame({"temp_air": t_ext, "ghi": ghi, "dni": np.asarray(soleil["dni"]),
                          "dhi": np.asarray(soleil["dhi"]),
                          "ghi_infrared": 5.67e-8 * (t_ext + 273.15 - 12) ** 4}, index=heures)
    TOLE, ISOLANT, BETON = (50.0, 7800 * 480), (0.035, 30 * 1000), (1.75, 2300 * 920)

    def couches(surface, *liste, he=25.0):
        mur = CompositeWall(he=he, hi=3.0, A=surface)
        for epaisseur, (conductivite, capacite) in liste:
            mur.add_layer(epaisseur, conductivity=conductivite, capacite_volumique=capacite)
        return mur

    def atelier(masses=None, climatise=True, vitrage=180, toit=0.8):
        parois = [ParoiOrientee(couches(40 if azimut == vitrage else 60, (0.001, TOLE), (0.10, ISOLANT), (0.001, TOLE)),
                                azimut_deg=azimut, inclinaison_deg=90, absorptance=0.6, emissivite=0.9)
                  for azimut in (0, 90, 180, 270)]
        parois.append(ParoiOrientee(couches(200, (0.001, TOLE), (0.12, ISOLANT), (0.001, TOLE)),
                                    azimut_deg=0, inclinaison_deg=0, absorptance=toit, emissivite=0.9))
        parois.append(ParoiOrientee(couches(200, (0.10, ISOLANT), (0.15, BETON), he=1000.0),
                                    azimut_deg=0, inclinaison_deg=180, absorptance=0.0, temperature_imposee_C=12.0))
        zone = BuildingRC(volume_m3=800, t_ext_C=0.0, parois=parois, masses_internes=masses,
                          fenetres=[Fenetre(20.0, 1.6, azimut_deg=vitrage, inclinaison_deg=90, facteur_g=0.6)],
                          debit_renouv_m3h=400, apports_internes_W=1000, t_consigne_C=19.0, t_consigne_froid_C=26.0,
                          h_rad_int_W_m2K=5.0, fraction_convective_solaire=0.0)
        zone.calculer_ensoleillement(meteo, 45.7, 4.9, 200.0, albedo=0.2, decalage_position_min=30, modele_ciel="perez")
        zone.simuler_annee(jours_prechauffage=30, froid_actif=None if climatise else [False] * 8760)
        return zone

    surfaces = [0, 50, 100, 150, 200, 300]
    froid, chauffage, t_max = [], [], []
    for s in surfaces:
        masses = [MasseInterne(couches(s, (0.20, BETON), he=3.0), deux_faces=True)] if s else None
        z = atelier(masses=masses)
        froid.append(z.besoin_annuel_froid_kWh)
        chauffage.append(z.besoin_annuel_chauffage_kWh)
        t_max.append(max(atelier(masses=masses, climatise=False).t_zone_horaire_C))
        print(f"{s:4d} m2 : chauffage {chauffage[-1]:6.0f} kWh, froid {froid[-1]:4.0f} kWh, T max {t_max[-1]:.1f} degC")

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(surfaces, froid, marker="o", color="#2a6f97")
    g.set_ylabel("Besoin de froid annuel (kWh)")
    g.set_ylim(0, max(froid) * 1.1)
    d.plot(surfaces, t_max, marker="o", color="#c9a26b")
    d.set_ylabel("Température max. sans climatisation (°C)")
    for ax in (g, d):
        ax.axvline(150, color="#888888", linestyle="--", linewidth=1)
        ax.set_xlabel("Murs intérieurs en béton de 20 cm (m², une face)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "003_masse_interne_surface.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_avant_projet_batiment_plot() -> None:
    """Page 003-batiment/avant_projet, section « Exemple : une maison de 100 m2 »
    (classe ``avant_projet.Batiment``) : la maison de l'exemple, meteo fabriquee ;
    profil horaire ``zone.q_chauffage_horaire_W`` rendu par ``simuler`` : besoins
    mensuels (gauche) et monotone des puissances horaires (droite). Les sommes et
    les extremes redonnent la ligne de la page : 2 454 kWh / 1,3 kW de chauffage,
    641 kWh / 1,0 kW de froid."""
    import numpy as np
    import pandas as pd
    import pvlib
    from Building.avant_projet import Batiment, resultats, simuler
    from Building.meteo import TemperatureExterieure

    site = {"latitude": 45.7, "longitude": 4.9, "altitude": 200.0}
    heures = pd.date_range("2025-01-01", periods=8760, freq="h", tz="Etc/GMT-1")
    milieu = heures + pd.Timedelta(minutes=30)
    t_ext = np.array(TemperatureExterieure(0.5, 7.0, 15.0, 27.0).t_horaire_C)
    lieu = pvlib.location.Location(45.7, 4.9, "Etc/GMT-1", 200.0)
    zenith = lieu.get_solarposition(milieu)["zenith"].to_numpy()
    ghi = 0.6 * lieu.get_clearsky(milieu, model="haurwitz")["ghi"].to_numpy()
    soleil = pvlib.irradiance.erbs(ghi, zenith, milieu.dayofyear)
    meteo = pd.DataFrame({"temp_air": t_ext, "ghi": ghi, "dni": np.asarray(soleil["dni"]),
                          "dhi": np.asarray(soleil["dhi"]),
                          "ghi_infrared": 5.67e-8 * (t_ext + 273.15 - 12) ** 4}, index=heures)
    maison = Batiment(
        volume_m3=250.0,
        murs_m2={"N": 23.0, "E": 22.0, "S": 15.0, "O": 22.0},
        fenetres_m2={"N": 2.0, "E": 3.0, "S": 10.0, "O": 3.0},
        couches_mur="140|0.035|20|1030 ; 200|1.75|2300|920",
        u_fenetre_W_m2K=1.3, g_fenetre=0.6, fraction_cadre=0.25,
        toiture_m2=100.0, couches_toiture="300|0.035|20|1030 ; 13|0.25|825|1000",
        plancher_m2=100.0, type_plancher="sur_sol",
        couches_plancher="120|0.035|30|1450 ; 60|1.4|2000|1000", t_sous_plancher_C=12.0,
        cloisons_m2=80.0, couches_cloisons="72|0.25|300|1000",
        mitoyens_m2=0.0, couches_mitoyens="200|1.75|2300|920",
        absorptance_ext=0.6, emissivite_ext=0.9, albedo_sol=0.2, absorptance_solaire_int=0.6,
        h_conv_ext_W_m2K=20.0, h_conv_int_mur_W_m2K=2.7, h_conv_int_horizontal_W_m2K=1.7, h_rad_int_W_m2K=5.0,
        debit_renouv_m3h=100.0, apports_internes_W=400.0, fraction_radiative_apports=0.5,
        t_consigne_chaud_C=20.0, t_consigne_froid_C=26.0)

    zone = simuler(maison, meteo, site)
    r = resultats(zone)
    q = np.array(zone.q_chauffage_horaire_W)
    serie = pd.Series(q, index=heures)
    chaud_mois = serie.clip(lower=0).groupby(heures.month).sum() / 1000
    froid_mois = (-serie.clip(upper=0)).groupby(heures.month).sum() / 1000
    print(f"{len(q)} heures ; chauffage {chaud_mois.sum():.0f} kWh (resultats {r['besoin_chauffage_kWh']:.0f}), "
          f"froid {froid_mois.sum():.0f} kWh (resultats {r['besoin_froid_kWh']:.0f}), "
          f"max {q.max() / 1000:.2f} kW, min {q.min() / 1000:.2f} kW ; "
          f"heures de chauffage {(q > 0).sum()}, de froid {(q < 0).sum()}")
    print("chauffage par mois", chaud_mois.round(0).tolist())
    print("froid par mois", froid_mois.round(0).tolist())

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    mois = np.arange(1, 13)
    g.bar(mois - 0.2, chaud_mois.to_numpy(), width=0.4, color="#b03a2e", label="chauffage")
    g.bar(mois + 0.2, froid_mois.to_numpy(), width=0.4, color="#2a6f97", label="froid")
    g.set_xticks(mois, ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"])
    g.set_xlabel("Mois")
    g.set_ylabel("Besoin mensuel (kWh)")
    g.legend(frameon=False, fontsize=8)
    monotone = np.sort(q)[::-1] / 1000
    d.plot(np.arange(1, len(q) + 1), monotone, color="#2a6f97")
    d.axhline(0, color="#888888", linewidth=1)
    d.set_xlim(0, len(q))
    d.set_xlabel("Heures de l'année, classées")
    d.set_ylabel("Puissance horaire (kW, < 0 : froid)")
    for ax in (g, d):
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "003_avant_projet_profil_besoins.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_heat_exchange_element_plot() -> None:
    """Page 004-hydraulic/temperatures_reseau, section « Variante : bypass, temperature
    de depart, calorifuge » (classe ``network.HeatExchangeElement``) : le reseau de base
    de l'exemple (deux emetteurs en consigne ``"ua"``, 2 030 W/K, local a 20 degC,
    atelier au bout de 120 m), temperature de depart de 50 a 90 degC ; chaleur cedee
    par ``heat_to_fluid_W`` et temperature de retour par ``propagate_enthalpy``.
    La page imprime 99,9 / 93,4 kW et 57,5 degC a 80 degC, 66,7 / 62,3 kW et 45,1 degC
    a 60 degC."""
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Hydraulic.network import HeatExchangeElement, HydraulicNetwork, PipeElement

    def emetteur():
        return HeatExchangeElement(8.0, "ua", 2030.0, T_ambient=20 + 273.15)

    def chauffage(T_depart):
        net = HydraulicNetwork(fluid="water", T_K=T_depart + 273.15)
        net.add_node("départ", fixed_pressure=3.0e5)
        net.add_node("retour", fixed_pressure=2.7e5)
        net.add_node("entrée atelier")
        net.add_branch("bureaux", "départ", "retour", [emetteur()])
        net.add_branch("tuyau", "départ", "entrée atelier", [PipeElement(120, 0.0419)])
        net.add_branch("atelier", "entrée atelier", "retour", [emetteur()])
        return net

    def bilan(net, T_depart):
        r = net.solve()
        impose = {"départ": PropsSI("H", "T", T_depart + 273.15, "P", r.pressures["départ"], "water")}
        h = {n: impose["départ"] for n in net.nodes}
        for _ in range(10):
            chaleur = {}
            for nom, b in net.branches.items():
                for e in b.elements:
                    if isinstance(e, HeatExchangeElement):
                        chaleur[nom] = e.heat_to_fluid_W(r.flows[nom], h[b.from_node], r.pressures[b.from_node],
                                                         "water", P_out=r.pressures[b.to_node])
            h, _ = net.propagate_enthalpy(r, impose, chaleur)
        T = {n: PropsSI("T", "H", h[n], "P", r.pressures[n], "water") - 273.15 for n in net.nodes}
        return {n: -q / 1000 for n, q in chaleur.items()}, T

    departs = [50, 55, 60, 65, 70, 75, 80, 85, 90]
    bureaux, atelier, retour = [], [], []
    for td in departs:
        kW, T = bilan(chauffage(td), td)
        bureaux.append(kW["bureaux"])
        atelier.append(kW["atelier"])
        retour.append(T["retour"])
        print(f"{td} degC : bureaux {kW['bureaux']:.1f} kW, atelier {kW['atelier']:.1f} kW, retour {T['retour']:.1f} degC")

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(departs, bureaux, marker="o", color="#2a6f97", label="bureaux")
    g.plot(departs, atelier, marker="s", color="#c9a26b", label="atelier (120 m de tuyau)")
    g.set_ylabel("Chaleur cédée (kW)")
    g.legend(frameon=False, fontsize=8)
    d.plot(departs, retour, marker="o", color="#b03a2e")
    d.set_ylabel("Température de retour (°C)")
    for ax in (g, d):
        for x in (60, 80):
            ax.axvline(x, color="#888888", linestyle="--", linewidth=1)
        ax.set_xlabel("Température de départ (°C)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "004_reseau_emetteurs_temperature_depart.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_branch_state_plot() -> None:
    """Page 005-aeraulic/dimensionnement_gaines, section « Pieges et cas limites »
    (classe ``Balancing.BranchState``) : les trois branches de l'exemple (B1 120 Pa,
    B2 95 Pa, B3 70 Pa) ; perte de chaque branche lue sur ``BranchState.delta_p_pa``,
    perte a ajouter par ``Balancing.required_register_losses`` apres conversion en
    dictionnaire. La page imprime 0 / 25 / 50 Pa."""
    from ThermodynamicCycles.Aeraulic import Balancing, BranchState

    branches = [BranchState("B1", 120.0), BranchState("B2", 95.0), BranchState("B3", 70.0)]
    a_ajouter = Balancing.required_register_losses({b.name: b.delta_p_pa for b in branches})
    noms = [b.name for b in branches]
    pertes = [b.delta_p_pa for b in branches]
    ajouts = [a_ajouter[n] for n in noms]
    print(dict(zip(noms, ajouts)))

    plt.close("all")
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    ax.bar(noms, pertes, color="#2a6f97", label="perte de la branche (delta_p_pa)")
    ax.bar(noms, ajouts, bottom=pertes, color="#c9a26b", label="perte à ajouter par le registre")
    for i, (p, a) in enumerate(zip(pertes, ajouts)):
        ax.text(i, p / 2, f"{p:.0f} Pa", ha="center", va="center", color="white", fontsize=9)
        if a > 0:
            ax.text(i, p + a / 2, f"+{a:.0f} Pa", ha="center", va="center", fontsize=9)
    total = max(p + a for p, a in zip(pertes, ajouts))
    ax.axhline(total, color="#888888", linestyle="--", linewidth=1)
    ax.set_ylim(0, total * 1.3)
    ax.set_xlabel("Branche (BranchState.name)")
    ax.set_ylabel("Perte de charge (Pa)")
    ax.legend(frameon=False, fontsize=8, loc="upper right", ncol=2)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "005_registres_branches_equilibrage.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_retards_mesure_plot() -> None:
    """Page 013-simulation-temporelle/retards_mesure, section « Exemple : un départ qui
    passe de 50 à 70 °C » : tuyau de 200 m en DN 50 (diamètre 52,5 mm), 5 m³/h, sonde de
    40 s, pas de 1 s. Échelon au départ, température de l'eau en sortie de
    ``PlugFlowDelay`` (hold="backward") et mesure de ``FirstOrderLag``. Le temps de
    transport est lu sur ``delay_s`` ; les instants 312 s et 431 s de la page sont
    recalculés et repérés."""
    import math

    from ThermodynamicCycles.Signals.dynamics import FirstOrderLag, PlugFlowDelay

    debit_m3s = 5.0 / 3600
    tuyau = PlugFlowDelay(volume_m3=math.pi / 4 * 0.0525 ** 2 * 200.0, hold="backward")
    sonde = FirstOrderLag(tau_s=40.0)
    tuyau.update(0, 50.0, debit_m3s)
    sonde.update(0, 50.0)
    temps, depart, eau, mesure = [0], [50.0], [50.0], [50.0]
    for t in range(1, 901):
        temps.append(t)
        depart.append(70.0)
        eau.append(tuyau.update(t, 70.0, debit_m3s))
        mesure.append(sonde.update(t, eau[-1]))
    transport = tuyau.delay_s
    t_eau = next(t for t, v in zip(temps, eau) if v >= 69.9)
    t_mes = next(t for t, v in zip(temps, mesure) if v >= 69.0)
    print(f"transport {transport:.1f} s, eau à 70 °C {t_eau} s, mesure à 69 °C {t_mes} s")

    plt.close("all")
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    ax.step([-60] + temps, [50.0] + depart, where="post", color="#888888", linestyle="--",
            linewidth=1.2, label="départ (entrée du tuyau)")
    ax.plot(temps, eau, color="#2a6f97", linewidth=1.8,
            label="eau au bout du tuyau (PlugFlowDelay)")
    ax.plot(temps, mesure, color="#c9a26b", linewidth=1.8,
            label="mesure de la sonde (FirstOrderLag)")
    ax.axhline(69.0, color="#b03a2e", linewidth=0.8, linestyle=":")
    ax.plot([t_eau, t_mes], [70.0, 69.0], "o", color="#b03a2e", markersize=5)
    ax.annotate(f"{t_eau} s : l'eau arrive", (t_eau, 70.0), xytext=(t_eau - 250, 66.0),
                fontsize=8, color="#b03a2e", arrowprops=dict(arrowstyle="-", color="#b03a2e", lw=0.8))
    ax.annotate(f"{t_mes} s : mesure à 69 °C", (t_mes, 69.0), xytext=(t_mes + 60, 64.0),
                fontsize=8, color="#b03a2e", arrowprops=dict(arrowstyle="-", color="#b03a2e", lw=0.8))
    ax.set_xlim(-60, 900)
    ax.set_ylim(48, 72)
    ax.set_xlabel("Temps après l'échelon (s)")
    ax.set_ylabel("Température (°C)")
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "013_retards_echelon_tuyau_sonde.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_fluid_regime_plot() -> None:
    """Page 004-hydraulic/perte_pression_lineaire, section « Quel régime le calcul
    retient : detect_regime » (classe ``FluidRegime``) : eau pure, enthalpie de
    0 à 3 500 kJ/kg. À gauche, titre et régime rendus par ``detect_regime`` à
    10 bar (le cas « vapeur humide à 10 bar, titre 0,9 » de la page) ; à droite,
    carte du régime dans le plan (h, P) de 1 à 50 bar, avec les trois états
    d'eau de l'exemple. Régime et titre lus sur l'objet ``FluidRegime``."""
    import numpy as np
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Hydraulic.fluid_regime import detect_regime

    code = {"liquid": 0, "two_phase": 1, "gas": 2, "undetermined": 3}
    couleurs = ["#2a6f97", "#c9a26b", "#b03a2e", "#888888"]

    # Gauche : balayage en enthalpie à 10 bar
    P10 = 10e5
    h_g = np.linspace(100e3, 3500e3, 341)
    reg_g, x_g = [], []
    for h in h_g:
        r = detect_regime("Water", P10, h)
        reg_g.append(r.regime)
        x_g.append(r.quality)
    h09 = PropsSI("H", "P", P10, "Q", 0.9, "Water")
    r09 = detect_regime("Water", P10, h09)
    print("10 bar, titre 0,9 : h = %.1f kJ/kg -> %s, titre = %r"
          % (h09 / 1e3, r09.regime, r09.quality))
    hl = PropsSI("H", "P", P10, "Q", 0, "Water")
    hv = PropsSI("H", "P", P10, "Q", 1, "Water")
    print("10 bar : h' = %.1f kJ/kg, h'' = %.1f kJ/kg" % (hl / 1e3, hv / 1e3))
    print("régimes rencontrés à 10 bar :", sorted(set(reg_g)))

    # Droite : carte (h, P)
    h_d = np.linspace(100e3, 3500e3, 171)
    P_d = np.geomspace(1e5, 50e5, 80)
    carte = np.empty((len(P_d), len(h_d)))
    for i, P in enumerate(P_d):
        for j, h in enumerate(h_d):
            carte[i, j] = code[detect_regime("Water", P, h).regime]
    print("codes rencontrés sur la carte :", sorted(set(carte.ravel().tolist())))

    points = [
        ("eau 3 bar, 60 °C", 3e5, PropsSI("H", "P", 3e5, "T", 333.15, "Water")),
        ("vapeur 42 bar, 454 °C", 42e5, PropsSI("H", "P", 42e5, "T", 727.6, "Water")),
        ("10 bar, titre 0,9", P10, h09),
    ]
    for nom, P, h in points:
        r = detect_regime("Water", P, h)
        print("%-24s h = %7.1f kJ/kg  %s  titre=%r" % (nom, h / 1e3, r.regime, r.quality))

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    hk = h_g / 1e3
    titre = [1.0 if rg == "gas" else (0.0 if rg == "liquid" else x)
             for rg, x in zip(reg_g, x_g)]
    g.plot(hk, titre, color="#888888", linewidth=1)
    for nom_reg, lib in (("liquid", "liquid (titre pris à 0)"),
                         ("two_phase", "two_phase (titre rendu)"),
                         ("gas", "gas (titre pris à 1)")):
        sel = [k for k, rg in enumerate(reg_g) if rg == nom_reg]
        g.scatter(hk[sel], [titre[k] for k in sel], s=6, color=couleurs[code[nom_reg]],
                  label=lib, zorder=3)
    g.plot([h09 / 1e3], [0.9], marker="o", markersize=8, markerfacecolor="none",
           markeredgecolor="black", linestyle="none")
    g.annotate("titre 0,9 (exemple)", (h09 / 1e3, 0.9), xytext=(1500, 0.95),
               fontsize=8, arrowprops=dict(arrowstyle="-", color="#888888"))
    g.set_xlabel("Enthalpie massique h (kJ/kg)")
    g.set_ylabel("Titre de vapeur à 10 bar (-)")
    g.set_ylim(-0.05, 1.1)
    g.legend(frameon=False, fontsize=8, loc="lower right")

    from matplotlib.colors import ListedColormap
    d.pcolormesh(h_d / 1e3, P_d / 1e5, carte, cmap=ListedColormap(couleurs),
                 vmin=-0.5, vmax=3.5, shading="nearest", alpha=0.35)
    for nom, P, h in points:
        d.plot(h / 1e3, P / 1e5, marker="o", color="black", markersize=5)
        d.annotate(nom, (h / 1e3, P / 1e5), xytext=(5, 4), textcoords="offset points",
                   fontsize=8)
    d.set_yscale("log")
    d.text(300, 1.4, "liquid", color="#2a6f97", fontsize=9)
    d.text(1700, 1.4, "two_phase", color="#c9a26b", fontsize=9)
    d.text(3100, 1.4, "gas", color="#b03a2e", fontsize=9)
    d.set_xlabel("Enthalpie massique h (kJ/kg)")
    d.set_ylabel("Pression P (bar)")
    for ax in (g, d):
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "004_regime_eau_detect_regime.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_exergy_environment_plot() -> None:
    """Page 002-thermodynamic_cycles/exergie, section « Exemple : un compresseur
    d'air » (classe ``Environment``) : le compresseur de la page (1 kg/s d'air
    aspire a 20 degC, 1 -> 8 bar, eta_is 0,75), sa variante refroidie a 80 degC
    et l'installation compresseur + vanne 8 -> 6 bar, recalcules avec un etat
    mort ``Environment(T0)`` de 263,15 a 308,15 K (P0 = 1 atm). Les machines ne
    changent pas : seul T0 bouge. psi et I lus sur ``ControlRegion`` et
    ``PlantExergyAnalysis``."""
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Compressor import Compressor
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.FluidPort.FluidPort import FluidPort
    from ThermodynamicCycles.Exergy import Environment
    from ThermodynamicCycles.Exergy.ExergyBalance import ControlRegion, PlantExergyAnalysis

    SOURCE = Source.Object()
    SOURCE.fluid, SOURCE.Pi_bar, SOURCE.Ti_degC, SOURCE.F = "air", 1.01325, 20, 1.0
    SOURCE.calculate()

    COMP = Compressor.Object()
    Fluid_connect(COMP.Inlet, SOURCE.Outlet)
    COMP.HP_bar, COMP.eta_is = 8, 0.75
    COMP.calculate()

    COMP_R = Compressor.Object()
    Fluid_connect(COMP_R.Inlet, SOURCE.Outlet)
    COMP_R.HP_bar, COMP_R.eta_is, COMP_R.Tdischarge_target = 8, 0.75, 80
    COMP_R.calculate()

    aval = FluidPort()
    aval.fluid, aval.P, aval.h, aval.F = "air", 6e5, COMP.Outlet.h, COMP.Outlet.F

    t0_degC = [-10, -5, 0, 5, 10, 15, 20, 25, 30, 35]
    psi_c, psi_r, psi_u, i_c, i_r, i_v = [], [], [], [], [], []
    for t in t0_degC:
        env = Environment(T0=t + 273.15)
        bilan = ControlRegion("compresseur", env)
        bilan.add_inlet(COMP.Inlet, "in")
        bilan.add_outlet(COMP.Outlet, "out")
        bilan.add_work_input(COMP.Q_comp, "arbre")
        bilan.set_product(["in", "out"])
        bilan.calculate()

        bilan_r = ControlRegion("compresseur refroidi", env)
        bilan_r.add_inlet(COMP_R.Inlet, "in")
        bilan_r.add_outlet(COMP_R.Outlet, "out")
        bilan_r.add_work_input(COMP_R.Q_comp, "arbre")
        bilan_r.add_heat(-COMP_R.Q_losses, None, "refroidissement")
        bilan_r.set_product(["in", "out"])
        bilan_r.calculate()

        vanne = ControlRegion("vanne", env)
        vanne.add_inlet(COMP.Outlet, "in")
        vanne.add_outlet(aval, "out")
        vanne.calculate()

        usine = PlantExergyAnalysis("air comprimé", env)
        usine.add_region(bilan).add_region(vanne)
        usine.set_plant_fuel(COMP.Q_comp)
        usine.calculate()

        psi_c.append(bilan.psi)
        psi_r.append(bilan_r.psi)
        psi_u.append(usine.psi)
        i_c.append(bilan.I / 1000)
        i_r.append(bilan_r.I / 1000)
        i_v.append(vanne.I / 1000)
        print(f"T0 = {t:4d} degC  psi comp {bilan.psi:.3f}  psi refroidi {bilan_r.psi:.3f}  "
              f"psi usine {usine.psi:.3f}  I comp {bilan.I/1e3:6.1f}  I refr {bilan_r.I/1e3:6.1f}  "
              f"I vanne {vanne.I/1e3:5.1f} kW")

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot(t0_degC, psi_c, marker="o", color="#2a6f97", label="compresseur")
    g.plot(t0_degC, psi_u, marker="s", color="#c9a26b", label="installation (compresseur + vanne)")
    g.plot(t0_degC, psi_r, marker="^", color="#b03a2e", label="compresseur refroidi à 80 °C")
    g.set_ylabel("Rendement exergétique ψ (–)")
    g.set_ylim(0, 1)
    g.legend(frameon=False, fontsize=8, loc="lower left")
    d.plot(t0_degC, i_r, marker="^", color="#b03a2e", label="compresseur refroidi à 80 °C")
    d.plot(t0_degC, i_c, marker="o", color="#2a6f97", label="compresseur")
    d.plot(t0_degC, i_v, marker="s", color="#c9a26b", label="vanne 8 → 6 bar")
    d.set_ylabel("Irréversibilité I (kW)")
    d.set_ylim(bottom=0)
    d.legend(frameon=False, fontsize=8, loc="upper left")
    for ax in (g, d):
        ax.axvline(20, color="#888888", linestyle="--", linewidth=1)
        ax.set_xlabel("Température de l'état mort T0 (°C)")
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_exergie_etat_mort.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_network_elements_plot() -> None:
    """Page 004-hydraulic/resolution_circuit, section « Réseau maillé ou bouclé :
    le solveur nodal » (liste des classes du module ``network``) : perte de charge
    ``dp(m, ctx)`` de chaque élément en fonction du débit, propriétés prises sur
    ``HydraulicNetwork``.
    Gauche : eau à 20 °C (``HydraulicNetwork(fluid="water", T_K=293.15)``), tout sur
    DN 50 (d = 0,05 m) ; le ``KvElement`` de Kv 1,5/√0,08 = 5,30 est le départ
    proche de l'exemple de la page (8 kPa à 1,5 m³/h). Les tés lisent leur débit
    combiné sur une branche ``C`` qui porte deux fois le débit tracé (q = 0,5).
    Droite : air (``HydraulicNetwork(rho=1.2, mu=1.8e-5)``, propriétés indiquées
    par la docstring de ``DuctElement``), gaine Ø 315 mm."""
    from ThermodynamicCycles.Hydraulic.network import (
        HydraulicNetwork, FlowContext, KvElement, CurvedBendElement,
        EdgedBendElement, CoilElement, AreaChangeElement, TeeElement,
        ModelLossElement, ControlValveElement, ThreeWayValveElement,
        DuctElement, AshraeFittingElement, AshraeTeeElement)
    from ThermodynamicCycles.Hydraulic import GateValve
    from ThermodynamicCycles.Valve3Way import Valve3Way

    # ---- eau, DN 50 ------------------------------------------------------
    net = HydraulicNetwork(fluid="water", T_K=293.15)
    rho, mu = net.rho, net.mu
    d = 0.05
    vanne = GateValve.Object()
    vanne.d_hyd = d
    v3v = Valve3Way.Object()
    v3v.Kvs, v3v.alpha = 10.0, 0.5
    eau = [
        ("KvElement, Kv 5,30 (exemple)", KvElement(1.5 / 0.08 ** 0.5)),
        ("ControlValveElement, Kvs 10, 70 %", ControlValveElement(10.0, opening=0.7)),
        ("ThreeWayValveElement, Kvs 10, α 0,5", ThreeWayValveElement(v3v, "direct")),
        ("ModelLossElement (GateValve)", ModelLossElement(vanne)),
        ("TeeElement, dérivation (q 0,5)",
         TeeElement("diverging_side", d, common="C", side="S")),
        ("AreaChangeElement, 100 → 50 mm", AreaChangeElement(0.10, d)),
        ("EdgedBendElement, 90°", EdgedBendElement(d)),
        ("CurvedBendElement, R/D 1,5", CurvedBendElement(d)),
        ("CoilElement, 1 spire R/D 5", CoilElement(d)),
    ]
    q_eau = [0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0, 10.0, 12.0]   # m3/h
    dp_eau = {nom: [] for nom, _ in eau}
    for q in q_eau:
        m = q * rho / 3600.0
        ctx = FlowContext(rho, mu, {"C": 2.0 * m, "S": m})
        for nom, el in eau:
            dp_eau[nom].append(el.dp(m, ctx) / 1000.0)

    # ---- air, gaine 315 mm ----------------------------------------------------
    air = HydraulicNetwork(rho=1.2, mu=1.8e-5)
    da = 0.315
    elts_air = [
        ("DuctElement, 10 m", DuctElement(10.0, d=da)),
        ("AshraeFittingElement, coude CD3-1",
         AshraeFittingElement("EdgedBend", d=da, model="ashrae", ashrae_code="CD3-1")),
        ("AshraeTeeElement ED5-1, dérivation 200 mm (q 0,5)",
         AshraeTeeElement("branch", "ED5-1", d_common=da, d_branch=0.2,
                          common="C", branch="B", area_ratio_straight=1.0)),
    ]
    q_air = [500, 1000, 1500, 2000, 2500, 3000, 3500, 4000]          # m3/h
    dp_air = {nom: [] for nom, _ in elts_air}
    for q in q_air:
        m = q * air.rho / 3600.0
        ctx = FlowContext(air.rho, air.mu, {"C": 2.0 * m, "B": m})
        for nom, el in elts_air:
            dp_air[nom].append(el.dp(m, ctx))

    for nom, v in dp_eau.items():
        print(f"{nom:42s}", " ".join(f"{x:8.3f}" for x in v))
    for nom, v in dp_air.items():
        print(f"{nom:42s}", " ".join(f"{x:8.2f}" for x in v))

    couleurs = ["#2a6f97", "#c9a26b", "#b03a2e", "#888888"]
    styles = ["-", "--", ":"]
    marques = ["o", "s", "^", "D", "v", "P", "X", "<", ">"]
    plt.close("all")
    fig, (g, dr) = plt.subplots(1, 2, figsize=(10, 3.6))
    for i, (nom, v) in enumerate(dp_eau.items()):
        g.plot(q_eau, v, marker=marques[i], markersize=4,
               color=couleurs[i % 4], linestyle=styles[i // 4 % 3], label=nom)
    g.plot([1.5], [dp_eau[eau[0][0]][2]], "o", markersize=9, mfc="none", color="#b03a2e")
    g.set_xscale("log")
    g.set_yscale("log")
    g.set_xlabel("Débit d'eau (m³/h)")
    g.set_ylabel("Perte de charge (kPa)")
    g.set_title("Eau à 20 °C, DN 50", fontsize=9)
    g.set_xticks([0.5, 1, 2, 5, 10], ["0,5", "1", "2", "5", "10"])
    g.legend(frameon=False, fontsize=7, ncol=2, loc="upper center",
             bbox_to_anchor=(0.5, -0.2))
    for i, (nom, v) in enumerate(dp_air.items()):
        dr.plot(q_air, v, marker=marques[i], markersize=4, color=couleurs[i], label=nom)
    dr.set_xlabel("Débit d'air (m³/h)")
    dr.set_ylabel("Perte de charge (Pa)")
    dr.set_title("Air (ρ 1,2 kg/m³), gaine Ø 315 mm", fontsize=9)
    dr.legend(frameon=False, fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.2))
    for ax in (g, dr):
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "004_elements_reseau_perte_debit.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_signal_link_plot() -> None:
    """Page 002-thermodynamic_cycles/capteur_signaux, section Signals / Classe
    SignalLink : montage de l'exemple (SOURCE d'air 1,01325 bar, 1 kg/s ->
    SENSOR en 'Température' -> SignalLink vers Ti_degC de CIBLE, eau 2 bar,
    1 kg/s, 10 degC), temperature de SOURCE de 0 a 60 degC. A gauche : valeur
    recue par CIBLE selon la valeur emise par le capteur. A droite : enthalpie
    du port de sortie de CIBLE, avec propagate(recompute=True) et avec
    propagate(recompute=False) sur une CIBLE deja calculee a 10 degC."""
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Sensor import Sensor
    from ThermodynamicCycles.Signals import Signals

    def cible(calculee):
        c = Source.Object()
        c.fluid, c.Pi_bar, c.F, c.Ti_degC = "water", 2, 1, 10
        if calculee:
            c.calculate()
        return c

    temperatures = [0, 10, 20, 25, 30, 40, 50, 60]
    emis, recu, h_avec, h_sans = [], [], [], []
    for t in temperatures:
        source = Source.Object()
        source.Pi_bar, source.Ti_degC, source.fluid, source.F = 1.01325, t, "air", 1
        source.calculate()
        capteur = Sensor.Object()
        capteur.Inlet = source.Outlet
        capteur.measurement_type = "Température"
        capteur.calculate()

        c1 = cible(False)
        Signals.SignalLink(source=capteur, src_attr="temperature_degC",
                           target=c1, tgt_attr="Ti_degC").propagate(recompute=True)
        c2 = cible(True)
        Signals.SignalLink(source=capteur, src_attr="temperature_degC",
                           target=c2, tgt_attr="Ti_degC").propagate(recompute=False)
        emis.append(capteur.temperature_degC)
        recu.append(c1.Ti_degC)
        h_avec.append(c1.Outlet.h / 1000)
        h_sans.append(c2.Outlet.h / 1000)
        if t == 25:
            print("25 degC : emis", capteur.temperature_degC, "recu", c1.Ti_degC,
                  "h avec", c1.Outlet.h, "h sans", c2.Outlet.h, "Ti sans", c2.Ti_degC)

    print("emis", emis)
    print("recu", recu)
    print("h avec", h_avec)
    print("h sans", h_sans)

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    g.plot([0, 60], [0, 60], color="#888888", linestyle="--", linewidth=1,
           label="première bissectrice")
    g.plot(emis, recu, marker="o", linestyle="none", color="#2a6f97",
           label="Ti_degC reçu par CIBLE")
    g.annotate("exemple : 25 °C", (emis[3], recu[3]), xytext=(32, 12),
               fontsize=8, color="#b03a2e",
               arrowprops=dict(arrowstyle="->", color="#b03a2e"))
    g.set_xlabel("Température émise par le capteur (°C)")
    g.set_ylabel("Ti_degC reçu par CIBLE (°C)")
    g.legend(frameon=False, fontsize=8, loc="upper left")
    d.plot(recu, h_avec, marker="o", color="#2a6f97",
           label="propagate(recompute=True)")
    d.plot(emis, h_sans, marker="s", color="#c9a26b",
           label="propagate(recompute=False),\nCIBLE calculée avant à 10 °C")
    d.set_xlabel("Température transmise (°C)")
    d.set_ylabel("Enthalpie de sortie de CIBLE (kJ/kg)")
    d.legend(frameon=False, fontsize=8, loc="upper left")
    for ax in (g, d):
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_lien_signal_temperature.svg", format="svg", bbox_inches="tight")
    plt.close("all")


def generate_courbe_plr_plot() -> None:
    """Page 002-thermodynamic_cycles/groupe_froid_charge_partielle, section Cas limites
    (``CourbePLR``) : la courbe de l'exemple (groupe a vis, 9 points ASHRAE 2024
    ch. 43 fig. 13, plr_coupure = 0,10), taux de charge balaye de 0 a 1.
    A gauche, ``CourbePLR.facteur`` (EER / EER nominal) ; a droite, la puissance
    du compresseur en % de sa puissance nominale, lue sur
    ``GroupeFroidChargePartielle.calculer`` (EER nominal 5, 1 000 kW), avec les
    14 points de controle de la page. Zones : arret (PLR <= 0,10), facteur
    extrapole a plat (0,10 < PLR < 0,15)."""
    from ThermodynamicCycles.ChillerPerf.part_load import CourbePLR, GroupeFroidChargePartielle

    releve = [(15, 23.9), (25, 29.7), (35, 36.1), (45, 42.6), (55, 51.3),
              (65, 60.7), (75, 71.4), (85, 82.3), (100, 100.0)]
    courbe = CourbePLR([(q / 100, q / w) for q, w in releve], plr_coupure=0.10)
    groupe = GroupeFroidChargePartielle(eer_nominal=5.0, courbe=courbe,
                                        puissance_aux_fixe_kW=8.0, puissance_aux_variable_kW=12.0)
    capacite = 1000.0
    controle = {18: 25.6, 22: 27.8, 28: 31.7, 32: 34.1, 42: 40.8, 48: 45.4, 52: 48.9, 58: 53.8,
                62: 57.7, 68: 63.8, 72: 68.1, 78: 74.7, 82: 78.9, 88: 85.7}

    coupure = courbe.plr_coupure
    plr_min, _ = courbe.points_mesures
    plrs = [k / 1000 for k in range(0, 1001)]
    facteurs = [courbe.facteur(p) for p in plrs]
    pw_nom = capacite / groupe.eer_nominal
    puissance = [100 * groupe.calculer(p * capacite, capacite)["w_comp_kW"] / pw_nom for p in plrs]

    plr_pts = [q / 100 for q, _ in releve]
    fac_pts = [courbe.facteur(p) for p in plr_pts]

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    # coupure : tracer le saut sans relier 0 et la valeur extrapolée
    x_arret = [p * 100 for p in plrs if p <= coupure]
    x_marche = [p * 100 for p in plrs if p > coupure]
    g.plot(x_arret, [facteurs[i] for i, p in enumerate(plrs) if p <= coupure], color="#2a6f97")
    g.plot(x_marche, [facteurs[i] for i, p in enumerate(plrs) if p > coupure], color="#2a6f97",
           label="facteur interpolé")
    g.plot([p * 100 for p in plr_pts], fac_pts, "o", color="#c9a26b", label="9 points saisis")
    g.axhline(1.0, color="#888888", lw=0.8, ls="--")
    g.set_ylabel("Facteur EER / EER nominal (–)")
    g.set_ylim(0, 1.2)
    g.legend(frameon=False, fontsize=8, loc="lower right")

    d.plot(x_arret, [puissance[i] for i, p in enumerate(plrs) if p <= coupure], color="#2a6f97")
    d.plot(x_marche, [puissance[i] for i, p in enumerate(plrs) if p > coupure], color="#2a6f97",
           label="modèle")
    d.plot([q for q, _ in releve], [w for _, w in releve], "o", color="#c9a26b", label="points saisis")
    d.plot(list(controle), list(controle.values()), "x", color="#b03a2e", label="points de contrôle")
    d.plot([0, 100], [0, 100], color="#888888", lw=0.8, ls="--", label="EER constant")
    d.set_ylabel("Puissance compresseur (% nominale)")
    d.set_ylim(0, 105)
    d.legend(frameon=False, fontsize=8, loc="upper left")

    for ax in (g, d):
        ax.axvspan(0, coupure * 100, color="#b03a2e", alpha=0.12)
        ax.axvspan(coupure * 100, plr_min * 100, color="#c9a26b", alpha=0.18)
        ax.set_xlim(0, 100)
        ax.set_xlabel("Taux de charge (%)")
        ax.spines[["top", "right"]].set_visible(False)
    g.text(1, 1.1, "arrêt", fontsize=8, color="#b03a2e")
    fig.tight_layout()
    fig.savefig(IMAGES / "002_courbe_plr_facteur.svg", format="svg", bbox_inches="tight")
    plt.close("all")

    # contrôles imprimés
    print("f(0.10)", courbe.facteur(0.10), "f(0.12)", courbe.facteur(0.12), "f(0.15)", courbe.facteur(0.15))
    print("f(0.5)", courbe.facteur(0.5), "EER", 5 * courbe.facteur(0.5))
    i_max = max(range(len(plrs)), key=lambda i: facteurs[i])
    print("max facteur", facteurs[i_max], "à", plrs[i_max])
    r = groupe.calculer(120, capacite)
    print("120 kW w_comp", r["w_comp_kW"])
    for q in (12, 22, 52, 72, 88):
        print(q, 100 * groupe.calculer(q * 10.0, capacite)["w_comp_kW"] / pw_nom)


def generate_reseau_thermique_ports_plot() -> None:
    """Page 001-heat_transfer/reseau_thermique, section « Paramètres à personnaliser »
    (HeatPort, SurfaceResistance, FixedHeatFlow) : la paroi de l'exemple (10 m²,
    -10 / 20 °C) avec ses deux films d'air écrits en ``SurfaceResistance``
    (1/23 et 1/8 m².K/W). À gauche, les températures lues aux ``HeatPort`` le long
    de la paroi (redonnent 91,50 W et -9,60 / -8,29 / 18,62 / 18,86 °C). À droite,
    un ``FixedHeatFlow`` posé sur le port de la face intérieure (apport absorbé
    par la surface : radiateur adossé, tache solaire), de 0 à 500 W, pour deux
    résistances superficielles intérieures : température de la face et flux sortant
    vers l'extérieur, lus sur le réseau résolu."""
    from HeatTransfer.ThermalNetwork import (FixedTemperature, FixedHeatFlow, SurfaceResistance,
                                             ConductionLayer, Heat_connect, ThermalNetwork)

    def paroi(R_si, Q_apport=None):
        ext, interieur = FixedTemperature(-10), FixedTemperature(20)
        couches = [SurfaceResistance(1 / 23, 10),
                   ConductionLayer(0.20, 10, material="Parpaings creux"),
                   ConductionLayer(0.10, 10, material="Laine de verre"),
                   ConductionLayer(0.013, 10, material="Plâtre"),
                   SurfaceResistance(R_si, 10)]
        Heat_connect(ext.port, couches[0].port_a)
        for a, b in zip(couches, couches[1:]):
            Heat_connect(a.port_b, b.port_a)
        Heat_connect(couches[-1].port_b, interieur.port)
        apport = None
        if Q_apport is not None:
            apport = FixedHeatFlow(Q_apport)
            Heat_connect(apport.port, couches[-1].port_a)   # face intérieure
        ThermalNetwork(ext).solve()
        return ext, interieur, couches, apport

    # Gauche : profil aux HeatPort
    ext, interieur, couches, _ = paroi(1 / 8)
    ports = [couches[0].port_a] + [c.port_b for c in couches]
    T_ports = [p.T_degC for p in ports]
    epaisseurs = [0.0, 0.20, 0.10, 0.013, 0.0]
    x = [0.0]
    for e in epaisseurs:
        x.append(x[-1] + e)
    # films d'air dessinés sur 2 cm pour être visibles
    x_aff = [-0.02, 0.0, 0.20, 0.30, 0.313, 0.333]
    print("Déperdition", interieur.Q_W, "W ; ports", [round(t, 2) for t in T_ports])

    # Droite : FixedHeatFlow sur la face intérieure
    apports = [0, 50, 100, 150, 200, 250, 300, 350, 400, 450, 500]
    cas = {}
    for R_si in (1 / 8, 0.25):
        ts, qe = [], []
        for q in apports:
            e, i, c, ap = paroi(R_si, q)
            ts.append(ap.T_degC)
            qe.append(-e.Q_W)   # flux reçu par l'extérieur
        cas[R_si] = (ts, qe)
        print("R_si", R_si, "T face", [round(t, 2) for t in ts], "Q ext", [round(v, 2) for v in qe])

    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.6))
    for x0, x1, nom in ((0.0, 0.20, "parpaings"), (0.20, 0.30, "laine de verre"), (0.30, 0.313, "")):
        g.axvspan(x0, x1, color="#888888", alpha=0.10 if nom != "laine de verre" else 0.22)
        if nom:
            g.text((x0 + x1) / 2, 21.5, nom, ha="center", fontsize=8, color="#555555")
    g.plot(x_aff, T_ports, marker="o", color="#2a6f97")
    decalages = [(-6, 8), (4, 8), (2, 8), (-30, -4), (-4, -14), (5, -3)]
    for xi, t, dxy in zip(x_aff, T_ports, decalages):
        g.annotate(f"{t:.2f}".replace(".", ","), (xi, t), textcoords="offset points", xytext=dxy,
                   fontsize=7.5, color="#2a6f97")
    g.set_ylim(-13, 24)
    g.set_xlabel("Position dans la paroi (m), films d'air sur 2 cm")
    g.set_ylabel("Température au HeatPort (°C)")
    g.set_title(f"Paroi de l'exemple : {interieur.Q_W:.2f} W".replace(".", ","), fontsize=10)

    couleurs = {1 / 8: "#2a6f97", 0.25: "#c9a26b"}
    for R_si, (ts, qe) in cas.items():
        d.plot(apports, ts, marker="o", color=couleurs[R_si],
               label=f"R_si = {R_si:.3f} m².K/W".replace(".", ",", 1) + ("  (h = 8, exemple)" if R_si == 1 / 8 else ""))
    d.axhline(20, color="#888888", lw=0.8, ls="--")
    d.text(330, 19.3, "air intérieur 20 °C", fontsize=8, color="#888888")
    d.annotate(f"{cas[1 / 8][0][0]:.2f} °C (exemple)".replace(".", ","), (0, cas[1 / 8][0][0]),
               textcoords="offset points", xytext=(8, -14), fontsize=8, color="#2a6f97")
    d.set_xlabel("Apport imposé FixedHeatFlow sur la face intérieure (W)")
    d.set_ylabel("Température de la face intérieure (°C)")
    d.legend(fontsize=8, frameon=False, loc="upper left")
    for ax in (g, d):
        ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "001_reseau_thermique_ports_flux_impose.svg", format="svg", bbox_inches="tight")


def generate_ipmvp_reference_suivi_plot() -> None:
    """Exemple de 007-ipmvp/exemples : relevés, modèle de référence prolongé sur le suivi, économie."""
    import contextlib
    import io
    from datetime import datetime

    import numpy as np
    import pandas as pd
    from IPMVP.IPMVP import Mathematical_Models

    rng = np.random.default_rng(2024)
    mois = pd.date_range("2017-01-01", "2022-12-01", freq="MS")
    dju_normal = {1: 430, 2: 360, 3: 300, 4: 190, 5: 90, 6: 20,
                  7: 0, 8: 0, 9: 40, 10: 160, 11: 300, 12: 400}
    dju = np.array([dju_normal[m.month] for m in mois]) * rng.normal(1, 0.10, len(mois))
    dju = dju.clip(min=0)
    conso = 8000 + 52 * dju + rng.normal(0, 900, len(mois))
    conso[mois >= datetime(2021, 1, 1)] *= 0.85
    conso[mois == datetime(2018, 3, 1)] *= 2.5
    df = pd.DataFrame({"DJU": dju.round(1), "Consommation_kWh": conso.round(0)}, index=mois)
    X, y = df[["DJU"]], df["Consommation_kWh"]
    with contextlib.redirect_stdout(io.StringIO()):
        (y_pred, df_bl, _, _, y_pred_report, _, _, _, df_savings) = Mathematical_Models(
            y, X,
            datetime(2017, 1, 1), datetime(2020, 12, 1),
            datetime(2021, 1, 1), datetime(2022, 12, 1),
            degree=1, seuil_z_scores=3, site="exemple_site",
            imposed_intercept=None, niveau_confiance=0.8, print_report=False,
        )
    b0, b1 = float(df_bl.loc["coef_const", "ANTE-POST"]), float(df_bl.loc["coef_DJU", "ANTE-POST"])
    suivi = df.loc["2021-01-01":"2022-12-01"]
    ref = df.loc["2017-01-01":"2020-12-01"]
    exclu = ref.index.difference(y_pred.index)
    gardes = ref.drop(exclu)
    pred_suivi = b0 + b1 * suivi["DJU"]
    releve = float(df_savings.loc["Relevé de consommation", "ANTE-POST"])
    prediction = float(df_savings.loc["Prédiction", "ANTE-POST"])
    pct = float(df_savings.loc["pourcentage d'économie>0", "ANTE-POST"])
    assert abs(suivi["Consommation_kWh"].sum() - releve) < 1
    assert abs(pred_suivi.sum() - prediction) < 1, (pred_suivi.sum(), prediction)
    print(f"référence {len(gardes)} mois, exclus {list(exclu.strftime('%Y-%m'))}")
    print(f"modèle {b0:.1f} + {b1:.3f} DJU ; suivi relevé {releve:.0f} prédit {prediction:.2f} -> {pct:.2f} %")

    bleu, orange, gris, rouge = "#2b6cb0", "#dd6b20", "#4a5568", "#c53030"
    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 4.4), gridspec_kw={"width_ratios": [1.6, 1]})
    g.axvspan(datetime(2017, 1, 1), datetime(2020, 12, 31), color="#ebf4ff", zorder=0)
    g.axvspan(datetime(2021, 1, 1), datetime(2022, 12, 31), color="#fffaf0", zorder=0)
    g.plot(ref.index, ref["Consommation_kWh"] / 1000, "o-", color=gris, ms=3, lw=0.8,
           label="relevés, référence")
    g.plot(exclu, [39.3] * len(exclu), "x", color=rouge, ms=8, mew=2,
           label="relevé exclu (z-score)")
    g.plot(y_pred.index, y_pred.iloc[:, 0] / 1000, color=bleu, lw=1.2, label="modèle sur la référence")
    g.plot(suivi.index, pred_suivi / 1000, "--", color=bleu, lw=1.2,
           label="modèle appliqué aux DJU du suivi")
    g.plot(suivi.index, suivi["Consommation_kWh"] / 1000, "o-", color=orange, ms=3, lw=0.8,
           label="relevés, suivi")
    g.fill_between(suivi.index, suivi["Consommation_kWh"] / 1000, pred_suivi / 1000,
                   where=pred_suivi >= suivi["Consommation_kWh"], color=orange, alpha=0.25,
                   label=f"économie : {pct:.2f} %".replace(".", ","))
    g.set_ylim(0, 40)
    g.text(datetime(2018, 12, 15), 1.0, "période de référence", ha="center", va="bottom", fontsize=8, color=bleu)
    g.text(datetime(2021, 12, 31), 1.0, "période de suivi", ha="center", va="bottom", fontsize=8, color=orange)
    g.annotate("57,97 MWh\n(hors échelle)", xy=(exclu[0], 39.5), xytext=(datetime(2018, 8, 1), 34),
               fontsize=7, color=rouge, arrowprops=dict(arrowstyle="->", color=rouge, lw=0.8))
    g.set_ylabel("consommation (MWh/mois)")
    g.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3, frameon=False)

    xs = np.linspace(0, 520, 50)
    d.plot(gardes["DJU"], gardes["Consommation_kWh"] / 1000, "o", color=gris, ms=3.5, label="référence")
    d.plot(suivi["DJU"], suivi["Consommation_kWh"] / 1000, "o", color=orange, ms=3.5, label="suivi")
    d.plot(xs, (b0 + b1 * xs) / 1000, color=bleu, lw=1.2,
           label=f"référence : {b0:.0f} + {b1:.2f} × DJU".replace(".", ","))
    d.set_xlabel("DJU du mois (base 18 °C)")
    d.set_ylabel("consommation (MWh/mois)")
    d.set_ylim(0, 40)
    d.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=1, frameon=False)
    for a in (g, d):
        a.spines["top"].set_visible(False)
        a.spines["right"].set_visible(False)
        a.grid(alpha=0.3, lw=0.5)
    fig.tight_layout()
    fig.savefig(IMAGES / "007_ipmvp_reference_suivi.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_dju_costic_plot() -> None:
    """DJU_costic selon la température moyenne du jour, pour trois amplitudes (008-meteo/degres_jours)."""
    import numpy as np
    from MeteoCiel.DJU_costic import DJU_costic

    tm = np.linspace(0, 32, 321)
    couleurs = {4: "#2b6cb0", 10: "#dd6b20", 20: "#38a169"}
    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.8))
    for amp, c in couleurs.items():
        ch = [DJU_costic(t - amp / 2, t + amp / 2)[0] for t in tm]
        rf = [DJU_costic(t - amp / 2, t + amp / 2)[1] for t in tm]
        g.plot(tm, ch, color=c, lw=1.4, label=f"amplitude {amp} K")
        d.plot(tm, rf, color=c, lw=1.4, label=f"amplitude {amp} K")
    g.plot(tm, np.clip(18 - tm, 0, None), "k--", lw=0.9, label="moyenne simple : 18 − Tm")
    d.plot(tm, np.clip(tm - 23, 0, None), "k--", lw=0.9, label="moyenne simple : Tm − 23")
    jours = [(2, 10), (5, 25), (24, 30)]
    for tmin, tmax in jours:
        c_, r_ = DJU_costic(tmin, tmax)
        t = (tmin + tmax) / 2
        print(f"{tmin}/{tmax} : Tm {t} chauffage {c_:.3f} raf {r_:.4f}")
        g.plot(t, c_, "o", color="#c53030", ms=5, zorder=5)
        d.plot(t, r_, "o", color="#c53030", ms=5, zorder=5)
    g.annotate("2 / 10 °C : 12,000", xy=(6, 12), xytext=(8, 14.5), fontsize=7, color="#c53030",
               arrowprops=dict(arrowstyle="->", color="#c53030", lw=0.7))
    g.annotate("5 / 25 °C : 4,589", xy=(15, DJU_costic(5, 25)[0]), xytext=(19, 7), fontsize=7, color="#c53030",
               arrowprops=dict(arrowstyle="->", color="#c53030", lw=0.7))
    d.annotate("24 / 30 °C : 4,000", xy=(27, 4), xytext=(14, 6), fontsize=7, color="#c53030",
               arrowprops=dict(arrowstyle="->", color="#c53030", lw=0.7))
    d.annotate("5 / 25 °C : 0,0244", xy=(15, DJU_costic(5, 25)[1]), xytext=(4, 2.5), fontsize=7, color="#c53030",
               arrowprops=dict(arrowstyle="->", color="#c53030", lw=0.7))
    g.set_title("chauffage, base 18 °C", fontsize=9)
    d.set_title("rafraîchissement, base 23 °C", fontsize=9)
    for a in (g, d):
        a.set_xlabel("température moyenne du jour Tm (°C)")
        a.set_ylabel("DJU du jour")
        a.set_xlim(0, 32)
        a.set_ylim(0, 18 if a is g else 9)
        a.spines["top"].set_visible(False)
        a.spines["right"].set_visible(False)
        a.grid(alpha=0.3, lw=0.5)
        a.legend(fontsize=7, frameon=False, loc="upper right" if a is g else "upper left")
    fig.tight_layout()
    fig.savefig(IMAGES / "008_dju_costic_amplitude.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_facture_gaz_plot() -> None:
    """Facture T4 de 010-achat-energie/contrat_gaz : donut tracé par ATR_calculation.plot(), sans retouche."""
    import contextlib
    import io

    from Facture.ATR_Transport_Distribution import (
        ATR_calculation, input_Contrat, input_Facture, input_Tarif,
    )

    contrat = input_Contrat(
        type_tarif_acheminement="T4", CAR_MWh=15466.800, profil="P016",
        station_meteo="PARIS-MONTSOURIS", reseau_transport="naTran",
        niv_tarif_region=2, CJA_MWh_j=109,
    )
    facture = input_Facture(start="2026-02-01", end="2026-02-28", kWh_total=2043755)
    tarif = input_Tarif(prix_kWh=0.04580)
    atr = ATR_calculation(contrat, facture, tarif)
    with contextlib.redirect_stdout(io.StringIO()):
        atr.calculate()
    acheminement = atr.euro_ATRD_total + atr.euro_total_ATRT
    print(f"acheminement {acheminement:.2f}  molécule {atr.euro_molecule_gaz:.2f}  "
          f"taxes {atr.taxes_contributions:.2f}  total HT {atr.euro_total_HTVA:.2f}")
    assert abs(atr.euro_total_HTVA - 140246.81) < 0.01
    import warnings

    plt.close("all")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)   # plt.show() sous Agg
        atr.plot()
    fig = plt.gcf()
    fig.savefig(IMAGES / "010_facture_gaz_composantes.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_prix_spot_jour_plot() -> None:
    """Prévision DayAheadPrice du 10/06/2026 contre le prix réel, six heures choisies (010-achat-energie/prix_spot_prevision)."""
    import contextlib
    import io

    from Facture import SpotPriceFR

    donnees = SpotPriceFR.load_public_data()
    m = SpotPriceFR.DayAheadPrice()
    m.spot_EUR_MWh = donnees["spot_EUR_MWh"]
    m.load_forecast_MW = donnees["load_forecast_MW"]
    m.renewable_forecast_MW = donnees["renewable_forecast_MW"]
    m.day = "2026-06-10"
    with contextlib.redirect_stdout(io.StringIO()):
        m.calculate()
    prevu = m.price_EUR_MWh
    reel = donnees["spot_EUR_MWh"].loc["2026-06-10"]
    choix = prevu.nsmallest(6).index.sort_values()
    print("prévu moyen", round(prevu.mean(), 2), "min", round(prevu.min(), 2), "à", prevu.idxmin().hour,
          "max", round(prevu.max(), 2), "à", prevu.idxmax().hour)
    print("heures", list(choix.hour), "réel choisi", round(reel[choix].mean(), 2), "réel jour", round(reel.mean(), 2))
    assert round(prevu.mean(), 2) == 43.45 and round(reel.mean(), 2) == 33.49

    plt.close("all")
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    h_prevu, h_reel = prevu.index.hour, reel.index.hour
    for h in choix.hour:
        ax.axvspan(h - 0.5, h + 0.5, color="#c6f6d5", zorder=0)
    ax.step(h_reel, reel.values, where="mid", color="#4a5568", lw=1.4, label="prix réel (EPEX Spot)")
    ax.step(h_prevu, prevu.values, where="mid", color="#2b6cb0", lw=1.4, ls="--", label="prévision DayAheadPrice")
    ax.axhline(0, color="black", lw=0.6)
    ax.plot([], [], "s", color="#c6f6d5", ms=9, label="six heures choisies sur la prévision")
    ax.set_xlim(-0.5, 23.5)
    ax.set_xticks(range(0, 24, 2))
    ax.set_xlabel("heure du 10 juin 2026")
    ax.set_ylabel("prix (EUR/MWh)")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(alpha=0.3, lw=0.5)
    ax.legend(fontsize=8, frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(IMAGES / "010_prix_spot_prevision_jour.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_rentabilite_projet_plot() -> None:
    """Récupération de chaleur de 011-cee/rentabilite_projet : cumul des flux et VAN selon le taux."""
    import numpy as np
    from Facture.ProjectEconomics import irr, npv, simple_payback

    investissement, gain_annuel, duree, taux = 90_000, 350 * 50 - 1_500, 15, 0.08
    flux = [-investissement] + [gain_annuel] * duree
    van, tri, retour = npv(flux, taux), irr(flux), simple_payback(investissement, gain_annuel)
    assert round(van) == 46952 and round(100 * tri, 1) == 15.8 and round(retour, 1) == 5.6
    annees = list(range(duree + 1))
    cumul_brut = np.cumsum(flux) / 1000
    cumul_actu = [npv(flux[: n + 1], taux) / 1000 for n in annees]
    retour_actu = next(n for n in annees if cumul_actu[n] >= 0)
    taux_axe = np.linspace(0, 0.25, 101)
    van_axe = [npv(flux, t) / 1000 for t in taux_axe]
    print(f"VAN {van:.0f}, TRI {100 * tri:.2f} %, retour brut {retour:.2f} ans, "
          f"cumul actualisé positif à l'année {retour_actu} ({cumul_actu[retour_actu]:.1f} k€)")

    bleu, orange = "#2b6cb0", "#dd6b20"
    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.8))
    g.step(annees, cumul_brut, where="post", color=orange, lw=1.4, label="cumul brut")
    g.step(annees, cumul_actu, where="post", color=bleu, lw=1.4, label="cumul actualisé à 8 %")
    g.axhline(0, color="black", lw=0.7)
    g.axvline(retour, color=orange, ls=":", lw=1)
    g.annotate(f"retour brut {retour:.1f} ans".replace(".", ","), xy=(retour, 0), xytext=(6.3, -55),
               fontsize=8, color=orange)
    g.annotate(f"VAN {van / 1000:.1f} k€".replace(".", ","), xy=(duree, van / 1000), xytext=(11, 5),
               fontsize=8, color=bleu, arrowprops=dict(arrowstyle="->", color=bleu, lw=0.8))
    g.set_xlabel("année")
    g.set_ylabel("flux cumulés (k€)")
    g.legend(fontsize=8, frameon=False, loc="upper left")

    d.plot(100 * taux_axe, van_axe, color=bleu, lw=1.4)
    d.axhline(0, color="black", lw=0.7)
    d.plot([100 * taux], [van / 1000], "o", color=bleu, ms=5)
    d.plot([100 * tri], [0], "o", color="#c53030", ms=5)
    d.annotate(f"8 % : {van / 1000:.1f} k€".replace(".", ","), xy=(8, van / 1000), xytext=(10, 75),
               fontsize=8, color=bleu, arrowprops=dict(arrowstyle="->", color=bleu, lw=0.8))
    d.annotate(f"TRI {100 * tri:.1f} %".replace(".", ","), xy=(100 * tri, 0), xytext=(17, 30),
               fontsize=8, color="#c53030", arrowprops=dict(arrowstyle="->", color="#c53030", lw=0.8))
    d.set_xlabel("taux demandé (%)")
    d.set_ylabel("VAN sur 15 ans (k€)")
    for a in (g, d):
        a.spines["top"].set_visible(False)
        a.spines["right"].set_visible(False)
        a.grid(alpha=0.3, lw=0.5)
    fig.tight_layout()
    fig.savefig(IMAGES / "011_rentabilite_flux_van.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_cee_principe_schema() -> None:
    """Chaîne du calcul CEE de 011-cee/principe, valeurs recalculées par calcul_CEE (IND-UT-120, 100 kW)."""
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
    from CEE.CEE import calcul_CEE

    import warnings

    base = calcul_CEE("IND-UT-120", return_details=True, date_engagement="2026-09-28",
                      puissance_nominale=100)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")   # DebutNonEtabliWarning : début de l'art. 4 non daté
        bonif = calcul_CEE("IND-UT-120", return_details=True, date_engagement="2026-09-28",
                           puissance_nominale=100, bonification="4")
    assert base["MWh_cumac"] == 1930.0 and base["euro"] == 9650.0
    assert bonif["kWh_cumac"] == 2 * bonif["kWh_cumac_base"] == 3_860_000
    prix = base["euro"] / base["MWh_cumac"]
    print(base["version_en_vigueur"], base["MWh_cumac"], base["euro"], bonif["kWh_cumac"], prix)

    def fr(x, d=1):
        return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")

    boites = [
        ("fiche et date", "IND-UT-120\nengagée le\n28/09/2026", "#ebf4ff"),
        ("version en vigueur", base["version_en_vigueur"], "#ebf4ff"),
        ("forfait × paramètres", f"puissance_nominale\n= 100 kW\n→ {fr(base['MWh_cumac'])} MWh cumac", "#fffaf0"),
        ("bonification (option)", f"art. 4, zone non\ninterconnectée : × 2\n→ {fr(bonif['kWh_cumac'] / 1000)} MWh cumac", "#fffaf0"),
        ("× prix interne", f"{fr(prix, 0)} €/MWh cumac\n(à renseigner)\n→ {fr(base['euro'], 0)} € sans\nbonification", "#f0fff4"),
    ]
    plt.close("all")
    fig, ax = plt.subplots(figsize=(11, 3.0))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 2.6)
    ax.axis("off")
    largeur, x0 = 1.78, 0.05
    for k, (titre, texte, couleur) in enumerate(boites):
        x = x0 + k * 2.0
        ax.add_patch(FancyBboxPatch((x, 0.45), largeur, 1.55, boxstyle="round,pad=0.02",
                                    fc=couleur, ec="#4a5568", lw=0.9))
        ax.text(x + largeur / 2, 1.78, titre, ha="center", va="center", fontsize=8.5, weight="bold")
        ax.text(x + largeur / 2, 1.0, texte, ha="center", va="center", fontsize=7.5, linespacing=1.4)
        if k:
            ax.add_patch(FancyArrowPatch((x - 0.2 + 0.02, 1.22), (x - 0.01, 1.22),
                                         arrowstyle="-|>", mutation_scale=10, color="#4a5568"))
    ax.text(5, 0.18, "calcul_CEE(fiche, date_engagement=..., **paramètres) — le calcul ne vérifie pas l'éligibilité",
            ha="center", va="center", fontsize=7.5, style="italic", color="#4a5568")
    fig.savefig(IMAGES / "schema_cee_principe.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_noyau_calcul_lot_plot() -> None:
    """Scène « Pompe et vanne d'équilibrage » de noyau_calcul rejouée en lot par service.solve (tours de la vanne TA)."""
    import copy
    import json

    import PyqtSimulator
    from energysystemmodels import service

    fichier = Path(PyqtSimulator.__file__).parent / "json" / "3 - Hydraulique" / "Pompe et vanne d equilibrage.json"
    scene = json.loads(fichier.read_text(encoding="utf-8"))
    pompe = next(n for n in scene["nodes"] if n["title"] == "Pompe")
    vanne = next(n for n in scene["nodes"] if n["title"] == "Vanne TA")
    tours = [0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4]
    debit, hmt, dp = [], [], []
    for t in tours:
        variante = copy.deepcopy(scene)
        for n in variante["nodes"]:
            if n["id"] == vanne["id"]:
                n["content"]["turns"] = str(t)
        r = service.solve(variante)
        assert r["status"] == "converged", (t, r["message"])
        v = {c["component_id"]: c["values"] for c in r["component_results"]}
        debit.append(v[str(vanne["id"])]["ta_flow_m3h"])
        dp.append(v[str(vanne["id"])]["delta_p"] / 1000)
        hmt.append(v[str(pompe["id"])]["head"])
    assert round(debit[-1], 2) == 20.18 and round(hmt[-1], 2) == 30.38 and round(dp[-1], 1) == 39.0
    xf = [float(x) for x in pompe["content"]["xf"].split(",")]
    yh = [float(y) for y in pompe["content"]["yhmt"].split(",")]
    print([round(x, 2) for x in debit], [round(h, 2) for h in hmt])

    bleu, orange, gris = "#2b6cb0", "#dd6b20", "#4a5568"
    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.8))
    g.plot(tours, debit, "o-", color=bleu, ms=4, lw=1.4)
    g.set_xlabel("ouverture de la vanne TA STAD-DN50 (tours)")
    g.set_ylabel("débit (m³/h)", color=bleu)
    g2 = g.twinx()
    g2.plot(tours, dp, "s--", color=orange, ms=4, lw=1.2)
    g2.set_ylabel("perte de charge de la vanne (kPa)", color=orange)
    g.annotate("4 tours : 20,18 m³/h, 39,0 kPa", xy=(4, debit[-1]), xytext=(1.6, 21.5), fontsize=8, color=gris,
               arrowprops=dict(arrowstyle="->", color=gris, lw=0.8))
    g.set_ylim(0, 24)
    g2.set_ylim(0, 180)

    d.plot(xf, yh, "D", color=gris, ms=5, label="points de courbe saisis (pompe)")
    d.plot(debit, hmt, "o-", color=bleu, ms=4, lw=1.2, label="points de fonctionnement calculés")
    for t, q, h in zip(tours, debit, hmt):
        if t in (0.5, 2, 4):
            d.annotate(f"{t:g} t".replace(".", ","), xy=(q, h), xytext=(q + 0.6, h + 1.2), fontsize=7.5, color=bleu)
    d.set_xlabel("débit (m³/h)")
    d.set_ylabel("HMT de la pompe (m)")
    d.set_xlim(0, 32)
    d.set_ylim(15, 48)
    d.legend(fontsize=8, frameon=False, loc="lower left")
    for a in (g, g2, d):
        a.spines["top"].set_visible(False)
    for a in (g, d):
        a.grid(alpha=0.3, lw=0.5)
    d.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "noyau_calcul_lot_vanne_ta.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_control_valve_dpmax_plot() -> None:
    """dp_max avant blocage selon la température d'eau (004-hydraulic/dimensionnement_vannes), p1 = 6 bar."""
    import numpy as np
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Hydraulic import control_valve as cv

    p1, dp = 6.0, 3.0
    pc = PropsSI("Pcrit", "water") / 1e5
    temps = np.arange(20, 151, 2.0)
    vannes = [("soupape FL 0,90", 0.90, "#2b6cb0"), ("papillon FL 0,55", 0.55, "#dd6b20")]
    courbes = {}
    for nom, fl, _ in vannes:
        courbes[nom] = [cv.dp_max_liquid(p1, PropsSI("P", "T", t + 273.15, "Q", 0, "water") / 1e5, pc, fl=fl)
                        for t in temps]
    pv130 = PropsSI("P", "T", 403.15, "Q", 0, "water") / 1e5
    assert round(cv.dp_max_liquid(p1, pv130, pc, fl=0.90), 2) == 2.83
    assert round(cv.dp_max_liquid(p1, pv130, pc, fl=0.55), 2) == 1.06
    seuil = next(t for t, d in zip(temps, courbes["soupape FL 0,90"]) if d < dp)
    print(f"20 °C : {courbes['soupape FL 0,90'][0]:.2f} / {courbes['papillon FL 0,55'][0]:.2f} bar ; "
          f"soupape sous 3 bar dès {seuil:.0f} °C")

    plt.close("all")
    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    for nom, _, couleur in vannes:
        ax.plot(temps, courbes[nom], color=couleur, lw=1.5, label=nom)
    ax.axhline(dp, color="#c53030", ls="--", lw=1, label="perte demandée : 6 → 3 bar")
    ax.axvline(130, color="#718096", ls=":", lw=0.9)
    ax.plot([130, 130], [2.83, 1.06], "o", color="#4a5568", ms=4)
    ax.annotate("130 °C : 2,83 bar", xy=(130, 2.83), xytext=(96, 3.6), fontsize=8, color="#2b6cb0",
                arrowprops=dict(arrowstyle="->", color="#2b6cb0", lw=0.8))
    ax.annotate("130 °C : 1,06 bar", xy=(130, 1.06), xytext=(96, 0.45), fontsize=8, color="#dd6b20",
                arrowprops=dict(arrowstyle="->", color="#dd6b20", lw=0.8))
    ax.set_xlabel("température de l'eau à l'entrée (°C)")
    ax.set_ylabel("dp_max avant blocage (bar)")
    ax.set_xlim(20, 150)
    ax.set_ylim(0, 5.2)
    ax.legend(fontsize=8, frameon=False, loc="lower left")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(alpha=0.3, lw=0.5)
    fig.tight_layout()
    fig.savefig(IMAGES / "004_vanne_dp_max_temperature.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_cee_fiches_applicables_plot() -> None:
    """Nombre de fiches CEE applicables mois par mois (011-cee/date_validite), par fiches_applicables."""
    import datetime as dt
    from CEE.validite import fiches_applicables

    mois = [dt.date(a, m, 1) for a in range(2015, 2027) for m in range(1, 13)
            if dt.date(a, m, 1) <= dt.date(2026, 12, 1)]
    total = [len(fiches_applicables(d.isoformat())) for d in mois]
    industrie = [len(fiches_applicables(d.isoformat(), secteur="Industrie")) for d in mois]
    assert len(fiches_applicables("2020-01-01")) == 199 and len(fiches_applicables("2026-09-28")) == 214
    assert len(fiches_applicables("2026-09-28", secteur="Industrie")) == 32
    k = max(range(len(mois)), key=lambda i: total[i])
    print(f"max {total[k]} au {mois[k]} ; 01/12/2026 : {total[-1]} dont {industrie[-1]} en industrie")

    plt.close("all")
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ax.step(mois, total, where="post", color="#2b6cb0", lw=1.4, label="toutes les fiches")
    ax.step(mois, industrie, where="post", color="#dd6b20", lw=1.4, label="industrie")
    for d, n, txt in [(dt.date(2020, 1, 1), 199, "199"), (dt.date(2026, 9, 28), 214, "214 au 28/09/2026")]:
        ax.plot([d], [n], "o", color="#2b6cb0", ms=4)
        ax.annotate(txt, xy=(d, n), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=8,
                    color="#2b6cb0")
    ax.annotate("32 au 28/09/2026", xy=(dt.date(2026, 9, 28), 32), xytext=(-30, 10), textcoords="offset points",
                ha="right", fontsize=8, color="#dd6b20",
                arrowprops=dict(arrowstyle="->", color="#dd6b20", lw=0.8))
    ax.set_ylabel("fiches applicables")
    ax.set_xlabel("date d'engagement (1er de chaque mois)")
    ax.set_ylim(0, 260)
    ax.legend(fontsize=8, frameon=False, loc="center right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(alpha=0.3, lw=0.5)
    fig.tight_layout()
    fig.savefig(IMAGES / "011_cee_fiches_applicables.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_openweathermap_schema() -> None:
    """Chaîne d'un appel OpenWeatherMap (008-meteo/openweathermap) : clé, requête, conversion, tableau."""
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
    from OpenWeatherMap.get_weather import ENV_API_KEY, MissingApiKeyError

    assert ENV_API_KEY == "OPENWEATHERMAP_API_KEY" and issubclass(MissingApiKeyError, RuntimeError)
    boites = [
        ("1. clé d'API", "variable d'environnement\nOPENWEATHERMAP_\nAPI_KEY ; sinon\nconfig.ini ; sinon\nMissingApiKeyError", "#ebf4ff"),
        ("2. requête", "GET en http (non\nchiffré) vers\napi.openweathermap.org\nlat, lon, clé\ndélai 5 s", "#ebf4ff"),
        ("3. réponse JSON", "main.temp en K\nmain.humidity en %\nmain.pressure en hPa", "#fffaf0"),
        ("4. conversion", "T = temp − 273,15\nP = pressure × 100", "#fffaf0"),
        ("5. tableau", "T(°C), RH(%), P(Pa)\nTimestamp = heure\nde l'appel (machine)", "#f0fff4"),
    ]
    plt.close("all")
    fig, ax = plt.subplots(figsize=(11, 3.0))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 2.6)
    ax.axis("off")
    largeur = 1.78
    for k, (titre, texte, couleur) in enumerate(boites):
        x = 0.05 + k * 2.0
        ax.add_patch(FancyBboxPatch((x, 0.45), largeur, 1.55, boxstyle="round,pad=0.02",
                                    fc=couleur, ec="#4a5568", lw=0.9))
        ax.text(x + largeur / 2, 1.78, titre, ha="center", va="center", fontsize=8.5, weight="bold")
        ax.text(x + largeur / 2, 1.0, texte, ha="center", va="center", fontsize=7.3, linespacing=1.4)
        if k:
            ax.add_patch(FancyArrowPatch((x - 0.18, 1.22), (x - 0.01, 1.22),
                                         arrowstyle="-|>", mutation_scale=10, color="#4a5568"))
    ax.text(5, 0.18, "API_call_location(lat, lon) — lat et lon en chaînes de caractères",
            ha="center", va="center", fontsize=7.5, style="italic", color="#4a5568")
    fig.savefig(IMAGES / "schema_openweathermap_appel.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_fumees_point_rosee_plot() -> None:
    """Point de rosée des fumées (ports_connexions) : T_condensation du port contre Tsat CoolProp à p_H2O."""
    import numpy as np
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.FluidPort.FluidPort import FluidPort

    P = 101325.0
    teneurs = np.round(np.arange(0.2, 30.01, 0.2), 2)
    port_t, ref_t = [], []
    for h in teneurs:
        fumees = {"N2": 85.0 - h, "H2O": h, "CO2": 9.0, "O2": 3.0, "Ar": 3.0}
        port = FluidPort()
        port.set_humid_gas_mixture(fumees, P=P, T=120 + 273.15, F_Nm3h=5000.0)
        port_t.append(port.T_condensation)
        ref_t.append(PropsSI("T", "P", h / 100 * P, "Q", 1, "water") - 273.15)
    port_t, ref_t = np.array(port_t), np.array(ref_t)
    hors = teneurs * P / 100 <= 610.78
    ecart = port_t - ref_t
    assert abs(port_t[list(teneurs).index(14.0)] - 52.84) < 0.005
    assert np.all(port_t[hors] == 0.0)
    e_max = np.max(np.abs(ecart[~hors]))
    print(f"écart max {e_max:.3f} K au-dessus de 611 Pa ; {hors.sum()} teneurs <= 0,6 % rendues 0,0 °C ; "
          f"CoolProp à 0,4 % : {ref_t[list(teneurs).index(0.4)]:.2f} °C")

    bleu, orange, rouge = "#2b6cb0", "#dd6b20", "#c53030"
    plt.close("all")
    fig, (g, d) = plt.subplots(1, 2, figsize=(10, 3.8))
    g.plot(teneurs, ref_t, color=orange, lw=2.2, alpha=0.6, label="CoolProp : Tsat de l'eau à p_H2O")
    g.plot(teneurs, port_t, color=bleu, lw=1.2, label="port : T_condensation")
    g.plot([14.0], [52.84], "o", color=bleu, ms=4)
    g.annotate("14 % : 52,84 °C (exemple)", xy=(14, 52.84), xytext=(15.5, 35), fontsize=8, color=bleu,
               arrowprops=dict(arrowstyle="->", color=bleu, lw=0.8))
    g.annotate("≤ 0,6 % : 0,0 °C rendu\n(CoolProp : −5,5 °C à 0,4 %)", xy=(0.4, 0), xytext=(4, -12),
               fontsize=8, color=rouge, arrowprops=dict(arrowstyle="->", color=rouge, lw=0.8))
    g.set_xlabel("vapeur d'eau dans les fumées (% vol.)")
    g.set_ylabel("point de rosée (°C)")
    g.set_ylim(-20, 75)
    g.legend(fontsize=8, frameon=False, loc="upper left")

    d.plot(teneurs[~hors], ecart[~hors], color=bleu, lw=1.2)
    d.axhline(0, color="black", lw=0.7)
    d.set_xlabel("vapeur d'eau dans les fumées (% vol.)")
    d.set_ylabel("T_condensation − CoolProp (K)")
    d.set_ylim(-0.1, 0.1)
    d.text(15, 0.075, f"écart au plus {e_max:.3f} K".replace(".", ","), ha="center", fontsize=8, color=bleu)
    for a in (g, d):
        a.spines["top"].set_visible(False)
        a.spines["right"].set_visible(False)
        a.grid(alpha=0.3, lw=0.5)
    fig.tight_layout()
    fig.savefig(IMAGES / "ports_fumees_point_rosee.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_registre_sources_plot() -> None:
    """Sources du registre bibliographique (api) par décennie, détenues ou non (list_sources, get_source)."""
    from ThermodynamicCycles.References import get_source, list_sources

    sources = [get_source(k) for k in list_sources()]
    sans_annee = [s for s in sources if not s.year]
    datees = [s for s in sources if s.year]
    decennies = list(range(min(s.year for s in datees) // 10 * 10, max(s.year for s in datees) // 10 * 10 + 1, 10))
    detenues = [sum(1 for s in datees if s.year // 10 * 10 == d and s.available) for d in decennies]
    absentes = [sum(1 for s in datees if s.year // 10 * 10 == d and not s.available) for d in decennies]
    chemins = [s for s in sources if s.path]
    trouves = [s for s in chemins if Path(s.path).exists()]
    print(f"{len(sources)} sources ; {sum(not s.available for s in sources)} non détenues ; "
          f"{len(sans_annee)} sans année ; chemins {len(trouves)}/{len(chemins)} ; "
          f"depuis 2020 : {sum(1 for s in datees if s.year >= 2020)}")

    plt.close("all")
    fig, ax = plt.subplots(figsize=(8, 3.6))
    x = list(range(len(decennies)))
    ax.bar(x, detenues, color="#2b6cb0", width=0.7, label="détenue (available = True)")
    ax.bar(x, absentes, bottom=detenues, color="#dd6b20", width=0.7, label="non détenue")
    for i, (a, b) in enumerate(zip(detenues, absentes)):
        if a + b:
            ax.text(i, a + b + 0.8, str(a + b), ha="center", fontsize=8)
    ax.set_xticks(x, [str(d) for d in decennies], fontsize=8)
    ax.set_ylabel("sources du registre")
    ax.set_xlabel("décennie de publication (année de début)")
    ax.text(0.02, 0.95, f"{len(sources)} sources, dont {len(sans_annee)} sans année (non tracées)\n"
            f"{len(trouves)} chemins de fichier sur {len(chemins)} trouvés sur le disque",
            transform=ax.transAxes, va="top", fontsize=8, color="#4a5568")
    ax.legend(fontsize=8, frameon=False, loc="center left")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.3, lw=0.5)
    fig.tight_layout()
    fig.savefig(IMAGES / "api_registre_sources.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_double_tube_plot() -> None:
    """UA d'un double tube selon le débit du fluide froid (côté annulaire).

    Rejoue l'exemple de ``002-thermodynamic_cycles/echangeur_double_tube.rst``
    (tube inox 16/20 mm dans un tube de 32 mm, 6 m, eau à 80 °C / 0,3 kg/s
    contre eau à 15 °C) et fait varier le débit froid. La zone d'écoulement
    annulaire 2 300 < Re < 10^4 n'est couverte ni par la forme laminaire ni par
    la forme turbulente du VDI L1.2 : le modèle lève ``VDIRangeError``. Elle
    est dessinée comme une bande interdite, pas interprétée.
    """
    from HeatTransfer.DoublePipe import DoublePipe
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.HEX.TwoStreamSteadyHEX import TwoStreamSteadyHEX
    from ThermodynamicCycles.Source import Source

    def eau(T_degC, debit_kgs):
        s = Source.Object()
        s.fluid, s.Ti_degC, s.Pi_bar, s.F = "water", T_degC, 3.0, debit_kgs
        s.calculate()
        return s.Outlet

    def ua(tube, debit_froid):
        ech = TwoStreamSteadyHEX(mode="ntu")
        Fluid_connect(ech.Inlet1, eau(80, 0.3))
        Fluid_connect(ech.Inlet2, eau(15, debit_froid))
        ech.geometry = tube
        ech.geometry_side1 = "tube"
        ech.geometry_pressure_drop = True
        ech.calculate()
        return ech.UA

    tube = DoublePipe(d_i=0.016, d_o=0.020, D=0.032, L=6.0, lambda_wall=15.0)

    # Valeur de la page (6 m, propre) : UA 704 W/K à 0,4 kg/s.
    assert abs(ua(tube, 0.4) - 703.8) < 1.0

    lam = [0.03, 0.04, 0.05, 0.06, 0.07, 0.08]
    turb = [0.5, 0.55, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2]
    ua_lam = [ua(tube, f) for f in lam]
    ua_turb = [ua(tube, f) for f in turb]

    # Bornes du domaine refusé, mesurées : le modèle lève entre les deux.
    for f in (0.10, 0.30):
        try:
            ua(tube, f)
        except Exception as exc:
            assert type(exc).__name__ == "VDIRangeError", type(exc).__name__
        else:
            raise AssertionError("VDIRangeError attendu à %.2f kg/s" % f)

    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.plot(lam, ua_lam, "o-", color="#2b6cb0", lw=1.8, ms=5, label="laminaire (Re* <= 2 300)")
    ax.plot(turb, ua_turb, "s-", color="#c53030", lw=1.8, ms=5, label="turbulent (Re* >= 10 000)")
    ax.axvspan(0.107, 0.464, color="#a0aec0", alpha=0.25, lw=0)
    ax.text(0.285, min(ua_lam) + 0.55 * (max(ua_turb) - min(ua_lam)),
            "VDIRangeError\n(2 300 < Re* < 10 000)", ha="center", va="center",
            fontsize=8, color="#4a5568")
    ax.plot([0.4], [ua(tube, 0.4)], "D", color="#2d3748", ms=8,
            label="exemple de la page : 0,4 kg/s, UA 704 W/K")
    ax.set_xlabel("débit d'eau froide (kg/s)")
    ax.set_ylabel("UA (W/K)")
    ax.set_title("Double tube 16/20 mm dans 32 mm, 6 m — UA selon le débit annulaire")
    ax.legend(fontsize=8, frameon=False, loc="lower right")
    ax.grid(alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_double_tube_ua_debit.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_pinch_balance_plot() -> None:
    """Puissance récupérable et surface selon le pincement (TwoStreamPinchBalanceHEX).

    Rejoue l'exemple de ``002-thermodynamic_cycles/echangeur_pincement.rst`` :
    gaz chauds d'une installation à l'ammoniac (110 °C, condensation 35 °C,
    0,1 kg/s) contre de l'eau à 15 °C, 0,8 kg/s, U = 800 W/m².K. Fait varier le
    pincement de 0,5 à 20 K. Le trait vertical marque le pincement qui fait
    passer la position du pincement de ``internal`` à ``hot_outlet`` (mesuré).
    """
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.HEX import TwoStreamPinchBalanceHEX

    def echangeur(chaud, froid, pincement, U=800.0, points=100):
        hx = TwoStreamPinchBalanceHEX()
        for port, (fluide, P, T, debit) in ((hx.Inlet1, chaud), (hx.Inlet2, froid)):
            port.fluid, port.P, port.F = fluide, P, debit
            port.h = PropsSI("H", "P", P, "T", T + 273.15, fluide)
        hx.pinch, hx.U, hx.n_segments = pincement, U, points
        hx.calculate()
        return hx

    P_cond = PropsSI("P", "T", 35 + 273.15, "Q", 1, "ammonia")
    gaz = ("ammonia", P_cond, 110, 0.1)
    eau = ("water", 3e5, 15, 0.8)

    pincements = [0.5, 1, 2, 3, 5, 8, 12, 16, 20]
    puissances, surfaces, positions = [], [], []
    for p in pincements:
        hx = echangeur(gaz, eau, p)
        puissances.append(hx.Q_flow / 1000.0)
        surfaces.append(hx.A)
        positions.append(hx.pinch_location)

    # Valeur publiée de la page : pincement 3 K, eau 0,3 kg/s -> 42,5 kW.
    # Ici 0,8 kg/s ; on vérifie la cohérence interne (puissance décroissante).
    assert puissances == sorted(puissances, reverse=True)
    assert positions[0] == "internal" and positions[-1] == "hot_outlet"

    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    l1 = ax.plot(pincements, puissances, "o-", color="#2b6cb0", lw=1.8, ms=5,
                 label="puissance récupérée (kW)")
    ax.set_xlabel("pincement (K)")
    ax.set_ylabel("puissance récupérée (kW)", color="#2b6cb0")
    ax.tick_params(axis="y", labelcolor="#2b6cb0")
    ax.set_xscale("log")
    ax.set_xticks(pincements)
    ax.set_xticklabels([str(p) for p in pincements], fontsize=8)

    ax2 = ax.twinx()
    l2 = ax2.plot(pincements, surfaces, "s--", color="#c53030", lw=1.6, ms=5,
                  label="surface avec U = 800 W/m².K (m²)")
    ax2.set_ylabel("surface (m²)", color="#c53030")
    ax2.tick_params(axis="y", labelcolor="#c53030")

    ax.axvline(19, color="#718096", lw=1, ls=":")
    ax.text(19.4, max(puissances) * 0.55, "pincement en\nsortie chaude\n(hot_outlet)", fontsize=7.5,
            color="#4a5568", va="center")

    lignes = l1 + l2
    labels = [l.get_label() for l in lignes]
    ax.legend(lignes, labels, fontsize=8, frameon=False, loc="upper right")
    ax.set_title("Chaleur récupérable et surface selon le pincement (ammoniac 110 °C / eau 15 °C)")
    ax.grid(alpha=0.3, lw=0.5)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_pinch_balance_pincement.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_transcritical_co2_plot() -> None:
    """Pression de refoulement optimale du CO2 transcritique selon tc.

    Rejoue la variante de ``002-thermodynamic_cycles/refrigerant_transcritique.rst`` :
    te = -5 °C, tc de 32 à 48 °C, kc nul (rendement isentropique indépendant de la
    pression) ou kc = 0,2. Les valeurs de la page (80,16 / 125,87 bar et 78,33 /
    109,59 bar) sont vérifiées par ``assert``.
    """
    from ThermodynamicCycles.Refrigeration.TranscriticalCO2 import pression_optimale

    tcs = list(range(32, 49))
    p0 = [pression_optimale(-5.0, tc)["p_opt_bar"] for tc in tcs]
    p2 = [pression_optimale(-5.0, tc, 0.2)["p_opt_bar"] for tc in tcs]

    # Deux valeurs publiées de la page (table de la variante exécutée).
    assert abs(p0[0] - 80.16) < 0.05 and abs(p0[-1] - 125.87) < 0.05
    assert abs(p2[0] - 78.33) < 0.05 and abs(p2[-1] - 109.59) < 0.05

    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.plot(tcs, p0, "o-", color="#2b6cb0", lw=1.8, ms=4, label="kc nul (rendement constant)")
    ax.plot(tcs, p2, "s--", color="#c53030", lw=1.6, ms=4, label="kc = 0,2 K/C (rendement en baisse)")
    ax.axhline(120, color="#718096", lw=1, ls=":")
    ax.text(32.2, 121.5, "au-delà de 120 bar : avertissement (domaine Liao 2000 : 71-120 bar)",
            fontsize=7.5, color="#4a5568")
    ax.axvline(31.0, color="#a0aec0", lw=1, ls=":")
    ax.text(31.4, 80, "point critique\n31 °C", fontsize=7.5, color="#4a5568")
    ax.set_xlabel("température de sortie du refroidisseur de gaz, tc (°C)")
    ax.set_ylabel("pression de refoulement optimale (bar)")
    ax.set_title("CO2 transcritique, te = -5 °C — pression optimale selon tc")
    ax.legend(fontsize=8, frameon=False, loc="upper left")
    ax.grid(alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "002_transcritical_co2_popt.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_refrigeration_bangbang_plot() -> None:
    """Chambre froide régulée en tout-ou-rien : T(t) et commande ON/OFF.

    Rejoue la simulation de couplage de ``002-thermodynamic_cycles/refrigeration.rst`` :
    tank 60 L, apports 2 000 W, groupe 3 000 W, seuils -39 / -40 °C, pas 30 s,
    départ -25 °C sur 6 h. La température finale (--39,95 °C) est vérifiée par
    ``assert``.
    """
    from ThermodynamicCycles.Refrigeration.ColdStorageTank import Object as Tank
    from ThermodynamicCycles.Refrigeration.RefrigerationBangBang import Object as Refr

    tank = Tank()
    tank.V = 60e-3
    tank.rho = 1060.0
    tank.Cp = 3060.0
    tank.Q_air = 2000.0
    tank.t = 30.0
    tank.T = 273.15 - 25.0

    refr = Refr()
    refr.T_opening = 273.15 - 39.0
    refr.T_closing = 273.15 - 40.0
    refr.P_f_opening = 3000.0
    refr.is_on = True

    heures, t, temps, temperatures, commandes = [], 0.0, [], [], []
    t_end = 6 * 3600.0
    while t <= t_end:
        refr.T_measured = tank.T
        refr.calculate()
        tank.Q_f_in = refr.P_f_out
        tank.calculate()
        heures.append(t / 3600.0)
        temperatures.append(tank.T - 273.15)
        commandes.append(1 if refr.is_on else 0)
        t += tank.t

    # Valeur publiée de la page : T finale = -39,95 °C.
    assert abs(temperatures[-1] - (-39.95)) < 0.05, temperatures[-1]

    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(7.2, 4.8), sharex=True,
                                  gridspec_kw={"height_ratios": [3, 1]})
    ax.plot(heures, temperatures, color="#2b6cb0", lw=1.2)
    ax.axhline(-39.0, color="#c53030", lw=0.9, ls="--", label="T_opening (-39 °C)")
    ax.axhline(-40.0, color="#2f855a", lw=0.9, ls="--", label="T_closing (-40 °C)")
    ax.set_ylabel("température (°C)")
    ax.set_title("Chambre froide tout-ou-rien : 2 kW d'apports, groupe de 3 kW")
    ax.legend(fontsize=8, frameon=False, loc="upper right")
    ax.grid(alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax2.step(heures, commandes, where="post", color="#2d3748", lw=1.0)
    ax2.set_ylabel("groupe")
    ax2.set_yticks([0, 1])
    ax2.set_yticklabels(["arrêt", "marche"], fontsize=8)
    ax2.set_xlabel("temps (heures)")
    ax2.grid(alpha=0.3, lw=0.5)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout()
    fig.savefig(IMAGES / "002_refrigeration_bangbang.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_air_humide_plot() -> None:
    """Diagramme psychrométrique de l'air humide (AHU.air_humide).

    Trace ``w`` (humidité absolue) contre ``T_db`` pour des humidités relatives
    de 20 à 100 %, calculées par ``Air_w``. Les deux points de la page
    (25 °C, RH 50 %) sont marqués à 101 325 Pa (niveau de la mer) et à 84 560 Pa
    (≈ 1 500 m) ; les valeurs publiées (9,882 et 11,878 g/kg) sont vérifiées par
    ``assert``.
    """
    from AHU.air_humide import air_humide as ah

    w_mer = ah.Air_w(RH=50, T_db=25)
    w_alt = ah.Air_w(RH=50, T_db=25, P=84560)
    assert abs(w_mer - 9.882) < 0.01 and abs(w_alt - 11.878) < 0.01

    temps = [t for t in range(-10, 46, 2)]
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    for rh, style in ((100, "-"), (50, "--"), (20, ":")):
        ax.plot(temps, [ah.Air_w(RH=rh, T_db=t) for t in temps], style,
                color="#2b6cb0" if rh == 100 else "#4a5568", lw=1.4 if rh == 100 else 1.0,
                label=f"RH {rh} %")
    ax.plot([25], [w_mer], "o", color="#c53030", ms=7, label="25 °C / 50 %, mer (9,88 g/kg)")
    ax.plot([25], [w_alt], "D", color="#2f855a", ms=7, label="25 °C / 50 %, 1 500 m (11,88 g/kg)")
    ax.set_xlabel("température sèche T_db (°C)")
    ax.set_ylabel("humidité absolue w (g/kg d'air sec)")
    ax.set_title("Diagramme psychrométrique — AHU.air_humide (Air_w)")
    ax.legend(fontsize=8, frameon=False, loc="upper left")
    ax.grid(alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "003_air_humide_psychrometrie.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_grilles_turpe_plot() -> None:
    """Évolution de la grille MUDT (BT < 36 kVA, contrat unique) sur l'historique.

    Lit ``Facture/coefficients_elec.json`` (comme la page
    ``010-achat-energie/grilles_turpe.rst``) et trace les neuf grilles publiées :
    prix de l'énergie HP et HC (c€/kWh) et part puissance ``b`` (€/kVA/an) de
    TURPE 5 (2018) à TURPE 7 (2026). Les neuf lignes de la page sont vérifiées
    par ``assert``.
    """
    import json
    from pathlib import Path

    import Facture

    fichier = Path(Facture.__file__).parent / "coefficients_elec.json"
    grilles = json.loads(fichier.read_text(encoding="utf-8"))["coefficients"]
    mudt = [g for g in grilles
            if g.get("domaine_tension") == "BT < 36 kVA"
            and g.get("version_utilisation") == "MUDT"
            and g.get("cadre_contractuel") == "contrat unique"]
    mudt.sort(key=lambda g: g["start_date"])

    # Les neuf grilles publiées dans la variante de la page (HP, HC, b).
    attendus = [
        ("2018-08-01", 0.0388, 0.0238, 7.2),
        ("2019-08-01", 0.0400, 0.0245, 7.92),
        ("2020-08-01", 0.0411, 0.0251, 8.52),
        ("2022-08-01", 0.0402, 0.0284, 11.04),
        ("2023-08-01", 0.0447, 0.0316, 12.24),
        ("2024-11-01", 0.0468, 0.0331, 12.72),
        ("2025-02-01", 0.0504, 0.0357, 13.80),
        ("2025-08-01", 0.0494, 0.0350, 13.49),
        ("2026-08-01", 0.0509, 0.0361, 13.90),
    ]
    assert len(mudt) == len(attendus), (len(mudt), len(attendus))
    for g, (date, hp, hc, b) in zip(mudt, attendus):
        assert g["start_date"] == date, (g["start_date"], date)
        assert abs(g["c"][0] - hp) < 1e-4 and abs(g["c"][1] - hc) < 1e-4, date
        assert abs(g["b"][0] - b) < 1e-2, date

    dates = [g["start_date"] for g in mudt]
    xs = list(range(len(dates)))
    hp = [g["c"][0] * 100.0 for g in mudt]   # c en €/kWh dans le JSON -> c€/kWh
    hc = [g["c"][1] * 100.0 for g in mudt]
    b = [g["b"][0] for g in mudt]

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    l1 = ax.plot(xs, hp, "o-", color="#2b6cb0", lw=1.8, ms=5, label="énergie HP (c€/kWh)")
    l2 = ax.plot(xs, hc, "s-", color="#2f855a", lw=1.6, ms=5, label="énergie HC (c€/kWh)")
    ax.set_ylabel("prix de l'énergie (c€/kWh)")
    ax.set_xticks(xs)
    ax.set_xticklabels(dates, rotation=35, fontsize=7.5, ha="right")

    ax2 = ax.twinx()
    l3 = ax2.plot(xs, b, "D--", color="#c53030", lw=1.6, ms=5, label="part puissance b (€/kVA/an)")
    ax2.set_ylabel("part puissance b (€/kVA/an)", color="#c53030")
    ax2.tick_params(axis="y", labelcolor="#c53030")

    lignes = l1 + l2 + l3
    ax.legend(lignes, [l.get_label() for l in lignes], fontsize=8, frameon=False, loc="upper left")
    ax.set_title("Grille TURPE MUDT (BT < 36 kVA, contrat unique) — 9 grilles, 2018 à 2026")
    ax.grid(alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "010_grilles_turpe_mudt.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_facture_reelle_decomposition_plot() -> None:
    """Décomposition d'une facture réelle BT > 36 kVA CU (32 jours).

    Rejoue l'exemple de ``010-achat-energie/exemples/exemple_bt_p36_cu_facture_reelle.rst``
    (contrat unique BT > 36 kVA, CU, 140 kVA ×4, 9 337 kWh HPH + 1 405 kWh HCH,
    facturation fixe au mois) et trace les postes qui composent le TTC de
    2 860,14 EUR. Les montants publiés sont vérifiés par ``assert``.
    """
    from Facture.TURPE import input_Contrat, TurpeCalculator, input_Facture, input_Tarif

    contrat = input_Contrat(
        domaine_tension="BT > 36 kVA", version_utilisation="CU",
        cadre_contractuel="contrat unique",
        PS_HPH=140, PS_HCH=140, PS_HPB=140, PS_HCB=140,
        pourcentage_ENR=0, abonnement_annuel=0)
    tarif = input_Tarif(c_euro_kWh_HPH=0.102462, c_euro_kWh_HCH=0.102462,
                        c_euro_kwh_CSPE_TICFE=0.02579)
    calc = TurpeCalculator(contrat, tarif, input_Facture(
        start="2025-12-09", end="2026-01-09",
        kWh_HPH=9337, kWh_HCH=1405, facturation_fixe="mois"))
    calc.calculate_turpe()

    tot = calc.df_totaux.set_index("Ligne")["Résultat"]
    ach = calc.df_acheminement.set_index("Ligne")["Résultat"]
    tax = calc.df_taxes.set_index("Ligne")["Résultat"]

    fourniture = float(tot["Fourniture"])
    acheminement = float(tot["Acheminement (TURPE)"])
    taxes = float(tot["Taxes et contributions"])
    tva = float(tot["TVA 20%"])
    ttc = float(tot["= Total TTC"])
    assert abs(fourniture - 1100.65) < 0.02 and abs(acheminement - 951.55) < 0.02
    assert abs(taxes - 331.25) < 0.02 and abs(tva - 476.69) < 0.02
    assert abs(ttc - 2860.14) < 0.02

    cg = float(ach["Composante de Gestion (CG)"])
    cc = float(ach["Composante de Comptage (CC)"])
    cs_fixe = float(ach["= CS Fixe (proratisé)"])
    cs_var = float(ach["= CS Variable total"])
    cta = float(tax["CTA (Contribution Tarifaire d'Acheminement)"])
    accise = float(tax["TICFE / CSPE (accise électricité)"])

    postes = ["Fourniture", "Acheminement (TURPE)", "Taxes et contributions", "TVA 20 %"]
    montants = [fourniture, acheminement, taxes, tva]
    couleurs = ["#2b6cb0", "#2f855a", "#c53030", "#718096"]

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(9.0, 4.2),
                                  gridspec_kw={"width_ratios": [1.35, 1]})
    y = list(range(len(postes)))[::-1]
    ax.barh(y, montants, color=couleurs, height=0.6)
    for yi, m in zip(y, montants):
        ax.text(m + 25, yi, f"{m:,.2f} EUR".replace(",", " "), va="center", fontsize=8)
    ax.set_yticks(y)
    ax.set_yticklabels(postes, fontsize=8)
    ax.set_xlim(0, max(montants) * 1.32)
    ax.set_xlabel("EUR (HTVA sauf TVA)")
    ax.set_title(f"Facture réelle : TTC {ttc:,.2f} EUR".replace(",", " "), fontsize=10)
    ax.grid(axis="x", alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Détail acheminement + taxes (parts empilées)
    detail = [cg, cc, cs_fixe, cs_var, cta, accise]
    noms = ["CG", "CC", "CS fixe", "CS variable", "CTA", "Accise"]
    cols2 = ["#2f855a", "#38a169", "#68d391", "#9ae6b4", "#c53030", "#fc8181"]
    yb = [0]
    left = 0.0
    for m, c in zip(detail, cols2):
        ax2.barh(yb, m, left=left, color=c, height=0.55)
        left += m
    for i, (m, n) in enumerate(zip(detail, noms)):
        ax2.text(sum(detail[:i]) + m / 2, 0.34, n, ha="center", fontsize=7.5)
        ax2.text(sum(detail[:i]) + m / 2, -0.34, f"{m:.0f}", ha="center", fontsize=7.5)
    ax2.set_xlim(0, left * 1.05)
    ax2.set_yticks([])
    ax2.set_xlabel("EUR")
    ax2.set_title("Acheminement (vert) + taxes (rouge)", fontsize=10)
    ax2.grid(axis="x", alpha=0.3, lw=0.5)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.tight_layout()
    fig.savefig(IMAGES / "010_facture_reelle_decomposition.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_cee_industrie_plot() -> None:
    """MWh cumac par fiche CEE du secteur industrie (31 fiches de la page).

    Rejoue les 31 appels de ``011-cee/industrie.rst`` (engagement au 2026-09-28)
    et trace les montants en MWh cumac, du plus petit au plus grand. Les
    valeurs publiées (3 600 / 8 550 / 43 000 / 0,5 MWh cumac) sont vérifiées
    par ``assert``.
    """
    from CEE.CEE import calcul_CEE

    appels = [
        ("IND-BA-110", dict(type_chauffage='convectif', fonctionnement='3*8h_ArrWE', hauteur=12, puissance_nominale=500, zone='H1')),
        ("IND-BA-113", dict(surface=500, zone='H1')),
        ("IND-BA-114", dict(surface=500)),
        ("IND-BA-117", dict(type_appareil='radiant', fonctionnement='3*8h_ArrWE', puissance_nominale=50, zone='H1')),
        ("IND-EN-101", dict(type_construction='existant', surface=200)),
        ("IND-EN-102", dict(type_construction='existant', surface=200)),
        ("IND-UT-102", dict(application='pompage', puissance_nominale=75)),
        ("IND-UT-103", dict(fonctionnement='3*8h_ArrWE', Department=75, Heat_Use='chauffage de locaux', puissance_nominale=100)),
        ("IND-UT-104", dict(fonctionnement='3*8h_ArrWE', puissance_nominale=5000)),
        ("IND-UT-105", dict(fonctionnement='3*8h_ArrWE', puissance_nominale=5000)),
        ("IND-UT-113", dict(type_condensation='air_sec', delta_T=10, fonctionnement='3*8h_ArrWE', puissance_nominale=500)),
        ("IND-UT-114", dict(application='pompage', puissance_nominale=75)),
        ("IND-UT-115", dict(puissance_nominale=500)),
        ("IND-UT-116", dict(type_condensation='eau', puissance_nominale=500, zone='H1')),
        ("IND-UT-118", dict(nature='recuperateur_fumees', fonctionnement='3*8h_ArrWE', puissance_nominale=5000, temperature_fumees=400)),
        ("IND-UT-120", dict(puissance_nominale=100)),
        ("IND-UT-122", dict(fonctionnement='3*8h_ArrWE', puissance_nominale=100)),
        ("IND-UT-124", dict(nb_compresseurs=3, type_sequenceur='avec', puissance_nominale=100)),
        ("IND-UT-125", dict(fonctionnement='3*8h_ArrWE', puissance_nominale=5000, zone='A')),
        ("IND-UT-127", dict(type_transmission='poulie_courroie_synchrone', puissance_nominale=75)),
        ("IND-UT-129", dict(nature='electrique_neuve', fonctionnement='3*8h_ArrWE', puissance_nominale=500)),
        ("IND-UT-130", dict(fonctionnement='3*8h_ArrWE', puissance_nominale=5000)),
        ("IND-UT-131", dict(fonctionnement='3*8h_ArrWE', Temperature=75, Geometry='plan', S=100)),
        ("IND-UT-132", dict(puissance_utile=75)),
        ("IND-UT-133", dict(heures_fonctionnement=2000, taux_freinage=0.30, puissance_utile=75)),
        ("IND-UT-134", dict(fonctionnement='3*8h_ArrWE', duree_contrat=3, puissance_nominale=500, prix_mwh_cumac=5)),
        ("IND-UT-135", dict(fonctionnement='3*8h_ArrWE', Department=75, Supply_Temperature=12, puissance_nominale=500)),
        ("IND-UT-137", dict(Q=1000, Eelec=300)),
        ("IND-UT-138", dict(D=5000, Precup=300, rendement=0.4, Pconso=50)),
        ("IND-UT-139", dict(rendement=0.9, capacite_stockage=100, nb_cycles=200)),
        ("IND-UT-140", dict(fonctionnement='3*8h_ArrWE', debit_air=10)),
        ("IND-UT-141", dict(puissance_thermique_nominale=6, puissance_remplacee=5)),
    ]
    fiches = [(f, calcul_CEE(f, date_engagement="2026-09-28", **kw) / 1000.0)
              for f, kw in appels]

    # Valeurs publiées de la page (4 reprises — contrôle).
    m = dict(fiches)
    assert abs(m["IND-BA-110"] - 3600.0) < 0.1 and abs(m["IND-BA-114"] - 8550.0) < 0.1
    assert abs(m["IND-UT-141"] - 43000.0) < 0.1 and abs(m["IND-UT-140"] - 0.5) < 0.05

    fiches.sort(key=lambda t: t[1])
    noms = [f for f, _ in fiches]
    vals = [v for _, v in fiches]

    fig, ax = plt.subplots(figsize=(7.4, 7.0))
    y = list(range(len(noms)))
    ax.barh(y, vals, color="#2b6cb0", height=0.7)
    ax.set_yticks(y)
    ax.set_yticklabels(noms, fontsize=7)
    ax.set_xscale("log")
    ax.set_xlabel("MWh cumac (échelle log)")
    ax.set_title("CEE secteur industrie — 31 fiches, engagement au 2026-09-28")
    ax.grid(axis="x", alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for yi, v in zip(y, vals):
        ax.text(v * 1.08, yi, f"{v:,.1f}".replace(",", " "), va="center", fontsize=6.5)
    ax.set_xlim(min(vals) * 0.6, max(vals) * 3.0)
    fig.tight_layout()
    fig.savefig(IMAGES / "011_cee_industrie_fiches.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_cee_tertiaire_plot() -> None:
    """MWh cumac par fiche CEE du secteur tertiaire (54 fiches de la page).

    Rejoue les 54 appels de ``011-cee/tertiaire.rst`` (engagement au 2026-09-28)
    et trace les montants en MWh cumac, colorés par famille (BAT-EN, BAT-EQ,
    BAT-SE, BAT-TH), du plus petit au plus grand. Quatre valeurs publiées
    (1 248 / 1 152 / 8 550 / 2,6 MWh cumac) sont vérifiées par ``assert``.
    """
    from CEE.CEE import calcul_CEE

    appels = [
        ("BAT-EN-101", dict(surface=400, zone='H1', secteur_activite='sante')),
        ("BAT-EN-102", dict(surface=400, zone='H1', energie_chauffage='combustible', secteur_activite='bureaux')),
        ("BAT-EN-103", dict(surface=400, zone='H1', secteur_activite='bureaux')),
        ("BAT-EN-104", dict(surface=400, zone='H1', secteur_activite='bureaux', energie_chauffage='combustible')),
        ("BAT-EN-106", dict(surface=400, secteur_activite='bureaux', batiment='existant')),
        ("BAT-EN-107", dict(surface=400, zone='H1', energie_chauffage='combustible', secteur_activite='bureaux')),
        ("BAT-EN-108", dict(surface=400, secteur_activite='bureaux', batiment='existant')),
        ("BAT-EN-109", dict(surface=400, secteur_activite='bureaux', batiment='existant', territoire='reunion')),
        ("BAT-EN-110", dict(surface=400, facteur_solaire=0.3, batiment='existant', secteur_activite='bureaux', territoire='reunion')),
        ("BAT-EN-111", dict(surface=400, zone='H1', secteur_activite='bureaux')),
        ("BAT-EN-112", dict(surface=400, zone='H1')),
        ("BAT-EN-113", dict(surface=400, zone='H1', secteur_activite='bureaux')),
        ("BAT-EQ-117", dict(cas=1, puissance_positive=100)),
        ("BAT-EQ-123", dict(puissance_nominale=100, application='chauffage_pompage')),
        ("BAT-EQ-124", dict(longueur=20)),
        ("BAT-EQ-125", dict(longueur=20, type_meuble='simple')),
        ("BAT-EQ-129", dict(surface=400, zone='H1', secteur_activite='commerces')),
        ("BAT-EQ-130", dict(puissance_nominale=100, systeme='eau', delta_t=8, application='climatisation_confort')),
        ("BAT-EQ-131", dict(surface=400, secteur_activite='bureaux', localisation='metropole')),
        ("BAT-EQ-134", dict(longueur=20, classe_energetique='A', type_meuble='armoire_verticale')),
        ("BAT-EQ-135", dict(puissance_nominale=150)),
        ("BAT-SE-103", dict(surface=400, zone='H1')),
        ("BAT-SE-104", dict(surface=400, duree_garantie=3, zone='H1', postes='climatisation', secteur_activite='bureaux')),
        ("BAT-SE-105", dict(surface=400, zone='H1', secteur_activite='bureaux')),
        ("BAT-TH-103", dict(surface=400, zone='H1', secteur_activite='bureaux')),
        ("BAT-TH-105", dict(surface=400, zone='H1', secteur_activite='bureaux')),
        ("BAT-TH-108", dict(surface=400, zone='H1', secteur_activite='bureaux', energie_chauffage='combustible')),
        ("BAT-TH-109", dict(surface=400, zone='H1', secteur_activite='bureaux')),
        ("BAT-TH-110", dict(surface=400, usage='chauffage', zone='H1', secteur_activite='bureaux', coefficient_r=0.8, puissance_equipee=None, puissance_chaufferie=None)),
        ("BAT-TH-111", dict(besoin_annuel=100000, taux_couverture=50, production_solaire_utile=None)),
        ("BAT-TH-112", dict(puissance_nominale=100, application='climatisation')),
        ("BAT-TH-115", dict(secteur_activite='bureaux', classe_energetique='A', puissance_frigorifique=8.21, puissance_btu=None)),
        ("BAT-TH-116", dict(surfaces={'chauffage': 400}, classe='A', zone='H1', secteur_activite='bureaux')),
        ("BAT-TH-121", dict(besoin_annuel=100000, taux_couverture=60, type_chauffe_eau='collectif_centralise')),
        ("BAT-TH-122", dict(surface=400, secteur_activite='bureaux')),
        ("BAT-TH-125", dict(surface=400, type_ventilation='debit_constant', zone='H1', secteur_activite='bureaux')),
        ("BAT-TH-126", dict(surface=400, type_ventilation='debit_constant', zone='H1', secteur_activite='bureaux')),
        ("BAT-TH-127", dict(surface=400, puissance_souscrite=100, zone='H1', secteur_activite='bureaux', usage='chauffage')),
        ("BAT-TH-134", dict(puissance_nominale=100, application='climatisation_confort', condensation='atmosphere', departement=69)),
        ("BAT-TH-135", dict(puissance_nominale=100, application='climatisation_confort')),
        ("BAT-TH-139", dict(duree_annuelle=2000, puissance_recuperee=100, puissance_compresseurs=300, puissance_deja_recuperee=0)),
        ("BAT-TH-142", dict(zone='H2', puissance_convectif=120, puissance_radiatif=40)),
        ("BAT-TH-143", dict(zone='H1', secteur_activite='bureaux_restauration_commerces', surface_chauffee=400, surface_rafraichie=400)),
        ("BAT-TH-145", dict(puissance_nominale=100, application='climatisation_confort')),
        ("BAT-TH-153", dict(delta_t=10, puissance_nominale=100)),
        ("BAT-TH-154", dict(nombre_unites=10, efficacite=0.8, debits='egaux', usage='hotellerie', departement=69)),
        ("BAT-TH-156", dict(puissance_compresseurs=300, temperature_consigne=16, departement=69, secteur='hors_datacenter')),
        ("BAT-TH-157", dict(chaleur_utile=100000, puissance_chaudiere=500)),
        ("BAT-TH-158", dict(surface=400, zone='H1', secteur_activite='bureaux', puissance_calorifique=100, rooftop=False)),
        ("BAT-TH-159", dict(puissance_thermique=100, zone='H1', secteur_activite='bureaux')),
        ("BAT-TH-161", dict(puissance_nominale=900, nombre_groupes=2)),
        ("BAT-TH-162", dict(surface=400, puissance_thermique=100, usage='chauffage', zone='H1', secteur_activite='bureaux', etas=130, cop=None, puissance_chaufferie=300, coefficient_r=None)),
        ("BAT-TH-163", dict(surface=400, puissance_thermique=100, zone='H1', secteur_activite='bureaux', etas=130, cop=None, puissance_chaufferie=300, coefficient_r=None)),
        ("BAT-TH-164", dict(surface=400, puissance_thermique=100, zone='H1', secteur_activite='bureaux', etas=130, cop=None, puissance_chaufferie=300, coefficient_r=None)),
    ]
    fiches = [(f, calcul_CEE(f, date_engagement="2026-09-28", **kw) / 1000.0)
              for f, kw in appels]

    m = dict(fiches)
    assert abs(m["BAT-EN-101"] - 1248.0) < 0.1 and abs(m["BAT-EN-102"] - 1152.0) < 0.1
    assert abs(m["BAT-EQ-131"] - 8550.0) < 0.1 and abs(m["BAT-TH-115"] - 2.6) < 0.05

    fiches.sort(key=lambda t: t[1])
    noms = [f for f, _ in fiches]
    vals = [v for _, v in fiches]
    couleurs = {"BAT-EN": "#2b6cb0", "BAT-EQ": "#2f855a", "BAT-SE": "#b7791f", "BAT-TH": "#c53030"}
    cols = [couleurs.get(n[:6], "#718096") for n in noms]

    fig, ax = plt.subplots(figsize=(7.4, 11.0))
    y = list(range(len(noms)))
    ax.barh(y, vals, color=cols, height=0.7)
    ax.set_yticks(y)
    ax.set_yticklabels(noms, fontsize=6.5)
    ax.set_xscale("log")
    ax.set_xlabel("MWh cumac (échelle log)")
    ax.set_title("CEE secteur tertiaire — 54 fiches, engagement au 2026-09-28")
    ax.grid(axis="x", alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for yi, v in zip(y, vals):
        ax.text(v * 1.08, yi, f"{v:,.1f}".replace(",", " "), va="center", fontsize=5.8)
    ax.set_xlim(min(vals) * 0.6, max(vals) * 3.0)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=c, label=p) for p, c in couleurs.items()],
              fontsize=7.5, frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(IMAGES / "011_cee_tertiaire_fiches.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_cee_residentiel_plot() -> None:
    """MWh cumac par fiche CEE du secteur residentiel (56 fiches de la page).

    Rejoue les 56 appels de ``011-cee/residentiel.rst`` (engagement au 2026-09-28)
    et trace les montants en MWh cumac, colours par famille (BAR-EN, BAR-EQ,
    BAR-SE, BAR-TH), du plus petit au plus grand. Quatre valeurs publiees
    (153 / 520 / 1 426,7 / 0,2 MWh cumac) sont verifiees par ``assert``.
    """
    from CEE.CEE import calcul_CEE

    appels = [
        ("BAR-EN-101", dict(surface=90, departement=69)),
        ("BAR-EN-102", dict(surface=90, departement=69)),
        ("BAR-EN-103", dict(surface=90, departement=69)),
        ("BAR-EN-104", dict(surface=2, departement=69)),
        ("BAR-EN-105", dict(surface=90, departement=69)),
        ("BAR-EN-106", dict(surface=90, type_logement='maison', etat_logement='existant')),
        ("BAR-EN-107", dict(surface=90, type_logement='maison', etat_logement='existant', resistance_thermique=4)),
        ("BAR-EN-108", dict(surface=90, departement=69, nombre_fermetures=2)),
        ("BAR-EN-109", dict(surface=90, type_logement='maison')),
        ("BAR-EN-110", dict(nombre_fenetres=8, departement=69)),
        ("BAR-EQ-115", dict(type_logement='maison', surface_habitable=100, suivi_confort=False, departement=69, nombre_appartements=1)),
        ("BAR-SE-104", dict(nombre_appartements=40, departement=69)),
        ("BAR-SE-105", dict(duree_garantie=2, nombre_appartements=40, departement=69)),
        ("BAR-SE-106", dict(type_logement='appartement', usages=['chauffage_electrique', 'electricite_specifique'], departement=69)),
        ("BAR-SE-107", dict(nombre_logements=40, departement=69)),
        ("BAR-SE-108", dict(type_logement='appartement', departement=69)),
        ("BAR-TH-101", dict(zone='H1')),
        ("BAR-TH-102", dict(besoin_annuel=10000, taux_couverture=50, production_solaire_utile=5000)),
        ("BAR-TH-110", dict(nombre_radiateurs=10, type_logement='maison', departement=69)),
        ("BAR-TH-111", dict(surface_habitable=100, energie_chauffage='combustible', departement=69)),
        ("BAR-TH-112", dict(etas=130, departement=69)),
        ("BAR-TH-113", dict(zone='H1')),
        ("BAR-TH-116", dict(surface=100, type_logement='maison', departement=69)),
        ("BAR-TH-117", dict(nombre_robinets=10, type_logement='maison', departement=69)),
        ("BAR-TH-122", dict(nombre_appartements=40, puissance_chaudieres_equipees=200, puissance_chaufferie=300, avec_bar_th_150=False, departement=69)),
        ("BAR-TH-123", dict(nombre_appartements=40, departement=69)),
        ("BAR-TH-124", dict(surface=90, etat_logement='existant', territoire='reunion', departement=974)),
        ("BAR-TH-125", dict(type_installation='collectif', type_ventilation='autoreglable', nombre_logements=10, surface_habitable=700, departement=69)),
        ("BAR-TH-127", dict(type_installation='collectif', type_systeme='A', caisson='standard', nombre_logements=10, surface_habitable=700, departement=69)),
        ("BAR-TH-129", dict(type_logement='maison', scop=4.5, surface_chauffee=100, departement=69)),
        ("BAR-TH-130", dict(cef=15, sref=100, cep_max=50, mode_chauffage='electrique', mode_ecs='electrique')),
        ("BAR-TH-135", dict(besoin_annuel=10000, taux_couverture=60, type_appoint='individualise', etat_logement='existant', territoire='reunion', departement=974)),
        ("BAR-TH-137", dict(type_logement='appartement', nombre_appartements=40, surface_habitable=2800, departement=69)),
        ("BAR-TH-139", dict(puissance_nominale=5)),
        ("BAR-TH-141", dict(puissance_btu=9000, seer=7, classe='A++', nombre_climatiseurs=2)),
        ("BAR-TH-143", dict(zone='H1')),
        ("BAR-TH-148", dict(type_logement='maison')),
        ("BAR-TH-155", dict(nombre_appartements=40, type_systeme='A', extracteur='standard', departement=69)),
        ("BAR-TH-158", dict(nombre_emetteurs=10, type_logement='maison', departement=69)),
        ("BAR-TH-159", dict(type_logement='maison', etas=145, surface_chauffee=110, departement=69)),
        ("BAR-TH-161", dict(nombre_housses=50, diametre_nominal=32, temperature_fluide=100, departement=69, type_point='housse')),
        ("BAR-TH-162", dict()),
        ("BAR-TH-165", dict(chaleur_nette_utile=50000, puissance_nominale=20)),
        ("BAR-TH-168", dict(surface=4, usage='ecs', departement=69)),
        ("BAR-TH-169", dict(nombre_appartements=40, pacs=[(4.0, 0.6)], departement=69)),
        ("BAR-TH-170", dict(puissance_electrique=1000)),
        ("BAR-TH-171", dict(type_logement='maison', etas=145, surface_chauffee=110, zone='H2')),
        ("BAR-TH-172", dict(etas=145, surface_chauffee=110, departement=69, usage='chauffage')),
        ("BAR-TH-173", dict(nombre_emetteurs=8, type_logement='maison', departement=69)),
        ("BAR-TH-174", dict(sauts_classe=3, surface_habitable=100)),
        ("BAR-TH-175", dict(sauts_classe=3, surface_habitable=100)),
        ("BAR-TH-176", dict(type_logement='maison', volume_chauffe_eau=200, departement=69)),
        ("BAR-TH-177", dict(surface_habitable=100)),
        ("BAR-TH-178", dict(nombre_appartements=40, pacs=[{'puissance': 100, 'etas': 130}], puissance_chaufferie=300, usage='chauffage', departement=69)),
        ("BAR-TH-179", dict(nombre_appartements=40, pacs=[{'puissance': 100, 'etas': 130}], puissance_chaufferie=300, usage='chauffage', departement=69)),
        ("BAR-TH-180", dict(nombre_appartements=40, pacs=[{'puissance': 100, 'etas': 130}], puissance_chaufferie=300, usage='chauffage', departement=69)),
    ]
    fiches = [(f, calcul_CEE(f, date_engagement="2026-09-28", **kw) / 1000.0)
              for f, kw in appels]

    m = dict(fiches)
    assert abs(m["BAR-EN-101"] - 153.0) < 0.1 and abs(m["BAR-SE-107"] - 520.0) < 0.1
    assert abs(m["BAR-TH-180"] - 1426.7) < 0.1 and abs(m["BAR-SE-106"] - 0.2) < 0.05

    fiches.sort(key=lambda t: t[1])
    noms = [f for f, _ in fiches]
    vals = [v for _, v in fiches]
    couleurs = {"BAR-EN": "#2b6cb0", "BAR-EQ": "#2f855a", "BAR-SE": "#b7791f", "BAR-TH": "#c53030"}
    cols = [couleurs.get(n[:6], "#718096") for n in noms]

    fig, ax = plt.subplots(figsize=(7.4, 11.0))
    y = list(range(len(noms)))
    ax.barh(y, vals, color=cols, height=0.7)
    ax.set_yticks(y)
    ax.set_yticklabels(noms, fontsize=6.5)
    ax.set_xscale("log")
    ax.set_xlabel("MWh cumac (echelle log)")
    ax.set_title("CEE secteur residentiel — 56 fiches, engagement au 2026-09-28")
    ax.grid(axis="x", alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for yi, v in zip(y, vals):
        ax.text(v * 1.08, yi, f"{v:,.1f}".replace(",", " "), va="center", fontsize=5.8)
    ax.set_xlim(min(vals) * 0.6, max(vals) * 3.0)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=c, label=p) for p, c in couleurs.items()],
              fontsize=7.5, frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(IMAGES / "011_cee_residentiel_fiches.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_cee_agriculture_plot() -> None:
    """MWh cumac par fiche CEE du secteur agriculture (25 fiches de la page).

    Rejoue les 25 appels de ``011-cee/agriculture.rst`` (engagement au
    2026-09-28) et trace les montants en MWh cumac, colors par famille
    (AGRI-EQ, AGRI-SE, AGRI-TH). Quatre valeurs publiees (415 / 1 450 /
    5 300 / 20 MWh cumac) sont verifiees par ``assert``.
    """
    from CEE.CEE import calcul_CEE

    appels = [
        ("AGRI-EQ-101", dict(type_serre='maraichere', surface=5000)),
        ("AGRI-EQ-102", dict(type_serre='maraichere', surface=5000)),
        ("AGRI-EQ-104", dict(type_serre='maraichere', surface=5000)),
        ("AGRI-EQ-105", dict(nombre_vehicules=3)),
        ("AGRI-EQ-106", dict(type_regulation='capteurs_thermiques', volume_cereales=2000)),
        ("AGRI-EQ-107", dict(type_serre='maraichere', surface=5000)),
        ("AGRI-EQ-108", dict(surface=5000)),
        ("AGRI-EQ-109", dict(type_paroi='double_paroi_etfe', type_serre='maraichere', surface=5000)),
        ("AGRI-EQ-111", dict(type_serre='maraichere', surface=5000)),
        ("AGRI-EQ-112", dict(type_serre='maraichere', surface=5000)),
        ("AGRI-SE-101", dict(puissance_moteur_ch=150)),
        ("AGRI-TH-101", dict(surface=5000)),
        ("AGRI-TH-102", dict(surface=5000)),
        ("AGRI-TH-103", dict(production_laitiere=500000)),
        ("AGRI-TH-104", dict(duree_besoins_ponderee=3000, duree_fonctionnement_compresseurs=2000, puissance_systeme_recuperation=50, puissance_a_couvrir=100, puissance_compresseurs=150, puissance_deja_recuperee=0)),
        ("AGRI-TH-105", dict(production_laitiere=500000)),
        ("AGRI-TH-108", dict(type_serre='maraichere', surface=5000, puissance_thermique_nominale=200, efficacite_saisonniere=130, type_pac='basse')),
        ("AGRI-TH-109", dict(type_serre='maraichere', surface=5000)),
        ("AGRI-TH-110", dict(type_serre='maraichere', surface=5000, puissance_thermique_nominale=500)),
        ("AGRI-TH-113", dict(surface=5000)),
        ("AGRI-TH-118", dict(surface=5000)),
        ("AGRI-UT-101", dict(application='pompage_irrigation', puissance_nominale=150)),
        ("AGRI-UT-102", dict(application='pompe_irrigation', puissance_nominale=150)),
        ("AGRI-UT-103", dict(puissance_electrique_nominale=150)),
        ("AGRI-UT-104", dict(type_condensation='atmosphere', puissance_electrique_nominale=150, zone='H1')),
    ]
    fiches = [(f, calcul_CEE(f, date_engagement="2026-09-28", **kw) / 1000.0)
              for f, kw in appels]

    m = dict(fiches)
    assert abs(m["AGRI-EQ-101"] - 415.0) < 0.1 and abs(m["AGRI-EQ-102"] - 1450.0) < 0.1
    assert abs(m["AGRI-EQ-109"] - 5300.0) < 0.1 and abs(m["AGRI-EQ-106"] - 20.0) < 0.05

    fiches.sort(key=lambda t: t[1])
    noms = [f for f, _ in fiches]
    vals = [v for _, v in fiches]
    couleurs = {"AGRI-EQ": "#2f855a", "AGRI-SE": "#b7791f", "AGRI-TH": "#c53030", "AGRI-UT": "#2b6cb0"}
    cols = [couleurs.get(n[:7], "#718096") for n in noms]

    fig, ax = plt.subplots(figsize=(7.4, 5.6))
    y = list(range(len(noms)))
    ax.barh(y, vals, color=cols, height=0.7)
    ax.set_yticks(y)
    ax.set_yticklabels(noms, fontsize=7)
    ax.set_xscale("log")
    ax.set_xlabel("MWh cumac (echelle log)")
    ax.set_title("CEE secteur agriculture — 25 fiches, engagement au 2026-09-28")
    ax.grid(axis="x", alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for yi, v in zip(y, vals):
        ax.text(v * 1.08, yi, f"{v:,.1f}".replace(",", " "), va="center", fontsize=6.5)
    ax.set_xlim(min(vals) * 0.6, max(vals) * 3.0)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=c, label=p) for p, c in couleurs.items()],
              fontsize=7.5, frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(IMAGES / "011_cee_agriculture_fiches.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_cee_reseaux_transport_plot() -> None:
    """MWh cumac par fiche CEE des reseaux de chaleur et transports (47 fiches).

    Rejoue les 47 appels de ``011-cee/reseaux_transport.rst`` (engagement au
    2026-09-28) et trace les montants en MWh cumac, colors par famille
    (RES-CH, RES-EC, TRA-EQ, TRA-SE). Quatre valeurs publiees
    (1 155 / 7 067 / 18 600 / 1,3 MWh cumac) sont verifiees par ``assert``.
    """
    from CEE.CEE import calcul_CEE

    appels = [
        ("RES-CH-103", dict(secteur_activite='bureaux', surface_chauffee=5000, zone='H1')),
        ("RES-CH-104", dict(nb_appartements=40, departement=59)),
        ("RES-CH-105", dict(dn=100, longueur=500, duree_utilisation_mois=12)),
        ("RES-CH-106", dict(norme_isolation='classe_4', fluide='eau_chaude', dn=100, longueur=500, duree_utilisation_mois=12)),
        ("RES-CH-108", dict(chaleur_nette_kwh_an=500000)),
        ("RES-EC-104", dict(nb_luminaires_gradation=100, nb_luminaires_gradation_detection=50)),
        ("TRA-EQ-101", dict(longueur_uti='UTIinf9', nb_voyage_an=200, nb_uti=10)),
        ("TRA-EQ-103", dict(categorie_vehicule='M1', nb_vehicules=3)),
        ("TRA-EQ-104", dict(volume_diesel_l=10000, fuel_economy_diesel_pct=1.5)),
        ("TRA-EQ-106", dict(kilometrage_annuel_moyen=50000, nb_pneus_classe_a=4, nb_pneus_classe_b=0, nb_pneus_classe_c=0)),
        ("TRA-EQ-107", dict(type_bateau='Bateau DEK (1 000 t)', bassin_navigation='Seine', nb_voyage_uti=100)),
        ("TRA-EQ-108", dict(type_ligne='Calais_Folkstone', nb_voyage_ligne=200)),
        ("TRA-EQ-109", dict(bassin_navigation='seine', tkm_releve=1000000)),
        ("TRA-EQ-110", dict(type_automoteur='dek', bassin_navigation='seine', tkm_releve=1000000)),
        ("TRA-EQ-111", dict(rg_pondere=2.5)),
        ("TRA-EQ-113", dict(volume_lubrifiant_m3=10, y1_pct=-0.5, y2_pct=1)),
        ("TRA-EQ-114", dict(origine='neuf', categorie_vehicule='M1', nb_vehicules=3)),
        ("TRA-EQ-115", dict(nb_vehicules=3)),
        ("TRA-EQ-117", dict(origine='neuf', categorie_vehicule='M1', nb_vehicules=3)),
        ("TRA-EQ-118", dict(navires=[{'facade': 'manche', 'art': 'trainants', 'longueur': 20, 'volume_m3': 10}], gain_pct=1.5)),
        ("TRA-EQ-119", dict(type_acquisition='auxiliaire', gain=0.03, volume_auxiliaire_m3=1, concentration=0.001)),
        ("TRA-EQ-120", dict(type_unite='automoteur', bassin_navigation='seine', port_en_lourd_t=400, tkm_releve=1000000)),
        ("TRA-EQ-121", dict(mode_acquisition='location', nb_cycles=100)),
        ("TRA-EQ-122", dict(nb_engins=3)),
        ("TRA-EQ-123", dict(categorie_vehicule='M1', nb_simulateurs=2)),
        ("TRA-EQ-124", dict(type_port='maritime', consommation_kwh=1000000)),
        ("TRA-EQ-125", dict(type_vehicule='fret', nb_heures_moteur=500)),
        ("TRA-EQ-126", dict(motorisation_initiale='thermique', type_bateau='plaisance', heures_relevees=200, puissance_initiale_kw=150)),
        ("TRA-EQ-127", dict(motorisation='electrique', type_bateau='plaisance', heures_relevees=200, puissance_kw=50)),
        ("TRA-EQ-128", dict(categorie_vehicule='autocar_standard', nb_vehicules=3)),
        ("TRA-EQ-129", dict(operation='neuf', type_vehicule='porteur', nb_vehicules=3, ptac_t=19)),
        ("TRA-EQ-130", dict(acquereur='autre_personne_morale', categorie_vehicule='L7e-C', nb_vehicules=3)),
        ("TRA-EQ-132", dict(type_navire='art_trainant', longueur=20, nb_jours_mer=200)),
        ("TRA-EQ-133", dict(nb_vehicules=3)),
        ("TRA-SE-101", dict(categorie_vehicule='N2', nb_personnes_formees=10)),
        ("TRA-SE-102", dict(categorie_vehicule='M1', nb_personnes_formees=10)),
        ("TRA-SE-105", dict(nb_pneumatiques=100)),
        ("TRA-SE-106", dict(type_unite='automoteur', bassin_navigation='seine', equipement='debitmetre', port_en_lourd_t=400, tkm_releve=1000000)),
        ("TRA-SE-107", dict(type_unite='automoteur', bassin_navigation='seine', port_en_lourd_t=400, tkm_releve=1000000)),
        ("TRA-SE-108", dict(nb_ensembles_articules=3, nb_porteurs=3)),
        ("TRA-SE-109", dict(nb_vehicules=3)),
        ("TRA-SE-110", dict(nb_ensembles_articules=3, nb_porteurs=3)),
        ("TRA-SE-111", dict(nb_vehicules=3)),
        ("TRA-SE-112", dict(nb_abonnements=100)),
        ("TRA-SE-113", dict(nb_cartes=100)),
        ("TRA-SE-116", dict(type_flux='existant', tkm=1000000, duree_contrat_mois=12)),
        ("TRA-SE-117", dict(type_flux='existant', trajets=[{'type_bateau': 'automoteur', 'port_en_lourd_t': 500, 'voie': 'seine', 'tkm': 1000000}], duree_contrat_mois=12)),
    ]
    fiches = [(f, calcul_CEE(f, date_engagement="2026-09-28", **kw) / 1000.0)
              for f, kw in appels]

    m = dict(fiches)
    assert abs(m["RES-CH-103"] - 1155.0) < 0.1 and abs(m["RES-CH-108"] - 7067.0) < 0.1
    assert abs(m["TRA-EQ-101"] - 18600.0) < 0.1 and abs(m["TRA-SE-111"] - 1.3) < 0.1

    fiches.sort(key=lambda t: t[1])
    noms = [f for f, _ in fiches]
    vals = [v for _, v in fiches]
    couleurs = {"RES-CH": "#c53030", "RES-EC": "#2b6cb0",
                "TRA-EQ": "#2f855a", "TRA-SE": "#b7791f"}
    cols = [couleurs.get(n[:6], "#718096") for n in noms]

    fig, ax = plt.subplots(figsize=(7.4, 9.6))
    y = list(range(len(noms)))
    ax.barh(y, vals, color=cols, height=0.7)
    ax.set_yticks(y)
    ax.set_yticklabels(noms, fontsize=6.5)
    ax.set_xscale("log")
    ax.set_xlabel("MWh cumac (echelle log)")
    ax.set_title("CEE reseaux et transports — 47 fiches, engagement au 2026-09-28")
    ax.grid(axis="x", alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for yi, v in zip(y, vals):
        ax.text(v * 1.12, yi, f"{v:,.1f}".replace(",", " "), va="center", fontsize=5.8)
    ax.set_xlim(min(vals) * 0.6, max(vals) * 3.0)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=c, label=p) for p, c in couleurs.items()],
              fontsize=7.5, frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(IMAGES / "011_cee_reseaux_transport_fiches.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_quickstart_mur_plot() -> None:
    """Profil de température dans un mur composite (quickstart.rst).

    Rejoue l'exemple de ``quickstart.rst`` : mur de 10 m², he=23, hi=8,
    Ti=20 °C, Te=-10 °C, parpaings 20 cm + polystyrène 5 cm + plâtre 2 cm, puis
    la variante à 12 cm d'isolant. Trace la température à travers les couches
    (points du ``df``) pour les deux murs. Les valeurs publiées (R 2,018 →
    4,351 ; flux 148,66 → 68,94 W ; −53,6 %) sont vérifiées par ``assert``.
    """
    from HeatTransfer import CompositeWall

    def mur(iso):
        m = CompositeWall.Object(he=23, hi=8, Ti=20, Te=-10, A=10)
        m.add_layer(thickness=0.20, material="Parpaings creux")
        m.add_layer(thickness=iso, material="Polystyrène")
        m.add_layer(thickness=0.02, material="Plâtre")
        m.calculate()
        return m

    m5, m12 = mur(0.05), mur(0.12)
    assert abs(m5.R_total - 2.018) < 0.002 and abs(m12.R_total - 4.351) < 0.002
    assert abs(m5.Q - 148.66) < 0.05 and abs(m12.Q - 68.94) < 0.05
    assert abs(100 * (m5.Q - m12.Q) / m5.Q - 53.6) < 0.1

    def points(m):
        """Un point par ligne du df : position de SORTIE de la couche, en m."""
        df = m.df
        x, T = [], []
        pos = 0.0
        for _, r in df.iterrows():
            nom = str(r["Matériau"])
            if not nom.startswith("Air"):
                pos += float(r["Épaisseur (m)"])
            x.append(pos)
            T.append(float(r["Température sortie (°C)"]))
        return x, T

    x5, T5 = points(m5)
    x12, T12 = points(m12)

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    ax.plot(x5, T5, "o-", color="#2b6cb0", lw=1.8, ms=5, label="isolant 5 cm (Q = 148,7 W)")
    ax.plot(x12, T12, "s--", color="#c53030", lw=1.6, ms=5, label="isolant 12 cm (Q = 68,9 W)")
    ax.axhline(0, color="#718096", lw=0.8, ls=":")
    ax.text(0.22, 1.5, "point de rosée (0 °C)", fontsize=7.5, color="#4a5568")
    ax.set_xlabel("position dans la paroi, de l'extérieur (0) à l'intérieur (m)")
    ax.set_ylabel("température (°C)")
    ax.set_title("Profil de température dans le mur composite — quickstart")
    ax.legend(fontsize=8, frameon=False, loc="lower right")
    ax.grid(alpha=0.3, lw=0.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGES / "quickstart_profil_mur.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


def generate_pinch_limites_plot() -> None:
    """Grande courbe composite des deux cas limites de ``limites.rst``.

    Gauche : le probleme a SEUIL (``pinch_case == 'seuil'``) -- la GCC ne
    touche zero qu'a une extremite, Qh,min = 0. Droite : le pincement UNIQUE
    (``pinch_case == 'unique'``), qui passe par zero a 110 C, Qh,min = 170 kW.
    Les valeurs publiees de la page sont verifiees par ``assert``.
    """
    import pandas as pd
    from PinchAnalysis import PinchAnalysis

    def gcc(df):
        obj = PinchAnalysis.Object(df)
        return obj, obj.GCC

    seuil_df = pd.DataFrame({
        "id": [1, 2, 3], "name": ["H1", "H2", "C1"],
        "Ti": [250, 200, 20], "To": [60, 40, 200],
        "mCp": [1.0, 1.0, 1.0], "dTmin2": [10] * 3,
    })
    unique_df = pd.DataFrame({
        "id": [1, 2, 3, 4], "name": ["H1", "H2", "C1", "C2"],
        "Ti": [200, 120, 60, 100], "To": [100, 40, 150, 300],
        "mCp": [1.0, 1.0, 1.0, 1.0], "dTmin2": [10] * 4,
    })

    s_obj, s_gcc = gcc(seuil_df)
    u_obj, u_gcc = gcc(unique_df)

    assert s_obj.pinch_case == "seuil" and s_obj.Heating_duty == 0
    assert abs(s_obj.Cooling_duty - 170.0) < 0.01
    assert u_obj.pinch_case == "unique"
    assert abs(u_obj.Heating_duty - 170.0) < 0.01 and abs(u_obj.Cooling_duty - 60.0) < 0.01
    assert [float(t) for t in u_obj.Pinch_Temperatures] == [110.0]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 4.0), sharey=True)
    for ax, obj, g, titre in ((ax1, s_obj, s_gcc, "seuil — aucun pincement interne"),
                              (ax2, u_obj, u_gcc, "unique — un pincement a 110 C")):
        ax.step(g["cumulative_delta_H"], g["T_shifted"], where="post", color="#2b6cb0", lw=1.8)
        ax.axvline(0, color="#718096", lw=0.8, ls=":")
        ax.set_xlabel("enthalpie cumulee Q (kW)")
        ax.set_title(titre, fontsize=9)
        ax.grid(alpha=0.3, lw=0.5)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    ax1.set_ylabel("temperature decalee (C)")
    ax1.text(0.04, 0.08, f"Qh,min = {s_obj.Heating_duty:.0f} kW\nQc,min = {s_obj.Cooling_duty:.0f} kW",
             transform=ax1.transAxes, fontsize=7.5, color="#4a5568")
    ax2.text(0.04, 0.08, f"Qh,min = {u_obj.Heating_duty:.0f} kW\nQc,min = {u_obj.Cooling_duty:.0f} kW",
             transform=ax2.transAxes, fontsize=7.5, color="#4a5568")
    fig.suptitle("GCC des cas limites — seuil contre pincement unique (PinchAnalysis)", fontsize=10)
    fig.tight_layout()
    fig.savefig(IMAGES / "006_pinch_limites_gcc.svg", format="svg", bbox_inches="tight")
    plt.close(fig)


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
    generate_pompe_reseau_plot()
    generate_vannes_regulation_plot()
    generate_reseau_transitoire_plot()
    generate_segmented_tube_plots()
    generate_convection_vent_plot()
    generate_coolingcoil_sensible_plot()
    generate_heatingcoil_nut_plot()
    generate_equilibrage_point_fonctionnement_plot()
    generate_onoff_controller_plot()
    generate_groupe_froid_charge_partielle_plot()
    generate_pertes_cycle_plot()
    generate_condenseur_calandre_plot()
    generate_nh3_lino3_equilibre_plot()
    generate_echangeur_givrant_plot()
    generate_masse_interne_plot()
    generate_avant_projet_batiment_plot()
    generate_heat_exchange_element_plot()
    generate_branch_state_plot()
    generate_retards_mesure_plot()
    generate_fluid_regime_plot()
    generate_exergy_environment_plot()
    generate_network_elements_plot()
    generate_signal_link_plot()
    generate_courbe_plr_plot()
    generate_reseau_thermique_ports_plot()
    generate_ipmvp_reference_suivi_plot()
    generate_dju_costic_plot()
    generate_facture_gaz_plot()
    generate_prix_spot_jour_plot()
    generate_rentabilite_projet_plot()
    generate_cee_principe_schema()
    generate_noyau_calcul_lot_plot()
    generate_control_valve_dpmax_plot()
    generate_cee_fiches_applicables_plot()
    generate_openweathermap_schema()
    generate_fumees_point_rosee_plot()
    generate_registre_sources_plot()
    generate_double_tube_plot()
    generate_pinch_balance_plot()
    generate_transcritical_co2_plot()
    generate_refrigeration_bangbang_plot()
    generate_air_humide_plot()
    generate_grilles_turpe_plot()
    generate_facture_reelle_decomposition_plot()
    generate_cee_industrie_plot()
    generate_cee_tertiaire_plot()
    generate_cee_residentiel_plot()
    generate_cee_agriculture_plot()
    generate_cee_reseaux_transport_plot()
    generate_quickstart_mur_plot()
    generate_pinch_limites_plot()
    print("generated real model plots")


if __name__ == "__main__":
    main()
