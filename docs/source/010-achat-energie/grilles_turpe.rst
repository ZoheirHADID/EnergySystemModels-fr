.. _grilles_turpe:

Grilles TURPE : tous les coefficients, par profil et par date
=============================================================

Cette annexe liste **toutes les grilles** que ``TurpeCalculator`` sait appliquer, avec **tous les coefficients** qu'il lit : un tableau par profil (domaine de tension × version d'utilisation), une ligne par grille, dans l'ordre des dates de validité. Elle est générée par ``tools/grilles_turpe.py`` à partir du fichier ``Facture/coefficients_elec.json`` de la bibliothèque (dernière modification : commit ``c54364ba``) : aucune valeur n'y est recopiée à la main. Mode d'emploi du calcul : :doc:`contrat_electricite`.

**254 grilles**, 44 TURPE 7, 101 TURPE 6, 90 TURPE 5 et 19 TURPE 4.

Lire les tableaux
-----------------

.. list-table::
   :header-rows: 1
   :widths: 22 58 20

   * - Colonne
     - Contenu
     - Unité
   * - Validité
     - Premier et dernier jour d'application de la grille (« — » : pas d'échéance connue)
     - date
   * - Cadre
     - ``contrat unique`` (fournisseur) ou ``CARD`` (contrat d'accès direct) ; la gestion (CG) diffère
     - —
   * - b …
     - Composante de soutirage, part **puissance**, par poste horosaisonnier ; tarif dégressif appliqué aux écarts de puissance souscrite (``b1 × (PS_HPH − PS_Pointe)``…)
     - €/kW/an (€/kVA/an en BT ≤ 36 kVA)
   * - c …
     - Composante de soutirage, part **énergie**, par poste
     - €/kWh
   * - CG, CC
     - Composantes annuelles de gestion et de comptage
     - €/an
   * - CMDPS
     - Coefficient des dépassements de puissance souscrite
     - voir :doc:`contrat_electricite`
   * - CTA
     - Taux de la contribution tarifaire d'acheminement, appliqué à la part fixe
     - fraction

**Postes.** Une grille à cinq valeurs se lit Pointe, HPH, HCH, HPB, HCB ; une grille à quatre valeurs se lit HPH, HCH, HPB, HCB. En BT ≤ 36 kVA, la bibliothèque range aussi quatre valeurs : identiques pour une version à un seul prix (CU, LU), alternées heures pleines / heures creuses pour MUDT, par saison et plage pour CU4 et MU4.

**Sources.** Chaque grille porte sa source (délibération de la CRE, page) ; elles sont listées sous chaque tableau, renvoyées par le numéro de ligne.

Retrouver les grilles d'un profil
---------------------------------

Les mêmes données se lisent depuis Python ; ici les grilles HTA LU_pf en contrat unique depuis le TURPE 7 :

.. code-block:: python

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

Sortie réelle :

.. code-block:: text

   2025-08-01 2026-07-31 b = [35.33, 32.3, 20.39, 14.33, 11.56] c = [0.0265, 0.021, 0.0147, 0.0092, 0.0068] CG = 435.72 CC = 376.39
   2026-08-01 2029-07-31 b = [36.4, 33.28, 21.01, 14.77, 11.91] c = [0.0273, 0.0216, 0.0151, 0.0095, 0.007] CG = 445.09 CC = 387.84

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 50 24

   * - Filtre
     - Effet
     - Valeurs
   * - ``domaine_tension``
     - Domaine de tension du point de livraison
     - ``HTA``, ``BT > 36 kVA``, ``BT < 36 kVA``
   * - ``version_utilisation``
     - Version tarifaire du contrat ; fixe le nombre de postes
     - voir les titres des tableaux ci-dessous
   * - ``cadre_contractuel``
     - Contrat unique ou CARD ; seule la gestion (CG) change
     - ``contrat unique``, ``CARD``
   * - ``TURPE`` / ``start_date``
     - Génération tarifaire et date d'entrée en vigueur
     - TURPE 4 à TURPE 7

Variante : l'évolution d'un coefficient sur tout l'historique
-------------------------------------------------------------

Le prix de l'énergie en heures pleines et en heures creuses d'un particulier en MUDT (BT ≤ 36 kVA, contrat unique), grille par grille :

.. code-block:: python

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

Sortie réelle :

.. code-block:: text

   TURPE 5 2018-08-01 HP 0.0388 HC 0.0238 EUR/kWh ; b 7.2 EUR/kVA/an
   TURPE 5 2019-08-01 HP 0.04 HC 0.0245 EUR/kWh ; b 7.92 EUR/kVA/an
   TURPE 5 2020-08-01 HP 0.0411 HC 0.0251 EUR/kWh ; b 8.52 EUR/kVA/an
   TURPE 6 2022-08-01 HP 0.0402 HC 0.0284 EUR/kWh ; b 11.04 EUR/kVA/an
   TURPE 6 2023-08-01 HP 0.0447 HC 0.0316 EUR/kWh ; b 12.24 EUR/kVA/an
   TURPE 6 2024-11-01 HP 0.0468 HC 0.0331 EUR/kWh ; b 12.72 EUR/kVA/an
   TURPE 6 2025-02-01 HP 0.0504 HC 0.0357 EUR/kWh ; b 13.8 EUR/kVA/an
   TURPE 7 2025-08-01 HP 0.0494 HC 0.035 EUR/kWh ; b 13.49 EUR/kVA/an
   TURPE 7 2026-08-01 HP 0.0509 HC 0.0361 EUR/kWh ; b 13.9 EUR/kVA/an

.. figure:: ../images/010_grilles_turpe_mudt.svg
   :alt: Évolution des prix HP, HC et de la part puissance de la grille TURPE MUDT, 2018 à 2026

   Les neuf grilles ci-dessus en courbe. À gauche l'axe des prix de l'énergie
   (HP en bleu, HC en vert, c€/kWh) ; à droite la part puissance ``b``
   (rouge, €/kVA/an). En sept ans, le prix HP passe de 3,88 à 5,09 c€/kWh
   (+31 %) et la part puissance de 7,2 à 13,9 €/kVA/an (+93 %). Les trois
   courbes montent ensemble — le raccordement et la puissance souscrite
   pèsent plus lourd qu'avant dans la facture du particulier.

Contrôle : la grille en vigueur contre la brochure Enedis
---------------------------------------------------------

.. code-block:: python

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

Sortie réelle :

.. code-block:: text

   Versions : 11 sur 11 livrées
   Coefficients comparés : 96
   Coefficients différents : 0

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

**Pièges.** Une grille couvre une période **entière** de facture, sinon ``GrilleTURPEIntrouvableError`` (sauf en BT > 36 kVA, découpée entre grilles) ; le cadre ``CARD`` ne change que la composante de gestion ; une grille retirée (fin de page) n'est plus jamais appliquée.

Domaine HTA
-----------

HTA — CU_pf (24 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: HTA CU_pf
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b Pointe
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c Pointe
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/08/2017 → 31/12/2017
     - 5
     - CARD
     - 2,59
     - 2,32
     - 1,96
     - 1,78
     - 0,93
     - 0,0303
     - 0,0285
     - 0,0205
     - 0,019
     - 0,0115
     - 429,96
     - 534,48
     - 0,11
     - 0,2704
   * - 2
     - 01/08/2017 → 31/12/2017
     - 5
     - contrat unique
     - 2,59
     - 2,32
     - 1,96
     - 1,78
     - 0,93
     - 0,0303
     - 0,0285
     - 0,0205
     - 0,019
     - 0,0115
     - 200,04
     - 534,48
     - 0,11
     - 0,2704
   * - 3
     - 01/01/2018 → 31/07/2018
     - 5
     - CARD
     - 2,59
     - 2,32
     - 1,96
     - 1,78
     - 0,93
     - 0,0303
     - 0,0285
     - 0,0205
     - 0,019
     - 0,0115
     - 411,96
     - 534,48
     - 0,11
     - 0,2704
   * - 4
     - 01/01/2018 → 31/07/2018
     - 5
     - contrat unique
     - 2,59
     - 2,32
     - 1,96
     - 1,78
     - 0,93
     - 0,0303
     - 0,0285
     - 0,0205
     - 0,019
     - 0,0115
     - 356,04
     - 534,48
     - 0,11
     - 0,2704
   * - 5
     - 01/08/2018 → 31/07/2019
     - 5
     - CARD
     - 2,56
     - 2,29
     - 1,94
     - 1,76
     - 0,92
     - 0,0299
     - 0,0282
     - 0,0203
     - 0,0188
     - 0,0114
     - 411,6
     - 533,4
     - 0,11
     - 0,2704
   * - 6
     - 01/08/2018 → 31/07/2019
     - 5
     - contrat unique
     - 2,56
     - 2,29
     - 1,94
     - 1,76
     - 0,92
     - 0,0299
     - 0,0282
     - 0,0203
     - 0,0188
     - 0,0114
     - 355,56
     - 533,4
     - 0,11
     - 0,2704
   * - 7
     - 01/08/2019 → 31/07/2020
     - 5
     - CARD
     - 2,61
     - 2,34
     - 1,98
     - 1,8
     - 0,94
     - 0,0306
     - 0,0288
     - 0,0207
     - 0,0192
     - 0,0116
     - 417,6
     - 549,6
     - 0,11
     - 0,2704
   * - 8
     - 01/08/2019 → 31/07/2020
     - 5
     - contrat unique
     - 2,61
     - 2,34
     - 1,98
     - 1,8
     - 0,94
     - 0,0306
     - 0,0288
     - 0,0207
     - 0,0192
     - 0,0116
     - 361,68
     - 549,6
     - 0,11
     - 0,2704
   * - 9
     - 01/08/2020 → 31/07/2021
     - 5
     - CARD
     - 2,66
     - 2,38
     - 2,01
     - 1,83
     - 0,96
     - 0,0311
     - 0,0293
     - 0,0211
     - 0,0195
     - 0,0118
     - 423,36
     - 564,72
     - 0,11
     - 0,2704
   * - 10
     - 01/08/2020 → 31/07/2021
     - 5
     - contrat unique
     - 2,66
     - 2,38
     - 2,01
     - 1,83
     - 0,96
     - 0,0311
     - 0,0293
     - 0,0211
     - 0,0195
     - 0,0118
     - 367,32
     - 564,72
     - 0,11
     - 0,2704
   * - 11
     - 01/08/2021 → 31/07/2022
     - 6
     - CARD
     - 4,88
     - 4,67
     - 4,4
     - 4,26
     - 3,6
     - 0,0373
     - 0,032
     - 0,0217
     - 0,0164
     - 0,0101
     - 425,64
     - 312,12
     - 0,04
     - 0,2193
   * - 12
     - 01/08/2021 → 31/07/2022
     - 6
     - contrat unique
     - 4,88
     - 4,67
     - 4,4
     - 4,26
     - 3,6
     - 0,0373
     - 0,032
     - 0,0217
     - 0,0164
     - 0,0101
     - 369,6
     - 312,12
     - 0,04
     - 0,2193
   * - 13
     - 01/08/2022 → 31/07/2023
     - 6
     - CARD
     - 7,25
     - 7,11
     - 6,91
     - 6,82
     - 6,37
     - 0,0442
     - 0,0352
     - 0,0226
     - 0,0135
     - 0,0084
     - 433,8
     - 319,2
     - 0,04
     - 0,2193
   * - 14
     - 01/08/2022 → 31/07/2023
     - 6
     - contrat unique
     - 7,25
     - 7,11
     - 6,91
     - 6,82
     - 6,37
     - 0,0442
     - 0,0352
     - 0,0226
     - 0,0135
     - 0,0084
     - 376,8
     - 319,2
     - 0,04
     - 0,2193
   * - 15
     - 01/08/2023 → 31/10/2024
     - 6
     - CARD
     - 10,12
     - 10,04
     - 9,94
     - 9,89
     - 9,65
     - 0,0535
     - 0,0401
     - 0,0245
     - 0,0108
     - 0,007
     - 459,48
     - 339,96
     - 0,04
     - 0,2193
   * - 16
     - 01/08/2023 → 31/10/2024
     - 6
     - contrat unique
     - 10,12
     - 10,04
     - 9,94
     - 9,89
     - 9,65
     - 0,0535
     - 0,0401
     - 0,0245
     - 0,0108
     - 0,007
     - 399,48
     - 339,96
     - 0,04
     - 0,2193
   * - 17
     - 01/11/2024 → 31/01/2025
     - 6
     - CARD
     - 13,12
     - 13,12
     - 13,12
     - 13,12
     - 13,12
     - 0,0628
     - 0,045
     - 0,0263
     - 0,0076
     - 0,005
     - 481,68
     - 356,28
     - 0,04
     - 0,2193
   * - 18
     - 01/11/2024 → 31/01/2025
     - 6
     - contrat unique
     - 13,12
     - 13,12
     - 13,12
     - 13,12
     - 13,12
     - 0,0628
     - 0,045
     - 0,0263
     - 0,0076
     - 0,005
     - 418,68
     - 356,28
     - 0,04
     - 0,2193
   * - 19
     - 01/02/2025 → 31/07/2025
     - 6
     - CARD
     - 14,13
     - 14,13
     - 14,13
     - 14,13
     - 14,13
     - 0,0676
     - 0,0484
     - 0,0283
     - 0,0082
     - 0,0054
     - 504,84
     - 383,76
     - 0,04
     - 0,2193
   * - 20
     - 01/02/2025 → 31/07/2025
     - 6
     - contrat unique
     - 14,13
     - 14,13
     - 14,13
     - 14,13
     - 14,13
     - 0,0676
     - 0,0484
     - 0,0283
     - 0,0082
     - 0,0054
     - 440,76
     - 383,76
     - 0,04
     - 0,2193
   * - 21
     - 01/08/2025 → 31/07/2026
     - 7
     - CARD
     - 14,41
     - 14,41
     - 14,41
     - 12,55
     - 11,22
     - 0,0574
     - 0,0423
     - 0,0199
     - 0,0101
     - 0,0069
     - 499,8
     - 376,39
     - 0,04
     - 0,2193
   * - 22
     - 01/08/2025 → 31/07/2026
     - 7
     - contrat unique
     - 14,41
     - 14,41
     - 14,41
     - 12,55
     - 11,22
     - 0,0574
     - 0,0423
     - 0,0199
     - 0,0101
     - 0,0069
     - 435,72
     - 376,39
     - 0,04
     - 0,2193
   * - 23
     - 01/08/2026 → 31/07/2029
     - 7
     - CARD
     - 14,85
     - 14,85
     - 14,85
     - 12,93
     - 11,56
     - 0,0591
     - 0,0436
     - 0,0205
     - 0,0104
     - 0,0071
     - 509,75
     - 387,84
     - 0,04
     - 0,15
   * - 24
     - 01/08/2026 → 31/07/2029
     - 7
     - contrat unique
     - 14,85
     - 14,85
     - 14,85
     - 12,93
     - 11,56
     - 0,0591
     - 0,0436
     - 0,0205
     - 0,0104
     - 0,0071
     - 445,09
     - 387,84
     - 0,04
     - 0,15

Composantes de raccordement HTA (cellules, km de ligne) :

.. list-table::
   :header-rows: 1

   * - N°
     - Cellules €/an
     - km aérien €/an
     - km souterrain €/an
   * - 1
     - 3236,72
     - 882,94
     - 1324,4
   * - 2
     - 3236,72
     - 882,94
     - 1324,4
   * - 3
     - 3236,72
     - 882,94
     - 1324,4
   * - 4
     - 3236,72
     - 882,94
     - 1324,4
   * - 5
     - 3199,17
     - 872,7
     - 1309,04
   * - 6
     - 3199,17
     - 872,7
     - 1309,04
   * - 7
     - 3266,04
     - 890,94
     - 1336,4
   * - 8
     - 3266,04
     - 890,94
     - 1336,4
   * - 9
     - 3324,83
     - 906,97
     - 1360,45
   * - 10
     - 3324,83
     - 906,97
     - 1360,45
   * - 11
     - 3355,09
     - 915,22
     - 1372,83
   * - 12
     - 3355,09
     - 915,22
     - 1372,83
   * - 13
     - 3430,92
     - 935,9
     - 1403,86
   * - 14
     - 3430,92
     - 935,9
     - 1403,86
   * - 15
     - 3654,36
     - 996,86
     - 1495,29
   * - 16
     - 3654,36
     - 996,86
     - 1495,29
   * - 17
     - 3830,23
     - 1044,83
     - 1567,25
   * - 18
     - 3830,23
     - 1044,83
     - 1567,25
   * - 19
     - 4125,16
     - 1125,28
     - 1687,93
   * - 20
     - 4125,16
     - 1125,28
     - 1687,93
   * - 21
     - 4045,96
     - 1103,68
     - 1655,52
   * - 22
     - 4045,96
     - 1103,68
     - 1655,52
   * - 23
     - 4169,01
     - 1137,25
     - 1705,87
   * - 24
     - 4169,01
     - 1137,25
     - 1705,87

Sources :

1. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 9 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
2. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 9 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
3. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 9 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
4. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 9 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
5. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 411.6 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 533.4 EUR/an), tableau 16 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
6. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par le fournisseur 355.56 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 533.4 EUR/an), tableau 16 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
7. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 417.6 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 549.6 EUR/an), tableau 16 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
8. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par le fournisseur 361.68 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 549.6 EUR/an), tableau 16 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
9. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 423.36 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 564.72 EUR/an), tableau 16 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
10. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par le fournisseur 367.32 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 564.72 EUR/an), tableau 16 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
11. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 41-44 pp. 91-92 (b, c), tableau 39 p. 89 (CC) ; CG (Rf et Ccard inclus) et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 4 HTA. CG CARD 425.64 EUR/an, CC 312.12 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
12. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 41-44 pp. 91-92 (b, c), tableau 39 p. 89 (CC) ; CG (Rf et Ccard inclus) et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 4 HTA. CG contrat unique 369.60 EUR/an, CC 312.12 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
13. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, pp. 17-18 (b, c), p. 15 (CG hors Rf : 218,04), p. 7 (Rf 158,76, Ccard 215,76), p. 16 (CC). Contrôle : facture réelle HTA LU_pf d'avril 2023 reproduite au centime (test/Facture/France). CG CARD 433.80 EUR/an, CC 319.20 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
14. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, pp. 17-18 (b, c), p. 15 (CG hors Rf : 218,04), p. 7 (Rf 158,76, Ccard 215,76), p. 16 (CC). Contrôle : facture réelle HTA LU_pf d'avril 2023 reproduite au centime (test/Facture/France). CG contrat unique 376.80 EUR/an, CC 319.20 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
15. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, pp. 19-20 (b, c), p. 17 (CG), p. 18 (CC) ; CG Rf et Ccard inclus et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 4 HTA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG CARD 459.48 EUR/an, CC 339.96 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
16. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, pp. 19-20 (b, c), p. 17 (CG), p. 18 (CC) ; CG Rf et Ccard inclus et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 4 HTA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG contrat unique 399.48 EUR/an, CC 339.96 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
17. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG CARD 481.68 EUR/an, CC 356.28 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
18. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG contrat unique 418.68 EUR/an, CC 356.28 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
19. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe, pp. 6-13, applicable au 1er février 2025 jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG CARD 504.84 EUR/an, CC 383.76 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
20. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe, pp. 6-13, applicable au 1er février 2025 jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG contrat unique 440.76 EUR/an, CC 383.76 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
21. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146, CC p. 149, HTA pointe fixe p. 151, pointe mobile p. 152, CMDPS HTA p. 153, BT > 36 kVA p. 155, CMDPS BT p. 156, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Fin au 31/07/2026 : nouvelle grille au 1er août 2026 (CRE n° 2026-105 ; Enedis, tarifs au 01/08/2026). Contrôle : grille 2026 = grille 2025 × 1,0304 (+3,04 %). CG CARD 499.80 EUR/an, CC 376.39 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
22. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146, CC p. 149, HTA pointe fixe p. 151, pointe mobile p. 152, CMDPS HTA p. 153, BT > 36 kVA p. 155, CMDPS BT p. 156, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Fin au 31/07/2026 : nouvelle grille au 1er août 2026 (CRE n° 2026-105 ; Enedis, tarifs au 01/08/2026). Contrôle : grille 2026 = grille 2025 × 1,0304 (+3,04 %). CG contrat unique 435.72 EUR/an, CC 376.39 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
23. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 4 HTA, pp. 9-11 : CG CARD 509,75 EUR/an, CC (transmission mensuelle) 387,84 EUR/an, b et c des quatre formules (CU/LU, pointe fixe/mobile), CMDPS = 0,04 x b_i x racine(somme dP²). https://www.enedis.fr/media/4717/download
24. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 4 HTA, pp. 9-11 : CG contrat unique 445,09 EUR/an, CC (transmission mensuelle) 387,84 EUR/an, b et c des quatre formules (CU/LU, pointe fixe/mobile), CMDPS = 0,04 x b_i x racine(somme dP²). https://www.enedis.fr/media/4717/download

