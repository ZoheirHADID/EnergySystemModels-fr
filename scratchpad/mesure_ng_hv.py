"""Mesure PCS, PCI, densite et Wobbe du gaz de reference."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Combustion.NG_Heating_Value import NG_Heating_Value

GasComponent = NG_Heating_Value.GasComponent

COMPO = [GasComponent("CH4", 0.9489), GasComponent("C2H6", 0.01235),
         GasComponent("C3H8", 0.00935), GasComponent("C4H10", 0.00614),
         GasComponent("C5H12", 0.00162), GasComponent("C6H14", 0.00056),
         GasComponent("N2", 0.00839), GasComponent("CO2", 0.01269)]

g = NG_Heating_Value(comps=COMPO)
print([a for a in dir(g) if not a.startswith("_")])
print()
for nom in ("HHV_mol", "LHV_mol", "M_mix", "Cp_mix", "Z", "sum_b"):
    v = getattr(g, nom, None)
    v = v() if callable(v) else v
    print("%-12s %s" % (nom, round(v, 4) if isinstance(v, float) else v))
