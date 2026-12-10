"""Génère l'annexe des grilles TURPE (``docs/source/010-achat-energie/grilles_turpe.rst``).

Les tableaux sont construits **à partir du fichier de grilles de la
bibliothèque** (``src/Facture/coefficients_elec.json``), sans aucune valeur
écrite à la main : un tableau par profil (domaine de tension × version
d'utilisation), une ligne par grille, triées par date de début de validité,
avec tous les coefficients que ``TurpeCalculator`` lit.

Usage :

    py -3.12 tools/grilles_turpe.py                    # bibliothèque ../EnergySystemModels
    py -3.12 tools/grilles_turpe.py --lib CHEMIN/src   # autre arbre (ex. HEAD extrait)
    py -3.12 tools/banc_doc.py --page docs/source/010-achat-energie/grilles_turpe.rst
"""

from __future__ import annotations

import argparse
import re
import json
import math
import subprocess
from pathlib import Path

DOC_ROOT = Path(__file__).resolve().parent.parent
LIB_ROOT = DOC_ROOT.parent / "EnergySystemModels"
PAGE = DOC_ROOT / "docs" / "source" / "010-achat-energie" / "grilles_turpe.rst"

DOMAINES = ["HTA", "BT > 36 kVA", "BT < 36 kVA"]
VERSIONS = {
    "HTA": ["CU_pf", "CU_pm", "LU_pf", "LU_pm", "CU"],
    "BT > 36 kVA": ["CU", "MU", "LU"],
    "BT < 36 kVA": ["CU", "CU4", "MU4", "MUDT", "LU"],
}
POSTES_5 = ["Pointe", "HPH", "HCH", "HPB", "HCB"]
POSTES_4 = ["HPH", "HCH", "HPB", "HCB"]

EXEMPLE = '''
import json
from pathlib import Path
import pandas as pd
import Facture

fichier = Path(Facture.__file__).parent / "coefficients_elec.json"
grilles = pd.DataFrame(json.loads(fichier.read_text(encoding="utf-8"))["coefficients"])
profil = grilles[(grilles.domaine_tension == "HTA") & (grilles.version_utilisation == "LU_pf")
                 & (grilles.cadre_contractuel == "contrat unique") & (grilles.TURPE == "TURPE 7")]
for _, g in profil.sort_values("start_date").iterrows():
    print(g.start_date, g.expiration_date, "b =", g.b, "c =", g.c,
          "CG =", g.euro_an_CG, "CC =", g.euro_an_CC)
'''

CONTROLE = '''
# Grilles au 01/08/2026 recopiées de la brochure Enedis (p. 10, 15, 16 et 19), contrat unique
import json
from pathlib import Path
import Facture

enedis = {   # version : (b en €/kW/an ou €/kVA/an, c en c€/kWh)
    ("HTA", "CU_pf"): ([14.85, 14.85, 14.85, 12.93, 11.56], [5.91, 4.36, 2.05, 1.04, 0.71]),
    ("HTA", "CU_pm"): ([14.85, 14.85, 14.85, 12.93, 11.56], [7.22, 4.17, 2.05, 1.04, 0.71]),
    ("HTA", "LU_pf"): ([36.40, 33.28, 21.01, 14.77, 11.91], [2.73, 2.16, 1.51, 0.95, 0.70]),
    ("HTA", "LU_pm"): ([39.43, 35.34, 21.01, 14.77, 11.91], [3.25, 1.93, 1.51, 0.95, 0.70]),
    ("BT > 36 kVA", "CU"): ([18.15, 16.45, 15.00, 12.34], [7.12, 4.34, 2.19, 1.57]),
    ("BT > 36 kVA", "LU"): ([31.08, 21.82, 17.15, 12.75], [5.86, 3.58, 2.07, 1.54]),
    ("BT < 36 kVA", "CU4"): ([10.42] * 4, [7.72, 4.09, 1.71, 1.20]),
    ("BT < 36 kVA", "MU4"): ([12.49] * 4, [7.21, 3.84, 1.66, 1.14]),
    ("BT < 36 kVA", "LU"): ([95.96] * 4, [1.29] * 4),
    ("BT < 36 kVA", "CU"): ([11.41] * 4, [4.99] * 4),
    ("BT < 36 kVA", "MUDT"): ([13.90] * 4, [5.09, 3.61, 5.09, 3.61]),
}
fichier = Path(Facture.__file__).parent / "coefficients_elec.json"
livrees = {(g["domaine_tension"], g["version_utilisation"]): g
           for g in json.loads(fichier.read_text(encoding="utf-8"))["coefficients"]
           if g["start_date"] == "2026-08-01" and g.get("cadre_contractuel") == "contrat unique"}
compares = ecarts = 0
for version, (b, c) in enedis.items():
    g = livrees[version]
    for officiel, livre in zip(b + c, g["b"] + [100 * x for x in g["c"]]):
        compares += 1
        ecarts += abs(officiel - livre) > 1e-6
print("Versions :", len(enedis), "sur", len(livrees), "livrées")
print("Coefficients comparés :", compares)
print("Coefficients différents :", ecarts)
'''

