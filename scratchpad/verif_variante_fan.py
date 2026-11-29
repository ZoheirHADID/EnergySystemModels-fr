"""Verifie les sorties de la variante publiee dans la page Ventilateur."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Aeraulic.FanPower import FanPower


def essai(eta=0.60, transmission=1.00, charge=None):
    v = FanPower()
    v.qv_m3_s = 20000 / 3600
    v.delta_P_total = 850.0
    v.eta_fan = eta
    v.eta_transmission = transmission
    v.calculate()
    energie = (v.energy_kWh_year if charge is None
               else v.energy_kWh_variateur(charge))
    return v.P_electric_W / 1e3, energie


for etiquette, reglages in (
        ("aubes arriere, direct  ", {}),
        ("aubes avant (0,65)     ", {"eta": 0.65}),
        ("courroie (0,90)        ", {"transmission": 0.90}),
        ("arriere + variateur 80%", {"charge": 0.80})):
    p, e = essai(**reglages)
    print("%s P = %5.2f kW   E = %6.0f kWh/an" % (etiquette, p, e))

# les valeurs du tableau
v = FanPower()
v.qv_m3_s, v.delta_P_total, v.eta_fan = 20000 / 3600, 850.0, 0.85
v.calculate()
print("\neta 0,85 -> P = %.2f kW" % (v.P_electric_W / 1e3))
v = FanPower()
v.qv_m3_s, v.delta_P_total, v.eta_fan, v.eta_motor = 20000 / 3600, 850.0, 0.60, 0.95
v.calculate()
print("eta_motor 0,95 -> P = %.2f kW (+%.1f %%)"
      % (v.P_electric_W / 1e3, (1 / 0.95 - 1) * 100))
