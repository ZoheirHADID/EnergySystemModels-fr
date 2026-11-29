"""Pourquoi la paroi detaillee ne redonne-t-elle pas l'UA global ?"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from HeatTransfer.ThermalNetwork import (
    ConductionLayer, Convection, FixedTemperature, Heat_connect, ThermalNetwork)

r_total = 1.0 / 45.0
h_ext, a, h_int = 23.0, 10.0, 8.0
r_ext = 1.0 / (h_ext * a)
r_int = 1.0 / (h_int * a)
r_couche = r_total - r_ext - r_int
print("R total = %.6f ; R ext = %.6f ; R int = %.6f ; R couche = %.6f"
      % (r_total, r_ext, r_int, r_couche))

zone = FixedTemperature(20.0)
dehors = FixedTemperature(-5.0)
conv_int = Convection(h=h_int, area=a)
couche = ConductionLayer(thickness=1.0, area=a, conductivity=1.0 / r_couche)
conv_ext = Convection(h=h_ext, area=a)
# chaine : zone - conv_int - couche - conv_ext - dehors
Heat_connect(zone.port, conv_int.port_a)
Heat_connect(conv_int.port_b, couche.port_a)
Heat_connect(couche.port_b, conv_ext.port_a)
Heat_connect(conv_ext.port_b, dehors.port)

res = ThermalNetwork(zone, dehors, conv_int, couche, conv_ext)
res.solve()
print("statut :", res.status)
for nom, e in (("conv_int", conv_int), ("couche", couche), ("conv_ext", conv_ext)):
    print("  %-9s Q = %9.3f W  (G = %.6f)" % (nom, e.Q_W, e.conductance_W_K))
print("\nattendu : UA * dT = 45 * 25 = 1125 W")
print("obtenu  :", sum(e.Q_W for e in (conv_int, couche, conv_ext)))
