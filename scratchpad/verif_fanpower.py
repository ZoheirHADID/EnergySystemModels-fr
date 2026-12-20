"""Rejoue l'exemple FanPower de la page pour verifier la figure."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Aeraulic.FanPower import FanPower

vent = FanPower()
vent.qv_m3_s = 20000 / 3600
vent.delta_P_total = 850.0
vent.eta_fan = 0.60
vent.calculate()

print("P   =", round(vent.P_electric_W / 1e3, 2), "kW   (page : 7,87)")
print("SFP =", round(vent.SFP_W_per_m3s), "W/(m3/s)   (page : 1417)")
print("E   =", round(vent.energy_kWh_year), "kWh/an   (page : 68944)")
print()
print("rendements reels : fan", vent.eta_fan,
      "| transmission", vent.eta_transmission,
      "| moteur", vent.eta_motor)