HTA — CU_pm (24 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: HTA CU_pm
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b Pointe
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c Pointe
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/08/2017 → 31/12/2017
     - 5
     - CARD
     - 3,17
     - 2,23
     - 1,96
     - 1,78
     - 0,93
     - 0,0404
     - 0,0273
     - 0,0205
     - 0,019
     - 0,0115
     - 429,96
     - 534,48
     - 0,11
     - 0,2704
   * - 2
     - 01/08/2017 → 31/12/2017
     - 5
     - contrat unique
     - 3,17
     - 2,23
     - 1,96
     - 1,78
     - 0,93
     - 0,0404
     - 0,0273
     - 0,0205
     - 0,019
     - 0,0115
     - 200,04
     - 534,48
     - 0,11
     - 0,2704
   * - 3
     - 01/01/2018 → 31/07/2018
     - 5
     - CARD
     - 3,17
     - 2,23
     - 1,96
     - 1,78
     - 0,93
     - 0,0404
     - 0,0273
     - 0,0205
     - 0,019
     - 0,0115
     - 411,96
     - 534,48
     - 0,11
     - 0,2704
   * - 4
     - 01/01/2018 → 31/07/2018
     - 5
     - contrat unique
     - 3,17
     - 2,23
     - 1,96
     - 1,78
     - 0,93
     - 0,0404
     - 0,0273
     - 0,0205
     - 0,019
     - 0,0115
     - 356,04
     - 534,48
     - 0,11
     - 0,2704
   * - 5
     - 01/08/2018 → 31/07/2019
     - 5
     - CARD
     - 3,13
     - 2,2
     - 1,94
     - 1,76
     - 0,92
     - 0,0399
     - 0,027
     - 0,0203
     - 0,0188
     - 0,0114
     - 411,6
     - 533,4
     - 0,11
     - 0,2704
   * - 6
     - 01/08/2018 → 31/07/2019
     - 5
     - contrat unique
     - 3,13
     - 2,2
     - 1,94
     - 1,76
     - 0,92
     - 0,0399
     - 0,027
     - 0,0203
     - 0,0188
     - 0,0114
     - 355,56
     - 533,4
     - 0,11
     - 0,2704
   * - 7
     - 01/08/2019 → 31/07/2020
     - 5
     - CARD
     - 3,2
     - 2,25
     - 1,98
     - 1,8
     - 0,94
     - 0,0408
     - 0,0275
     - 0,0207
     - 0,0192
     - 0,0116
     - 417,6
     - 549,6
     - 0,11
     - 0,2704
   * - 8
     - 01/08/2019 → 31/07/2020
     - 5
     - contrat unique
     - 3,2
     - 2,25
     - 1,98
     - 1,8
     - 0,94
     - 0,0408
     - 0,0275
     - 0,0207
     - 0,0192
     - 0,0116
     - 361,68
     - 549,6
     - 0,11
     - 0,2704
   * - 9
     - 01/08/2020 → 31/07/2021
     - 5
     - CARD
     - 3,26
     - 2,29
     - 2,01
     - 1,83
     - 0,96
     - 0,0415
     - 0,028
     - 0,0211
     - 0,0195
     - 0,0118
     - 423,36
     - 564,72
     - 0,11
     - 0,2704
   * - 10
     - 01/08/2020 → 31/07/2021
     - 5
     - contrat unique
     - 3,26
     - 2,29
     - 2,01
     - 1,83
     - 0,96
     - 0,0415
     - 0,028
     - 0,0211
     - 0,0195
     - 0,0118
     - 367,32
     - 564,72
     - 0,11
     - 0,2704
   * - 11
     - 01/08/2021 → 31/07/2022
     - 6
     - CARD
     - 5,34
     - 4,61
     - 4,4
     - 4,26
     - 3,6
     - 0,0478
     - 0,0307
     - 0,0217
     - 0,0164
     - 0,0101
     - 425,64
     - 312,12
     - 0,04
     - 0,2193
   * - 12
     - 01/08/2021 → 31/07/2022
     - 6
     - contrat unique
     - 5,34
     - 4,61
     - 4,4
     - 4,26
     - 3,6
     - 0,0478
     - 0,0307
     - 0,0217
     - 0,0164
     - 0,0101
     - 369,6
     - 312,12
     - 0,04
     - 0,2193
   * - 13
     - 01/08/2022 → 31/07/2023
     - 6
     - CARD
     - 7,56
     - 7,06
     - 6,91
     - 6,82
     - 6,37
     - 0,0549
     - 0,0338
     - 0,0226
     - 0,0135
     - 0,0084
     - 433,8
     - 319,2
     - 0,04
     - 0,2193
   * - 14
     - 01/08/2022 → 31/07/2023
     - 6
     - contrat unique
     - 7,56
     - 7,06
     - 6,91
     - 6,82
     - 6,37
     - 0,0549
     - 0,0338
     - 0,0226
     - 0,0135
     - 0,0084
     - 376,8
     - 319,2
     - 0,04
     - 0,2193
   * - 15
     - 01/08/2023 → 31/10/2024
     - 6
     - CARD
     - 10,28
     - 10,02
     - 9,94
     - 9,89
     - 9,65
     - 0,0649
     - 0,0387
     - 0,0245
     - 0,0108
     - 0,007
     - 459,48
     - 339,96
     - 0,04
     - 0,2193
   * - 16
     - 01/08/2023 → 31/10/2024
     - 6
     - contrat unique
     - 10,28
     - 10,02
     - 9,94
     - 9,89
     - 9,65
     - 0,0649
     - 0,0387
     - 0,0245
     - 0,0108
     - 0,007
     - 399,48
     - 339,96
     - 0,04
     - 0,2193
   * - 17
     - 01/11/2024 → 31/01/2025
     - 6
     - CARD
     - 13,12
     - 13,12
     - 13,12
     - 13,12
     - 13,12
     - 0,0748
     - 0,0433
     - 0,0263
     - 0,0076
     - 0,005
     - 481,68
     - 356,28
     - 0,04
     - 0,2193
   * - 18
     - 01/11/2024 → 31/01/2025
     - 6
     - contrat unique
     - 13,12
     - 13,12
     - 13,12
     - 13,12
     - 13,12
     - 0,0748
     - 0,0433
     - 0,0263
     - 0,0076
     - 0,005
     - 418,68
     - 356,28
     - 0,04
     - 0,2193
   * - 19
     - 01/02/2025 → 31/07/2025
     - 6
     - CARD
     - 14,13
     - 14,13
     - 14,13
     - 14,13
     - 14,13
     - 0,0805
     - 0,0466
     - 0,0283
     - 0,0082
     - 0,0054
     - 504,84
     - 383,76
     - 0,04
     - 0,2193
   * - 20
     - 01/02/2025 → 31/07/2025
     - 6
     - contrat unique
     - 14,13
     - 14,13
     - 14,13
     - 14,13
     - 14,13
     - 0,0805
     - 0,0466
     - 0,0283
     - 0,0082
     - 0,0054
     - 440,76
     - 383,76
     - 0,04
     - 0,2193
   * - 21
     - 01/08/2025 → 31/07/2026
     - 7
     - CARD
     - 14,41
     - 14,41
     - 14,41
     - 12,55
     - 11,22
     - 0,0701
     - 0,0405
     - 0,0199
     - 0,0101
     - 0,0069
     - 499,8
     - 376,39
     - 0,04
     - 0,2193
   * - 22
     - 01/08/2025 → 31/07/2026
     - 7
     - contrat unique
     - 14,41
     - 14,41
     - 14,41
     - 12,55
     - 11,22
     - 0,0701
     - 0,0405
     - 0,0199
     - 0,0101
     - 0,0069
     - 435,72
     - 376,39
     - 0,04
     - 0,2193
   * - 23
     - 01/08/2026 → 31/07/2029
     - 7
     - CARD
     - 14,85
     - 14,85
     - 14,85
     - 12,93
     - 11,56
     - 0,0722
     - 0,0417
     - 0,0205
     - 0,0104
     - 0,0071
     - 509,75
     - 387,84
     - 0,04
     - 0,15
   * - 24
     - 01/08/2026 → 31/07/2029
     - 7
     - contrat unique
     - 14,85
     - 14,85
     - 14,85
     - 12,93
     - 11,56
     - 0,0722
     - 0,0417
     - 0,0205
     - 0,0104
     - 0,0071
     - 445,09
     - 387,84
     - 0,04
     - 0,15

Composantes de raccordement HTA (cellules, km de ligne) :

.. list-table::
   :header-rows: 1

   * - N°
     - Cellules €/an
     - km aérien €/an
     - km souterrain €/an
   * - 1
     - 3236,72
     - 882,94
     - 1324,4
   * - 2
     - 3236,72
     - 882,94
     - 1324,4
   * - 3
     - 3236,72
     - 882,94
     - 1324,4
   * - 4
     - 3236,72
     - 882,94
     - 1324,4
   * - 5
     - 3199,17
     - 872,7
     - 1309,04
   * - 6
     - 3199,17
     - 872,7
     - 1309,04
   * - 7
     - 3266,04
     - 890,94
     - 1336,4
   * - 8
     - 3266,04
     - 890,94
     - 1336,4
   * - 9
     - 3324,83
     - 906,97
     - 1360,45
   * - 10
     - 3324,83
     - 906,97
     - 1360,45
   * - 11
     - 3355,09
     - 915,22
     - 1372,83
   * - 12
     - 3355,09
     - 915,22
     - 1372,83
   * - 13
     - 3430,92
     - 935,9
     - 1403,86
   * - 14
     - 3430,92
     - 935,9
     - 1403,86
   * - 15
     - 3654,36
     - 996,86
     - 1495,29
   * - 16
     - 3654,36
     - 996,86
     - 1495,29
   * - 17
     - 3830,23
     - 1044,83
     - 1567,25
   * - 18
     - 3830,23
     - 1044,83
     - 1567,25
   * - 19
     - 4125,16
     - 1125,28
     - 1687,93
   * - 20
     - 4125,16
     - 1125,28
     - 1687,93
   * - 21
     - 4045,96
     - 1103,68
     - 1655,52
   * - 22
     - 4045,96
     - 1103,68
     - 1655,52
   * - 23
     - 4169,01
     - 1137,25
     - 1705,87
   * - 24
     - 4169,01
     - 1137,25
     - 1705,87

Sources :

1. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 11 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
2. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 11 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
3. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 11 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
4. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 11 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
5. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 411.6 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 533.4 EUR/an), tableau 18 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
6. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par le fournisseur 355.56 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 533.4 EUR/an), tableau 18 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
7. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 417.6 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 549.6 EUR/an), tableau 18 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
8. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par le fournisseur 361.68 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 549.6 EUR/an), tableau 18 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
9. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 423.36 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 564.72 EUR/an), tableau 18 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
10. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par le fournisseur 367.32 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 564.72 EUR/an), tableau 18 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
11. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 41-44 pp. 91-92 (b, c), tableau 39 p. 89 (CC) ; CG (Rf et Ccard inclus) et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 4 HTA. CG CARD 425.64 EUR/an, CC 312.12 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
12. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 41-44 pp. 91-92 (b, c), tableau 39 p. 89 (CC) ; CG (Rf et Ccard inclus) et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 4 HTA. CG contrat unique 369.60 EUR/an, CC 312.12 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
13. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, pp. 17-18 (b, c), p. 15 (CG hors Rf : 218,04), p. 7 (Rf 158,76, Ccard 215,76), p. 16 (CC). Contrôle : facture réelle HTA LU_pf d'avril 2023 reproduite au centime (test/Facture/France). CG CARD 433.80 EUR/an, CC 319.20 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
14. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, pp. 17-18 (b, c), p. 15 (CG hors Rf : 218,04), p. 7 (Rf 158,76, Ccard 215,76), p. 16 (CC). Contrôle : facture réelle HTA LU_pf d'avril 2023 reproduite au centime (test/Facture/France). CG contrat unique 376.80 EUR/an, CC 319.20 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
15. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, pp. 19-20 (b, c), p. 17 (CG), p. 18 (CC) ; CG Rf et Ccard inclus et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 4 HTA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG CARD 459.48 EUR/an, CC 339.96 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
16. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, pp. 19-20 (b, c), p. 17 (CG), p. 18 (CC) ; CG Rf et Ccard inclus et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 4 HTA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG contrat unique 399.48 EUR/an, CC 339.96 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
17. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG CARD 481.68 EUR/an, CC 356.28 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
18. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG contrat unique 418.68 EUR/an, CC 356.28 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
19. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe, pp. 6-13, applicable au 1er février 2025 jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG CARD 504.84 EUR/an, CC 383.76 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
20. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe « composantes applicables à compter du 1er février 2025 et jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT » : CG p. 6 et 8, CC p. 9, HTA pointe fixe p. 10, pointe mobile p. 11, BT > 36 kVA p. 12-13 (α 12,65 €/h), BT ≤ 36 kVA p. 14-16, CACS p. 17. https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Grille relue et confirmée le 09/12/2026.
21. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146, CC p. 149, HTA pointe fixe p. 151, pointe mobile p. 152, CMDPS HTA p. 153, BT > 36 kVA p. 155, CMDPS BT p. 156, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Fin au 31/07/2026 : nouvelle grille au 1er août 2026 (CRE n° 2026-105 ; Enedis, tarifs au 01/08/2026). Contrôle : grille 2026 = grille 2025 × 1,0304 (+3,04 %). CG CARD 499.80 EUR/an, CC 376.39 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
22. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146, CC p. 149, HTA pointe fixe p. 151, pointe mobile p. 152, CMDPS HTA p. 153, BT > 36 kVA p. 155, CMDPS BT p. 156, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Fin au 31/07/2026 : nouvelle grille au 1er août 2026 (CRE n° 2026-105 ; Enedis, tarifs au 01/08/2026). Contrôle : grille 2026 = grille 2025 × 1,0304 (+3,04 %). CG contrat unique 435.72 EUR/an, CC 376.39 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
23. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 4 HTA, pp. 9-11 : CG CARD 509,75 EUR/an, CC (transmission mensuelle) 387,84 EUR/an, b et c des quatre formules (CU/LU, pointe fixe/mobile), CMDPS = 0,04 x b_i x racine(somme dP²). https://www.enedis.fr/media/4717/download
24. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 4 HTA, pp. 9-11 : CG contrat unique 445,09 EUR/an, CC (transmission mensuelle) 387,84 EUR/an, b et c des quatre formules (CU/LU, pointe fixe/mobile), CMDPS = 0,04 x b_i x racine(somme dP²). https://www.enedis.fr/media/4717/download

HTA — LU_pf (29 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: HTA LU_pf
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b Pointe
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c Pointe
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/01/2014 → 31/07/2015
     - 4
     - CARD
     - 9,36
     - 8,61
     - 5,15
     - 3,74
     - 1,12
     - 0,0302
     - 0,0259
     - 0,0155
     - 0,0132
     - 0,0088
     - 723,24
     - 519,36
     - 0,04
     - 0,2704
   * - 2
     - 01/08/2014 → 31/07/2017
     - 4
     - contrat unique
     - 22,75
     - 21,08
     - 14,6
     - 10,83
     - 6,76
     - 0,0278
     - 0,0211
     - 0,0145
     - 0,008
     - 0,0067
     - 376,8
     - 319,2
     - 0,04
     - 0,2704
   * - 3
     - 01/08/2015 → 31/07/2016
     - 4
     - CARD
     - 9,24
     - 8,5
     - 5,08
     - 3,7
     - 1,11
     - 0,0299
     - 0,0257
     - 0,0154
     - 0,0131
     - 0,0087
     - 716,76
     - 514,68
     - 0,04
     - 0,2704
   * - 4
     - 01/08/2016 → 31/07/2017
     - 4
     - CARD
     - 9,36
     - 8,61
     - 5,15
     - 3,74
     - 1,12
     - 0,0302
     - 0,026
     - 0,0156
     - 0,0132
     - 0,0088
     - 724,68
     - 520,32
     - 0,04
     - 0,2704
   * - 5
     - 01/08/2017 → 31/12/2017
     - 5
     - CARD
     - 15,88
     - 15,34
     - 12,94
     - 8,52
     - 1,63
     - 0,0277
     - 0,0208
     - 0,013
     - 0,0096
     - 0,0085
     - 429,96
     - 534,48
     - 0,11
     - 0,2704
   * - 6
     - 01/08/2017 → 31/12/2017
     - 5
     - contrat unique
     - 15,88
     - 15,34
     - 12,94
     - 8,52
     - 1,63
     - 0,0277
     - 0,0208
     - 0,013
     - 0,0096
     - 0,0085
     - 200,04
     - 534,48
     - 0,11
     - 0,2704
   * - 7
     - 01/01/2018 → 31/07/2018
     - 5
     - CARD
     - 15,88
     - 15,34
     - 12,94
     - 8,52
     - 1,63
     - 0,0277
     - 0,0208
     - 0,013
     - 0,0096
     - 0,0085
     - 411,96
     - 534,48
     - 0,11
     - 0,2704
   * - 8
     - 01/01/2018 → 31/07/2018
     - 5
     - contrat unique
     - 15,88
     - 15,34
     - 12,94
     - 8,52
     - 1,63
     - 0,0277
     - 0,0208
     - 0,013
     - 0,0096
     - 0,0085
     - 356,04
     - 534,48
     - 0,11
     - 0,2704
   * - 9
     - 01/08/2018 → 31/07/2019
     - 5
     - CARD
     - 15,7
     - 15,16
     - 12,79
     - 8,42
     - 1,61
     - 0,0274
     - 0,0206
     - 0,0128
     - 0,0095
     - 0,0084
     - 411,6
     - 533,4
     - 0,11
     - 0,2704
   * - 10
     - 01/08/2018 → 31/07/2019
     - 5
     - contrat unique
     - 15,7
     - 15,16
     - 12,79
     - 8,42
     - 1,61
     - 0,0274
     - 0,0206
     - 0,0128
     - 0,0095
     - 0,0084
     - 355,56
     - 533,4
     - 0,11
     - 0,2704
   * - 11
     - 01/08/2019 → 31/07/2020
     - 5
     - CARD
     - 16,02
     - 15,48
     - 13,06
     - 8,6
     - 1,64
     - 0,028
     - 0,021
     - 0,0131
     - 0,0097
     - 0,0086
     - 417,6
     - 549,6
     - 0,11
     - 0,2704
   * - 12
     - 01/08/2019 → 31/07/2020
     - 5
     - contrat unique
     - 16,02
     - 15,48
     - 13,06
     - 8,6
     - 1,64
     - 0,028
     - 0,021
     - 0,0131
     - 0,0097
     - 0,0086
     - 361,68
     - 549,6
     - 0,11
     - 0,2704
   * - 13
     - 01/08/2020 → 31/07/2021
     - 5
     - CARD
     - 16,31
     - 15,76
     - 13,29
     - 8,75
     - 1,67
     - 0,0285
     - 0,0214
     - 0,0134
     - 0,0099
     - 0,0087
     - 423,36
     - 564,72
     - 0,11
     - 0,2704
   * - 14
     - 01/08/2020 → 31/07/2021
     - 5
     - contrat unique
     - 16,31
     - 15,76
     - 13,29
     - 8,75
     - 1,67
     - 0,0285
     - 0,0214
     - 0,0134
     - 0,0099
     - 0,0087
     - 367,32
     - 564,72
     - 0,11
     - 0,2704
   * - 15
     - 01/08/2021 → 31/07/2022
     - 6
     - CARD
     - 19,36
     - 18,26
     - 13,85
     - 9,71
     - 4,15
     - 0,028
     - 0,0211
     - 0,0138
     - 0,0089
     - 0,0077
     - 425,64
     - 312,12
     - 0,04
     - 0,2193
   * - 16
     - 01/08/2021 → 31/07/2022
     - 6
     - contrat unique
     - 19,36
     - 18,26
     - 13,85
     - 9,71
     - 4,15
     - 0,028
     - 0,0211
     - 0,0138
     - 0,0089
     - 0,0077
     - 369,6
     - 312,12
     - 0,04
     - 0,2193
   * - 17
     - 01/08/2022 → 31/07/2023
     - 6
     - CARD
     - 22,75
     - 21,08
     - 14,6
     - 10,83
     - 6,76
     - 0,0278
     - 0,0211
     - 0,0145
     - 0,008
     - 0,0067
     - 433,8
     - 319,2
     - 0,04
     - 0,2193
   * - 18
     - 01/08/2022 → 31/07/2023
     - 6
     - contrat unique
     - 22,75
     - 21,08
     - 14,6
     - 10,83
     - 6,76
     - 0,0278
     - 0,0211
     - 0,0145
     - 0,008
     - 0,0067
     - 376,8
     - 319,2
     - 0,04
     - 0,2193
   * - 19
     - 01/08/2023 → 31/10/2024
     - 6
     - CARD
     - 27,39
     - 25,01
     - 16,01
     - 12,49
     - 9,89
     - 0,0288
     - 0,0219
     - 0,0158
     - 0,0074
     - 0,0059
     - 459,48
     - 339,96
     - 0,04
     - 0,2193
   * - 20
     - 01/08/2023 → 31/10/2024
     - 6
     - contrat unique
     - 27,39
     - 25,01
     - 16,01
     - 12,49
     - 9,89
     - 0,0288
     - 0,0219
     - 0,0158
     - 0,0074
     - 0,0059
     - 399,48
     - 339,96
     - 0,04
     - 0,2193
   * - 21
     - 01/11/2024 → 31/01/2025
     - 6
     - CARD
     - 32,01
     - 28,89
     - 17,28
     - 14,1
     - 13,17
     - 0,0293
     - 0,0224
     - 0,017
     - 0,0065
     - 0,0049
     - 481,68
     - 356,28
     - 0,04
     - 0,2193
   * - 22
     - 01/11/2024 → 31/01/2025
     - 6
     - contrat unique
     - 32,01
     - 28,89
     - 17,28
     - 14,1
     - 13,17
     - 0,0293
     - 0,0224
     - 0,017
     - 0,0065
     - 0,0049
     - 418,68
     - 356,28
     - 0,04
     - 0,2193
   * - 23
     - 01/02/2025 → 31/07/2025
     - 6
     - CARD
     - 34,48
     - 31,12
     - 18,61
     - 15,18
     - 14,19
     - 0,0316
     - 0,0241
     - 0,0183
     - 0,007
     - 0,0053
     - 504,84
     - 383,76
     - 0,04
     - 0,2193
   * - 24
     - 01/02/2025 → 31/07/2025
     - 6
     - contrat unique
     - 34,48
     - 31,12
     - 18,61
     - 15,18
     - 14,19
     - 0,0316
     - 0,0241
     - 0,0183
     - 0,007
     - 0,0053
     - 440,76
     - 383,76
     - 0,04
     - 0,2193
   * - 25
     - 01/02/2025 → 31/07/2025
     - 6
     - injection
     - 34,48
     - 31,12
     - 18,61
     - 15,18
     - 14,19
     - 0,0316
     - 0,0241
     - 0,0183
     - 0,007
     - 0,0053
     - 725,16
     - 383,76
     - 0,04
     - 0,2193
   * - 26
     - 01/08/2025 → 31/07/2026
     - 7
     - CARD
     - 35,33
     - 32,3
     - 20,39
     - 14,33
     - 11,56
     - 0,0265
     - 0,021
     - 0,0147
     - 0,0092
     - 0,0068
     - 499,8
     - 376,39
     - 0,04
     - 0,2193
   * - 27
     - 01/08/2025 → 31/07/2026
     - 7
     - contrat unique
     - 35,33
     - 32,3
     - 20,39
     - 14,33
     - 11,56
     - 0,0265
     - 0,021
     - 0,0147
     - 0,0092
     - 0,0068
     - 435,72
     - 376,39
     - 0,04
     - 0,2193
   * - 28
     - 01/08/2026 → 31/07/2029
     - 7
     - CARD
     - 36,4
     - 33,28
     - 21,01
     - 14,77
     - 11,91
     - 0,0273
     - 0,0216
     - 0,0151
     - 0,0095
     - 0,007
     - 509,75
     - 387,84
     - 0,04
     - 0,15
   * - 29
     - 01/08/2026 → 31/07/2029
     - 7
     - contrat unique
     - 36,4
     - 33,28
     - 21,01
     - 14,77
     - 11,91
     - 0,0273
     - 0,0216
     - 0,0151
     - 0,0095
     - 0,007
     - 445,09
     - 387,84
     - 0,04
     - 0,15

Composantes de raccordement HTA (cellules, km de ligne) :

.. list-table::
   :header-rows: 1

   * - N°
     - Cellules €/an
     - km aérien €/an
     - km souterrain €/an
   * - 1
     - —
     - —
     - —
   * - 2
     - —
     - —
     - —
   * - 3
     - —
     - —
     - —
   * - 4
     - —
     - —
     - —
   * - 5
     - 3236,72
     - 882,94
     - 1324,4
   * - 6
     - 3236,72
     - 882,94
     - 1324,4
   * - 7
     - 3236,72
     - 882,94
     - 1324,4
   * - 8
     - 3236,72
     - 882,94
     - 1324,4
   * - 9
     - 3199,17
     - 872,7
     - 1309,04
   * - 10
     - 3199,17
     - 872,7
     - 1309,04
   * - 11
     - 3266,04
     - 890,94
     - 1336,4
   * - 12
     - 3266,04
     - 890,94
     - 1336,4
   * - 13
     - 3324,83
     - 906,97
     - 1360,45
   * - 14
     - 3324,83
     - 906,97
     - 1360,45
   * - 15
     - 3355,09
     - 915,22
     - 1372,83
   * - 16
     - 3355,09
     - 915,22
     - 1372,83
   * - 17
     - 3430,92
     - 935,9
     - 1403,86
   * - 18
     - 3430,92
     - 935,9
     - 1403,86
   * - 19
     - 3654,36
     - 996,86
     - 1495,29
   * - 20
     - 3654,36
     - 996,86
     - 1495,29
   * - 21
     - 3830,23
     - 1044,83
     - 1567,25
   * - 22
     - 3830,23
     - 1044,83
     - 1567,25
   * - 23
     - 4125,16
     - 1125,28
     - 1687,93
   * - 24
     - 4125,16
     - 1125,28
     - 1687,93
   * - 25
     - 4125,16
     - 1125,28
     - 1687,93
   * - 26
     - 4045,96
     - 1103,68
     - 1655,52
   * - 27
     - 4045,96
     - 1103,68
     - 1655,52
   * - 28
     - 4169,01
     - 1137,25
     - 1705,87
   * - 29
     - 4169,01
     - 1137,25
     - 1705,87

Sources :

1. non renseignée
2. non renseignée
3. non renseignée
4. non renseignée
5. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 10 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
6. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 10 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
7. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 10 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
8. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 10 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
9. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 411.6 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 533.4 EUR/an), tableau 17 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
10. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par le fournisseur 355.56 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 533.4 EUR/an), tableau 17 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
11. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 417.6 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 549.6 EUR/an), tableau 17 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
12. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par le fournisseur 361.68 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 549.6 EUR/an), tableau 17 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
13. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 423.36 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 564.72 EUR/an), tableau 17 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
14. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par le fournisseur 367.32 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 564.72 EUR/an), tableau 17 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
15. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 41-44 pp. 91-92 (b, c), tableau 39 p. 89 (CC) ; CG (Rf et Ccard inclus) et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 4 HTA. CG CARD 425.64 EUR/an, CC 312.12 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
16. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 41-44 pp. 91-92 (b, c), tableau 39 p. 89 (CC) ; CG (Rf et Ccard inclus) et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 4 HTA. CG contrat unique 369.60 EUR/an, CC 312.12 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
17. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, pp. 17-18 (b, c), p. 15 (CG hors Rf : 218,04), p. 7 (Rf 158,76, Ccard 215,76), p. 16 (CC). Contrôle : facture réelle HTA LU_pf d'avril 2023 reproduite au centime (test/Facture/France). CG CARD 433.80 EUR/an, CC 319.20 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
18. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, pp. 17-18 (b, c), p. 15 (CG hors Rf : 218,04), p. 7 (Rf 158,76, Ccard 215,76), p. 16 (CC). Contrôle : facture réelle HTA LU_pf d'avril 2023 reproduite au centime (test/Facture/France). CG contrat unique 376.80 EUR/an, CC 319.20 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
19. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, pp. 19-20 (b, c), p. 17 (CG), p. 18 (CC) ; CG Rf et Ccard inclus et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 4 HTA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG CARD 459.48 EUR/an, CC 339.96 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
20. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, pp. 19-20 (b, c), p. 17 (CG), p. 18 (CC) ; CG Rf et Ccard inclus et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 4 HTA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG contrat unique 399.48 EUR/an, CC 339.96 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
21. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG CARD 481.68 EUR/an, CC 356.28 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
22. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG contrat unique 418.68 EUR/an, CC 356.28 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
23. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe « composantes applicables à compter du 1er février 2025 et jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT » : CG p. 6 et 8, CC p. 9, HTA pointe fixe p. 10, pointe mobile p. 11, BT > 36 kVA p. 12-13 (α 12,65 €/h), BT ≤ 36 kVA p. 14-16, CACS p. 17. https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Grille relue et confirmée le 09/12/2026.
24. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe « composantes applicables à compter du 1er février 2025 et jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT » : CG p. 6 et 8, CC p. 9, HTA pointe fixe p. 10, pointe mobile p. 11, BT > 36 kVA p. 12-13 (α 12,65 €/h), BT ≤ 36 kVA p. 14-16, CACS p. 17. https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Grille relue et confirmée le 09/12/2026.
25. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe « composantes applicables à compter du 1er février 2025 et jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT » : CG p. 6 et 8, CC p. 9, HTA pointe fixe p. 10, pointe mobile p. 11, BT > 36 kVA p. 12-13 (α 12,65 €/h), BT ≤ 36 kVA p. 14-16, CACS p. 17. https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Grille relue et confirmée le 09/12/2026.
26. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146, CC p. 149, HTA pointe fixe p. 151, pointe mobile p. 152, CMDPS HTA p. 153, BT > 36 kVA p. 155, CMDPS BT p. 156, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Fin au 31/07/2026 : nouvelle grille au 1er août 2026 (CRE n° 2026-105 ; Enedis, tarifs au 01/08/2026). Contrôle : grille 2026 = grille 2025 × 1,0304 (+3,04 %). CG CARD 499.80 EUR/an, CC 376.39 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
27. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146, CC p. 149, HTA pointe fixe p. 151, pointe mobile p. 152, CMDPS HTA p. 153, BT > 36 kVA p. 155, CMDPS BT p. 156, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Fin au 31/07/2026 : nouvelle grille au 1er août 2026 (CRE n° 2026-105 ; Enedis, tarifs au 01/08/2026). Contrôle : grille 2026 = grille 2025 × 1,0304 (+3,04 %). CG contrat unique 435.72 EUR/an, CC 376.39 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
28. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 4 HTA, pp. 9-11 : CG CARD 509,75 EUR/an, CC (transmission mensuelle) 387,84 EUR/an, b et c des quatre formules (CU/LU, pointe fixe/mobile), CMDPS = 0,04 x b_i x racine(somme dP²). https://www.enedis.fr/media/4717/download
29. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 4 HTA, pp. 9-11 : CG contrat unique 445,09 EUR/an, CC (transmission mensuelle) 387,84 EUR/an, b et c des quatre formules (CU/LU, pointe fixe/mobile), CMDPS = 0,04 x b_i x racine(somme dP²). https://www.enedis.fr/media/4717/download

