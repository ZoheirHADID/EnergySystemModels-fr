"""Mesure les pertes reelles d'une chaudiere gaz, pour la figure.

Cas repris de test/Combustion/test_economiseur_fumees.py : gaz de Hassi R'Mel,
2 000 Nm3/h, fumees a 180 degC, O2 mesure 3,5 %, tubes d'eau.
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X import (
    NG_Boiler_Efficiency as B)

GAZ = {'CH4': 0.9489, 'C2H6': 0.01235, 'C3H8': 0.00935, 'n-C4H10': 0.00614,
       'i-C5H12': 0.00162, 'n-C6H14': 0.00056, 'N2': 0.00839, 'CO2': 0.01269}

b = B(gas_composition=GAZ, ng_flow_Nm3h=2000, flue_gas_temperature_C=180,
      O2_measured=0.035, boiler_type='water_tube',
      design_useful_heat_kW=22000)
b.calculate()

for nom in ("efficiency_LHV", "efficiency_HHV", "flue_gas_loss",
            "water_vapor_loss", "CO_loss", "radiation_loss",
            "excess_air_pct", "flue_gas_loss_kW", "fuel_input_LHV_kW",
            "useful_heat_LHV_kW"):
    v = getattr(b, nom, "absent")
    print("%-22s %s" % (nom, round(v, 4) if isinstance(v, float) else v))