VALIDATION = '''
.. admonition:: Validation : brochure Enedis et délibérations de la CRE
   :class: validation

   **Sources.** `Brochure Enedis, TURPE 7 au 01/08/2026 <https://www.enedis.fr/media/4717/download>`__, p. 9 à 19.
   CRE, `délibération n° 2025-08 <https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf>`__,
   p. 6 à 16, et `n° 2024-122 <https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf>`__,
   p. 21, 23, 26 et 27.

   **Montage.** Coefficients recopiés à la main depuis les documents, puis comparés au fichier de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 40 20 20 20

      * - Grandeur
        - Attendu
        - Fichier
        - Écart
      * - Coefficients comparés
        - 96
        - 96
        - nul
      * - Coefficients différents
        - 0
        - 0
        - nul

   **Ce que disent les chiffres.** Les onze versions en vigueur sont exactes. Les grilles de février 2025 (HTA, CU4)
   et de novembre 2024 (BT > 36 kVA, CU) sont refaites à la main dans les exemples :
   :doc:`exemples/exemple_hta_lu_pm`, :doc:`exemples/exemple_bt_p36_cu`, :doc:`exemples/exemple_bt_m36_cu4`.

   **Conclusion.** Les prix actuels sont sûrs. Les grilles d'avant novembre 2024 ne sont pas relues ici : pour une
   vieille facture, ouvrez la source citée sous le tableau.
'''

VARIANTE = '''
# variante : un profil BT ≤ 36 kVA (MUDT) sur tout l'historique
import json
from pathlib import Path
import pandas as pd
import Facture

fichier = Path(Facture.__file__).parent / "coefficients_elec.json"
grilles = pd.DataFrame(json.loads(fichier.read_text(encoding="utf-8"))["coefficients"])
mudt = grilles[(grilles.domaine_tension == "BT < 36 kVA") & (grilles.version_utilisation == "MUDT")
               & (grilles.cadre_contractuel == "contrat unique")].sort_values("start_date")
for _, g in mudt.iterrows():
    print(g.TURPE, g.start_date, "HP", g.c[0], "HC", g.c[1], "EUR/kWh ; b", g.b[0], "EUR/kVA/an")
'''


def _vide(v):
    return v is None or (isinstance(v, float) and math.isnan(v))


def _nombre(v, chiffres=None):
    if _vide(v):
        return "—"
    if chiffres is None:
        texte = repr(float(v)) if isinstance(v, float) else str(v)
        if texte.endswith(".0"):
            texte = texte[:-2]
    else:
        texte = f"{float(v):.{chiffres}f}"
    return texte.replace(".", ",")


def _date(iso):
    if _vide(iso) or not iso:
        return "—"
    a, m, j = str(iso)[:10].split("-")
    return f"{j}/{m}/{a}"


# Le guide est public : une note de la bibliothèque peut citer la facture d'un site
# réel. Seuls les fournisseurs et gestionnaires nationaux restent nommés.
_FACTURE_NOMMEE = re.compile(
    r"\b(factures?) (?!EDF|ENGIE|Enedis|TURPE|HTA|BT|CU|LU|MU)[A-Z][a-zé]+(?: \([A-Z][\w' -]+\))?")


