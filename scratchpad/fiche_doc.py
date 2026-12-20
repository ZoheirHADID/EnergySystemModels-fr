"""Affiche la docstring (valeurs admises) de fonctions de fiches CEE."""
import importlib
import inspect
import sys

sys.stdout.reconfigure(encoding="utf-8")
m = importlib.import_module("CEE.CEE")

for nom in sys.argv[1:]:
    src = inspect.getsource(getattr(m, nom))
    doc = src[src.find('"""') + 3:]
    doc = doc[:doc.find('"""')]
    print("=== %s\n%s\n" % (nom, doc.strip()[:900]))