HTA — LU_pm (24 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: HTA LU_pm
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b Pointe
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c Pointe
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/08/2017 → 31/12/2017
     - 5
     - CARD
     - 18,25
     - 16,97
     - 12,94
     - 8,52
     - 1,63
     - 0,0317
     - 0,0191
     - 0,013
     - 0,0096
     - 0,0085
     - 429,96
     - 534,48
     - 0,11
     - 0,2704
   * - 2
     - 01/08/2017 → 31/12/2017
     - 5
     - contrat unique
     - 18,25
     - 16,97
     - 12,94
     - 8,52
     - 1,63
     - 0,0317
     - 0,0191
     - 0,013
     - 0,0096
     - 0,0085
     - 200,04
     - 534,48
     - 0,11
     - 0,2704
   * - 3
     - 01/01/2018 → 31/07/2018
     - 5
     - CARD
     - 18,25
     - 16,97
     - 12,94
     - 8,52
     - 1,63
     - 0,0317
     - 0,0191
     - 0,013
     - 0,0096
     - 0,0085
     - 411,96
     - 534,48
     - 0,11
     - 0,2704
   * - 4
     - 01/01/2018 → 31/07/2018
     - 5
     - contrat unique
     - 18,25
     - 16,97
     - 12,94
     - 8,52
     - 1,63
     - 0,0317
     - 0,0191
     - 0,013
     - 0,0096
     - 0,0085
     - 356,04
     - 534,48
     - 0,11
     - 0,2704
   * - 5
     - 01/08/2018 → 31/07/2019
     - 5
     - CARD
     - 18,04
     - 16,77
     - 12,79
     - 8,42
     - 1,61
     - 0,0313
     - 0,0189
     - 0,0128
     - 0,0095
     - 0,0084
     - 411,6
     - 533,4
     - 0,11
     - 0,2704
   * - 6
     - 01/08/2018 → 31/07/2019
     - 5
     - contrat unique
     - 18,04
     - 16,77
     - 12,79
     - 8,42
     - 1,61
     - 0,0313
     - 0,0189
     - 0,0128
     - 0,0095
     - 0,0084
     - 355,56
     - 533,4
     - 0,11
     - 0,2704
   * - 7
     - 01/08/2019 → 31/07/2020
     - 5
     - CARD
     - 18,42
     - 17,12
     - 13,06
     - 8,6
     - 1,64
     - 0,032
     - 0,0193
     - 0,0131
     - 0,0097
     - 0,0086
     - 417,6
     - 549,6
     - 0,11
     - 0,2704
   * - 8
     - 01/08/2019 → 31/07/2020
     - 5
     - contrat unique
     - 18,42
     - 17,12
     - 13,06
     - 8,6
     - 1,64
     - 0,032
     - 0,0193
     - 0,0131
     - 0,0097
     - 0,0086
     - 361,68
     - 549,6
     - 0,11
     - 0,2704
   * - 9
     - 01/08/2020 → 31/07/2021
     - 5
     - CARD
     - 18,75
     - 17,43
     - 13,29
     - 8,75
     - 1,67
     - 0,0326
     - 0,0196
     - 0,0134
     - 0,0099
     - 0,0087
     - 423,36
     - 564,72
     - 0,11
     - 0,2704
   * - 10
     - 01/08/2020 → 31/07/2021
     - 5
     - contrat unique
     - 18,75
     - 17,43
     - 13,29
     - 8,75
     - 1,67
     - 0,0326
     - 0,0196
     - 0,0134
     - 0,0099
     - 0,0087
     - 367,32
     - 564,72
     - 0,11
     - 0,2704
   * - 11
     - 01/08/2021 → 31/07/2022
     - 6
     - CARD
     - 21,81
     - 19,93
     - 13,85
     - 9,71
     - 4,15
     - 0,0321
     - 0,0193
     - 0,0138
     - 0,0089
     - 0,0077
     - 425,64
     - 312,12
     - 0,04
     - 0,2193
   * - 12
     - 01/08/2021 → 31/07/2022
     - 6
     - contrat unique
     - 21,81
     - 19,93
     - 13,85
     - 9,71
     - 4,15
     - 0,0321
     - 0,0193
     - 0,0138
     - 0,0089
     - 0,0077
     - 369,6
     - 312,12
     - 0,04
     - 0,2193
   * - 13
     - 01/08/2022 → 31/07/2023
     - 6
     - CARD
     - 25,25
     - 22,77
     - 14,6
     - 10,83
     - 6,76
     - 0,0321
     - 0,0192
     - 0,0145
     - 0,008
     - 0,0067
     - 433,8
     - 319,2
     - 0,04
     - 0,2193
   * - 14
     - 01/08/2022 → 31/07/2023
     - 6
     - contrat unique
     - 25,25
     - 22,77
     - 14,6
     - 10,83
     - 6,76
     - 0,0321
     - 0,0192
     - 0,0145
     - 0,008
     - 0,0067
     - 376,8
     - 319,2
     - 0,04
     - 0,2193
   * - 15
     - 01/08/2023 → 31/10/2024
     - 6
     - CARD
     - 30,04
     - 26,81
     - 16,01
     - 12,49
     - 9,89
     - 0,0333
     - 0,0199
     - 0,0158
     - 0,0074
     - 0,0059
     - 459,48
     - 339,96
     - 0,04
     - 0,2193
   * - 16
     - 01/08/2023 → 31/10/2024
     - 6
     - contrat unique
     - 30,04
     - 26,81
     - 16,01
     - 12,49
     - 9,89
     - 0,0333
     - 0,0199
     - 0,0158
     - 0,0074
     - 0,0059
     - 399,48
     - 339,96
     - 0,04
     - 0,2193
   * - 17
     - 01/11/2024 → 31/01/2025
     - 6
     - CARD
     - 34,79
     - 30,78
     - 17,28
     - 14,1
     - 13,17
     - 0,034
     - 0,0203
     - 0,017
     - 0,0065
     - 0,0049
     - 481,68
     - 356,28
     - 0,04
     - 0,2193
   * - 18
     - 01/11/2024 → 31/01/2025
     - 6
     - contrat unique
     - 34,79
     - 30,78
     - 17,28
     - 14,1
     - 13,17
     - 0,034
     - 0,0203
     - 0,017
     - 0,0065
     - 0,0049
     - 418,68
     - 356,28
     - 0,04
     - 0,2193
   * - 19
     - 01/02/2025 → 31/07/2025
     - 6
     - CARD
     - 37,46
     - 33,15
     - 18,61
     - 15,18
     - 14,19
     - 0,0366
     - 0,0219
     - 0,0183
     - 0,007
     - 0,0053
     - 504,84
     - 383,76
     - 0,04
     - 0,2193
   * - 20
     - 01/02/2025 → 31/07/2025
     - 6
     - contrat unique
     - 37,46
     - 33,15
     - 18,61
     - 15,18
     - 14,19
     - 0,0366
     - 0,0219
     - 0,0183
     - 0,007
     - 0,0053
     - 440,76
     - 383,76
     - 0,04
     - 0,2193
   * - 21
     - 01/08/2025 → 31/07/2026
     - 7
     - CARD
     - 38,27
     - 34,3
     - 20,39
     - 14,33
     - 11,56
     - 0,0315
     - 0,0187
     - 0,0147
     - 0,0092
     - 0,0068
     - 499,8
     - 376,39
     - 0,04
     - 0,2193
   * - 22
     - 01/08/2025 → 31/07/2026
     - 7
     - contrat unique
     - 38,27
     - 34,3
     - 20,39
     - 14,33
     - 11,56
     - 0,0315
     - 0,0187
     - 0,0147
     - 0,0092
     - 0,0068
     - 435,72
     - 376,39
     - 0,04
     - 0,2193
   * - 23
     - 01/08/2026 → 31/07/2029
     - 7
     - CARD
     - 39,43
     - 35,34
     - 21,01
     - 14,77
     - 11,91
     - 0,0325
     - 0,0193
     - 0,0151
     - 0,0095
     - 0,007
     - 509,75
     - 387,84
     - 0,04
     - 0,15
   * - 24
     - 01/08/2026 → 31/07/2029
     - 7
     - contrat unique
     - 39,43
     - 35,34
     - 21,01
     - 14,77
     - 11,91
     - 0,0325
     - 0,0193
     - 0,0151
     - 0,0095
     - 0,007
     - 445,09
     - 387,84
     - 0,04
     - 0,15

Composantes de raccordement HTA (cellules, km de ligne) :

.. list-table::
   :header-rows: 1

   * - N°
     - Cellules €/an
     - km aérien €/an
     - km souterrain €/an
   * - 1
     - 3236,72
     - 882,94
     - 1324,4
   * - 2
     - 3236,72
     - 882,94
     - 1324,4
   * - 3
     - 3236,72
     - 882,94
     - 1324,4
   * - 4
     - 3236,72
     - 882,94
     - 1324,4
   * - 5
     - 3199,17
     - 872,7
     - 1309,04
   * - 6
     - 3199,17
     - 872,7
     - 1309,04
   * - 7
     - 3266,04
     - 890,94
     - 1336,4
   * - 8
     - 3266,04
     - 890,94
     - 1336,4
   * - 9
     - 3324,83
     - 906,97
     - 1360,45
   * - 10
     - 3324,83
     - 906,97
     - 1360,45
   * - 11
     - 3355,09
     - 915,22
     - 1372,83
   * - 12
     - 3355,09
     - 915,22
     - 1372,83
   * - 13
     - 3430,92
     - 935,9
     - 1403,86
   * - 14
     - 3430,92
     - 935,9
     - 1403,86
   * - 15
     - 3654,36
     - 996,86
     - 1495,29
   * - 16
     - 3654,36
     - 996,86
     - 1495,29
   * - 17
     - 3830,23
     - 1044,83
     - 1567,25
   * - 18
     - 3830,23
     - 1044,83
     - 1567,25
   * - 19
     - 4125,16
     - 1125,28
     - 1687,93
   * - 20
     - 4125,16
     - 1125,28
     - 1687,93
   * - 21
     - 4045,96
     - 1103,68
     - 1655,52
   * - 22
     - 4045,96
     - 1103,68
     - 1655,52
   * - 23
     - 4169,01
     - 1137,25
     - 1705,87
   * - 24
     - 4169,01
     - 1137,25
     - 1705,87

Sources :

1. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 12 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
2. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 12 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
3. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 12 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
4. CRE, délibération du 17 novembre 2016 portant décision sur les tarifs d'utilisation des réseaux publics d'électricité dans les domaines de tension HTA et BT (TURPE 5 HTA-BT), annexe 1 « coefficients tarifaires applicables le 1er août 2017 » : tableau 12 (b en €/kW/an, c en c€/kWh), § 3.2.4.3 (CMDPS = 0,11 x b_i x racine de la somme des ΔP²), tableau 6 (comptage propriété GRD, HTA mensuelle) 534,48 EUR/an, tableau 2 (gestion temporaire : 429,96 EUR/an contrat conclu par l’utilisateur). Confirmé par la facture Enedis CARD HTA LU de décembre 2017 (c 2,77 / 2,08 / 1,30 c€/kWh, soutirage fixe 0,04351 €/kW/j = 15,88 €/kW/an, gestion 36,52 € et comptage 45,39 € sur 31 jours).
5. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 411.6 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 533.4 EUR/an), tableau 19 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
6. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par le fournisseur 355.56 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 533.4 EUR/an), tableau 19 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
7. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 417.6 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 549.6 EUR/an), tableau 19 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
8. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par le fournisseur 361.68 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 549.6 EUR/an), tableau 19 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
9. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 423.36 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 564.72 EUR/an), tableau 19 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
10. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par le fournisseur 367.32 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 564.72 EUR/an), tableau 19 (b, c), CMDPS = somme 0,11 x b_i x racine(somme dP²) (§ CMDPS HTA). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
11. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 41-44 pp. 91-92 (b, c), tableau 39 p. 89 (CC) ; CG (Rf et Ccard inclus) et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 4 HTA. CG CARD 425.64 EUR/an, CC 312.12 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
12. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 41-44 pp. 91-92 (b, c), tableau 39 p. 89 (CC) ; CG (Rf et Ccard inclus) et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 4 HTA. CG contrat unique 369.60 EUR/an, CC 312.12 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
13. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, pp. 17-18 (b, c), p. 15 (CG hors Rf : 218,04), p. 7 (Rf 158,76, Ccard 215,76), p. 16 (CC). Contrôle : facture réelle HTA LU_pf d'avril 2023 reproduite au centime (test/Facture/France). CG CARD 433.80 EUR/an, CC 319.20 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
14. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, pp. 17-18 (b, c), p. 15 (CG hors Rf : 218,04), p. 7 (Rf 158,76, Ccard 215,76), p. 16 (CC). Contrôle : facture réelle HTA LU_pf d'avril 2023 reproduite au centime (test/Facture/France). CG contrat unique 376.80 EUR/an, CC 319.20 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
15. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, pp. 19-20 (b, c), p. 17 (CG), p. 18 (CC) ; CG Rf et Ccard inclus et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 4 HTA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG CARD 459.48 EUR/an, CC 339.96 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
16. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, pp. 19-20 (b, c), p. 17 (CG), p. 18 (CC) ; CG Rf et Ccard inclus et contrôle des b et c : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 4 HTA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG contrat unique 399.48 EUR/an, CC 339.96 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
17. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG CARD 481.68 EUR/an, CC 356.28 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
18. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG contrat unique 418.68 EUR/an, CC 356.28 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
19. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe, pp. 6-13, applicable au 1er février 2025 jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG CARD 504.84 EUR/an, CC 383.76 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
20. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe, pp. 6-13, applicable au 1er février 2025 jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf ; CG « incluant Rf » / « incluant Ccard », CC mensuelle. CG contrat unique 440.76 EUR/an, CC 383.76 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
21. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146, CC p. 149, HTA pointe fixe p. 151, pointe mobile p. 152, CMDPS HTA p. 153, BT > 36 kVA p. 155, CMDPS BT p. 156, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Fin au 31/07/2026 : nouvelle grille au 1er août 2026 (CRE n° 2026-105 ; Enedis, tarifs au 01/08/2026). Contrôle : grille 2026 = grille 2025 × 1,0304 (+3,04 %). CG CARD 499.80 EUR/an, CC 376.39 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
22. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146, CC p. 149, HTA pointe fixe p. 151, pointe mobile p. 152, CMDPS HTA p. 153, BT > 36 kVA p. 155, CMDPS BT p. 156, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Fin au 31/07/2026 : nouvelle grille au 1er août 2026 (CRE n° 2026-105 ; Enedis, tarifs au 01/08/2026). Contrôle : grille 2026 = grille 2025 × 1,0304 (+3,04 %). CG contrat unique 435.72 EUR/an, CC 376.39 EUR/an, CMDPS = 0,04 x b_i x racine(somme dP²). Ajoutée le 29/10/2026.
23. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 4 HTA, pp. 9-11 : CG CARD 509,75 EUR/an, CC (transmission mensuelle) 387,84 EUR/an, b et c des quatre formules (CU/LU, pointe fixe/mobile), CMDPS = 0,04 x b_i x racine(somme dP²). https://www.enedis.fr/media/4717/download
24. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 4 HTA, pp. 9-11 : CG contrat unique 445,09 EUR/an, CC (transmission mensuelle) 387,84 EUR/an, b et c des quatre formules (CU/LU, pointe fixe/mobile), CMDPS = 0,04 x b_i x racine(somme dP²). https://www.enedis.fr/media/4717/download

HTA — CU (1 grille)
~~~~~~~~~~~~~~~~~~~

.. list-table:: HTA CU
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b Pointe
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c Pointe
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/08/2014 → 31/07/2017
     - 4
     - contrat unique
     - 2,05
     - 1,83
     - 1,54
     - 1,41
     - 0,73
     - 0,0293
     - 0,028
     - 0,0189
     - 0,0178
     - 0,0112
     - 376,8
     - 319,2
     - 0,11
     - 0,2704

Sources :

1. non renseignée

Domaine BT > 36 kVA
-------------------

