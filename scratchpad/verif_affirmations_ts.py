"""Verifie les affirmations de la page series_chronologiques.rst."""
import subprocess
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

# 1) headless : matplotlib ne doit pas etre charge a l'import
code = ("import sys; sys.path.insert(0, r'A:\\OneDrive\\_Github_\\EnergySystemModels\\src');"
        "import ThermodynamicCycles.Signals.TimeSeries;"
        "print('matplotlib' in sys.modules, 'PyQt5' in sys.modules)")
sortie = subprocess.run([sys.executable, "-c", code],
                        capture_output=True, text=True)
print("modules charges a l'import (matplotlib, PyQt5) :", sortie.stdout.strip())

# 2) time_column force
import pandas as pd
from ThermodynamicCycles.Signals.TimeSeries import TimeSeriesTable

df = pd.DataFrame({"quand": pd.date_range("2026-01-01", periods=3, freq="h"),
                   "puissance_kW": [1.0, 2.0, 3.0]})
t = TimeSeriesTable.from_dataframe(df, time_column="quand")
print("time_column force :", t.time_column, "| series :", t.names)

# 3) step_seconds sur pas irregulier
df2 = pd.DataFrame({"date": pd.to_datetime(["2026-01-01 00:00", "2026-01-01 01:00",
                                            "2026-01-01 03:00"]),
                    "x": [1.0, 2.0, 3.0]})
t2 = TimeSeriesTable.from_dataframe(df2)
print("pas irregulier -> step_seconds :", t2.step_seconds)
