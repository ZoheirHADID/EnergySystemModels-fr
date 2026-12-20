"""Verifie la sensibilite a l'O2 affichee sur la figure."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X import (
    NG_Boiler_Efficiency as B)

GAZ = {'CH4': 0.9489, 'C2H6': 0.01235, 'C3H8': 0.00935, 'n-C4H10': 0.00614,
       'i-C5H12': 0.00162, 'n-C6H14': 0.00056, 'N2': 0.00839, 'CO2': 0.01269}

for o2 in (0.015, 0.025, 0.035):
    b = B(gas_composition=GAZ, ng_flow_Nm3h=2000, flue_gas_temperature_C=180,
          O2_measured=o2, boiler_type='water_tube',
          design_useful_heat_kW=22000)
    b.calculate()
    print("O2 %.1f %% -> rendement PCI %.2f %%  (page : %s)"
          % (o2 * 100, b.efficiency_LHV * 100,
             {0.015: "92,70", 0.025: "92,42", 0.035: "92,09"}[o2]))