BT > 36 kVA — CU (27 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: BT > 36 kVA CU
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/01/2014 → 31/07/2015
     - 4
     - —
     - 12
     - 12
     - 12
     - 12
     - 0,0427
     - 0,0311
     - 0,0221
     - 0,0164
     - 55,92
     - 321
     - 11,11
     - 0,2704
   * - 2
     - 01/08/2015 → 31/07/2016
     - 4
     - —
     - 12
     - 12
     - 12
     - 12
     - 0,0429
     - 0,0312
     - 0,0222
     - 0,0165
     - 56,16
     - 322,32
     - 11,15
     - 0,2704
   * - 3
     - 01/08/2016 → 31/07/2017
     - 4
     - —
     - 12,27
     - 12,27
     - 12,27
     - 12,27
     - 0,0427
     - 0,0311
     - 0,0221
     - 0,0164
     - 57,15
     - 328,08
     - 11,36
     - 0,2704
   * - 4
     - 01/08/2017 → 31/12/2017
     - 5
     - CARD
     - 9,99
     - 5,13
     - 3,74
     - 1,13
     - 0,0481
     - 0,0295
     - 0,0218
     - 0,0179
     - 200,04
     - 414,6
     - 9,65
     - 0,2704
   * - 5
     - 01/08/2017 → 31/12/2017
     - 5
     - contrat unique
     - 9,99
     - 5,13
     - 3,74
     - 1,13
     - 0,0481
     - 0,0295
     - 0,0218
     - 0,0179
     - 99,96
     - 414,6
     - 9,65
     - 0,2704
   * - 6
     - 01/01/2018 → 31/07/2018
     - 5
     - CARD
     - 9,99
     - 5,13
     - 3,74
     - 1,13
     - 0,0481
     - 0,0295
     - 0,0218
     - 0,0179
     - 206,04
     - 414,6
     - 9,65
     - 0,2704
   * - 7
     - 01/01/2018 → 31/07/2018
     - 5
     - contrat unique
     - 9,99
     - 5,13
     - 3,74
     - 1,13
     - 0,0481
     - 0,0295
     - 0,0218
     - 0,0179
     - 177,96
     - 414,6
     - 9,65
     - 0,2704
   * - 8
     - 01/08/2018 → 31/07/2019
     - 5
     - CARD
     - 9,93
     - 5,1
     - 3,72
     - 1,12
     - 0,0478
     - 0,0293
     - 0,0217
     - 0,0178
     - 205,8
     - 413,76
     - 9,63
     - 0,2704
   * - 9
     - 01/08/2018 → 31/07/2019
     - 5
     - contrat unique
     - 9,93
     - 5,1
     - 3,72
     - 1,12
     - 0,0478
     - 0,0293
     - 0,0217
     - 0,0178
     - 177,84
     - 413,76
     - 9,63
     - 0,2704
   * - 10
     - 01/08/2019 → 31/07/2020
     - 5
     - CARD
     - 10,2
     - 5,24
     - 3,82
     - 1,15
     - 0,0491
     - 0,0301
     - 0,0222
     - 0,0183
     - 208,8
     - 426,36
     - 9,92
     - 0,2704
   * - 11
     - 01/08/2019 → 31/07/2020
     - 5
     - contrat unique
     - 10,2
     - 5,24
     - 3,82
     - 1,15
     - 0,0491
     - 0,0301
     - 0,0222
     - 0,0183
     - 180,84
     - 426,36
     - 9,92
     - 0,2704
   * - 12
     - 01/08/2020 → 31/07/2021
     - 5
     - CARD
     - 10,44
     - 5,36
     - 3,91
     - 1,18
     - 0,0503
     - 0,0308
     - 0,0228
     - 0,0187
     - 211,68
     - 438
     - 10,2
     - 0,2704
   * - 13
     - 01/08/2020 → 31/07/2021
     - 5
     - contrat unique
     - 10,44
     - 5,36
     - 3,91
     - 1,18
     - 0,0503
     - 0,0308
     - 0,0228
     - 0,0187
     - 183,6
     - 438
     - 10,2
     - 0,2704
   * - 14
     - 01/08/2021 → 31/07/2022
     - 6
     - CARD
     - 11,61
     - 7,11
     - 5,9
     - 3,74
     - 0,0515
     - 0,0336
     - 0,0228
     - 0,018
     - 212,88
     - 234,9
     - 10,29
     - 0,2193
   * - 15
     - 01/08/2021 → 31/07/2022
     - 6
     - contrat unique
     - 11,61
     - 7,11
     - 5,9
     - 3,74
     - 0,0515
     - 0,0336
     - 0,0228
     - 0,018
     - 184,8
     - 234,9
     - 10,29
     - 0,2193
   * - 16
     - 01/08/2022 → 31/07/2023
     - 6
     - CARD
     - 12,82
     - 8,94
     - 7,99
     - 6,4
     - 0,0528
     - 0,0364
     - 0,0228
     - 0,0173
     - 216,84
     - 240,24
     - 10,52
     - 0,2193
   * - 17
     - 01/08/2022 → 31/07/2023
     - 6
     - contrat unique
     - 12,82
     - 8,94
     - 7,99
     - 6,4
     - 0,0528
     - 0,0364
     - 0,0228
     - 0,0173
     - 188,28
     - 240,24
     - 10,52
     - 0,2193
   * - 18
     - 01/08/2023 → 31/10/2024
     - 6
     - CARD
     - 14,67
     - 11,29
     - 10,59
     - 9,57
     - 0,0563
     - 0,0411
     - 0,0237
     - 0,0172
     - 229,8
     - 255,84
     - 11,21
     - 0,2193
   * - 19
     - 01/08/2023 → 31/10/2024
     - 6
     - contrat unique
     - 14,67
     - 11,29
     - 10,59
     - 9,57
     - 0,0563
     - 0,0411
     - 0,0237
     - 0,0172
     - 199,8
     - 255,84
     - 11,21
     - 0,2193
   * - 20
     - 01/11/2024 → 31/01/2025
     - 6
     - CARD
     - 16,44
     - 13,7
     - 13,28
     - 12,92
     - 0,0591
     - 0,0453
     - 0,0243
     - 0,0168
     - 240,84
     - 268,2
     - 11,75
     - 0,2193
   * - 21
     - 01/11/2024 → 31/01/2025
     - 6
     - contrat unique
     - 16,44
     - 13,7
     - 13,28
     - 12,92
     - 0,0591
     - 0,0453
     - 0,0243
     - 0,0168
     - 209,4
     - 268,2
     - 11,75
     - 0,2193
   * - 22
     - 01/02/2025 → 31/07/2025
     - 6
     - CARD
     - 17,71
     - 14,75
     - 14,3
     - 13,92
     - 0,0637
     - 0,0488
     - 0,0262
     - 0,0181
     - 252,36
     - 288,84
     - 12,65
     - 0,2193
   * - 23
     - 01/02/2025 → 31/07/2025
     - 6
     - contrat unique
     - 17,71
     - 14,75
     - 14,3
     - 13,92
     - 0,0637
     - 0,0488
     - 0,0262
     - 0,0181
     - 220,32
     - 288,84
     - 12,65
     - 0,2193
   * - 24
     - 01/08/2025 → 31/07/2026
     - 7
     - CARD
     - 17,61
     - 15,96
     - 14,56
     - 11,98
     - 0,0691
     - 0,0421
     - 0,0213
     - 0,0152
     - 249,84
     - 283,27
     - 12,41
     - 0,2193
   * - 25
     - 01/08/2025 → 31/07/2026
     - 7
     - contrat unique
     - 17,61
     - 15,96
     - 14,56
     - 11,98
     - 0,0691
     - 0,0421
     - 0,0213
     - 0,0152
     - 217,8
     - 283,27
     - 12,41
     - 0,2193
   * - 26
     - 01/08/2026 → 31/07/2029
     - 7
     - CARD
     - 18,15
     - 16,45
     - 15
     - 12,34
     - 0,0712
     - 0,0434
     - 0,0219
     - 0,0157
     - 254,87
     - 291,88
     - 12,79
     - 0,15
   * - 27
     - 01/08/2026 → 31/07/2029
     - 7
     - contrat unique
     - 18,15
     - 16,45
     - 15
     - 12,34
     - 0,0712
     - 0,0434
     - 0,0219
     - 0,0157
     - 222,53
     - 291,88
     - 12,79
     - 0,15

Sources :

1. non renseignée
2. non renseignée
3. non renseignée
4. non renseignée
5. non renseignée
6. non renseignée
7. non renseignée
8. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 205.8 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 413.76 EUR/an), tableau 20 (b, c), α CMDPS = 9.63 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
9. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par le fournisseur 177.84 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 413.76 EUR/an), tableau 20 (b, c), α CMDPS = 9.63 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
10. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 208.8 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 426.36 EUR/an), tableau 20 (b, c), α CMDPS = 9.92 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
11. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par le fournisseur 180.84 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 426.36 EUR/an), tableau 20 (b, c), α CMDPS = 9.92 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
12. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 211.68 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 438.0 EUR/an), tableau 20 (b, c), α CMDPS = 10.2 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
13. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par le fournisseur 183.6 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 438.0 EUR/an), tableau 20 (b, c), α CMDPS = 10.2 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
14. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 45-46 pp. 94-95 (b, c), tableau 51 p. 96 (CMDPS) ; CG Rf/Ccard inclus, CC et contrôle : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 5 BT > 36 kVA. CG contrat unique 184.80 EUR/an (CARD 212.88), CC 234.90 EUR/an, CMDPS 10.29 EUR par heure de dépassement. Ajoutée le 29/10/2026.
15. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 45-46 pp. 94-95 (b, c), tableau 51 p. 96 (CMDPS) ; CG Rf/Ccard inclus, CC et contrôle : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 5 BT > 36 kVA. CG contrat unique 184.80 EUR/an (CARD 212.88), CC 234.90 EUR/an, CMDPS 10.29 EUR par heure de dépassement. Ajoutée le 29/10/2026.
16. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, p. 18 (b, c), p. 15 (CG hors Rf 108,96), p. 7 (Rf 79,32, Ccard 107,88), p. 16 (CC), p. 20 (CMDPS). CG contrat unique 188.28 EUR/an (CARD 216.84), CC 240.24 EUR/an, CMDPS 10.52 EUR par heure de dépassement. Ajoutée le 29/10/2026.
17. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, p. 18 (b, c), p. 15 (CG hors Rf 108,96), p. 7 (Rf 79,32, Ccard 107,88), p. 16 (CC), p. 20 (CMDPS). CG contrat unique 188.28 EUR/an (CARD 216.84), CC 240.24 EUR/an, CMDPS 10.52 EUR par heure de dépassement. Ajoutée le 29/10/2026.
18. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, p. 20 (b, c), p. 22 (CMDPS) ; CG Rf/Ccard inclus (199,80 / 229,80), CC et contrôle : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 5 BT > 36 kVA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG contrat unique 199.80 EUR/an (CARD 229.80), CC 255.84 EUR/an, CMDPS 11.21 EUR par heure de dépassement. Ajoutée le 29/10/2026.
19. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, p. 20 (b, c), p. 22 (CMDPS) ; CG Rf/Ccard inclus (199,80 / 229,80), CC et contrôle : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 5 BT > 36 kVA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG contrat unique 199.80 EUR/an (CARD 229.80), CC 255.84 EUR/an, CMDPS 11.21 EUR par heure de dépassement. Ajoutée le 29/10/2026.
20. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » (CARD 240,84), CC mensuelle. CG contrat unique 209.40 EUR/an (CARD 240.84), CC 268.20 EUR/an, CMDPS 11.75 EUR par heure de dépassement. Ajoutée le 29/10/2026.
21. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » (CARD 240,84), CC mensuelle. CG contrat unique 209.40 EUR/an (CARD 240.84), CC 268.20 EUR/an, CMDPS 11.75 EUR par heure de dépassement. Ajoutée le 29/10/2026.
22. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe, pp. 6-13, applicable au 1er février 2025 jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf ; CG « incluant Rf » (CARD 252,36), CC mensuelle, CMDPS « applicable au 1er février 2025 ». CG contrat unique 220.32 EUR/an (CARD 252.36), CC 288.84 EUR/an, CMDPS 12.65 EUR par heure de dépassement. Ajoutée le 29/10/2026.
23. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe, pp. 6-13, applicable au 1er février 2025 jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf ; CG « incluant Rf » (CARD 252,36), CC mensuelle, CMDPS « applicable au 1er février 2025 ». CG contrat unique 220.32 EUR/an (CARD 252.36), CC 288.84 EUR/an, CMDPS 12.65 EUR par heure de dépassement. Ajoutée le 29/10/2026.
24. TURPE 7 HTA-BT, grille au 01/08/2025 (CRE, délibération n° 2025-78 du 13 mars 2025), tarif des utilisateurs raccordés en BT > 36 kVA, pp. 15-18 : CG contrat unique 217,80 EUR/an (CARD : 249,84, non distingué par cette grille), CC 283,27 EUR/an, b et c CU/LU, CMDPS = 12,41 x h. Reproduit par SRD Énergies : https://www.srd-energies.fr/wp-content/uploads/sites/7/2022/02/TURPE-7-01082025.pdf. Vérifié contre une facture réelle (contrat unique, CU, 140 kVA, période 09/12/2025-09/01/2026).
25. TURPE 7 HTA-BT, grille au 01/08/2025 (CRE, délibération n° 2025-78 du 13 mars 2025), tarif des utilisateurs raccordés en BT > 36 kVA, pp. 15-18 : CG contrat unique 217,80 EUR/an (CARD : 249,84, non distingué par cette grille), CC 283,27 EUR/an, b et c CU/LU, CMDPS = 12,41 x h. Reproduit par SRD Énergies : https://www.srd-energies.fr/wp-content/uploads/sites/7/2022/02/TURPE-7-01082025.pdf. Vérifié contre une facture réelle (contrat unique, CU, 140 kVA, période 09/12/2025-09/01/2026).
26. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 5 BT > 36 kVA, pp. 14-16 : CG contrat unique 222,53 EUR/an (CARD : 254,87, non distingué par cette grille), CC 291,88 EUR/an, b et c CU/LU, CMDPS = 12,79 x h. https://www.enedis.fr/media/4717/download
27. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 5 BT > 36 kVA, pp. 14-16 : CG contrat unique 222,53 EUR/an (CARD : 254,87, non distingué par cette grille), CC 291,88 EUR/an, b et c CU/LU, CMDPS = 12,79 x h. https://www.enedis.fr/media/4717/download

