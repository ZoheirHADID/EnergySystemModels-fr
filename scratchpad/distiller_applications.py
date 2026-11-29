"""Distille le chapitre 10 (Etudes de Cas et Applications) dans les chapitres thematiques.

Consigne de Zoheir (2026-11-27) : « les cas du chapitre 10 doivent etre distilles
pour chaque thematique dans sa partie du rapport approprie, jusqu'a ce que le
chapitre 10 n'existe plus en tant que tel ».

Repartition decidee :
  Cas 1 (audit agroalimentaire)  -> ch.4 Production d'utilities, en fin de chapitre
  Cas 2 (chaleur des compresseurs) -> ch.4 section « Production d'air comprime »
  Cas 3 (PAC haute temperature)  -> ch.4 section « Pompes a chaleur industrielles »
  Synthese des cas               -> ch.1 (la chaine de valeur, vue d'ensemble)

Le script NE SUPPRIME RIEN tant que les trois blocs ne sont pas localises : il
s'arrete au premier echec. Il est idempotent (relance = rien a faire).
"""
import io
import os
import sys

for _flux in (sys.stdout, sys.stderr):
    try:
        _flux.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook"
APP = os.path.join(RACINE, "chapters", "09-applications.tex")
UTIL = os.path.join(RACINE, "chapters", "04-production-utilites.tex")
INTRO = os.path.join(RACINE, "chapters", "01-introduction.tex")


def lire(chemin):
    return io.open(chemin, encoding="utf-8", errors="replace").read()


def ecrire(chemin, texte):
    io.open(chemin, "w", encoding="utf-8", newline="").write(texte)


source = lire(APP)
lignes = source.splitlines()


def bloc(debut, fin):
    """Bloc [debut; fin[ par numeros de ligne 1-based."""
    return "\n".join(lignes[debut - 1:fin - 1]).rstrip()


# Bornes reperees dans le fichier (verifiees plus bas par leur contenu).
cas1 = bloc(8, 64)     # \section{Cas 1 ...} jusqu'a \section{Cas 2
cas2 = bloc(64, 109)   # \section{Cas 2 ...} jusqu'a \section{Cas 3
cas3 = bloc(109, 140)  # \section{Cas 3 ...} jusqu'a \section{Synthese
synthese = bloc(140, 161)

for nom, texte, marque in (("cas1", cas1, "\\section{Cas 1"),
                          ("cas2", cas2, "\\section{Cas 2"),
                          ("cas3", cas3, "\\section{Cas 3"),
                          ("synthese", synthese, "\\section{Synt")):
    assert texte.startswith(marque), (nom, texte[:60])
    print("%-9s %6d octets" % (nom, len(texte)))

# --- renumerotation : ce ne sont plus des « Cas 1/2/3 » d'un chapitre ---
cas1 = cas1.replace("\\section{Cas 1 : Audit Énergétique d'un Site Industriel Agroalimentaire}",
                    "\\section{Étude de cas : audit énergétique d'un site agroalimentaire}")
cas2 = cas2.replace("\\section{Cas 2 : Récupération de Chaleur sur Compresseurs d'Air}",
                    "\\subsection{Étude de cas : récupération de la chaleur des compresseurs}")
cas3 = cas3.replace("\\section{Cas 3 : Dimensionnement d'une PAC Haute Température pour Décarbonation}",
                    "\\subsection{Étude de cas : PAC haute température pour la décarbonation}")
# labels : on conserve les noms pour ne pas casser d'eventuels renvois
synthese = synthese.replace("\\section{Synthèse des Études de Cas}",
                            "\\section{Ce que trois études de cas enseignent}")

# --- destination 1 : cas 1 en fin du chapitre 4 (avant la conclusion) ---
util = lire(UTIL)
ancre_concl = "\\section{Conclusion du chapitre}"
assert util.count(ancre_concl) == 1, "ancre de fin de chapitre 4 introuvable"
if "audit énergétique d'un site agroalimentaire" not in util:
    util = util.replace(ancre_concl, cas1 + "\n\n" + ancre_concl, 1)
    print("cas 1 -> ch.4, avant la conclusion")

# --- destination 2 : cas 2 dans « Production d'Air Comprimé » ---
ancre_air = "\\section{Optimisation Globale et Technologies Émergentes}"
assert util.count(ancre_air) == 1, "ancre de fin de section air comprime introuvable"
if "récupération de la chaleur des compresseurs" not in util:
    util = util.replace(ancre_air, cas2 + "\n\n" + ancre_air, 1)
    print("cas 2 -> ch.4, fin de la section air comprime")

# --- destination 3 : cas 3 dans « Pompes à Chaleur Industrielles » ---
ancre_pac = "\\section{Production de Chaleur par Chaudières Industrielles}"
assert util.count(ancre_pac) == 1, "ancre de fin de section PAC introuvable"
if "PAC haute température pour la décarbonation" not in util:
    util = util.replace(ancre_pac, cas3 + "\n\n" + ancre_pac, 1)
    print("cas 3 -> ch.4, fin de la section PAC")

ecrire(UTIL, util)

# --- destination 4 : la synthese en chapitre 1 (vue d'ensemble) ---
intro = lire(INTRO)
ancre_intro = "\\section{Exemple d'une Chaîne Complète}"
assert intro.count(ancre_intro) == 1, "ancre du chapitre 1 introuvable"
if "trois études de cas enseignent" not in intro:
    intro = intro.replace(ancre_intro, synthese + "\n\n" + ancre_intro, 1)
    print("synthese -> ch.1, avant « Exemple d'une Chaine Complete »")
    ecrire(INTRO, intro)