def _cellule(texte):
    texte = str(texte).replace("\n", " ").strip()
    return _FACTURE_NOMMEE.sub(lambda m: m[1] + (" réelles" if m[1].endswith("s") else " réelle"), texte)


def tableau(grilles, n_postes, cle):
    postes = POSTES_5 if n_postes == 5 else POSTES_4
    entetes = (["N°", "Validité", "TURPE", "Cadre"]
               + [f"b {p}" for p in postes] + [f"c {p}" for p in postes]
               + ["CG €/an", "CC €/an", "CMDPS", "CTA"])
    lignes = [f".. list-table:: {cle}",
              "   :header-rows: 1",
              "   :class: tableau-grilles",
              ""]
    lignes.append("   * - " + "\n     - ".join(entetes))
    for num, g in grilles:
        cellules = [str(num),
                    f"{_date(g['start_date'])} → {_date(g.get('expiration_date'))}",
                    g["TURPE"].replace("TURPE ", ""),
                    "—" if _vide(g.get("cadre_contractuel")) else g["cadre_contractuel"]]
        cellules += [_nombre(x) for x in g["b"]]
        cellules += [_nombre(x) for x in g["c"]]
        cellules += [_nombre(g.get("euro_an_CG")), _nombre(g.get("euro_an_CC")),
                     _nombre(g.get("coefficient_CMDPS")), _nombre(g.get("coef_CTA"))]
        lignes.append("   * - " + "\n     - ".join(cellules))
    return lignes


