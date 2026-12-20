"""Mesure le comportement reel de TimeSeriesTable avant toute doc."""
import sys

import pandas as pd

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Signals.TimeSeries import TimeSeriesTable

# une heure manquante au milieu de six ; le temps est une COLONNE
df = pd.DataFrame({
    "horodatage": pd.date_range("2026-01-01", periods=6, freq="h"),
    "charge_kW": [100.0, 120.0, None, 150.0, 140.0, 130.0],
    "prix_EUR_MWh": [50.0, 55.0, 60.0, 58.0, 52.0, 49.0]})

t = TimeSeriesTable.from_dataframe(df)
print("colonnes    :", t.names)
print("pas (s)     :", t.step_seconds)
print("description :")
print(t.describe().to_string())

rempli = t.fill("interpolate")
print("\nfill(interpolate) :", list(rempli.data["charge_kW"]))
rempli2 = t.fill("zero")
print("fill(zero)        :", list(rempli2.data["charge_kW"]))
try:
    t.fill("mean")
except Exception as exc:
    print("fill('mean') refuse :", str(exc)[:70])


