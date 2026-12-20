"""Verifie la syntaxe compacte de parse_layers telle qu'ecrite dans la fiche."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from HeatTransfer.CompositeWall import parse_layers

essais = [
    "1|50 ; 20|0.04 ; 5|50",
    "1|50;20|0.04;5|50",
    "100|Laine de verre",
]
for s in essais:
    try:
        couches = parse_layers(s)
        print("OK   %-28s -> %r" % (s, couches))
    except Exception as exc:
        print("ECHEC %-28s -> %s: %s" % (s, type(exc).__name__, str(exc)[:60]))