BT > 36 kVA — MU (6 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: BT > 36 kVA MU
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/08/2014 → 31/07/2015
     - 4
     - CARD
     - 11,88
     - 11,88
     - 11,88
     - 11,88
     - 0,0421
     - 0,0307
     - 0,0218
     - 0,0162
     - 344,28
     - 397,68
     - 11,11
     - 0,2704
   * - 2
     - 01/08/2014 → 31/07/2015
     - 4
     - contrat unique
     - 11,88
     - 11,88
     - 11,88
     - 11,88
     - 0,0421
     - 0,0307
     - 0,0218
     - 0,0162
     - 55,2
     - 397,68
     - 11,11
     - 0,2704
   * - 3
     - 01/08/2015 → 31/07/2016
     - 4
     - CARD
     - 11,88
     - 11,88
     - 11,88
     - 11,88
     - 0,0423
     - 0,0308
     - 0,0219
     - 0,0163
     - 345,6
     - 399,24
     - 11,11
     - 0,2704
   * - 4
     - 01/08/2015 → 31/07/2016
     - 4
     - contrat unique
     - 11,88
     - 11,88
     - 11,88
     - 11,88
     - 0,0423
     - 0,0308
     - 0,0219
     - 0,0163
     - 55,44
     - 399,24
     - 11,11
     - 0,2704
   * - 5
     - 01/08/2016 → 31/07/2017
     - 4
     - CARD
     - 12
     - 12
     - 12
     - 12
     - 0,0428
     - 0,0311
     - 0,0221
     - 0,0165
     - 349,44
     - 403,68
     - 11,11
     - 0,2704
   * - 6
     - 01/08/2016 → 31/07/2017
     - 4
     - contrat unique
     - 12
     - 12
     - 12
     - 12
     - 0,0428
     - 0,0311
     - 0,0221
     - 0,0165
     - 56,04
     - 403,68
     - 11,11
     - 0,2704

Sources :

1. CRE, délibération du 4 juin 2014 portant décision sur l'évolution au 1er août 2014 des tarifs HTA/BT, annexe 2 : tableau 1 (a1, contrat d’accès conclu par l’utilisateur 344.28 EUR/an), tableau 2.1 (propriété GRD, mensuelle, dépassement, index) 397.68 EUR/an, tableau 8.1 (a2 11.88 €/kVA/an, sans pondération par classe : b = a2 sur les 4 postes) et 8.2 (d1 à d4 en c€/kWh). α CMDPS 11,11 €/h : imprimé sur les factures réelles BT > 36 kVA de septembre 2015 à juillet 2016 (« Dépassement de puissance en heure(s) … 11,11000 ») ; non indexé au 1er août 2015 (+0,4 % aurait donné 11,15) ; supposé identique au 01/08/2014 (non indexé). CSPE 22,50 €/MWh (taux 2016 ; 19,50 €/MWh en 2015, à passer par input_Tarif) et CTA 27,04 % : factures réelles 2015-2016. Ajoutée le 29/10/2026 : grille absente, 28 factures réelles 2015-2016 refusées.
2. CRE, délibération du 4 juin 2014 portant décision sur l'évolution au 1er août 2014 des tarifs HTA/BT, annexe 2 : tableau 1 (a1, contrat d’accès conclu par le fournisseur 55.2 EUR/an), tableau 2.1 (propriété GRD, mensuelle, dépassement, index) 397.68 EUR/an, tableau 8.1 (a2 11.88 €/kVA/an, sans pondération par classe : b = a2 sur les 4 postes) et 8.2 (d1 à d4 en c€/kWh). α CMDPS 11,11 €/h : imprimé sur les factures réelles BT > 36 kVA de septembre 2015 à juillet 2016 (« Dépassement de puissance en heure(s) … 11,11000 ») ; non indexé au 1er août 2015 (+0,4 % aurait donné 11,15) ; supposé identique au 01/08/2014 (non indexé). CSPE 22,50 €/MWh (taux 2016 ; 19,50 €/MWh en 2015, à passer par input_Tarif) et CTA 27,04 % : factures réelles 2015-2016. Ajoutée le 29/10/2026 : grille absente, 28 factures réelles 2015-2016 refusées.
3. CRE, délibération du 28 mai 2015 portant décision sur l'évolution au 1er août 2015 des tarifs HTA/BT, annexe 3 : tableau 1 (a1, contrat d’accès conclu par l’utilisateur 345.6 EUR/an), tableau 2.1 (propriété GRD, mensuelle) 399.24 EUR/an, tableau 8.1 (a2 11.88 €/kVA/an, sans pondération par classe : b = a2 sur les 4 postes) et 8.2 (d1 à d4 en c€/kWh). α CMDPS 11,11 €/h : imprimé sur les factures réelles BT > 36 kVA de septembre 2015 à juillet 2016 (« Dépassement de puissance en heure(s) … 11,11000 ») ; non indexé au 1er août 2015 (+0,4 % aurait donné 11,15). CSPE 22,50 €/MWh (taux 2016 ; 19,50 €/MWh en 2015, à passer par input_Tarif) et CTA 27,04 % : factures réelles 2015-2016. Ajoutée le 29/10/2026 : grille absente, 28 factures réelles 2015-2016 refusées.
4. CRE, délibération du 28 mai 2015 portant décision sur l'évolution au 1er août 2015 des tarifs HTA/BT, annexe 3 : tableau 1 (a1, contrat d’accès conclu par le fournisseur 55.44 EUR/an), tableau 2.1 (propriété GRD, mensuelle) 399.24 EUR/an, tableau 8.1 (a2 11.88 €/kVA/an, sans pondération par classe : b = a2 sur les 4 postes) et 8.2 (d1 à d4 en c€/kWh). α CMDPS 11,11 €/h : imprimé sur les factures réelles BT > 36 kVA de septembre 2015 à juillet 2016 (« Dépassement de puissance en heure(s) … 11,11000 ») ; non indexé au 1er août 2015 (+0,4 % aurait donné 11,15). CSPE 22,50 €/MWh (taux 2016 ; 19,50 €/MWh en 2015, à passer par input_Tarif) et CTA 27,04 % : factures réelles 2015-2016. Ajoutée le 29/10/2026 : grille absente, 28 factures réelles 2015-2016 refusées.
5. CRE, délibération du 19 mai 2016 portant projet de décision sur l'évolution au 1er août 2016 des tarifs HTA/BT, annexe 2 — valeurs confirmées par les factures réelles d'août 2016 à juillet 2017 (c HPB 2,21, HCB 1,65 c€/kWh ; part fixe annualisée 1 035,9 € à 48 kVA et 2 908,0 € à 204 kVA, soit a2 12,00 et CG + CC 459,7 €/an) : tableau 1 (a1, contrat d’accès conclu par l’utilisateur 349.44 EUR/an), tableau 2.1 (propriété GRD, mensuelle) 403.68 EUR/an, tableau 8.1 (a2 12.0 €/kVA/an, sans pondération par classe : b = a2 sur les 4 postes) et 8.2 (d1 à d4 en c€/kWh). α CMDPS 11,11 €/h : imprimé sur les factures réelles BT > 36 kVA de septembre 2015 à juillet 2016 (« Dépassement de puissance en heure(s) … 11,11000 ») ; non indexé au 1er août 2015 (+0,4 % aurait donné 11,15) ; supposé identique au 01/08/2016 (non indexé). CSPE 22,50 €/MWh (taux 2016 ; 19,50 €/MWh en 2015, à passer par input_Tarif) et CTA 27,04 % : factures réelles 2015-2016. Ajoutée le 29/10/2026 : grille absente, 28 factures réelles 2015-2016 refusées.
6. CRE, délibération du 19 mai 2016 portant projet de décision sur l'évolution au 1er août 2016 des tarifs HTA/BT, annexe 2 — valeurs confirmées par les factures réelles d'août 2016 à juillet 2017 (c HPB 2,21, HCB 1,65 c€/kWh ; part fixe annualisée 1 035,9 € à 48 kVA et 2 908,0 € à 204 kVA, soit a2 12,00 et CG + CC 459,7 €/an) : tableau 1 (a1, contrat d’accès conclu par le fournisseur 56.04 EUR/an), tableau 2.1 (propriété GRD, mensuelle) 403.68 EUR/an, tableau 8.1 (a2 12.0 €/kVA/an, sans pondération par classe : b = a2 sur les 4 postes) et 8.2 (d1 à d4 en c€/kWh). α CMDPS 11,11 €/h : imprimé sur les factures réelles BT > 36 kVA de septembre 2015 à juillet 2016 (« Dépassement de puissance en heure(s) … 11,11000 ») ; non indexé au 1er août 2015 (+0,4 % aurait donné 11,15) ; supposé identique au 01/08/2016 (non indexé). CSPE 22,50 €/MWh (taux 2016 ; 19,50 €/MWh en 2015, à passer par input_Tarif) et CTA 27,04 % : factures réelles 2015-2016. Ajoutée le 29/10/2026 : grille absente, 28 factures réelles 2015-2016 refusées.

BT > 36 kVA — LU (29 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: BT > 36 kVA LU, grilles à 5 postes
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b Pointe
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c Pointe
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/01/2014 → 31/07/2015
     - 4
     - —
     - 21,12
     - 20,06
     - 10,35
     - 6,55
     - 1,69
     - 0,0362
     - 0,0362
     - 0,025
     - 0,0194
     - 0,0149
     - 55,92
     - 321
     - 11,11
     - 0,2704
   * - 2
     - 01/08/2015 → 31/07/2016
     - 4
     - CARD
     - 21
     - 19,95
     - 10,29
     - 6,51
     - 1,68
     - 0,0358
     - 0,0358
     - 0,0248
     - 0,0192
     - 0,0148
     - 345,6
     - 399,24
     - 11,11
     - 0,2704
   * - 3
     - 01/08/2015 → 31/07/2016
     - 4
     - contrat unique
     - 21
     - 19,95
     - 10,29
     - 6,51
     - 1,68
     - 0,0358
     - 0,0358
     - 0,0248
     - 0,0192
     - 0,0148
     - 55,44
     - 399,24
     - 11,11
     - 0,2704
   * - 4
     - 01/08/2016 → 31/07/2017
     - 4
     - CARD
     - 21,24
     - 20,18
     - 10,41
     - 6,58
     - 1,7
     - 0,0362
     - 0,0362
     - 0,0251
     - 0,0194
     - 0,015
     - 349,44
     - 403,68
     - 11,36
     - 0,2704
   * - 5
     - 01/08/2016 → 31/07/2017
     - 4
     - contrat unique
     - 21,24
     - 20,18
     - 10,41
     - 6,58
     - 1,7
     - 0,0362
     - 0,0362
     - 0,0251
     - 0,0194
     - 0,015
     - 56,04
     - 403,68
     - 11,36
     - 0,2704

.. list-table:: BT > 36 kVA LU, grilles à 4 postes
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 6
     - 01/08/2017 → 31/12/2017
     - 5
     - CARD
     - 18,34
     - 10,92
     - 8,95
     - 3,71
     - 0,0418
     - 0,0281
     - 0,0189
     - 0,0174
     - 200,04
     - 414,6
     - 9,65
     - 0,2704
   * - 7
     - 01/08/2017 → 31/12/2017
     - 5
     - contrat unique
     - 18,34
     - 10,92
     - 8,95
     - 3,71
     - 0,0418
     - 0,0281
     - 0,0189
     - 0,0174
     - 99,96
     - 414,6
     - 9,65
     - 0,2704
   * - 8
     - 01/01/2018 → 31/07/2018
     - 5
     - CARD
     - 18,34
     - 10,92
     - 8,95
     - 3,71
     - 0,0418
     - 0,0281
     - 0,0189
     - 0,0174
     - 206,04
     - 414,6
     - 9,65
     - 0,2704
   * - 9
     - 01/01/2018 → 31/07/2018
     - 5
     - contrat unique
     - 18,34
     - 10,92
     - 8,95
     - 3,71
     - 0,0418
     - 0,0281
     - 0,0189
     - 0,0174
     - 177,96
     - 414,6
     - 9,65
     - 0,2704
   * - 10
     - 01/08/2018 → 31/07/2019
     - 5
     - CARD
     - 18,23
     - 10,86
     - 8,9
     - 3,69
     - 0,0416
     - 0,0279
     - 0,0188
     - 0,0173
     - 205,8
     - 413,76
     - 9,63
     - 0,2704
   * - 11
     - 01/08/2018 → 31/07/2019
     - 5
     - contrat unique
     - 18,23
     - 10,86
     - 8,9
     - 3,69
     - 0,0416
     - 0,0279
     - 0,0188
     - 0,0173
     - 177,84
     - 413,76
     - 9,63
     - 0,2704
   * - 12
     - 01/08/2019 → 31/07/2020
     - 5
     - CARD
     - 18,72
     - 11,14
     - 9,13
     - 3,79
     - 0,0427
     - 0,0287
     - 0,0193
     - 0,0178
     - 208,8
     - 426,36
     - 9,92
     - 0,2704
   * - 13
     - 01/08/2019 → 31/07/2020
     - 5
     - contrat unique
     - 18,72
     - 11,14
     - 9,13
     - 3,79
     - 0,0427
     - 0,0287
     - 0,0193
     - 0,0178
     - 180,84
     - 426,36
     - 9,92
     - 0,2704
   * - 14
     - 01/08/2020 → 31/07/2021
     - 5
     - CARD
     - 19,16
     - 11,41
     - 9,35
     - 3,88
     - 0,0437
     - 0,0294
     - 0,0197
     - 0,0182
     - 211,68
     - 438
     - 10,2
     - 0,2704
   * - 15
     - 01/08/2020 → 31/07/2021
     - 5
     - contrat unique
     - 19,16
     - 11,41
     - 9,35
     - 3,88
     - 0,0437
     - 0,0294
     - 0,0197
     - 0,0182
     - 183,6
     - 438
     - 10,2
     - 0,2704
   * - 16
     - 01/08/2021 → 31/07/2022
     - 6
     - CARD
     - 20,57
     - 12,51
     - 10,48
     - 5,95
     - 0,0443
     - 0,0311
     - 0,02
     - 0,017
     - 212,88
     - 234,9
     - 10,29
     - 0,2193
   * - 17
     - 01/08/2021 → 31/07/2022
     - 6
     - contrat unique
     - 20,57
     - 12,51
     - 10,48
     - 5,95
     - 0,0443
     - 0,0311
     - 0,02
     - 0,017
     - 184,8
     - 234,9
     - 10,29
     - 0,2193
   * - 18
     - 01/08/2022 → 31/07/2023
     - 6
     - CARD
     - 22,04
     - 13,65
     - 11,67
     - 8,12
     - 0,045
     - 0,0329
     - 0,0203
     - 0,0157
     - 216,84
     - 240,24
     - 10,52
     - 0,2193
   * - 19
     - 01/08/2022 → 31/07/2023
     - 6
     - contrat unique
     - 22,04
     - 13,65
     - 11,67
     - 8,12
     - 0,045
     - 0,0329
     - 0,0203
     - 0,0157
     - 188,28
     - 240,24
     - 10,52
     - 0,2193
   * - 20
     - 01/08/2023 → 31/10/2024
     - 6
     - CARD
     - 24,55
     - 15,46
     - 13,44
     - 10,82
     - 0,0476
     - 0,0363
     - 0,0216
     - 0,015
     - 229,8
     - 255,84
     - 11,21
     - 0,2193
   * - 21
     - 01/08/2023 → 31/10/2024
     - 6
     - contrat unique
     - 24,55
     - 15,46
     - 13,44
     - 10,82
     - 0,0476
     - 0,0363
     - 0,0216
     - 0,015
     - 199,8
     - 255,84
     - 11,21
     - 0,2193
   * - 22
     - 01/11/2024 → 31/01/2025
     - 6
     - CARD
     - 26,85
     - 17,16
     - 15,14
     - 13,6
     - 0,0494
     - 0,0393
     - 0,0225
     - 0,0138
     - 240,84
     - 268,2
     - 11,75
     - 0,2193
   * - 23
     - 01/11/2024 → 31/01/2025
     - 6
     - contrat unique
     - 26,85
     - 17,16
     - 15,14
     - 13,6
     - 0,0494
     - 0,0393
     - 0,0225
     - 0,0138
     - 209,4
     - 268,2
     - 11,75
     - 0,2193
   * - 24
     - 01/02/2025 → 31/07/2025
     - 6
     - CARD
     - 28,92
     - 18,48
     - 16,3
     - 14,64
     - 0,0532
     - 0,0423
     - 0,0242
     - 0,0149
     - 252,36
     - 288,84
     - 12,65
     - 0,2193
   * - 25
     - 01/02/2025 → 31/07/2025
     - 6
     - contrat unique
     - 28,92
     - 18,48
     - 16,3
     - 14,64
     - 0,0532
     - 0,0423
     - 0,0242
     - 0,0149
     - 220,32
     - 288,84
     - 12,65
     - 0,2193
   * - 26
     - 01/08/2025 → 31/07/2026
     - 7
     - CARD
     - 30,16
     - 21,18
     - 16,64
     - 12,37
     - 0,0569
     - 0,0347
     - 0,0201
     - 0,0149
     - 249,84
     - 283,27
     - 12,41
     - 0,2193
   * - 27
     - 01/08/2025 → 31/07/2026
     - 7
     - contrat unique
     - 30,16
     - 21,18
     - 16,64
     - 12,37
     - 0,0569
     - 0,0347
     - 0,0201
     - 0,0149
     - 217,8
     - 283,27
     - 12,41
     - 0,2193
   * - 28
     - 01/08/2026 → 31/07/2029
     - 7
     - CARD
     - 31,08
     - 21,82
     - 17,15
     - 12,75
     - 0,0586
     - 0,0358
     - 0,0207
     - 0,0154
     - 254,87
     - 291,88
     - 12,79
     - 0,15
   * - 29
     - 01/08/2026 → 31/07/2029
     - 7
     - contrat unique
     - 31,08
     - 21,82
     - 17,15
     - 12,75
     - 0,0586
     - 0,0358
     - 0,0207
     - 0,0154
     - 222,53
     - 291,88
     - 12,79
     - 0,15

Sources :

1. non renseignée
2. CRE, délibération du 28 mai 2015 portant décision sur l'évolution au 1er août 2015 des tarifs HTA/BT, annexe 3 : tableau 1 (a1, contrat d’accès conclu par le fournisseur 55,44 / par l’utilisateur 345,60 EUR/an), tableau 2.1 (propriété GRD, mensuelle) 399,24 EUR/an, tableau 7.1 (a2 21,00 €/kVA/an) et 7.2 (d1 à d5 = 3,58 / 3,58 / 2,48 / 1,92 / 1,48 c€/kWh ; k = 100 / 95 / 49 / 31 / 8 %, b = a2 x k arrondi au centime). α CMDPS 11,11 €/h : imprimé sur les factures réelles BT > 36 kVA LU et MU de septembre 2015 à juillet 2016.
3. CRE, délibération du 28 mai 2015 portant décision sur l'évolution au 1er août 2015 des tarifs HTA/BT, annexe 3 : tableau 1 (a1, contrat d’accès conclu par le fournisseur 55,44 / par l’utilisateur 345,60 EUR/an), tableau 2.1 (propriété GRD, mensuelle) 399,24 EUR/an, tableau 7.1 (a2 21,00 €/kVA/an) et 7.2 (d1 à d5 = 3,58 / 3,58 / 2,48 / 1,92 / 1,48 c€/kWh ; k = 100 / 95 / 49 / 31 / 8 %, b = a2 x k arrondi au centime). α CMDPS 11,11 €/h : imprimé sur les factures réelles BT > 36 kVA LU et MU de septembre 2015 à juillet 2016.
4. CRE, délibération du 19 mai 2016 portant projet de décision sur l'évolution au 1er août 2016 des tarifs HTA/BT, annexe 2 : tableau 1 (a1 56,04 fournisseur / 349,44 utilisateur EUR/an), tableau 2.1 403,68 EUR/an, tableau 7.1 (a2 21,24 €/kVA/an) et 7.2 (d1 à d5 = 3,62 / 3,62 / 2,51 / 1,94 / 1,50 c€/kWh). Confirmées au centime par les factures réelles LU du 15/08 au 31/08/2016 (168 kVA, part fixe 187,60 €) et du 01/09 au 14/09/2016 (216 kVA, 193,60 €).
5. CRE, délibération du 19 mai 2016 portant projet de décision sur l'évolution au 1er août 2016 des tarifs HTA/BT, annexe 2 : tableau 1 (a1 56,04 fournisseur / 349,44 utilisateur EUR/an), tableau 2.1 403,68 EUR/an, tableau 7.1 (a2 21,24 €/kVA/an) et 7.2 (d1 à d5 = 3,62 / 3,62 / 2,51 / 1,94 / 1,50 c€/kWh). Confirmées au centime par les factures réelles LU du 15/08 au 31/08/2016 (168 kVA, part fixe 187,60 €) et du 01/09 au 14/09/2016 (216 kVA, 193,60 €).
6. non renseignée
7. non renseignée
8. non renseignée
9. non renseignée
10. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 205.8 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 413.76 EUR/an), tableau 21 (b, c), α CMDPS = 9.63 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
11. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : tableau 5 (CG contrat d’accès conclu par le fournisseur 177.84 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 413.76 EUR/an), tableau 21 (b, c), α CMDPS = 9.63 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
12. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 208.8 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 426.36 EUR/an), tableau 21 (b, c), α CMDPS = 9.92 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
13. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : tableau 5 (CG contrat d’accès conclu par le fournisseur 180.84 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 426.36 EUR/an), tableau 21 (b, c), α CMDPS = 9.92 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
14. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par l’utilisateur 211.68 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 438.0 EUR/an), tableau 21 (b, c), α CMDPS = 10.2 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
15. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : tableau 5 (CG contrat d’accès conclu par le fournisseur 183.6 EUR/an), tableau 13 (CC, dispositif propriété du GRD, transmission mensuelle, 438.0 EUR/an), tableau 21 (b, c), α CMDPS = 10.2 €/h (tableau 26). CSPE 22,50 €/MWh et CTA 27,04 % : taux imprimés sur les factures réelles de 2018 (« 2,250 c€/kWh », « 27,04 % ») et identiques aux grilles TURPE 5 existantes. Ajoutée le 29/10/2026.
16. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 45-46 pp. 94-95 (b, c), tableau 51 p. 96 (CMDPS) ; CG Rf/Ccard inclus, CC et contrôle : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 5 BT > 36 kVA. CG contrat unique 184.80 EUR/an (CARD 212.88), CC 234.90 EUR/an, CMDPS 10.29 EUR par heure de dépassement. Ajoutée le 29/10/2026.
17. CRE, délibération n° 2021-13 du 21 janvier 2021 (TURPE 6 HTA-BT), grilles au 1er août 2021, https://www.cre.fr/fileadmin/Documents/Deliberations/import/210121_2021-13_TURPE_6_HTA-BT.pdf, tableaux 45-46 pp. 94-95 (b, c), tableau 51 p. 96 (CMDPS) ; CG Rf/Ccard inclus, CC et contrôle : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2021 » (enedis-brochure-tarifaire-turpe6.pdf, archive web.archive.org du 17/08/2021), § 5 BT > 36 kVA. CG contrat unique 184.80 EUR/an (CARD 212.88), CC 234.90 EUR/an, CMDPS 10.29 EUR par heure de dépassement. Ajoutée le 29/10/2026.
18. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, p. 18 (b, c), p. 15 (CG hors Rf 108,96), p. 7 (Rf 79,32, Ccard 107,88), p. 16 (CC), p. 20 (CMDPS). CG contrat unique 188.28 EUR/an (CARD 216.84), CC 240.24 EUR/an, CMDPS 10.52 EUR par heure de dépassement. Ajoutée le 29/10/2026.
19. CRE, délibération n° 2022-158 du 9 juin 2022, annexe 2, grilles « applicables du 1er août 2022 au 31 juillet 2023 », https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf, p. 18 (b, c), p. 15 (CG hors Rf 108,96), p. 7 (Rf 79,32, Ccard 107,88), p. 16 (CC), p. 20 (CMDPS). CG contrat unique 188.28 EUR/an (CARD 216.84), CC 240.24 EUR/an, CMDPS 10.52 EUR par heure de dépassement. Ajoutée le 29/10/2026.
20. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, p. 20 (b, c), p. 22 (CMDPS) ; CG Rf/Ccard inclus (199,80 / 229,80), CC et contrôle : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 5 BT > 36 kVA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG contrat unique 199.80 EUR/an (CARD 229.80), CC 255.84 EUR/an, CMDPS 11.21 EUR par heure de dépassement. Ajoutée le 29/10/2026.
21. CRE, délibération n° 2023-137 du 31 mai 2023, grilles « applicables du 1er août 2023 au 31 juillet 2024 », https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf, p. 20 (b, c), p. 22 (CMDPS) ; CG Rf/Ccard inclus (199,80 / 229,80), CC et contrôle : Enedis, « Tarifs d'utilisation des réseaux publics d'électricité — Tarifs en vigueur au 1er août 2023 » (https://www.enedis.fr/media/2959/download, archive web.archive.org du 09/12/2023), § 5 BT > 36 kVA. Échéance 31/10/2024 : la grille du 1er août 2024 (CRE n° 2024-122) n'a pas été publiée au JO à cette date ; CRE n° 2024-158 du 10 septembre 2024, p. 4 : entrée en vigueur au 1er novembre 2024, « se substitue à celle du 1er août 2024 ». CG contrat unique 199.80 EUR/an (CARD 229.80), CC 255.84 EUR/an, CMDPS 11.21 EUR par heure de dépassement. Ajoutée le 29/10/2026.
22. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » (CARD 240,84), CC mensuelle. CG contrat unique 209.40 EUR/an (CARD 240.84), CC 268.20 EUR/an, CMDPS 11.75 EUR par heure de dépassement. Ajoutée le 29/10/2026.
23. CRE, délibération n° 2024-122 du 26 juin 2024, annexe 2, pp. 21-28, en vigueur au 1er novembre 2024 (délibération n° 2024-158 du 10 septembre 2024, p. 4), https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf ; CG « incluant Rf » (CARD 240,84), CC mensuelle. CG contrat unique 209.40 EUR/an (CARD 240.84), CC 268.20 EUR/an, CMDPS 11.75 EUR par heure de dépassement. Ajoutée le 29/10/2026.
24. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe, pp. 6-13, applicable au 1er février 2025 jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf ; CG « incluant Rf » (CARD 252,36), CC mensuelle, CMDPS « applicable au 1er février 2025 ». CG contrat unique 220.32 EUR/an (CARD 252.36), CC 288.84 EUR/an, CMDPS 12.65 EUR par heure de dépassement. Ajoutée le 29/10/2026.
25. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe, pp. 6-13, applicable au 1er février 2025 jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT, https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf ; CG « incluant Rf » (CARD 252,36), CC mensuelle, CMDPS « applicable au 1er février 2025 ». CG contrat unique 220.32 EUR/an (CARD 252.36), CC 288.84 EUR/an, CMDPS 12.65 EUR par heure de dépassement. Ajoutée le 29/10/2026.
26. TURPE 7 HTA-BT, grille au 01/08/2025 (CRE, délibération n° 2025-78 du 13 mars 2025), tarif des utilisateurs raccordés en BT > 36 kVA, pp. 15-18 : CG contrat unique 217,80 EUR/an (CARD : 249,84, non distingué par cette grille), CC 283,27 EUR/an, b et c CU/LU, CMDPS = 12,41 x h. Reproduit par SRD Énergies : https://www.srd-energies.fr/wp-content/uploads/sites/7/2022/02/TURPE-7-01082025.pdf. Vérifié contre une facture réelle (contrat unique, CU, 140 kVA, période 09/12/2025-09/01/2026).
27. TURPE 7 HTA-BT, grille au 01/08/2025 (CRE, délibération n° 2025-78 du 13 mars 2025), tarif des utilisateurs raccordés en BT > 36 kVA, pp. 15-18 : CG contrat unique 217,80 EUR/an (CARD : 249,84, non distingué par cette grille), CC 283,27 EUR/an, b et c CU/LU, CMDPS = 12,41 x h. Reproduit par SRD Énergies : https://www.srd-energies.fr/wp-content/uploads/sites/7/2022/02/TURPE-7-01082025.pdf. Vérifié contre une facture réelle (contrat unique, CU, 140 kVA, période 09/12/2025-09/01/2026).
28. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 5 BT > 36 kVA, pp. 14-16 : CG contrat unique 222,53 EUR/an (CARD : 254,87, non distingué par cette grille), CC 291,88 EUR/an, b et c CU/LU, CMDPS = 12,79 x h. https://www.enedis.fr/media/4717/download
29. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », TURPE 7 HTA/BT, § 5 BT > 36 kVA, pp. 14-16 : CG contrat unique 222,53 EUR/an (CARD : 254,87, non distingué par cette grille), CC 291,88 EUR/an, b et c CU/LU, CMDPS = 12,79 x h. https://www.enedis.fr/media/4717/download

Domaine BT < 36 kVA
-------------------

BT < 36 kVA — CU (18 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: BT < 36 kVA CU
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/08/2018 → 31/07/2019
     - 5
     - CARD
     - 4,8
     - 4,8
     - 4,8
     - 4,8
     - 0,0366
     - 0,0366
     - 0,0366
     - 0,0366
     - 14,88
     - 19,8
     - —
     - 0,2704
   * - 2
     - 01/08/2018 → 31/07/2019
     - 5
     - contrat unique
     - 4,8
     - 4,8
     - 4,8
     - 4,8
     - 0,0366
     - 0,0366
     - 0,0366
     - 0,0366
     - 11,88
     - 19,8
     - —
     - 0,2704
   * - 3
     - 01/08/2019 → 31/07/2020
     - 5
     - CARD
     - 5,4
     - 5,4
     - 5,4
     - 5,4
     - 0,0377
     - 0,0377
     - 0,0377
     - 0,0377
     - 15,12
     - 20,4
     - —
     - 0,2704
   * - 4
     - 01/08/2019 → 31/07/2020
     - 5
     - contrat unique
     - 5,4
     - 5,4
     - 5,4
     - 5,4
     - 0,0377
     - 0,0377
     - 0,0377
     - 0,0377
     - 12,72
     - 20,4
     - —
     - 0,2704
   * - 5
     - 01/08/2020 → 31/07/2021
     - 5
     - CARD
     - 6
     - 6
     - 6
     - 6
     - 0,0388
     - 0,0388
     - 0,0388
     - 0,0388
     - 15,24
     - 20,88
     - —
     - 0,2704
   * - 6
     - 01/08/2020 → 31/07/2021
     - 5
     - contrat unique
     - 6
     - 6
     - 6
     - 6
     - 0,0388
     - 0,0388
     - 0,0388
     - 0,0388
     - 13,44
     - 20,88
     - —
     - 0,2704
   * - 7
     - 01/08/2022 → 31/07/2023
     - 6
     - CARD
     - 9
     - 9
     - 9
     - 9
     - 0,0394
     - 0,0394
     - 0,0394
     - 0,0394
     - 15,72
     - 18,6
     - —
     - 0,2193
   * - 8
     - 01/08/2022 → 31/07/2023
     - 6
     - contrat unique
     - 9
     - 9
     - 9
     - 9
     - 0,0394
     - 0,0394
     - 0,0394
     - 0,0394
     - 14,64
     - 18,6
     - —
     - 0,2193
   * - 9
     - 01/08/2023 → 31/10/2024
     - 6
     - CARD
     - 9,96
     - 9,96
     - 9,96
     - 9,96
     - 0,0437
     - 0,0437
     - 0,0437
     - 0,0437
     - 16,56
     - 19,92
     - —
     - 0,2193
   * - 10
     - 01/08/2023 → 31/10/2024
     - 6
     - contrat unique
     - 9,96
     - 9,96
     - 9,96
     - 9,96
     - 0,0437
     - 0,0437
     - 0,0437
     - 0,0437
     - 15,48
     - 19,92
     - —
     - 0,2193
   * - 11
     - 01/11/2024 → 31/01/2025
     - 6
     - CARD
     - 10,44
     - 10,44
     - 10,44
     - 10,44
     - 0,0458
     - 0,0458
     - 0,0458
     - 0,0458
     - 17,4
     - 20,88
     - —
     - 0,2193
   * - 12
     - 01/11/2024 → 31/01/2025
     - 6
     - contrat unique
     - 10,44
     - 10,44
     - 10,44
     - 10,44
     - 0,0458
     - 0,0458
     - 0,0458
     - 0,0458
     - 16,2
     - 20,88
     - —
     - 0,2193
   * - 13
     - 01/02/2025 → 31/07/2025
     - 6
     - CARD
     - 11,28
     - 11,28
     - 11,28
     - 11,28
     - 0,0493
     - 0,0493
     - 0,0493
     - 0,0493
     - 18,24
     - 22,44
     - 11,21
     - 0,2193
   * - 14
     - 01/02/2025 → 31/07/2025
     - 6
     - contrat unique
     - 11,28
     - 11,28
     - 11,28
     - 11,28
     - 0,0493
     - 0,0493
     - 0,0493
     - 0,0493
     - 16,92
     - 22,44
     - 11,21
     - 0,2193
   * - 15
     - 01/08/2025 → 31/07/2026
     - 7
     - CARD
     - 11,07
     - 11,07
     - 11,07
     - 11,07
     - 0,0484
     - 0,0484
     - 0,0484
     - 0,0484
     - 18
     - 22
     - —
     - 0,2193
   * - 16
     - 01/08/2025 → 31/07/2026
     - 7
     - contrat unique
     - 11,07
     - 11,07
     - 11,07
     - 11,07
     - 0,0484
     - 0,0484
     - 0,0484
     - 0,0484
     - 16,8
     - 22
     - —
     - 0,2193
   * - 17
     - 01/08/2026 → 31/07/2029
     - 7
     - CARD
     - 11,41
     - 11,41
     - 11,41
     - 11,41
     - 0,0499
     - 0,0499
     - 0,0499
     - 0,0499
     - 18,39
     - 22,67
     - —
     - 0,15
   * - 18
     - 01/08/2026 → 31/07/2029
     - 7
     - contrat unique
     - 11,41
     - 11,41
     - 11,41
     - 11,41
     - 0,0499
     - 0,0499
     - 0,0499
     - 0,0499
     - 17,12
     - 22,67
     - —
     - 0,15

Sources :

1. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : CG 14,88 (CARD) / 11,88 (contrat unique), tableau 5 p. 68 ; CC 19,80 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 70 ; CU tableaux 27-28 p. 105-106 (4,80 €/kVA/an ; 3,66 c€/kWh), CU4 tableaux 29-30 p. 106 (4,20), MUDT tableaux 31-32 p. 106 (7,20), MU4 tableaux 33-34 p. 106-107 (6,36), LU tableaux 35-36 p. 107 (58,68 ; 1,38). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
2. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : CG 14,88 (CARD) / 11,88 (contrat unique), tableau 5 p. 68 ; CC 19,80 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 70 ; CU tableaux 27-28 p. 105-106 (4,80 €/kVA/an ; 3,66 c€/kWh), CU4 tableaux 29-30 p. 106 (4,20), MUDT tableaux 31-32 p. 106 (7,20), MU4 tableaux 33-34 p. 106-107 (6,36), LU tableaux 35-36 p. 107 (58,68 ; 1,38). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
3. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : CG 15,12 (CARD) / 12,72 (contrat unique), tableau 5 p. 7 ; CC 20,40 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 9 ; CU tableaux 27-28 p. 13 (5,40 €/kVA/an ; 3,77 c€/kWh), CU4 tableaux 29-30 p. 13 (4,80), MUDT tableaux 31-32 p. 14 (7,92), MU4 tableaux 33-34 p. 14 (6,96), LU tableaux 35-36 p. 14-15 (60,60 ; 1,43). Attention : les tableaux 27 à 39 de cette délibération portent encore l'intitulé « Du 01/08/2018 au 31/07/2019 » et les notes 7 à 13 les valeurs non arrondies de 2018 (copie de 2018-148) ; les coefficients imprimés sont bien ceux de 2019 (ex. CU4 : 4,22 × 4,66/4,22 de la trajectoire × 1,0304 → 4,80 ; c CU 3,66 → 3,77). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
4. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : CG 15,12 (CARD) / 12,72 (contrat unique), tableau 5 p. 7 ; CC 20,40 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 9 ; CU tableaux 27-28 p. 13 (5,40 €/kVA/an ; 3,77 c€/kWh), CU4 tableaux 29-30 p. 13 (4,80), MUDT tableaux 31-32 p. 14 (7,92), MU4 tableaux 33-34 p. 14 (6,96), LU tableaux 35-36 p. 14-15 (60,60 ; 1,43). Attention : les tableaux 27 à 39 de cette délibération portent encore l'intitulé « Du 01/08/2018 au 31/07/2019 » et les notes 7 à 13 les valeurs non arrondies de 2018 (copie de 2018-148) ; les coefficients imprimés sont bien ceux de 2019 (ex. CU4 : 4,22 × 4,66/4,22 de la trajectoire × 1,0304 → 4,80 ; c CU 3,66 → 3,77). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
5. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : CG 15,24 (CARD) / 13,44 (contrat unique), tableau 5 p. 16 ; CC 20,88 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 17 ; CU tableaux 27-28 p. 21 (6,00 €/kVA/an, note 8 : non arrondi 6 ; 3,88 c€/kWh), CU4 tableaux 29-30 p. 21 (5,40, note 9 : non arrondi 5,39), MUDT tableaux 31-32 p. 22 (8,52), MU4 tableaux 33-34 p. 22 (7,56), LU tableaux 35-36 p. 22-23 (62,52 ; 1,47). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
6. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : CG 15,24 (CARD) / 13,44 (contrat unique), tableau 5 p. 16 ; CC 20,88 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 17 ; CU tableaux 27-28 p. 21 (6,00 €/kVA/an, note 8 : non arrondi 6 ; 3,88 c€/kWh), CU4 tableaux 29-30 p. 21 (5,40, note 9 : non arrondi 5,39), MUDT tableaux 31-32 p. 22 (8,52), MU4 tableaux 33-34 p. 22 (7,56), LU tableaux 35-36 p. 22-23 (62,52 ; 1,47). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
7. CRE, délibération n° 2022-158 du 9 juin 2022 : CG : hors Rf et Ccard 7,68 (annexe 2 p. 15) + Ccard 8,04 = 15,72 (CARD) ou + Rf 6,96 = 14,64 (contrat unique), p. 7 ; CC 18,60 p. 16 ; CU et CU4 p. 20, MUDT, MU4 et LU p. 21-22 (b arrondis à 12 c€ tels qu'imprimés : 9,00 ; 8,52 ; 11,04 ; 9,96 ; 77,04 €/kVA/an). https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
8. CRE, délibération n° 2022-158 du 9 juin 2022 : CG : hors Rf et Ccard 7,68 (annexe 2 p. 15) + Ccard 8,04 = 15,72 (CARD) ou + Rf 6,96 = 14,64 (contrat unique), p. 7 ; CC 18,60 p. 16 ; CU et CU4 p. 20, MUDT, MU4 et LU p. 21-22 (b arrondis à 12 c€ tels qu'imprimés : 9,00 ; 8,52 ; 11,04 ; 9,96 ; 77,04 €/kVA/an). https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
9. CRE, délibération n° 2023-137 du 31 mai 2023 : CG : hors Rf et Ccard 8,13 (annexe 2 p. 17) + Ccard 8,47 = 16,60 → 16,56 (CARD) ou + Rf 7,29 = 15,42 → 15,48 (contrat unique, demi-pas arrondi au supérieur comme 199,74 → 199,80 en BT > 36 kVA), p. 9, arrondi à 12 c€ calculé ici ; CC 19,92 p. 18 ; CU et CU4 p. 22, MUDT, MU4 et LU p. 23-24 (b arrondis : 9,96 ; 9,00 ; 12,24 ; 10,56 ; 81,24 €/kVA/an). Échéance 31/10/2024 : CRE n° 2024-158 (grille 2024 au 1er novembre 2024). https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
10. CRE, délibération n° 2023-137 du 31 mai 2023 : CG : hors Rf et Ccard 8,13 (annexe 2 p. 17) + Ccard 8,47 = 16,60 → 16,56 (CARD) ou + Rf 7,29 = 15,42 → 15,48 (contrat unique, demi-pas arrondi au supérieur comme 199,74 → 199,80 en BT > 36 kVA), p. 9, arrondi à 12 c€ calculé ici ; CC 19,92 p. 18 ; CU et CU4 p. 22, MUDT, MU4 et LU p. 23-24 (b arrondis : 9,96 ; 9,00 ; 12,24 ; 10,56 ; 81,24 €/kVA/an). Échéance 31/10/2024 : CRE n° 2024-158 (grille 2024 au 1er novembre 2024). https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
11. CRE, délibération n° 2024-122 du 26 juin 2024 : CG incluant Ccard 17,40 / incluant Rf 16,20 p. 21 ; CC 20,88 p. 23 ; CU et CU4 p. 29, MUDT et MU4 p. 30, LU p. 31 (b arrondis : 10,44 ; 9,36 ; 12,72 ; 11,04 ; 84,96 €/kVA/an). En vigueur au 1er novembre 2024 (CRE n° 2024-158). https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
12. CRE, délibération n° 2024-122 du 26 juin 2024 : CG incluant Ccard 17,40 / incluant Rf 16,20 p. 21 ; CC 20,88 p. 23 ; CU et CU4 p. 29, MUDT et MU4 p. 30, LU p. 31 (b arrondis : 10,44 ; 9,36 ; 12,72 ; 11,04 ; 84,96 €/kVA/an). En vigueur au 1er novembre 2024 (CRE n° 2024-158). https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
13. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe « composantes applicables à compter du 1er février 2025 et jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT » : CG p. 6 et 8, CC p. 9, HTA pointe fixe p. 10, pointe mobile p. 11, BT > 36 kVA p. 12-13 (α 12,65 €/h), BT ≤ 36 kVA p. 14-16, CACS p. 17. https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Grille relue et confirmée le 09/12/2026.
14. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe « composantes applicables à compter du 1er février 2025 et jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT » : CG p. 6 et 8, CC p. 9, HTA pointe fixe p. 10, pointe mobile p. 11, BT > 36 kVA p. 12-13 (α 12,65 €/h), BT ≤ 36 kVA p. 14-16, CACS p. 17. https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Grille relue et confirmée le 09/12/2026.
15. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146 (BT ≤ 36 kVA : CARD incluant Ccard 18,00 €/an, contrat unique incluant Rf 16,80 €/an), CC p. 149 (22,00 €/an), soutirage BT ≤ 36 kVA p. 158 (CU4, MU4, LU) et p. 159 (CU et MUDT, options dérogatoires sans compteur communicant). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
16. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146 (BT ≤ 36 kVA : CARD incluant Ccard 18,00 €/an, contrat unique incluant Rf 16,80 €/an), CC p. 149 (22,00 €/an), soutirage BT ≤ 36 kVA p. 158 (CU4, MU4, LU) et p. 159 (CU et MUDT, options dérogatoires sans compteur communicant). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
17. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », § 6 BT ≤ 36 kVA : CG p. 17 (CARD 18,39 €/an, contrat unique 17,12 €/an), CC p. 17 (22,67 €/an), b et c p. 19. https://www.enedis.fr/media/4717/download. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
18. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », § 6 BT ≤ 36 kVA : CG p. 17 (CARD 18,39 €/an, contrat unique 17,12 €/an), CC p. 17 (22,67 €/an), b et c p. 19. https://www.enedis.fr/media/4717/download. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.

BT < 36 kVA — CU4 (18 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: BT < 36 kVA CU4
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/08/2018 → 31/07/2019
     - 5
     - CARD
     - 4,2
     - 4,2
     - 4,2
     - 4,2
     - 0,0734
     - 0,0366
     - 0,0188
     - 0,0135
     - 14,88
     - 19,8
     - —
     - 0,2704
   * - 2
     - 01/08/2018 → 31/07/2019
     - 5
     - contrat unique
     - 4,2
     - 4,2
     - 4,2
     - 4,2
     - 0,0734
     - 0,0366
     - 0,0188
     - 0,0135
     - 11,88
     - 19,8
     - —
     - 0,2704
   * - 3
     - 01/08/2019 → 31/07/2020
     - 5
     - CARD
     - 4,8
     - 4,8
     - 4,8
     - 4,8
     - 0,0757
     - 0,0377
     - 0,0193
     - 0,0139
     - 15,12
     - 20,4
     - —
     - 0,2704
   * - 4
     - 01/08/2019 → 31/07/2020
     - 5
     - contrat unique
     - 4,8
     - 4,8
     - 4,8
     - 4,8
     - 0,0757
     - 0,0377
     - 0,0193
     - 0,0139
     - 12,72
     - 20,4
     - —
     - 0,2704
   * - 5
     - 01/08/2020 → 31/07/2021
     - 5
     - CARD
     - 5,4
     - 5,4
     - 5,4
     - 5,4
     - 0,0778
     - 0,0388
     - 0,0199
     - 0,0143
     - 15,24
     - 20,88
     - —
     - 0,2704
   * - 6
     - 01/08/2020 → 31/07/2021
     - 5
     - contrat unique
     - 5,4
     - 5,4
     - 5,4
     - 5,4
     - 0,0778
     - 0,0388
     - 0,0199
     - 0,0143
     - 13,44
     - 20,88
     - —
     - 0,2704
   * - 7
     - 01/08/2022 → 31/07/2023
     - 6
     - CARD
     - 8,52
     - 8,52
     - 8,52
     - 8,52
     - 0,0632
     - 0,0433
     - 0,0135
     - 0,0084
     - 15,72
     - 18,6
     - —
     - 0,2193
   * - 8
     - 01/08/2022 → 31/07/2023
     - 6
     - contrat unique
     - 8,52
     - 8,52
     - 8,52
     - 8,52
     - 0,0632
     - 0,0433
     - 0,0135
     - 0,0084
     - 14,64
     - 18,6
     - —
     - 0,2193
   * - 9
     - 01/08/2023 → 31/10/2024
     - 6
     - CARD
     - 9
     - 9
     - 9
     - 9
     - 0,0667
     - 0,0456
     - 0,0143
     - 0,0088
     - 16,56
     - 19,92
     - —
     - 0,2193
   * - 10
     - 01/08/2023 → 31/10/2024
     - 6
     - contrat unique
     - 9
     - 9
     - 9
     - 9
     - 0,0667
     - 0,0456
     - 0,0143
     - 0,0088
     - 15,48
     - 19,92
     - —
     - 0,2193
   * - 11
     - 01/11/2024 → 31/01/2025
     - 6
     - CARD
     - 9,36
     - 9,36
     - 9,36
     - 9,36
     - 0,0696
     - 0,0476
     - 0,0148
     - 0,0092
     - 17,4
     - 20,88
     - —
     - 0,2193
   * - 12
     - 01/11/2024 → 31/01/2025
     - 6
     - contrat unique
     - 9,36
     - 9,36
     - 9,36
     - 9,36
     - 0,0696
     - 0,0476
     - 0,0148
     - 0,0092
     - 16,2
     - 20,88
     - —
     - 0,2193
   * - 13
     - 01/02/2025 → 31/07/2025
     - 6
     - CARD
     - 10,08
     - 10,08
     - 10,08
     - 10,08
     - 0,075
     - 0,0513
     - 0,016
     - 0,01
     - 18,24
     - 22,44
     - 11,21
     - 0,2193
   * - 14
     - 01/02/2025 → 31/07/2025
     - 6
     - contrat unique
     - 10,08
     - 10,08
     - 10,08
     - 10,08
     - 0,075
     - 0,0513
     - 0,016
     - 0,01
     - 16,92
     - 22,44
     - 11,21
     - 0,2193
   * - 15
     - 01/08/2025 → 31/07/2026
     - 7
     - CARD
     - 10,11
     - 10,11
     - 10,11
     - 10,11
     - 0,0749
     - 0,0397
     - 0,0166
     - 0,0116
     - 18
     - 22
     - —
     - 0,2193
   * - 16
     - 01/08/2025 → 31/07/2026
     - 7
     - contrat unique
     - 10,11
     - 10,11
     - 10,11
     - 10,11
     - 0,0749
     - 0,0397
     - 0,0166
     - 0,0116
     - 16,8
     - 22
     - —
     - 0,2193
   * - 17
     - 01/08/2026 → 31/07/2029
     - 7
     - CARD
     - 10,42
     - 10,42
     - 10,42
     - 10,42
     - 0,0772
     - 0,0409
     - 0,0171
     - 0,012
     - 18,39
     - 22,67
     - —
     - 0,15
   * - 18
     - 01/08/2026 → 31/07/2029
     - 7
     - contrat unique
     - 10,42
     - 10,42
     - 10,42
     - 10,42
     - 0,0772
     - 0,0409
     - 0,0171
     - 0,012
     - 17,12
     - 22,67
     - —
     - 0,15

Sources :

1. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : CG 14,88 (CARD) / 11,88 (contrat unique), tableau 5 p. 68 ; CC 19,80 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 70 ; CU tableaux 27-28 p. 105-106 (4,80 €/kVA/an ; 3,66 c€/kWh), CU4 tableaux 29-30 p. 106 (4,20), MUDT tableaux 31-32 p. 106 (7,20), MU4 tableaux 33-34 p. 106-107 (6,36), LU tableaux 35-36 p. 107 (58,68 ; 1,38). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
2. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : CG 14,88 (CARD) / 11,88 (contrat unique), tableau 5 p. 68 ; CC 19,80 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 70 ; CU tableaux 27-28 p. 105-106 (4,80 €/kVA/an ; 3,66 c€/kWh), CU4 tableaux 29-30 p. 106 (4,20), MUDT tableaux 31-32 p. 106 (7,20), MU4 tableaux 33-34 p. 106-107 (6,36), LU tableaux 35-36 p. 107 (58,68 ; 1,38). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
3. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : CG 15,12 (CARD) / 12,72 (contrat unique), tableau 5 p. 7 ; CC 20,40 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 9 ; CU tableaux 27-28 p. 13 (5,40 €/kVA/an ; 3,77 c€/kWh), CU4 tableaux 29-30 p. 13 (4,80), MUDT tableaux 31-32 p. 14 (7,92), MU4 tableaux 33-34 p. 14 (6,96), LU tableaux 35-36 p. 14-15 (60,60 ; 1,43). Attention : les tableaux 27 à 39 de cette délibération portent encore l'intitulé « Du 01/08/2018 au 31/07/2019 » et les notes 7 à 13 les valeurs non arrondies de 2018 (copie de 2018-148) ; les coefficients imprimés sont bien ceux de 2019 (ex. CU4 : 4,22 × 4,66/4,22 de la trajectoire × 1,0304 → 4,80 ; c CU 3,66 → 3,77). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
4. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : CG 15,12 (CARD) / 12,72 (contrat unique), tableau 5 p. 7 ; CC 20,40 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 9 ; CU tableaux 27-28 p. 13 (5,40 €/kVA/an ; 3,77 c€/kWh), CU4 tableaux 29-30 p. 13 (4,80), MUDT tableaux 31-32 p. 14 (7,92), MU4 tableaux 33-34 p. 14 (6,96), LU tableaux 35-36 p. 14-15 (60,60 ; 1,43). Attention : les tableaux 27 à 39 de cette délibération portent encore l'intitulé « Du 01/08/2018 au 31/07/2019 » et les notes 7 à 13 les valeurs non arrondies de 2018 (copie de 2018-148) ; les coefficients imprimés sont bien ceux de 2019 (ex. CU4 : 4,22 × 4,66/4,22 de la trajectoire × 1,0304 → 4,80 ; c CU 3,66 → 3,77). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
5. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : CG 15,24 (CARD) / 13,44 (contrat unique), tableau 5 p. 16 ; CC 20,88 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 17 ; CU tableaux 27-28 p. 21 (6,00 €/kVA/an, note 8 : non arrondi 6 ; 3,88 c€/kWh), CU4 tableaux 29-30 p. 21 (5,40, note 9 : non arrondi 5,39), MUDT tableaux 31-32 p. 22 (8,52), MU4 tableaux 33-34 p. 22 (7,56), LU tableaux 35-36 p. 22-23 (62,52 ; 1,47). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
6. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : CG 15,24 (CARD) / 13,44 (contrat unique), tableau 5 p. 16 ; CC 20,88 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 17 ; CU tableaux 27-28 p. 21 (6,00 €/kVA/an, note 8 : non arrondi 6 ; 3,88 c€/kWh), CU4 tableaux 29-30 p. 21 (5,40, note 9 : non arrondi 5,39), MUDT tableaux 31-32 p. 22 (8,52), MU4 tableaux 33-34 p. 22 (7,56), LU tableaux 35-36 p. 22-23 (62,52 ; 1,47). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
7. CRE, délibération n° 2022-158 du 9 juin 2022 : CG : hors Rf et Ccard 7,68 (annexe 2 p. 15) + Ccard 8,04 = 15,72 (CARD) ou + Rf 6,96 = 14,64 (contrat unique), p. 7 ; CC 18,60 p. 16 ; CU et CU4 p. 20, MUDT, MU4 et LU p. 21-22 (b arrondis à 12 c€ tels qu'imprimés : 9,00 ; 8,52 ; 11,04 ; 9,96 ; 77,04 €/kVA/an). https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
8. CRE, délibération n° 2022-158 du 9 juin 2022 : CG : hors Rf et Ccard 7,68 (annexe 2 p. 15) + Ccard 8,04 = 15,72 (CARD) ou + Rf 6,96 = 14,64 (contrat unique), p. 7 ; CC 18,60 p. 16 ; CU et CU4 p. 20, MUDT, MU4 et LU p. 21-22 (b arrondis à 12 c€ tels qu'imprimés : 9,00 ; 8,52 ; 11,04 ; 9,96 ; 77,04 €/kVA/an). https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
9. CRE, délibération n° 2023-137 du 31 mai 2023 : CG : hors Rf et Ccard 8,13 (annexe 2 p. 17) + Ccard 8,47 = 16,60 → 16,56 (CARD) ou + Rf 7,29 = 15,42 → 15,48 (contrat unique, demi-pas arrondi au supérieur comme 199,74 → 199,80 en BT > 36 kVA), p. 9, arrondi à 12 c€ calculé ici ; CC 19,92 p. 18 ; CU et CU4 p. 22, MUDT, MU4 et LU p. 23-24 (b arrondis : 9,96 ; 9,00 ; 12,24 ; 10,56 ; 81,24 €/kVA/an). Échéance 31/10/2024 : CRE n° 2024-158 (grille 2024 au 1er novembre 2024). https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
10. CRE, délibération n° 2023-137 du 31 mai 2023 : CG : hors Rf et Ccard 8,13 (annexe 2 p. 17) + Ccard 8,47 = 16,60 → 16,56 (CARD) ou + Rf 7,29 = 15,42 → 15,48 (contrat unique, demi-pas arrondi au supérieur comme 199,74 → 199,80 en BT > 36 kVA), p. 9, arrondi à 12 c€ calculé ici ; CC 19,92 p. 18 ; CU et CU4 p. 22, MUDT, MU4 et LU p. 23-24 (b arrondis : 9,96 ; 9,00 ; 12,24 ; 10,56 ; 81,24 €/kVA/an). Échéance 31/10/2024 : CRE n° 2024-158 (grille 2024 au 1er novembre 2024). https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
11. CRE, délibération n° 2024-122 du 26 juin 2024 : CG incluant Ccard 17,40 / incluant Rf 16,20 p. 21 ; CC 20,88 p. 23 ; CU et CU4 p. 29, MUDT et MU4 p. 30, LU p. 31 (b arrondis : 10,44 ; 9,36 ; 12,72 ; 11,04 ; 84,96 €/kVA/an). En vigueur au 1er novembre 2024 (CRE n° 2024-158). https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
12. CRE, délibération n° 2024-122 du 26 juin 2024 : CG incluant Ccard 17,40 / incluant Rf 16,20 p. 21 ; CC 20,88 p. 23 ; CU et CU4 p. 29, MUDT et MU4 p. 30, LU p. 31 (b arrondis : 10,44 ; 9,36 ; 12,72 ; 11,04 ; 84,96 €/kVA/an). En vigueur au 1er novembre 2024 (CRE n° 2024-158). https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
13. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe « composantes applicables à compter du 1er février 2025 et jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT » : CG p. 6 et 8, CC p. 9, HTA pointe fixe p. 10, pointe mobile p. 11, BT > 36 kVA p. 12-13 (α 12,65 €/h), BT ≤ 36 kVA p. 14-16, CACS p. 17. https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Grille relue et confirmée le 09/12/2026.
14. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe « composantes applicables à compter du 1er février 2025 et jusqu'à l'entrée en vigueur du TURPE 7 HTA-BT » : CG p. 6 et 8, CC p. 9, HTA pointe fixe p. 10, pointe mobile p. 11, BT > 36 kVA p. 12-13 (α 12,65 €/h), BT ≤ 36 kVA p. 14-16, CACS p. 17. https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Grille relue et confirmée le 09/12/2026.
15. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146 (BT ≤ 36 kVA : CARD incluant Ccard 18,00 €/an, contrat unique incluant Rf 16,80 €/an), CC p. 149 (22,00 €/an), soutirage BT ≤ 36 kVA p. 158 (CU4, MU4, LU) et p. 159 (CU et MUDT, options dérogatoires sans compteur communicant). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
16. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146 (BT ≤ 36 kVA : CARD incluant Ccard 18,00 €/an, contrat unique incluant Rf 16,80 €/an), CC p. 149 (22,00 €/an), soutirage BT ≤ 36 kVA p. 158 (CU4, MU4, LU) et p. 159 (CU et MUDT, options dérogatoires sans compteur communicant). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
17. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », § 6 BT ≤ 36 kVA : CG p. 17 (CARD 18,39 €/an, contrat unique 17,12 €/an), CC p. 17 (22,67 €/an), b et c p. 19. https://www.enedis.fr/media/4717/download. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
18. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », § 6 BT ≤ 36 kVA : CG p. 17 (CARD 18,39 €/an, contrat unique 17,12 €/an), CC p. 17 (22,67 €/an), b et c p. 19. https://www.enedis.fr/media/4717/download. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.

BT < 36 kVA — MU4 (18 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: BT < 36 kVA MU4
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/08/2018 → 31/07/2019
     - 5
     - CARD
     - 6,36
     - 6,36
     - 6,36
     - 6,36
     - 0,0562
     - 0,0324
     - 0,0131
     - 0,0098
     - 14,88
     - 19,8
     - —
     - 0,2704
   * - 2
     - 01/08/2018 → 31/07/2019
     - 5
     - contrat unique
     - 6,36
     - 6,36
     - 6,36
     - 6,36
     - 0,0562
     - 0,0324
     - 0,0131
     - 0,0098
     - 11,88
     - 19,8
     - —
     - 0,2704
   * - 3
     - 01/08/2019 → 31/07/2020
     - 5
     - CARD
     - 6,96
     - 6,96
     - 6,96
     - 6,96
     - 0,0579
     - 0,0334
     - 0,0135
     - 0,0101
     - 15,12
     - 20,4
     - —
     - 0,2704
   * - 4
     - 01/08/2019 → 31/07/2020
     - 5
     - contrat unique
     - 6,96
     - 6,96
     - 6,96
     - 6,96
     - 0,0579
     - 0,0334
     - 0,0135
     - 0,0101
     - 12,72
     - 20,4
     - —
     - 0,2704
   * - 5
     - 01/08/2020 → 31/07/2021
     - 5
     - CARD
     - 7,56
     - 7,56
     - 7,56
     - 7,56
     - 0,0595
     - 0,0343
     - 0,0138
     - 0,0104
     - 15,24
     - 20,88
     - —
     - 0,2704
   * - 6
     - 01/08/2020 → 31/07/2021
     - 5
     - contrat unique
     - 7,56
     - 7,56
     - 7,56
     - 7,56
     - 0,0595
     - 0,0343
     - 0,0138
     - 0,0104
     - 13,44
     - 20,88
     - —
     - 0,2704
   * - 7
     - 01/08/2022 → 31/07/2023
     - 6
     - CARD
     - 9,96
     - 9,96
     - 9,96
     - 9,96
     - 0,058
     - 0,0402
     - 0,0132
     - 0,0083
     - 15,72
     - 18,6
     - —
     - 0,2193
   * - 8
     - 01/08/2022 → 31/07/2023
     - 6
     - contrat unique
     - 9,96
     - 9,96
     - 9,96
     - 9,96
     - 0,058
     - 0,0402
     - 0,0132
     - 0,0083
     - 14,64
     - 18,6
     - —
     - 0,2193
   * - 9
     - 01/08/2023 → 31/10/2024
     - 6
     - CARD
     - 10,56
     - 10,56
     - 10,56
     - 10,56
     - 0,0612
     - 0,0424
     - 0,0139
     - 0,0087
     - 16,56
     - 19,92
     - —
     - 0,2193
   * - 10
     - 01/08/2023 → 31/10/2024
     - 6
     - contrat unique
     - 10,56
     - 10,56
     - 10,56
     - 10,56
     - 0,0612
     - 0,0424
     - 0,0139
     - 0,0087
     - 15,48
     - 19,92
     - —
     - 0,2193
   * - 11
     - 01/11/2024 → 31/01/2025
     - 6
     - CARD
     - 11,04
     - 11,04
     - 11,04
     - 11,04
     - 0,0639
     - 0,0443
     - 0,0146
     - 0,0091
     - 17,4
     - 20,88
     - —
     - 0,2193
   * - 12
     - 01/11/2024 → 31/01/2025
     - 6
     - contrat unique
     - 11,04
     - 11,04
     - 11,04
     - 11,04
     - 0,0639
     - 0,0443
     - 0,0146
     - 0,0091
     - 16,2
     - 20,88
     - —
     - 0,2193
   * - 13
     - 01/02/2025 → 31/07/2025
     - 6
     - CARD
     - 11,88
     - 11,88
     - 11,88
     - 11,88
     - 0,0689
     - 0,0477
     - 0,0157
     - 0,0098
     - 18,24
     - 22,44
     - —
     - 0,2193
   * - 14
     - 01/02/2025 → 31/07/2025
     - 6
     - contrat unique
     - 11,88
     - 11,88
     - 11,88
     - 11,88
     - 0,0689
     - 0,0477
     - 0,0157
     - 0,0098
     - 16,92
     - 22,44
     - —
     - 0,2193
   * - 15
     - 01/08/2025 → 31/07/2026
     - 7
     - CARD
     - 12,12
     - 12,12
     - 12,12
     - 12,12
     - 0,07
     - 0,0373
     - 0,0161
     - 0,0111
     - 18
     - 22
     - —
     - 0,2193
   * - 16
     - 01/08/2025 → 31/07/2026
     - 7
     - contrat unique
     - 12,12
     - 12,12
     - 12,12
     - 12,12
     - 0,07
     - 0,0373
     - 0,0161
     - 0,0111
     - 16,8
     - 22
     - —
     - 0,2193
   * - 17
     - 01/08/2026 → 31/07/2029
     - 7
     - CARD
     - 12,49
     - 12,49
     - 12,49
     - 12,49
     - 0,0721
     - 0,0384
     - 0,0166
     - 0,0114
     - 18,39
     - 22,67
     - —
     - 0,15
   * - 18
     - 01/08/2026 → 31/07/2029
     - 7
     - contrat unique
     - 12,49
     - 12,49
     - 12,49
     - 12,49
     - 0,0721
     - 0,0384
     - 0,0166
     - 0,0114
     - 17,12
     - 22,67
     - —
     - 0,15

Sources :

1. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : CG 14,88 (CARD) / 11,88 (contrat unique), tableau 5 p. 68 ; CC 19,80 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 70 ; CU tableaux 27-28 p. 105-106 (4,80 €/kVA/an ; 3,66 c€/kWh), CU4 tableaux 29-30 p. 106 (4,20), MUDT tableaux 31-32 p. 106 (7,20), MU4 tableaux 33-34 p. 106-107 (6,36), LU tableaux 35-36 p. 107 (58,68 ; 1,38). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
2. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : CG 14,88 (CARD) / 11,88 (contrat unique), tableau 5 p. 68 ; CC 19,80 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 70 ; CU tableaux 27-28 p. 105-106 (4,80 €/kVA/an ; 3,66 c€/kWh), CU4 tableaux 29-30 p. 106 (4,20), MUDT tableaux 31-32 p. 106 (7,20), MU4 tableaux 33-34 p. 106-107 (6,36), LU tableaux 35-36 p. 107 (58,68 ; 1,38). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
3. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : CG 15,12 (CARD) / 12,72 (contrat unique), tableau 5 p. 7 ; CC 20,40 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 9 ; CU tableaux 27-28 p. 13 (5,40 €/kVA/an ; 3,77 c€/kWh), CU4 tableaux 29-30 p. 13 (4,80), MUDT tableaux 31-32 p. 14 (7,92), MU4 tableaux 33-34 p. 14 (6,96), LU tableaux 35-36 p. 14-15 (60,60 ; 1,43). Attention : les tableaux 27 à 39 de cette délibération portent encore l'intitulé « Du 01/08/2018 au 31/07/2019 » et les notes 7 à 13 les valeurs non arrondies de 2018 (copie de 2018-148) ; les coefficients imprimés sont bien ceux de 2019 (ex. CU4 : 4,22 × 4,66/4,22 de la trajectoire × 1,0304 → 4,80 ; c CU 3,66 → 3,77). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
4. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : CG 15,12 (CARD) / 12,72 (contrat unique), tableau 5 p. 7 ; CC 20,40 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 9 ; CU tableaux 27-28 p. 13 (5,40 €/kVA/an ; 3,77 c€/kWh), CU4 tableaux 29-30 p. 13 (4,80), MUDT tableaux 31-32 p. 14 (7,92), MU4 tableaux 33-34 p. 14 (6,96), LU tableaux 35-36 p. 14-15 (60,60 ; 1,43). Attention : les tableaux 27 à 39 de cette délibération portent encore l'intitulé « Du 01/08/2018 au 31/07/2019 » et les notes 7 à 13 les valeurs non arrondies de 2018 (copie de 2018-148) ; les coefficients imprimés sont bien ceux de 2019 (ex. CU4 : 4,22 × 4,66/4,22 de la trajectoire × 1,0304 → 4,80 ; c CU 3,66 → 3,77). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
5. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : CG 15,24 (CARD) / 13,44 (contrat unique), tableau 5 p. 16 ; CC 20,88 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 17 ; CU tableaux 27-28 p. 21 (6,00 €/kVA/an, note 8 : non arrondi 6 ; 3,88 c€/kWh), CU4 tableaux 29-30 p. 21 (5,40, note 9 : non arrondi 5,39), MUDT tableaux 31-32 p. 22 (8,52), MU4 tableaux 33-34 p. 22 (7,56), LU tableaux 35-36 p. 22-23 (62,52 ; 1,47). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
6. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : CG 15,24 (CARD) / 13,44 (contrat unique), tableau 5 p. 16 ; CC 20,88 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 17 ; CU tableaux 27-28 p. 21 (6,00 €/kVA/an, note 8 : non arrondi 6 ; 3,88 c€/kWh), CU4 tableaux 29-30 p. 21 (5,40, note 9 : non arrondi 5,39), MUDT tableaux 31-32 p. 22 (8,52), MU4 tableaux 33-34 p. 22 (7,56), LU tableaux 35-36 p. 22-23 (62,52 ; 1,47). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
7. CRE, délibération n° 2022-158 du 9 juin 2022 : CG : hors Rf et Ccard 7,68 (annexe 2 p. 15) + Ccard 8,04 = 15,72 (CARD) ou + Rf 6,96 = 14,64 (contrat unique), p. 7 ; CC 18,60 p. 16 ; CU et CU4 p. 20, MUDT, MU4 et LU p. 21-22 (b arrondis à 12 c€ tels qu'imprimés : 9,00 ; 8,52 ; 11,04 ; 9,96 ; 77,04 €/kVA/an). https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
8. CRE, délibération n° 2022-158 du 9 juin 2022 : CG : hors Rf et Ccard 7,68 (annexe 2 p. 15) + Ccard 8,04 = 15,72 (CARD) ou + Rf 6,96 = 14,64 (contrat unique), p. 7 ; CC 18,60 p. 16 ; CU et CU4 p. 20, MUDT, MU4 et LU p. 21-22 (b arrondis à 12 c€ tels qu'imprimés : 9,00 ; 8,52 ; 11,04 ; 9,96 ; 77,04 €/kVA/an). https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
9. CRE, délibération n° 2023-137 du 31 mai 2023 : CG : hors Rf et Ccard 8,13 (annexe 2 p. 17) + Ccard 8,47 = 16,60 → 16,56 (CARD) ou + Rf 7,29 = 15,42 → 15,48 (contrat unique, demi-pas arrondi au supérieur comme 199,74 → 199,80 en BT > 36 kVA), p. 9, arrondi à 12 c€ calculé ici ; CC 19,92 p. 18 ; CU et CU4 p. 22, MUDT, MU4 et LU p. 23-24 (b arrondis : 9,96 ; 9,00 ; 12,24 ; 10,56 ; 81,24 €/kVA/an). Échéance 31/10/2024 : CRE n° 2024-158 (grille 2024 au 1er novembre 2024). https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
10. CRE, délibération n° 2023-137 du 31 mai 2023 : CG : hors Rf et Ccard 8,13 (annexe 2 p. 17) + Ccard 8,47 = 16,60 → 16,56 (CARD) ou + Rf 7,29 = 15,42 → 15,48 (contrat unique, demi-pas arrondi au supérieur comme 199,74 → 199,80 en BT > 36 kVA), p. 9, arrondi à 12 c€ calculé ici ; CC 19,92 p. 18 ; CU et CU4 p. 22, MUDT, MU4 et LU p. 23-24 (b arrondis : 9,96 ; 9,00 ; 12,24 ; 10,56 ; 81,24 €/kVA/an). Échéance 31/10/2024 : CRE n° 2024-158 (grille 2024 au 1er novembre 2024). https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
11. CRE, délibération n° 2024-122 du 26 juin 2024 : CG incluant Ccard 17,40 / incluant Rf 16,20 p. 21 ; CC 20,88 p. 23 ; CU et CU4 p. 29, MUDT et MU4 p. 30, LU p. 31 (b arrondis : 10,44 ; 9,36 ; 12,72 ; 11,04 ; 84,96 €/kVA/an). En vigueur au 1er novembre 2024 (CRE n° 2024-158). https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
12. CRE, délibération n° 2024-122 du 26 juin 2024 : CG incluant Ccard 17,40 / incluant Rf 16,20 p. 21 ; CC 20,88 p. 23 ; CU et CU4 p. 29, MUDT et MU4 p. 30, LU p. 31 (b arrondis : 10,44 ; 9,36 ; 12,72 ; 11,04 ; 84,96 €/kVA/an). En vigueur au 1er novembre 2024 (CRE n° 2024-158). https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
13. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe : CG p. 6 (CARD 18,24 ; contrat unique 16,92 €/an), CC p. 9 (22,44 €/an), MUDT et MU4 p. 15, LU p. 16 (b arrondis à 12 c€ tels qu'imprimés : 13,80 ; 11,88 ; 91,44 €/kVA/an). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
14. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe : CG p. 6 (CARD 18,24 ; contrat unique 16,92 €/an), CC p. 9 (22,44 €/an), MUDT et MU4 p. 15, LU p. 16 (b arrondis à 12 c€ tels qu'imprimés : 13,80 ; 11,88 ; 91,44 €/kVA/an). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
15. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146 (BT ≤ 36 kVA : CARD incluant Ccard 18,00 €/an, contrat unique incluant Rf 16,80 €/an), CC p. 149 (22,00 €/an), soutirage BT ≤ 36 kVA p. 158 (CU4, MU4, LU) et p. 159 (CU et MUDT, options dérogatoires sans compteur communicant). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
16. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146 (BT ≤ 36 kVA : CARD incluant Ccard 18,00 €/an, contrat unique incluant Rf 16,80 €/an), CC p. 149 (22,00 €/an), soutirage BT ≤ 36 kVA p. 158 (CU4, MU4, LU) et p. 159 (CU et MUDT, options dérogatoires sans compteur communicant). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
17. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », § 6 BT ≤ 36 kVA : CG p. 17 (CARD 18,39 €/an, contrat unique 17,12 €/an), CC p. 17 (22,67 €/an), b et c p. 19. https://www.enedis.fr/media/4717/download. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
18. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », § 6 BT ≤ 36 kVA : CG p. 17 (CARD 18,39 €/an, contrat unique 17,12 €/an), CC p. 17 (22,67 €/an), b et c p. 19. https://www.enedis.fr/media/4717/download. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.

BT < 36 kVA — MUDT (18 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: BT < 36 kVA MUDT
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/08/2018 → 31/07/2019
     - 5
     - CARD
     - 7,2
     - 7,2
     - 7,2
     - 7,2
     - 0,0388
     - 0,0238
     - 0,0388
     - 0,0238
     - 14,88
     - 19,8
     - —
     - 0,2704
   * - 2
     - 01/08/2018 → 31/07/2019
     - 5
     - contrat unique
     - 7,2
     - 7,2
     - 7,2
     - 7,2
     - 0,0388
     - 0,0238
     - 0,0388
     - 0,0238
     - 11,88
     - 19,8
     - —
     - 0,2704
   * - 3
     - 01/08/2019 → 31/07/2020
     - 5
     - CARD
     - 7,92
     - 7,92
     - 7,92
     - 7,92
     - 0,04
     - 0,0245
     - 0,04
     - 0,0245
     - 15,12
     - 20,4
     - —
     - 0,2704
   * - 4
     - 01/08/2019 → 31/07/2020
     - 5
     - contrat unique
     - 7,92
     - 7,92
     - 7,92
     - 7,92
     - 0,04
     - 0,0245
     - 0,04
     - 0,0245
     - 12,72
     - 20,4
     - —
     - 0,2704
   * - 5
     - 01/08/2020 → 31/07/2021
     - 5
     - CARD
     - 8,52
     - 8,52
     - 8,52
     - 8,52
     - 0,0411
     - 0,0251
     - 0,0411
     - 0,0251
     - 15,24
     - 20,88
     - —
     - 0,2704
   * - 6
     - 01/08/2020 → 31/07/2021
     - 5
     - contrat unique
     - 8,52
     - 8,52
     - 8,52
     - 8,52
     - 0,0411
     - 0,0251
     - 0,0411
     - 0,0251
     - 13,44
     - 20,88
     - —
     - 0,2704
   * - 7
     - 01/08/2022 → 31/07/2023
     - 6
     - CARD
     - 11,04
     - 11,04
     - 11,04
     - 11,04
     - 0,0402
     - 0,0284
     - 0,0402
     - 0,0284
     - 15,72
     - 18,6
     - —
     - 0,2193
   * - 8
     - 01/08/2022 → 31/07/2023
     - 6
     - contrat unique
     - 11,04
     - 11,04
     - 11,04
     - 11,04
     - 0,0402
     - 0,0284
     - 0,0402
     - 0,0284
     - 14,64
     - 18,6
     - —
     - 0,2193
   * - 9
     - 01/08/2023 → 31/10/2024
     - 6
     - CARD
     - 12,24
     - 12,24
     - 12,24
     - 12,24
     - 0,0447
     - 0,0316
     - 0,0447
     - 0,0316
     - 16,56
     - 19,92
     - —
     - 0,2193
   * - 10
     - 01/08/2023 → 31/10/2024
     - 6
     - contrat unique
     - 12,24
     - 12,24
     - 12,24
     - 12,24
     - 0,0447
     - 0,0316
     - 0,0447
     - 0,0316
     - 15,48
     - 19,92
     - —
     - 0,2193
   * - 11
     - 01/11/2024 → 31/01/2025
     - 6
     - CARD
     - 12,72
     - 12,72
     - 12,72
     - 12,72
     - 0,0468
     - 0,0331
     - 0,0468
     - 0,0331
     - 17,4
     - 20,88
     - —
     - 0,2193
   * - 12
     - 01/11/2024 → 31/01/2025
     - 6
     - contrat unique
     - 12,72
     - 12,72
     - 12,72
     - 12,72
     - 0,0468
     - 0,0331
     - 0,0468
     - 0,0331
     - 16,2
     - 20,88
     - —
     - 0,2193
   * - 13
     - 01/02/2025 → 31/07/2025
     - 6
     - CARD
     - 13,8
     - 13,8
     - 13,8
     - 13,8
     - 0,0504
     - 0,0357
     - 0,0504
     - 0,0357
     - 18,24
     - 22,44
     - —
     - 0,2193
   * - 14
     - 01/02/2025 → 31/07/2025
     - 6
     - contrat unique
     - 13,8
     - 13,8
     - 13,8
     - 13,8
     - 0,0504
     - 0,0357
     - 0,0504
     - 0,0357
     - 16,92
     - 22,44
     - —
     - 0,2193
   * - 15
     - 01/08/2025 → 31/07/2026
     - 7
     - CARD
     - 13,49
     - 13,49
     - 13,49
     - 13,49
     - 0,0494
     - 0,035
     - 0,0494
     - 0,035
     - 18
     - 22
     - —
     - 0,2193
   * - 16
     - 01/08/2025 → 31/07/2026
     - 7
     - contrat unique
     - 13,49
     - 13,49
     - 13,49
     - 13,49
     - 0,0494
     - 0,035
     - 0,0494
     - 0,035
     - 16,8
     - 22
     - —
     - 0,2193
   * - 17
     - 01/08/2026 → 31/07/2029
     - 7
     - CARD
     - 13,9
     - 13,9
     - 13,9
     - 13,9
     - 0,0509
     - 0,0361
     - 0,0509
     - 0,0361
     - 18,39
     - 22,67
     - —
     - 0,15
   * - 18
     - 01/08/2026 → 31/07/2029
     - 7
     - contrat unique
     - 13,9
     - 13,9
     - 13,9
     - 13,9
     - 0,0509
     - 0,0361
     - 0,0509
     - 0,0361
     - 17,12
     - 22,67
     - —
     - 0,15

Sources :

1. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : CG 14,88 (CARD) / 11,88 (contrat unique), tableau 5 p. 68 ; CC 19,80 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 70 ; CU tableaux 27-28 p. 105-106 (4,80 €/kVA/an ; 3,66 c€/kWh), CU4 tableaux 29-30 p. 106 (4,20), MUDT tableaux 31-32 p. 106 (7,20), MU4 tableaux 33-34 p. 106-107 (6,36), LU tableaux 35-36 p. 107 (58,68 ; 1,38). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
2. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : CG 14,88 (CARD) / 11,88 (contrat unique), tableau 5 p. 68 ; CC 19,80 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 70 ; CU tableaux 27-28 p. 105-106 (4,80 €/kVA/an ; 3,66 c€/kWh), CU4 tableaux 29-30 p. 106 (4,20), MUDT tableaux 31-32 p. 106 (7,20), MU4 tableaux 33-34 p. 106-107 (6,36), LU tableaux 35-36 p. 107 (58,68 ; 1,38). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
3. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : CG 15,12 (CARD) / 12,72 (contrat unique), tableau 5 p. 7 ; CC 20,40 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 9 ; CU tableaux 27-28 p. 13 (5,40 €/kVA/an ; 3,77 c€/kWh), CU4 tableaux 29-30 p. 13 (4,80), MUDT tableaux 31-32 p. 14 (7,92), MU4 tableaux 33-34 p. 14 (6,96), LU tableaux 35-36 p. 14-15 (60,60 ; 1,43). Attention : les tableaux 27 à 39 de cette délibération portent encore l'intitulé « Du 01/08/2018 au 31/07/2019 » et les notes 7 à 13 les valeurs non arrondies de 2018 (copie de 2018-148) ; les coefficients imprimés sont bien ceux de 2019 (ex. CU4 : 4,22 × 4,66/4,22 de la trajectoire × 1,0304 → 4,80 ; c CU 3,66 → 3,77). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
4. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : CG 15,12 (CARD) / 12,72 (contrat unique), tableau 5 p. 7 ; CC 20,40 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 9 ; CU tableaux 27-28 p. 13 (5,40 €/kVA/an ; 3,77 c€/kWh), CU4 tableaux 29-30 p. 13 (4,80), MUDT tableaux 31-32 p. 14 (7,92), MU4 tableaux 33-34 p. 14 (6,96), LU tableaux 35-36 p. 14-15 (60,60 ; 1,43). Attention : les tableaux 27 à 39 de cette délibération portent encore l'intitulé « Du 01/08/2018 au 31/07/2019 » et les notes 7 à 13 les valeurs non arrondies de 2018 (copie de 2018-148) ; les coefficients imprimés sont bien ceux de 2019 (ex. CU4 : 4,22 × 4,66/4,22 de la trajectoire × 1,0304 → 4,80 ; c CU 3,66 → 3,77). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
5. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : CG 15,24 (CARD) / 13,44 (contrat unique), tableau 5 p. 16 ; CC 20,88 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 17 ; CU tableaux 27-28 p. 21 (6,00 €/kVA/an, note 8 : non arrondi 6 ; 3,88 c€/kWh), CU4 tableaux 29-30 p. 21 (5,40, note 9 : non arrondi 5,39), MUDT tableaux 31-32 p. 22 (8,52), MU4 tableaux 33-34 p. 22 (7,56), LU tableaux 35-36 p. 22-23 (62,52 ; 1,47). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
6. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : CG 15,24 (CARD) / 13,44 (contrat unique), tableau 5 p. 16 ; CC 20,88 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 17 ; CU tableaux 27-28 p. 21 (6,00 €/kVA/an, note 8 : non arrondi 6 ; 3,88 c€/kWh), CU4 tableaux 29-30 p. 21 (5,40, note 9 : non arrondi 5,39), MUDT tableaux 31-32 p. 22 (8,52), MU4 tableaux 33-34 p. 22 (7,56), LU tableaux 35-36 p. 22-23 (62,52 ; 1,47). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
7. CRE, délibération n° 2022-158 du 9 juin 2022 : CG : hors Rf et Ccard 7,68 (annexe 2 p. 15) + Ccard 8,04 = 15,72 (CARD) ou + Rf 6,96 = 14,64 (contrat unique), p. 7 ; CC 18,60 p. 16 ; CU et CU4 p. 20, MUDT, MU4 et LU p. 21-22 (b arrondis à 12 c€ tels qu'imprimés : 9,00 ; 8,52 ; 11,04 ; 9,96 ; 77,04 €/kVA/an). https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
8. CRE, délibération n° 2022-158 du 9 juin 2022 : CG : hors Rf et Ccard 7,68 (annexe 2 p. 15) + Ccard 8,04 = 15,72 (CARD) ou + Rf 6,96 = 14,64 (contrat unique), p. 7 ; CC 18,60 p. 16 ; CU et CU4 p. 20, MUDT, MU4 et LU p. 21-22 (b arrondis à 12 c€ tels qu'imprimés : 9,00 ; 8,52 ; 11,04 ; 9,96 ; 77,04 €/kVA/an). https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
9. CRE, délibération n° 2023-137 du 31 mai 2023 : CG : hors Rf et Ccard 8,13 (annexe 2 p. 17) + Ccard 8,47 = 16,60 → 16,56 (CARD) ou + Rf 7,29 = 15,42 → 15,48 (contrat unique, demi-pas arrondi au supérieur comme 199,74 → 199,80 en BT > 36 kVA), p. 9, arrondi à 12 c€ calculé ici ; CC 19,92 p. 18 ; CU et CU4 p. 22, MUDT, MU4 et LU p. 23-24 (b arrondis : 9,96 ; 9,00 ; 12,24 ; 10,56 ; 81,24 €/kVA/an). Échéance 31/10/2024 : CRE n° 2024-158 (grille 2024 au 1er novembre 2024). https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
10. CRE, délibération n° 2023-137 du 31 mai 2023 : CG : hors Rf et Ccard 8,13 (annexe 2 p. 17) + Ccard 8,47 = 16,60 → 16,56 (CARD) ou + Rf 7,29 = 15,42 → 15,48 (contrat unique, demi-pas arrondi au supérieur comme 199,74 → 199,80 en BT > 36 kVA), p. 9, arrondi à 12 c€ calculé ici ; CC 19,92 p. 18 ; CU et CU4 p. 22, MUDT, MU4 et LU p. 23-24 (b arrondis : 9,96 ; 9,00 ; 12,24 ; 10,56 ; 81,24 €/kVA/an). Échéance 31/10/2024 : CRE n° 2024-158 (grille 2024 au 1er novembre 2024). https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
11. CRE, délibération n° 2024-122 du 26 juin 2024 : CG incluant Ccard 17,40 / incluant Rf 16,20 p. 21 ; CC 20,88 p. 23 ; CU et CU4 p. 29, MUDT et MU4 p. 30, LU p. 31 (b arrondis : 10,44 ; 9,36 ; 12,72 ; 11,04 ; 84,96 €/kVA/an). En vigueur au 1er novembre 2024 (CRE n° 2024-158). https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
12. CRE, délibération n° 2024-122 du 26 juin 2024 : CG incluant Ccard 17,40 / incluant Rf 16,20 p. 21 ; CC 20,88 p. 23 ; CU et CU4 p. 29, MUDT et MU4 p. 30, LU p. 31 (b arrondis : 10,44 ; 9,36 ; 12,72 ; 11,04 ; 84,96 €/kVA/an). En vigueur au 1er novembre 2024 (CRE n° 2024-158). https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
13. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe : CG p. 6 (CARD 18,24 ; contrat unique 16,92 €/an), CC p. 9 (22,44 €/an), MUDT et MU4 p. 15, LU p. 16 (b arrondis à 12 c€ tels qu'imprimés : 13,80 ; 11,88 ; 91,44 €/kVA/an). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
14. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe : CG p. 6 (CARD 18,24 ; contrat unique 16,92 €/an), CC p. 9 (22,44 €/an), MUDT et MU4 p. 15, LU p. 16 (b arrondis à 12 c€ tels qu'imprimés : 13,80 ; 11,88 ; 91,44 €/kVA/an). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
15. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146 (BT ≤ 36 kVA : CARD incluant Ccard 18,00 €/an, contrat unique incluant Rf 16,80 €/an), CC p. 149 (22,00 €/an), soutirage BT ≤ 36 kVA p. 158 (CU4, MU4, LU) et p. 159 (CU et MUDT, options dérogatoires sans compteur communicant). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
16. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146 (BT ≤ 36 kVA : CARD incluant Ccard 18,00 €/an, contrat unique incluant Rf 16,80 €/an), CC p. 149 (22,00 €/an), soutirage BT ≤ 36 kVA p. 158 (CU4, MU4, LU) et p. 159 (CU et MUDT, options dérogatoires sans compteur communicant). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
17. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », § 6 BT ≤ 36 kVA : CG p. 17 (CARD 18,39 €/an, contrat unique 17,12 €/an), CC p. 17 (22,67 €/an), b et c p. 19. https://www.enedis.fr/media/4717/download. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
18. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », § 6 BT ≤ 36 kVA : CG p. 17 (CARD 18,39 €/an, contrat unique 17,12 €/an), CC p. 17 (22,67 €/an), b et c p. 19. https://www.enedis.fr/media/4717/download. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.

BT < 36 kVA — LU (18 grilles)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: BT < 36 kVA LU
   :header-rows: 1
   :class: tableau-grilles

   * - N°
     - Validité
     - TURPE
     - Cadre
     - b HPH
     - b HCH
     - b HPB
     - b HCB
     - c HPH
     - c HCH
     - c HPB
     - c HCB
     - CG €/an
     - CC €/an
     - CMDPS
     - CTA
   * - 1
     - 01/08/2018 → 31/07/2019
     - 5
     - CARD
     - 58,68
     - 58,68
     - 58,68
     - 58,68
     - 0,0138
     - 0,0138
     - 0,0138
     - 0,0138
     - 14,88
     - 19,8
     - —
     - 0,2704
   * - 2
     - 01/08/2018 → 31/07/2019
     - 5
     - contrat unique
     - 58,68
     - 58,68
     - 58,68
     - 58,68
     - 0,0138
     - 0,0138
     - 0,0138
     - 0,0138
     - 11,88
     - 19,8
     - —
     - 0,2704
   * - 3
     - 01/08/2019 → 31/07/2020
     - 5
     - CARD
     - 60,6
     - 60,6
     - 60,6
     - 60,6
     - 0,0143
     - 0,0143
     - 0,0143
     - 0,0143
     - 15,12
     - 20,4
     - —
     - 0,2704
   * - 4
     - 01/08/2019 → 31/07/2020
     - 5
     - contrat unique
     - 60,6
     - 60,6
     - 60,6
     - 60,6
     - 0,0143
     - 0,0143
     - 0,0143
     - 0,0143
     - 12,72
     - 20,4
     - —
     - 0,2704
   * - 5
     - 01/08/2020 → 31/07/2021
     - 5
     - CARD
     - 62,52
     - 62,52
     - 62,52
     - 62,52
     - 0,0147
     - 0,0147
     - 0,0147
     - 0,0147
     - 15,24
     - 20,88
     - —
     - 0,2704
   * - 6
     - 01/08/2020 → 31/07/2021
     - 5
     - contrat unique
     - 62,52
     - 62,52
     - 62,52
     - 62,52
     - 0,0147
     - 0,0147
     - 0,0147
     - 0,0147
     - 13,44
     - 20,88
     - —
     - 0,2704
   * - 7
     - 01/08/2022 → 31/07/2023
     - 6
     - CARD
     - 77,04
     - 77,04
     - 77,04
     - 77,04
     - 0,0104
     - 0,0104
     - 0,0104
     - 0,0104
     - 15,72
     - 18,6
     - —
     - 0,2193
   * - 8
     - 01/08/2022 → 31/07/2023
     - 6
     - contrat unique
     - 77,04
     - 77,04
     - 77,04
     - 77,04
     - 0,0104
     - 0,0104
     - 0,0104
     - 0,0104
     - 14,64
     - 18,6
     - —
     - 0,2193
   * - 9
     - 01/08/2023 → 31/10/2024
     - 6
     - CARD
     - 81,24
     - 81,24
     - 81,24
     - 81,24
     - 0,011
     - 0,011
     - 0,011
     - 0,011
     - 16,56
     - 19,92
     - —
     - 0,2193
   * - 10
     - 01/08/2023 → 31/10/2024
     - 6
     - contrat unique
     - 81,24
     - 81,24
     - 81,24
     - 81,24
     - 0,011
     - 0,011
     - 0,011
     - 0,011
     - 15,48
     - 19,92
     - —
     - 0,2193
   * - 11
     - 01/11/2024 → 31/01/2025
     - 6
     - CARD
     - 84,96
     - 84,96
     - 84,96
     - 84,96
     - 0,0115
     - 0,0115
     - 0,0115
     - 0,0115
     - 17,4
     - 20,88
     - —
     - 0,2193
   * - 12
     - 01/11/2024 → 31/01/2025
     - 6
     - contrat unique
     - 84,96
     - 84,96
     - 84,96
     - 84,96
     - 0,0115
     - 0,0115
     - 0,0115
     - 0,0115
     - 16,2
     - 20,88
     - —
     - 0,2193
   * - 13
     - 01/02/2025 → 31/07/2025
     - 6
     - CARD
     - 91,44
     - 91,44
     - 91,44
     - 91,44
     - 0,0124
     - 0,0124
     - 0,0124
     - 0,0124
     - 18,24
     - 22,44
     - —
     - 0,2193
   * - 14
     - 01/02/2025 → 31/07/2025
     - 6
     - contrat unique
     - 91,44
     - 91,44
     - 91,44
     - 91,44
     - 0,0124
     - 0,0124
     - 0,0124
     - 0,0124
     - 16,92
     - 22,44
     - —
     - 0,2193
   * - 15
     - 01/08/2025 → 31/07/2026
     - 7
     - CARD
     - 93,13
     - 93,13
     - 93,13
     - 93,13
     - 0,0125
     - 0,0125
     - 0,0125
     - 0,0125
     - 18
     - 22
     - —
     - 0,2193
   * - 16
     - 01/08/2025 → 31/07/2026
     - 7
     - contrat unique
     - 93,13
     - 93,13
     - 93,13
     - 93,13
     - 0,0125
     - 0,0125
     - 0,0125
     - 0,0125
     - 16,8
     - 22
     - —
     - 0,2193
   * - 17
     - 01/08/2026 → 31/07/2029
     - 7
     - CARD
     - 95,96
     - 95,96
     - 95,96
     - 95,96
     - 0,0129
     - 0,0129
     - 0,0129
     - 0,0129
     - 18,39
     - 22,67
     - —
     - 0,15
   * - 18
     - 01/08/2026 → 31/07/2029
     - 7
     - contrat unique
     - 95,96
     - 95,96
     - 95,96
     - 95,96
     - 0,0129
     - 0,0129
     - 0,0129
     - 0,0129
     - 17,12
     - 22,67
     - —
     - 0,15

Sources :

1. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : CG 14,88 (CARD) / 11,88 (contrat unique), tableau 5 p. 68 ; CC 19,80 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 70 ; CU tableaux 27-28 p. 105-106 (4,80 €/kVA/an ; 3,66 c€/kWh), CU4 tableaux 29-30 p. 106 (4,20), MUDT tableaux 31-32 p. 106 (7,20), MU4 tableaux 33-34 p. 106-107 (6,36), LU tableaux 35-36 p. 107 (58,68 ; 1,38). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
2. CRE, délibération n° 2018-148 du 28 juin 2018 (TURPE 5 bis HTA-BT, en vigueur au 1er août 2018) : CG 14,88 (CARD) / 11,88 (contrat unique), tableau 5 p. 68 ; CC 19,80 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 70 ; CU tableaux 27-28 p. 105-106 (4,80 €/kVA/an ; 3,66 c€/kWh), CU4 tableaux 29-30 p. 106 (4,20), MUDT tableaux 31-32 p. 106 (7,20), MU4 tableaux 33-34 p. 106-107 (6,36), LU tableaux 35-36 p. 107 (58,68 ; 1,38). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
3. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : CG 15,12 (CARD) / 12,72 (contrat unique), tableau 5 p. 7 ; CC 20,40 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 9 ; CU tableaux 27-28 p. 13 (5,40 €/kVA/an ; 3,77 c€/kWh), CU4 tableaux 29-30 p. 13 (4,80), MUDT tableaux 31-32 p. 14 (7,92), MU4 tableaux 33-34 p. 14 (6,96), LU tableaux 35-36 p. 14-15 (60,60 ; 1,43). Attention : les tableaux 27 à 39 de cette délibération portent encore l'intitulé « Du 01/08/2018 au 31/07/2019 » et les notes 7 à 13 les valeurs non arrondies de 2018 (copie de 2018-148) ; les coefficients imprimés sont bien ceux de 2019 (ex. CU4 : 4,22 × 4,66/4,22 de la trajectoire × 1,0304 → 4,80 ; c CU 3,66 → 3,77). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
4. CRE, délibération n° 2019-138 du 25 juin 2019 (évolution de la grille HTA-BT au 1er août 2019) : CG 15,12 (CARD) / 12,72 (contrat unique), tableau 5 p. 7 ; CC 20,40 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 9 ; CU tableaux 27-28 p. 13 (5,40 €/kVA/an ; 3,77 c€/kWh), CU4 tableaux 29-30 p. 13 (4,80), MUDT tableaux 31-32 p. 14 (7,92), MU4 tableaux 33-34 p. 14 (6,96), LU tableaux 35-36 p. 14-15 (60,60 ; 1,43). Attention : les tableaux 27 à 39 de cette délibération portent encore l'intitulé « Du 01/08/2018 au 31/07/2019 » et les notes 7 à 13 les valeurs non arrondies de 2018 (copie de 2018-148) ; les coefficients imprimés sont bien ceux de 2019 (ex. CU4 : 4,22 × 4,66/4,22 de la trajectoire × 1,0304 → 4,80 ; c CU 3,66 → 3,77). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
5. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : CG 15,24 (CARD) / 13,44 (contrat unique), tableau 5 p. 16 ; CC 20,88 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 17 ; CU tableaux 27-28 p. 21 (6,00 €/kVA/an, note 8 : non arrondi 6 ; 3,88 c€/kWh), CU4 tableaux 29-30 p. 21 (5,40, note 9 : non arrondi 5,39), MUDT tableaux 31-32 p. 22 (8,52), MU4 tableaux 33-34 p. 22 (7,56), LU tableaux 35-36 p. 22-23 (62,52 ; 1,47). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
6. CRE, délibération n° 2020-095 du 20 mai 2020 (évolution de la grille HTA-BT au 1er août 2020) : CG 15,24 (CARD) / 13,44 (contrat unique), tableau 5 p. 16 ; CC 20,88 (compteur du GRD, P ≤ 36 kVA), tableau 13 p. 17 ; CU tableaux 27-28 p. 21 (6,00 €/kVA/an, note 8 : non arrondi 6 ; 3,88 c€/kWh), CU4 tableaux 29-30 p. 21 (5,40, note 9 : non arrondi 5,39), MUDT tableaux 31-32 p. 22 (8,52), MU4 tableaux 33-34 p. 22 (7,56), LU tableaux 35-36 p. 22-23 (62,52 ; 1,47). CSPE 22,50 €/MWh et CTA 27,04 % : identiques aux grilles TURPE 5 BT > 36 kVA de la même période.. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
7. CRE, délibération n° 2022-158 du 9 juin 2022 : CG : hors Rf et Ccard 7,68 (annexe 2 p. 15) + Ccard 8,04 = 15,72 (CARD) ou + Rf 6,96 = 14,64 (contrat unique), p. 7 ; CC 18,60 p. 16 ; CU et CU4 p. 20, MUDT, MU4 et LU p. 21-22 (b arrondis à 12 c€ tels qu'imprimés : 9,00 ; 8,52 ; 11,04 ; 9,96 ; 77,04 €/kVA/an). https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
8. CRE, délibération n° 2022-158 du 9 juin 2022 : CG : hors Rf et Ccard 7,68 (annexe 2 p. 15) + Ccard 8,04 = 15,72 (CARD) ou + Rf 6,96 = 14,64 (contrat unique), p. 7 ; CC 18,60 p. 16 ; CU et CU4 p. 20, MUDT, MU4 et LU p. 21-22 (b arrondis à 12 c€ tels qu'imprimés : 9,00 ; 8,52 ; 11,04 ; 9,96 ; 77,04 €/kVA/an). https://www.cre.fr/content/download/25644/file/220609_2022-158_Evolution_TURPE_6_HTA-BT_1er_aout_2022.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
9. CRE, délibération n° 2023-137 du 31 mai 2023 : CG : hors Rf et Ccard 8,13 (annexe 2 p. 17) + Ccard 8,47 = 16,60 → 16,56 (CARD) ou + Rf 7,29 = 15,42 → 15,48 (contrat unique, demi-pas arrondi au supérieur comme 199,74 → 199,80 en BT > 36 kVA), p. 9, arrondi à 12 c€ calculé ici ; CC 19,92 p. 18 ; CU et CU4 p. 22, MUDT, MU4 et LU p. 23-24 (b arrondis : 9,96 ; 9,00 ; 12,24 ; 10,56 ; 81,24 €/kVA/an). Échéance 31/10/2024 : CRE n° 2024-158 (grille 2024 au 1er novembre 2024). https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
10. CRE, délibération n° 2023-137 du 31 mai 2023 : CG : hors Rf et Ccard 8,13 (annexe 2 p. 17) + Ccard 8,47 = 16,60 → 16,56 (CARD) ou + Rf 7,29 = 15,42 → 15,48 (contrat unique, demi-pas arrondi au supérieur comme 199,74 → 199,80 en BT > 36 kVA), p. 9, arrondi à 12 c€ calculé ici ; CC 19,92 p. 18 ; CU et CU4 p. 22, MUDT, MU4 et LU p. 23-24 (b arrondis : 9,96 ; 9,00 ; 12,24 ; 10,56 ; 81,24 €/kVA/an). Échéance 31/10/2024 : CRE n° 2024-158 (grille 2024 au 1er novembre 2024). https://www.cre.fr/content/download/27337/file/230531_2023-137_Evolution_TURPE_6_HTA-BT_1er_aout_2023.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
11. CRE, délibération n° 2024-122 du 26 juin 2024 : CG incluant Ccard 17,40 / incluant Rf 16,20 p. 21 ; CC 20,88 p. 23 ; CU et CU4 p. 29, MUDT et MU4 p. 30, LU p. 31 (b arrondis : 10,44 ; 9,36 ; 12,72 ; 11,04 ; 84,96 €/kVA/an). En vigueur au 1er novembre 2024 (CRE n° 2024-158). https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
12. CRE, délibération n° 2024-122 du 26 juin 2024 : CG incluant Ccard 17,40 / incluant Rf 16,20 p. 21 ; CC 20,88 p. 23 ; CU et CU4 p. 29, MUDT et MU4 p. 30, LU p. 31 (b arrondis : 10,44 ; 9,36 ; 12,72 ; 11,04 ; 84,96 €/kVA/an). En vigueur au 1er novembre 2024 (CRE n° 2024-158). https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
13. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe : CG p. 6 (CARD 18,24 ; contrat unique 16,92 €/an), CC p. 9 (22,44 €/an), MUDT et MU4 p. 15, LU p. 16 (b arrondis à 12 c€ tels qu'imprimés : 13,80 ; 11,88 ; 91,44 €/kVA/an). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
14. CRE, délibération n° 2025-08 du 15 janvier 2025, annexe : CG p. 6 (CARD 18,24 ; contrat unique 16,92 €/an), CC p. 9 (22,44 €/an), MUDT et MU4 p. 15, LU p. 16 (b arrondis à 12 c€ tels qu'imprimés : 13,80 ; 11,88 ; 91,44 €/kVA/an). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB. Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
15. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146 (BT ≤ 36 kVA : CARD incluant Ccard 18,00 €/an, contrat unique incluant Rf 16,80 €/an), CC p. 149 (22,00 €/an), soutirage BT ≤ 36 kVA p. 158 (CU4, MU4, LU) et p. 159 (CU et MUDT, options dérogatoires sans compteur communicant). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
16. CRE, délibération n° 2025-78 du 13 mars 2025 (TURPE 7 HTA-BT), § 5.2.1 « Grilles au 1er août 2025 » : CG p. 146 (BT ≤ 36 kVA : CARD incluant Ccard 18,00 €/an, contrat unique incluant Rf 16,80 €/an), CC p. 149 (22,00 €/an), soutirage BT ≤ 36 kVA p. 158 (CU4, MU4, LU) et p. 159 (CU et MUDT, options dérogatoires sans compteur communicant). https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250313_2025-78_Post-CSE_TURPE_7_HTA-BT.pdf. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
17. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », § 6 BT ≤ 36 kVA : CG p. 17 (CARD 18,39 €/an, contrat unique 17,12 €/an), CC p. 17 (22,67 €/an), b et c p. 19. https://www.enedis.fr/media/4717/download. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.
18. Enedis, « Tarifs d'utilisation des réseaux publics d'électricité au 01/08/2026 », § 6 BT ≤ 36 kVA : CG p. 17 (CARD 18,39 €/an, contrat unique 17,12 €/an), CC p. 17 (22,67 €/an), b et c p. 19. https://www.enedis.fr/media/4717/download. Format de la bibliothèque : b répété sur les 4 postes (CS = b × P, renseigner la même P sur PS_HPH…PS_HCB) ; c dans l'ordre HPH, HCH, HPB, HCB ; tarifs sans différenciation (LU, CU) : même c sur les 4 postes ; MUDT : HP sur HPH et HPB, HC sur HCH et HCB (présentation Enedis p. 19). Pas de CMDPS en BT ≤ 36 kVA. Ajoutée le 09/12/2026.

Grilles retirées
----------------

17 grilles ont été retirées du calcul faute de source ou parce qu'elles ne correspondaient pas à la délibération ; la bibliothèque garde leur motif :

* **TURPE 7 BT > 36 kVA CU 01/08/2025** — Retirée le 26/10/2026 : grille BT > 36 kVA « TURPE 7 2025-08-01 -> 2029-07-31 » sans source. Gestion et comptage recopiés de la grille du 01/02/2025 (220,32 / 288,84), coefficients b et c ne correspondant ni à la grille du 01/08/2025 ni à celle du 01/08/2026, CMDPS 11,21 au lieu de 12,41 puis 12,79, aucune indexation annuelle. Écart mesuré : +3,3 % sur l'acheminement d'une facture réelle. Conservée pour mémoire, jamais lue par TurpeCalculator.
* **TURPE 7 BT > 36 kVA LU 01/08/2025** — Retirée le 26/10/2026 : grille BT > 36 kVA « TURPE 7 2025-08-01 -> 2029-07-31 » sans source. Gestion et comptage recopiés de la grille du 01/02/2025 (220,32 / 288,84), coefficients b et c ne correspondant ni à la grille du 01/08/2025 ni à celle du 01/08/2026, CMDPS 11,21 au lieu de 12,41 puis 12,79, aucune indexation annuelle. Écart mesuré : +3,3 % sur l'acheminement d'une facture réelle. Conservée pour mémoire, jamais lue par TurpeCalculator.
* **TURPE 5 HTA CU_pf 01/08/2021** — Retirée le 28/09/2026 : étiquetée TURPE 5 sur 2021-08-01 -> 2025-01-31, période du TURPE 6 HTA-BT (entré en vigueur le 1er août 2021 selon la délibération CRE n° 2025-78, JORFTEXT000051587195). Elle précédait dans le fichier la grille TURPE 6 HTA CU_pf de même période et la masquait (b = 6,44 et c = 0,0369 uniformes). Coefficients sans source ; conservés ici pour mémoire, jamais lus par TurpeCalculator.
* **TURPE 6 HTA LU_pf 01/08/2021** — Retirée le 29/10/2026 : un seul bloc du 01/08/2021 au 31/01/2025 aux valeurs de la grille du 01/08/2022 (CRE n° 2022-158) : faux pour 08/2021-07/2022, 08/2023-10/2024 et 11/2024-01/2025. Remplacée par les grilles sourcées de chaque période.
* **TURPE 6 HTA LU_pf 01/08/2021** — Retirée le 29/10/2026 : un seul bloc du 01/08/2021 au 31/01/2025, grille hybride (b1 et c du 01/11/2024, b2-b5, CG et CC du 01/02/2025) sans source. Remplacée par les grilles sourcées de chaque période.
* **TURPE 6 HTA LU_pm 01/02/2025** — Retirée le 29/10/2026 : sans cadre contractuel (CG de contrat unique appliquée aux CARD) et CC 388,76 au lieu de 383,76 (CRE n° 2025-08). Remplacée par une grille par cadre.
* **TURPE 6 HTA CU_pm 01/08/2021** — Retirée le 29/10/2026 : un seul bloc du 01/08/2021 au 31/01/2025 aux b et c de la grille du 01/08/2021 avec la CG et la CC de 2022. Remplacée par les grilles sourcées de chaque période.
* **TURPE 7 HTA LU_pf 01/08/2025** — Retirée le 29/10/2026 : valeurs du PROJET de délibération n° 2025-40 du 4 février 2025, pas de la décision n° 2025-78 du 13 mars 2025 (écart déjà signalé le 27/10/2026, non corrigé alors). Remplacée par les valeurs de la décision.
* **TURPE 7 HTA CU_pf 01/08/2025** — Retirée le 29/10/2026 : valeurs du PROJET de délibération n° 2025-40 du 4 février 2025, pas de la décision n° 2025-78 du 13 mars 2025 (écart déjà signalé le 27/10/2026, non corrigé alors). Remplacée par les valeurs de la décision.
* **TURPE 6 HTA CU_pf 01/08/2021** — Retirée le 29/10/2026 : un seul bloc du 01/08/2021 au 31/01/2025, sans cadre contractuel (CG de contrat unique appliquée aux CARD), aux valeurs du 01/08/2022. Remplacée par les grilles sourcées de chaque période et de chaque cadre.
* **TURPE 6 HTA CU_pf 01/02/2025** — Retirée le 29/10/2026 : sans cadre contractuel (CG de contrat unique appliquée aux CARD). Valeurs exactes (CRE n° 2025-08), reprises dans une grille par cadre.
* **TURPE 6 BT > 36 kVA LU 01/08/2021** — Retirée le 29/10/2026 : un seul bloc du 01/08/2021 au 31/10/2024 aux b et c de 2021, CG 188,34 introuvable dans les délibérations, CMDPS 11,21 de 2023. Remplacée par les grilles sourcées de 2021, 2022 et 2023.
* **TURPE 6 BT > 36 kVA CU 01/08/2021** — Retirée le 29/10/2026 : un seul bloc du 01/08/2021 au 31/10/2024 aux b et c de 2021, CG 188,34 introuvable dans les délibérations, CMDPS 11,21 de 2023. Remplacée par les grilles sourcées de 2021, 2022 et 2023.
* **TURPE 6 BT > 36 kVA LU 01/11/2024** — Retirée le 29/10/2026 : CG 204,48 et CC 268,32 au lieu de 209,40 et 268,20 (CRE n° 2024-122, annexe 2). b, c et CMDPS exacts, repris.
* **TURPE 6 BT > 36 kVA CU 01/11/2024** — Retirée le 29/10/2026 : CG 204,48 et CC 268,32 au lieu de 209,40 et 268,20 (CRE n° 2024-122, annexe 2). b, c et CMDPS exacts, repris.
* **TURPE 6 BT > 36 kVA CU 01/02/2025** — Retirée le 29/10/2026 : b4 13,91 au lieu de 13,92 et CMDPS 11,21 au lieu de 12,65 EUR/h (CRE n° 2025-08, annexe). Le reste est exact, repris.
* **TURPE 6 BT > 36 kVA LU 01/02/2025** — Retirée le 29/10/2026 : b3 16,31 et b4 14,65 au lieu de 16,30 et 14,64, CMDPS 11,21 au lieu de 12,65 EUR/h (CRE n° 2025-08, annexe). Le reste est exact, repris.

