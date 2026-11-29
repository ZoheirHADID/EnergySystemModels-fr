"""Detail des 16 sources au registre mais sans usage : que decrivent-elles ?"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.References import registry as r

SANS_USAGE = [
    "rouhani_axelsson_1970", "muller_steinhagen_heck_1986", "chisholm_1967",
    "kim_mudawar_2012", "kim_mudawar_2013", "martin_1996", "yan_lin_1999",
    "amalfi_2016", "wang_1999_louver", "wang_2000_plain", "jin_2013",
    "winandy_2002", "lemort_2009", "kim_pettersen_bullard_2004", "liao_2000",
]
for cle in SANS_USAGE:
    s = r._SOURCES.get(cle)
    if s is None:
        print("%-28s ABSENT" % cle)
        continue
    titre = getattr(s, "title", "?")
    annee = getattr(s, "year", "?")
    print("%-28s %s (%s)" % (cle, str(titre)[:88], annee))