def generer(lib_src: Path) -> str:
    fichier = lib_src / "Facture" / "coefficients_elec.json"
    donnees = json.loads(fichier.read_text(encoding="utf-8"))
    grilles = donnees["coefficients"]
    try:
        commit = subprocess.run(["git", "-C", str(LIB_ROOT), "log", "-1", "--format=%h",
                                 "--", "src/Facture/coefficients_elec.json"],
                                capture_output=True, text=True, check=True).stdout.strip()
    except Exception:  # pragma: no cover - hors dépôt git
        commit = "inconnu"

    out = []
    w = out.append
    w(".. _grilles_turpe:")
    w("")
    w("Grilles TURPE : tous les coefficients, par profil et par date")
    w("=============================================================")
    w("")
    w("Cette annexe liste **toutes les grilles** que ``TurpeCalculator`` sait "
      "appliquer, avec **tous les coefficients** qu'il lit : un tableau par "
      "profil (domaine de tension × version d'utilisation), une ligne par grille, "
      "dans l'ordre des dates de validité. Elle est générée par "
      "``tools/grilles_turpe.py`` à partir du fichier "
      "``Facture/coefficients_elec.json`` de la bibliothèque (dernière "
      f"modification : commit ``{commit}``) : aucune valeur n'y est recopiée à "
      "la main. Mode d'emploi du calcul : :doc:`contrat_electricite`.")
    w("")
    w(f"**{len(grilles)} grilles**, {sum(1 for g in grilles if g['TURPE']=='TURPE 7')} "
      f"TURPE 7, {sum(1 for g in grilles if g['TURPE']=='TURPE 6')} TURPE 6, "
      f"{sum(1 for g in grilles if g['TURPE']=='TURPE 5')} TURPE 5 et "
      f"{sum(1 for g in grilles if g['TURPE']=='TURPE 4')} TURPE 4.")
    w("")
    w("Lire les tableaux")
    w("-----------------")
    w("")
    w(".. list-table::")
    w("   :header-rows: 1")
    w("   :widths: 22 58 20")
    w("")
    for a, b, c in [
        ("Colonne", "Contenu", "Unité"),
        ("Validité", "Premier et dernier jour d'application de la grille "
         "(« — » : pas d'échéance connue)", "date"),
        ("Cadre", "``contrat unique`` (fournisseur) ou ``CARD`` (contrat d'accès "
         "direct) ; la gestion (CG) diffère", "—"),
        ("b …", "Composante de soutirage, part **puissance**, par poste "
         "horosaisonnier ; tarif dégressif appliqué aux écarts de puissance "
         "souscrite (``b1 × (PS_HPH − PS_Pointe)``…)", "€/kW/an (€/kVA/an en BT ≤ 36 kVA)"),
        ("c …", "Composante de soutirage, part **énergie**, par poste", "€/kWh"),
        ("CG, CC", "Composantes annuelles de gestion et de comptage", "€/an"),
        ("CMDPS", "Coefficient des dépassements de puissance souscrite", "voir :doc:`contrat_electricite`"),
        ("CTA", "Taux de la contribution tarifaire d'acheminement, appliqué à la "
         "part fixe", "fraction"),
    ]:
        w(f"   * - {a}")
        w(f"     - {b}")
        w(f"     - {c}")
    w("")
    w("**Postes.** Une grille à cinq valeurs se lit Pointe, HPH, HCH, HPB, HCB ; "
      "une grille à quatre valeurs se lit HPH, HCH, HPB, HCB. En BT ≤ 36 kVA, la "
      "bibliothèque range aussi quatre valeurs : identiques pour une version à un "
      "seul prix (CU, LU), alternées heures pleines / heures creuses pour MUDT, "
      "par saison et plage pour CU4 et MU4.")
    w("")
    w("**Sources.** Chaque grille porte sa source (délibération de la CRE, page) ; "
      "elles sont listées sous chaque tableau, renvoyées par le numéro de ligne.")
    w("")
    w("Retrouver les grilles d'un profil")
    w("---------------------------------")
    w("")
    w("Les mêmes données se lisent depuis Python ; ici les grilles HTA LU_pf en "
      "contrat unique depuis le TURPE 7 :")
    w("")
    w(".. code-block:: python")
    w("")
    for l in EXEMPLE.strip("\n").split("\n"):
        w(("   " + l) if l else "")
    w("")
    w("Sortie réelle :")
    w("")
    w(".. code-block:: text")
    w("")
    sortie = subprocess.run([__import__("sys").executable, "-c", EXEMPLE], capture_output=True, text=True,
                            env={**__import__("os").environ, "PYTHONPATH": str(lib_src),
                                 "PYTHONUTF8": "1"}, check=True).stdout
    for l in sortie.rstrip("\n").split("\n"):
        w(("   " + l.rstrip()) if l.strip() else "")
    w("")
    w("Paramètres à personnaliser")
    w("--------------------------")
    w("")
    w(".. list-table::")
    w("   :header-rows: 1")
    w("   :widths: 26 50 24")
    w("")
    for a, b, c in [
        ("Filtre", "Effet", "Valeurs"),
        ("``domaine_tension``", "Domaine de tension du point de livraison",
         "``HTA``, ``BT > 36 kVA``, ``BT < 36 kVA``"),
        ("``version_utilisation``", "Version tarifaire du contrat ; fixe le nombre de postes",
         "voir les titres des tableaux ci-dessous"),
        ("``cadre_contractuel``", "Contrat unique ou CARD ; seule la gestion (CG) change",
         "``contrat unique``, ``CARD``"),
        ("``TURPE`` / ``start_date``", "Génération tarifaire et date d'entrée en vigueur",
         "TURPE 4 à TURPE 7"),
    ]:
        w(f"   * - {a}")
        w(f"     - {b}")
        w(f"     - {c}")
    w("")
    w("Variante : l'évolution d'un coefficient sur tout l'historique")
    w("-------------------------------------------------------------")
    w("")
    w("Le prix de l'énergie en heures pleines et en heures creuses d'un "
      "particulier en MUDT (BT ≤ 36 kVA, contrat unique), grille par grille :")
    w("")
    w(".. code-block:: python")
    w("")
    for l in VARIANTE.strip("\n").split("\n"):
        w(("   " + l) if l else "")
    w("")
    w("Sortie réelle :")
    w("")
    w(".. code-block:: text")
    w("")
    sortie = subprocess.run([__import__("sys").executable, "-c", VARIANTE],
                            capture_output=True, text=True,
                            env={**__import__("os").environ, "PYTHONPATH": str(lib_src),
                                 "PYTHONUTF8": "1"}, check=True).stdout
    for l in sortie.rstrip("\n").split("\n"):
        w(("   " + l.rstrip()) if l.strip() else "")
    w("")
    w("Contrôle : la grille en vigueur contre la brochure Enedis")
    w("---------------------------------------------------------")
    w("")
    w(".. code-block:: python")
    w("")
    for l in CONTROLE.strip("\n").split("\n"):
        w(("   " + l) if l else "")
    w("")
    w("Sortie réelle :")
    w("")
    w(".. code-block:: text")
    w("")
    sortie = subprocess.run([__import__("sys").executable, "-c", CONTROLE],
                            capture_output=True, text=True,
                            env={**__import__("os").environ, "PYTHONPATH": str(lib_src),
                                 "PYTHONUTF8": "1"}, check=True).stdout
    for l in sortie.rstrip("\n").split("\n"):
        w(("   " + l.rstrip()) if l.strip() else "")
    w("")
    for l in VALIDATION.strip("\n").split("\n"):
        w(l)
    w("")
    w("**Pièges.** Une grille couvre une période **entière** de facture, sinon "
      "``GrilleTURPEIntrouvableError`` (sauf en BT > 36 kVA, découpée entre "
      "grilles) ; le cadre ``CARD`` ne change que la composante de gestion ; une "
      "grille retirée (fin de page) n'est plus jamais appliquée.")
    w("")

    for domaine in DOMAINES:
        titre = f"Domaine {domaine}"
        w(titre)
        w("-" * len(titre))
        w("")
        versions = VERSIONS[domaine] + sorted(
            {g["version_utilisation"] for g in grilles if g["domaine_tension"] == domaine}
            - set(VERSIONS[domaine]))
        for version in versions:
            choix = sorted((g for g in grilles if g["domaine_tension"] == domaine
                            and g["version_utilisation"] == version),
                           key=lambda g: (g["start_date"], str(g.get("cadre_contractuel"))))
            if not choix:
                continue
            sous = f"{domaine} — {version} ({len(choix)} grille{'s' if len(choix) > 1 else ''})"
            w(sous)
            w("~" * len(sous))
            w("")
            numerotees = list(enumerate(choix, 1))
            for n in sorted({len(g["b"]) for g in choix}, reverse=True):
                bloc = [(k, g) for k, g in numerotees if len(g["b"]) == n]
                cle = f"{domaine} {version}, grilles à {n} postes" if len(
                    {len(g['b']) for g in choix}) > 1 else f"{domaine} {version}"
                out.extend(tableau(bloc, n, cle))
                w("")
            # Coefficients propres à la HTA (raccordement)
            if domaine == "HTA" and any(not _vide(g.get("euro_cellules")) for g in choix):
                w("Composantes de raccordement HTA (cellules, km de ligne) :")
                w("")
                w(".. list-table::")
                w("   :header-rows: 1")
                w("")
                w("   * - N°\n     - Cellules €/an\n     - km aérien €/an\n     - km souterrain €/an")
                for k, g in numerotees:
                    w(f"   * - {k}\n     - {_nombre(g.get('euro_cellules'))}"
                      f"\n     - {_nombre(g.get('euro_km_aerien'))}"
                      f"\n     - {_nombre(g.get('euro_km_souterrain'))}")
                w("")
            w("Sources :")
            w("")
            for k, g in numerotees:
                src = _cellule(g.get("source") or "non renseignée")
                w(f"{k}. {src}")
            w("")

    retirees = donnees.get("grilles_retirees") or []
    if retirees:
        w("Grilles retirées")
        w("----------------")
        w("")
        w(f"{len(retirees)} grilles ont été retirées du calcul faute de source ou "
          "parce qu'elles ne correspondaient pas à la délibération ; la "
          "bibliothèque garde leur motif :")
        w("")
        for g in retirees:
            motif = _cellule(g.get("motif_retrait", ""))
            w(f"* **{g.get('TURPE', '')} {g.get('domaine_tension', '')} "
              f"{g.get('version_utilisation', '')} {_date(g.get('start_date'))}** — {motif}")
        w("")
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--lib", type=Path, default=LIB_ROOT / "src")
    args = p.parse_args()
    PAGE.write_text(generer(args.lib).replace("\n", "\r\n") + "\r\n", encoding="utf-8",
                    newline="")
    print(PAGE)


if __name__ == "__main__":
    main()
