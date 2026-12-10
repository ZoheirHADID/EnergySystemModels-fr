.. _calcul_turpe:

Coût du réseau électrique — TURPE
=================================

Les composantes du TURPE
------------------------

Le prix payé annuellement pour l’utilisation des réseaux publics de distribution (RPD) est la somme des composantes suivantes :

.. list-table::
   :header-rows: 1
   :widths: 10 90

   * - Abréviation
     - Description
   * - **CG**
     - Composante annuelle de gestion
   * - **CC**
     - Composante annuelle de comptage
   * - **CS**
     - Composante annuelle de soutirage
   * - **CMDPS**
     - Composante mensuelle des dépassements de puissance souscrite
   * - **CACS**
     - Composante annuelle des alimentations complémentaires et de secours
   * - **CR**
     - Composante de regroupement
   * - **CER**
     - Composante annuelle de l’énergie réactive
   * - **CI**
     - Composante annuelle des injections

La formule générale du TURPE est donc :

.. code-block:: text

   TURPE = CG + CC + CS + CMDPS + CACS + CR + CER + CI

.. figure:: ../images/schema_turpe.svg
   :alt: Les huit composantes du TURPE en huit encarts, les trois dernières en
         pointillé car non calculées par TurpeCalculator
   :width: 100%
   :align: center

   Huit composantes, mais **cinq** seulement sont chiffrées :
   ``TurpeCalculator`` calcule CG, CC, CS, CMDPS et CACS. Les trois autres —
   CR, CER, CI — sont fixées à zéro dans le code. Une facture qui en porte
   l'une ne sera pas reproduite sur cette ligne.

   Cette limite est à connaître avant de conclure à une erreur de calcul.

**Détail des composantes :**

- **CG** : Frais fixes de gestion du contrat.
- **CC** : Frais liés à la mise à disposition et à la relève du compteur.
- **CS** : Frais liés à la quantité d’énergie soutirée du réseau.
- **CMDPS** : Pénalités en cas de dépassement de la puissance souscrite.
- **CACS** : Frais pour les alimentations complémentaires ou de secours.
- **CR** : Frais de regroupement de plusieurs sites.
- **CER** : Frais liés à l’énergie réactive consommée.
- **CI** : Frais pour l’injection d’énergie sur le réseau.

.. note::
   Le calculateur ``TurpeCalculator`` chiffre CG, CC, CS (part fixe et part
   variable), CMDPS et CACS. **CR, CER et CI sont fixés à zéro** dans le code :
   une facture qui en porte ne sera pas reproduite sur ces lignes.
   Pour ajouter le réactif (CER) : :ref:`facture_hta_complete`.

Grilles livrées avec la bibliothèque
------------------------------------

Le calcul lit ses coefficients (b, c, CG, CC, CMDPS, CTA, accise) dans le
fichier ``coefficients_elec.json`` du paquet ``Facture``. Une facture n'est
calculable que si **une grille couvre toute sa période** pour le domaine de
tension, la version d'utilisation et le cadre contractuel demandés. La liste
exacte s'obtient ainsi :

.. code-block:: python

   import json
   import pandas as pd
   from Facture import TURPE

   with open(TURPE.coefficients_file_path, encoding="utf-8") as f:
       grilles = pd.DataFrame(json.load(f)["coefficients"])

   print(len(grilles), "grilles")
   resume = (grilles.groupby(["domaine_tension", "TURPE"])
             .agg(versions=("version_utilisation", lambda s: ", ".join(sorted(set(s)))),
                  debut=("start_date", "min"), fin=("expiration_date", "max"),
                  grilles=("start_date", "size"))
             .reset_index())
   print(resume.to_string(index=False))

   # la liste complète, grille par grille :
   # colonnes = ["domaine_tension", "version_utilisation", "cadre_contractuel",
   #             "TURPE", "start_date", "expiration_date"]
   # print(grilles[colonnes].fillna("(tous)").to_string(index=False))

Sortie réelle :

.. code-block:: text

   254 grilles
   domaine_tension   TURPE                   versions      debut        fin  grilles
       BT < 36 kVA TURPE 5     CU, CU4, LU, MU4, MUDT 2018-08-01 2021-07-31       30
       BT < 36 kVA TURPE 6     CU, CU4, LU, MU4, MUDT 2022-08-01 2025-07-31       40
       BT < 36 kVA TURPE 7     CU, CU4, LU, MU4, MUDT 2025-08-01 2029-07-31       20
       BT > 36 kVA TURPE 4                 CU, LU, MU 2014-01-01 2017-07-31       14
       BT > 36 kVA TURPE 5                     CU, LU 2017-08-01 2021-07-31       20
       BT > 36 kVA TURPE 6                     CU, LU 2021-08-01 2025-07-31       20
       BT > 36 kVA TURPE 7                     CU, LU 2025-08-01 2029-07-31        8
               HTA TURPE 4                  CU, LU_pf 2014-01-01 2017-07-31        5
               HTA TURPE 5 CU_pf, CU_pm, LU_pf, LU_pm 2017-08-01 2021-07-31       40
               HTA TURPE 6 CU_pf, CU_pm, LU_pf, LU_pm 2021-08-01 2025-07-31       41
               HTA TURPE 7 CU_pf, CU_pm, LU_pf, LU_pm 2025-08-01 2029-07-31       16

Dans la liste complète, un cadre contractuel « (tous) » signifie que la grille
n'en précise pas : elle s'applique quel que soit ``cadre_contractuel``. Les
grilles TURPE 7 couvrent les trois domaines, toutes leurs versions et les deux
cadres (contrat unique et CARD) jusqu'au 31 juillet 2029. Une période sans
grille lève ``GrilleTURPEIntrouvableError`` (une ``LookupError``), dont le
message liste les grilles de la combinaison demandée ; par exemple BT < 36 kVA
avant le 1er août 2018 :

.. code-block:: text

   GrilleTURPEIntrouvableError : Aucune grille TURPE BT < 36 kVA / CU / contrat unique
   ne couvre toute la période du 2017-01-01 au 2017-01-31 ; grilles disponibles :
   TURPE 5 du 2018-08-01 au 2019-07-31, TURPE 5 du 2019-08-01 au 2020-07-31, …

Le TURPE 7 HTA-BT est entré en vigueur le 1er août 2025 (CRE, délibération
n° 2025-78 du 13 mars 2025) : les grilles TURPE 6 s'arrêtent au 31 juillet
2025. Une ancienne grille « TURPE 5 » HTA CU_pf datée d'août 2021 à
janvier 2025, qui masquait la TURPE 6, est retirée du calcul (conservée sous
``grilles_retirees`` dans le fichier).

**Tous les coefficients, grille par grille.** L'annexe :ref:`grilles_turpe`
donne, pour chaque profil (domaine × version d'utilisation), un tableau de
toutes les grilles de l'historique disponible, par date de validité : b et c de
chaque poste, CG, CC, CMDPS, CTA, raccordement HTA, avec la source de chaque
grille.

Calculer le TURPE d'une facture
-------------------------------

Un site HTA de 250 kW en courte utilisation à pointe fixe, facture de
septembre 2025. Les prix de fourniture sont laissés à zéro : on ne regarde que
le réseau et les taxes.

.. code-block:: python

   from Facture.TURPE import input_Contrat, TurpeCalculator, input_Facture, input_Tarif

   # 1. Contrat : raccordement et puissances souscrites (kW)
   contrat = input_Contrat(
       domaine_tension="HTA",
       version_utilisation="CU_pf",
       PS_pointe=250, PS_HPH=250, PS_HCH=250, PS_HPB=250, PS_HCB=250,
   )

   # 2. Tarif : prix de fourniture nuls ; accise saisie (taux de votre facture)
   tarif = input_Tarif(c_euro_kwh_CSPE_TICFE=0.0225)

   # 3. Facture : période et kWh par poste (septembre = saison basse)
   facture = input_Facture(
       start="2025-09-01", end="2025-09-30",
       kWh_pointe=0, kWh_HPH=0, kWh_HCH=0,
       kWh_HPB=45000, kWh_HCB=30000,
   )

   calc = TurpeCalculator(contrat, tarif, facture)
   calc.calculate_turpe()

   print(calc.df_contrat.iloc[3].to_string())       # grille retenue
   print(calc.df_acheminement.to_string(index=False))
   print(calc.df_taxes.to_string(index=False))

Sortie réelle (étapes intermédiaires ``euro_…`` résumées par « … ») :

.. code-block:: text

   …
   Ligne                  Grille tarifaire
   Formule
   Entrée(s)                       TURPE 7
   Coefficient    2025-08-01 au 2026-07-31
   Résultat
   Annuel
                          Ligne                                         Formule       Entrée(s)                 Coefficient Résultat    Annuel
     Composante de Gestion (CG) CG_annuel x 1/12 (grille TURPE 7 du 2025-08-01)   435.72 EUR/an                    30 jours    36.31    435.72
    Composante de Comptage (CC) CC_annuel x 1/12 (grille TURPE 7 du 2025-08-01)   376.39 EUR/an                    30 jours    31.37    376.39
                 CS Fixe Pointe                                  b0 x PS_Pointe          250 kW 14.4100 EUR/kW/an (TURPE 7)             3602.5
             CS Fixe HPH-Pointe                       b1 x (PS_HPH - PS_Pointe)            0 kW 14.4100 EUR/kW/an (TURPE 7)                0.0
                CS Fixe HCH-HPH                          b2 x (PS_HCH - PS_HPH)            0 kW 14.4100 EUR/kW/an (TURPE 7)                0.0
                CS Fixe HPB-HCH                          b3 x (PS_HPB - PS_HCH)            0 kW 12.5500 EUR/kW/an (TURPE 7)                0.0
                CS Fixe HCB-HPB                          b4 x (PS_HCB - PS_HPB)            0 kW 11.2200 EUR/kW/an (TURPE 7)                0.0
          = CS Fixe (proratisé)                       CS_annuel x nb_jour / 365 3,602.50 EUR/an                    30 jours    296.1    3602.5
                CS Variable HPB                                 c_HPB x kWh_HPB      45,000 kWh   0.01010 EUR/kWh (TURPE 7)    454.5
                CS Variable HCB                                 c_HCB x kWh_HCB      30,000 kWh   0.00690 EUR/kWh (TURPE 7)    207.0
            = CS Variable total                                   Somme c x kWh                                                661.5
         Dépassement PS (CMDPS)                                   CMDPS mensuel                                                  0.0
   = TOTAL TURPE (acheminement)       CG + CC + CS_fixe + CS_var + CMDPS + CACS                                              1025.28  12352.61
                                         Ligne                 Formule  Entrée(s)             Coefficient  Résultat    Annuel
   CTA (Contribution Tarifaire d'Acheminement) Assiette_CTA x taux_CTA 363.78 EUR                  21.93%     79.78    970.62
             TICFE / CSPE (accise électricité)  kWh_total x taux_TICFE 75,000 kWh 0.02250 EUR/kWh (saisi)   1687.50  20531.25
                = TOTAL TAXES ET CONTRIBUTIONS             CTA + TICFE                                      1767.28

La ligne accise porte le taux saisi, son origine (« saisi ») et son produit :
75 000 kWh × 0,0225 = 1 687,50 EUR ; le total des taxes (1 767,28 EUR) le
reprend. Le total TURPE est la somme des lignes : 36,31 + 31,37 + 296,10 +
661,50 = 1 025,28 EUR. Les tranches de puissance « CS Fixe … » sont données en
annuel (colonne « Annuel ») ; seule la ligne proratisée entre dans le total.

Chaque ligne donne la formule, l'entrée, le coefficient de la grille et le
montant : c'est la trame d'un contrôle de facture Enedis ligne à ligne (voir
:doc:`guide_audit_facture`).

Paramètres à personnaliser
--------------------------

Les trois objets d'entrée, et ce que chaque attribut change.

**Déclarer un contrat** (``input_Contrat``)

.. list-table::
   :header-rows: 1
   :widths: 28 36 36

   * - Paramètre
     - Valeurs possibles / plage
     - Description
   * - ``domaine_tension``
     - ``"BT < 36 kVA"``, ``"BT > 36 kVA"``, ``"HTA"``
     - Domaine de tension du raccordement
   * - ``version_utilisation``
     - voir le tableau des versions ci-dessous
     - Option tarifaire ; doit exister dans une grille livrée
   * - ``PS_pointe``
     - kW ; 0 en BT (pas de poste pointe)
     - Puissance souscrite en pointe (HTA)
   * - ``PS_HPH``, ``PS_HCH``, ``PS_HPB``, ``PS_HCB``
     - kVA en BT, kW en HTA ; croissantes d'un poste au suivant
     - Puissances souscrites par poste horosaisonnier
   * - ``cadre_contractuel``
     - ``"contrat unique"`` (défaut), ``"CARD"``, ``"injection"``
     - Les deux derniers n'existent que pour HTA LU_pf
   * - ``abonnement_annuel``
     - EUR/an, défaut 0
     - Abonnement du fournisseur, proratisé et ajouté à la fourniture
   * - ``pourcentage_ENR``
     - 0 à 100 %, ou ``None`` (défaut = 100 %)
     - Part des kWh à laquelle s'applique ``c_euro_kWh_ENR``
   * - ``nb_cellules_secours``, ``km_secours_aerien``, ``km_secours_souterrain``
     - défaut 0
     - Alimentation de secours (CACS) ; prix nuls dans les grilles livrées
   * - ``hausse_PS_kW``
     - défaut 0 ; kW, négatif = baisse ; ``None`` = pas de simulation
     - Changement de puissance souscrite simulé avec la facture, sur toutes les
       plages (:ref:`turpe_hausse_ps_contrat`)
   * - ``tarif_reduit_accise``
     - ``None`` (tarif normal) ; ``"électro-intensif"``, ``"concurrence
       internationale"``, ``"électro-sensible"``, ``"grand consommateur"``
     - Tarif réduit d'accise du site, au taux DGFiP des dates de la facture
       (:ref:`turpe_accise_tarifs_reduits`)

**Versions d'utilisation livrées**

.. list-table::
   :header-rows: 1
   :widths: 22 22 56

   * - Domaine
     - Version
     - Description
   * - BT < 36 kVA
     - ``CU4``
     - Courte utilisation, quatre postes (HPH, HCH, HPB, HCB)
   * - BT < 36 kVA
     - ``CU``
     - Courte utilisation sans différenciation temporelle
   * - BT > 36 kVA
     - ``CU``
     - Courte utilisation, quatre postes
   * - BT > 36 kVA
     - ``LU``
     - Longue utilisation, quatre postes
   * - HTA
     - ``CU_pf``, ``CU_pm``
     - Courte utilisation, pointe fixe ou mobile, cinq postes
   * - HTA
     - ``LU_pf``, ``LU_pm``
     - Longue utilisation, pointe fixe ou mobile, cinq postes
   * - HTA
     - ``CU``
     - Ancienne version (TURPE 4, 2014-2017)

Les versions ``MU4``, ``MU_DT``, ``LU`` (BT < 36 kVA) et les variantes
« autoproduction collective » (``_ac``) du TURPE n'ont **aucune grille** dans
la bibliothèque : elles ne sont pas calculables.

**Déclarer vos tarifs** (``input_Tarif``)

.. list-table::
   :header-rows: 1
   :widths: 34 26 40

   * - Paramètre
     - Valeurs possibles / plage
     - Description
   * - ``c_euro_kWh_pointe``, ``c_euro_kWh_HPH``, ``c_euro_kWh_HCH``, ``c_euro_kWh_HPB``, ``c_euro_kWh_HCB``
     - ≥ 0 EUR/kWh
     - Prix de fourniture par poste
   * - ``c_euro_kwh_CSPE_TICFE``
     - ≥ 0 EUR/kWh, ou ``None``
     - Accise sur l'électricité ; un taux saisi l'emporte toujours. ``None`` : tarif
       officiel DGFiP (normal, ou réduit si ``tarif_reduit_accise``) pour une
       facture qui finit à partir du 01/08/2025, taux de la grille signalé par
       ``AcciseNonVerifieeWarning`` avant (:ref:`turpe_accise_tarifs_reduits`)
   * - ``c_euro_kWh_certif_capacite_<poste>``
     - ≥ 0 EUR/kWh
     - Obligation de capacité, par poste
   * - ``c_euro_kWh_ENR``
     - ≥ 0 EUR/kWh
     - Garantie d'origine, appliquée à ``pourcentage_ENR`` % des kWh
   * - ``c_euro_kWh_ARENH``
     - ≥ 0 EUR/kWh
     - Complément ARENH, appliqué à **tous** les kWh

**Déclarer une facture** (``input_Facture``)

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Paramètre
     - Valeurs possibles / plage
     - Description
   * - ``start``, ``end``
     - date ou chaîne ``"AAAA-MM-JJ"``
     - Période facturée, bornes incluses
   * - ``kWh_pointe``, ``kWh_HPH``, ``kWh_HCH``, ``kWh_HPB``, ``kWh_HCB``
     - ≥ 0 kWh ; ``kWh_pointe`` = 0 sur une grille à 4 postes (BT)
     - Consommations relevées par poste
   * - ``depassement_PS_pointe`` … ``depassement_PS_HCB``
     - ≥ 0, en kW² (HTA)
     - Somme des carrés des dépassements 10 minutes ; CMDPS = Σ 0,04 × b × √(entrée)
   * - ``heures_depassement``
     - ≥ 0 h (BT > 36 kVA)
     - CMDPS BT = coefficient de la grille × heures
   * - ``facturation_fixe``
     - ``None`` (défaut), ``"jour"``, ``"mois"``
     - Comment le fournisseur facture CG, CC, soutirage fixe et CACS : au
       prorata des jours (``"jour"``) ou au douzième par mois facturé
       (``"mois"``, une période de 28 à 33 jours compte pour un mois). ``None`` :
       CG et CC au douzième de 28 à 31 jours, le reste au jour. Voir
       :doc:`exemples/exemple_bt_p36_cu_facture_reelle`

Variante : la même facture en février 2025
------------------------------------------

Changer la période change la grille. Même site, même consommation, facturée en
février 2025 (grille précédente) :

.. code-block:: python

   # variante : période de février 2025 au lieu de septembre 2025
   facture_fev = input_Facture(
       start="2025-02-01", end="2025-02-28",
       kWh_HPB=45000, kWh_HCB=30000,
   )
   calc_fev = TurpeCalculator(contrat, tarif, facture_fev)
   calc_fev.calculate_turpe()

   for nom, c in (("septembre 2025", calc), ("février 2025", calc_fev)):
       grille = c.df_contrat.iloc[3]["Entrée(s)"]
       print(f"{nom:15s} {grille}  CS fixe annuel {c.euro_an_CS_fixe:8.2f} EUR/an  "
             f"CS variable {c.euro_CS_variable:8.2f} EUR  TURPE {c.euro_TURPE:8.2f} EUR")

Sortie réelle (étapes intermédiaires résumées par « … ») :

.. code-block:: text

   …
   septembre 2025  TURPE 7  CS fixe annuel  3602.50 EUR/an  CS variable   661.50 EUR  TURPE  1025.28 EUR
   février 2025    TURPE 6  CS fixe annuel  3532.50 EUR/an  CS variable   531.00 EUR  TURPE   870.70 EUR

.. _turpe_lire_resultats:

Lire les résultats
------------------

``calculate_turpe()`` remplit six tableaux et une série d'attributs. Même
site que plus haut, avec cette fois des prix de fourniture :

.. code-block:: python

   from Facture.TURPE import input_Contrat, TurpeCalculator, input_Facture, input_Tarif

   contrat = input_Contrat(domaine_tension="HTA", version_utilisation="CU_pf",
                           PS_pointe=250, PS_HPH=250, PS_HCH=250, PS_HPB=250, PS_HCB=250)
   tarif = input_Tarif(c_euro_kWh_HPB=0.12, c_euro_kWh_HCB=0.09, c_euro_kwh_CSPE_TICFE=0.0225)
   facture = input_Facture(start="2025-09-01", end="2025-09-30", kWh_HPB=45000, kWh_HCB=30000)

   calc = TurpeCalculator(contrat, tarif, facture)
   calc.calculate_turpe()

   # 1. la synthèse : fourniture, réseau, taxes, totaux et coûts unitaires
   print(calc.df_totaux.to_string(index=False))

   # 2. tous les tableaux d'un coup
   print(list(calc.get_dataframes()))

   # 3. les montants, en attributs
   print(f"jours facturés {calc.nb_jour}, TURPE {calc.euro_TURPE} EUR, "
         f"CTA {calc.euro_CTA:.2f} EUR au taux {calc.taux_CTA_applique:.2%}, "
         f"accise {calc.euro_CSPE_TICFE} EUR ({calc.source_accise}), total HTVA {calc.euro_total} EUR")
   print(f"TURPE annualisé {calc.euro_an_TURPE} EUR/an")

Sortie réelle (lignes de calcul intermédiaires résumées par « … ») :

.. code-block:: text

   …
                         Ligne                    Formule Entrée(s) Coefficient  Résultat Annuel
                    Fourniture                                                    8100.00
          Acheminement (TURPE)                                                    1025.28
        Taxes et contributions                                                    1767.28
                  = Total HTVA Fourniture + TURPE + Taxes                        10892.56
                       TVA 20%           Total_HTVA x 20%                         2178.51
                   = Total TTC                 HTVA + TVA                        13071.07
           Coût HTVA (EUR/MWh)           Total_HTVA / MWh 75.00 MWh                145.23
     Coût fourniture (EUR/MWh)           Fourniture / MWh                          108.00
   Coût distribution (EUR/MWh)                TURPE / MWh                           13.67
          Coût taxes (EUR/MWh)                Taxes / MWh                           23.56
   ['df_contrat', 'df_fourniture_detail', 'df_acheminement', 'df_taxes', 'df_totaux', 'df', 'df_simulation_PS', 'df_comparaison_PS', 'df_postes_PS']
   jours facturés 30, TURPE 1025.28 EUR, CTA 79.78 EUR au taux 21.93%, accise 1687.5 EUR (saisi), total HTVA 10892.56 EUR
   TURPE annualisé 12352.61 EUR/an

.. list-table:: Ce que rend ``TurpeCalculator`` après ``calculate_turpe()``
   :header-rows: 1
   :widths: 30 70

   * - Sortie
     - Contenu
   * - ``df_contrat``
     - Domaine, version, cadre, **grille retenue** (ligne « Grille tarifaire »),
       période, puissances souscrites
   * - ``df_fourniture_detail``
     - kWh × prix par poste, capacité, ENR, ARENH, abonnement
   * - ``df_acheminement``
     - CG, CC, tranches de soutirage fixe, soutirage variable par poste, CMDPS,
       total TURPE ; formule, entrée et coefficient sur chaque ligne
   * - ``df_taxes``
     - CTA (assiette, taux appliqué) et accise (taux, origine « saisi » ou
       « grille … non vérifié »)
   * - ``df_totaux``
     - Fourniture, TURPE, taxes, HTVA, TVA 20 %, TTC et coûts en EUR/MWh
   * - ``df``
     - Les sections ci-dessus dans un seul tableau (colonne ``Section``), plus
       une section « Annuel » ; ``get_dataframes()`` les rend toutes en
       dictionnaire
   * - ``df_simulation_PS``, ``df_comparaison_PS``, ``df_postes_PS``
     - Simulation de changement de puissance souscrite : contrat actuel contre
       ``hausse_PS_kW`` (« +0 kW » par défaut, écarts nuls) ; absents si
       ``hausse_PS_kW=None`` (:ref:`turpe_hausse_ps_contrat`) ; si
       ``hausse_PS_kW`` ≠ 0, ``df`` en reprend l'essentiel dans des colonnes
       ``[nom du scénario]``
   * - ``euro_TURPE``, ``euro_CTA``, ``euro_CSPE_TICFE``, ``euro_fourniture``, ``euro_total``
     - Montants de la période, en EUR HTVA
   * - ``euro_CG``, ``euro_CC``, ``euro_CS_fixe``, ``euro_CS_variable``, ``euro_mois_CMDPS``, ``euro_CACS``
     - Composantes du TURPE sur la période
   * - ``euro_an_TURPE``, ``euro_an_CTA``, ``euro_an_CS_fixe``
     - Équivalents annuels (part variable et CMDPS × 12)
   * - ``nb_jour``, ``segments``, ``taux_CTA_applique``, ``source_accise``
     - Jours facturés (bornes incluses), grilles par sous-période, taux de CTA
       et origine de l'accise effectivement employés
   * - ``plot()``, ``plot_detail()``
     - Anneau fourniture / réseau / taxes, et trois cascades détaillées
       (matplotlib) ; figures dans :doc:`exemples/exemple_hta_cu_pf`

Le TURPE annualisé (12 352,61 EUR/an) suppose douze mois identiques à celui
facturé : c'est un ordre de grandeur, pas un budget.

Variante : un dépassement de puissance souscrite (HTA)
------------------------------------------------------

En HTA, chaque dépassement de la puissance souscrite sur un pas de 10 minutes
est relevé par le compteur ; la facture porte, par poste, la **somme des
carrés** des dépassements (kW²). C'est cette somme qu'on saisit :

.. code-block:: python

   from Facture.TURPE import input_Contrat, TurpeCalculator, input_Facture, input_Tarif

   contrat = input_Contrat(domaine_tension="HTA", version_utilisation="CU_pf",
                           PS_pointe=250, PS_HPH=250, PS_HCH=250, PS_HPB=250, PS_HCB=250)
   tarif = input_Tarif(c_euro_kwh_CSPE_TICFE=0.0225)

   # variante : deux dépassements en heures pleines de saison basse,
   # 20 kW et 10 kW sur deux pas de 10 minutes -> somme des carrés 20² + 10² = 500 kW²
   for nom, depassement in (("sans dépassement", 0), ("avec dépassement", 20**2 + 10**2)):
       facture = input_Facture(start="2025-09-01", end="2025-09-30",
                               kWh_HPB=45000, kWh_HCB=30000,
                               depassement_PS_HPB=depassement)
       calc = TurpeCalculator(contrat, tarif, facture)
       calc.calculate_turpe()
       print(f"{nom:18s} CMDPS {calc.euro_mois_CMDPS:6.2f} EUR   TURPE {calc.euro_TURPE:8.2f} EUR")

Sortie réelle (lignes intermédiaires résumées) :

.. code-block:: text

   …
   sans dépassement   CMDPS   0.00 EUR   TURPE  1025.28 EUR
   …
   avec dépassement   CMDPS  11.23 EUR   TURPE  1036.51 EUR

Vérification à la main : 0,04 × 12,55 EUR/kW/an (coefficient b du poste HPB,
TURPE 7) × √500 = 11,23 EUR. Le dépassement entre dans le total TURPE, pas
dans l'assiette de la CTA (part fixe seulement).

.. _turpe_simulation_ps:

Variante : simuler une hausse de la puissance souscrite (HTA LU pointe fixe, CARD)
----------------------------------------------------------------------------------

``simuler_puissances_souscrites()`` recalcule la même facture (mêmes kWh, même
période, même grille) avec d'autres puissances souscrites et compare chaque
scénario au contrat actuel. ``afficher_etude_PS()`` l'appelle et imprime trois
tableaux : la synthèse par scénario, le comparatif avant / après par
composante (Δ € et Δ %), et le détail par poste horaire (part fixe annuelle
en €/an, prix variable en €/MWh, et leurs deltas).

Avec ``courbe_10min`` (puissances moyennes au pas de 10 minutes, par poste),
les dépassements sont recalculés pour chaque scénario : ΣΔP² par poste, puis
CMDPS = Σ 0,04 × b\ :sub:`i` × √ΣΔP² (CRE, délibération n° 2025-78, p. 153).
Sans courbe, la CMDPS reste celle saisie pour le contrat actuel, et la colonne
« CMDPS » le dit.

.. code-block:: python

   import pandas as pd
   from Facture.TURPE import input_Contrat, TurpeCalculator, input_Facture, input_Tarif

   pd.set_option("display.width", 200)

   # HTA longue utilisation pointe fixe, contrat CARD, 1 000 kW sur les cinq postes
   contrat = input_Contrat(domaine_tension="HTA", version_utilisation="LU_pf",
                           cadre_contractuel="CARD",
                           PS_pointe=1000, PS_HPH=1000, PS_HCH=1000, PS_HPB=1000, PS_HCB=1000)
   # décembre 2026 : grille TURPE 7 au 01/08/2026
   facture = input_Facture(start="2026-12-01", end="2026-12-31",
                           kWh_pointe=20000, kWh_HPH=200000, kWh_HCH=100000)
   tarif = input_Tarif(c_euro_kWh_pointe=0.15, c_euro_kWh_HPH=0.12, c_euro_kWh_HCH=0.09,
                       c_euro_kwh_CSPE_TICFE=0.0225)
   calc = TurpeCalculator(contrat, tarif, facture)
   calc.calculate_turpe()

   # puissances moyennes au pas de 10 minutes au-dessus de 990 kW (courbe de charge, kW)
   courbe = {"HPH": [990, 1020, 1050, 1080, 1150]}

   sim, comparaison, postes = calc.afficher_etude_PS(variations=(0.10, 0.20),
                                                     courbe_10min=courbe)

Sortie réelle (bibliothèque ``energysystemmodels`` 202612090005) :

.. code-block:: text

   === Synthèse par scénario ===
   Scénario                                     Contrat actuel                       +10 %                       +20 %
   PS_pointe                                              1000                        1100                        1200
   PS_HPH                                                 1000                        1100                        1200
   PS_HCH                                                 1000                        1100                        1200
   PS_HPB                                                 1000                        1100                        1200
   PS_HCB                                                 1000                        1100                        1200
   CS fixe annuel (€/an)                               36400.0                     40040.0                     43680.0
   CMDPS (€)                                            237.39                       66.56                         0.0
   CMDPS                            recalculée (courbe 10 min)  recalculée (courbe 10 min)  recalculée (courbe 10 min)
   TURPE période (€)                                    9779.7                     9918.02                    10160.61
   CTA période (€)                                    474.9465                     521.319                    567.6915
   Total HTVA (€)                                     53454.65                    53639.34                     53928.3
   TURPE + CTA annuel (€/an)                         122250.38                   124386.42                    127773.7
   Écart TURPE période (€)                                 0.0                      138.32                      380.91
   Écart Total HTVA (€)                                    0.0                      184.69                      473.65
   Écart TURPE + CTA annuel (€/an)                         0.0                     2136.04                     5523.32
   Écart TURPE + CTA annuel (%)                            0.0                        1.75                        4.52

   === Comparatif avant / après par composante ===
                         Composante  Avant (Contrat actuel)  Après (+10 %)  Δ € (+10 %)  Δ % (+10 %)  Après (+20 %)  Δ € (+20 %)  Δ % (+20 %)
                       Gestion (CG)                   42.48          42.48         0.00         0.00          42.48         0.00         0.00
                      Comptage (CC)                   32.32          32.32         0.00         0.00          32.32         0.00         0.00
           Soutirage fixe (CS fixe)                 3091.51        3400.66       309.15        10.00        3709.81       618.30        20.00
   Soutirage variable (CS variable)                 6376.00        6376.00         0.00         0.00        6376.00         0.00         0.00
               Dépassements (CMDPS)                  237.39          66.56      -170.83       -71.96           0.00      -237.39      -100.00
                     Secours (CACS)                    0.00           0.00         0.00          NaN           0.00         0.00          NaN
              = TURPE de la période                 9779.70        9918.02       138.32         1.41       10160.61       380.91         3.89
                                CTA                  474.95         521.32        46.37         9.76         567.69        92.75        19.53
                     Accise (TICFE)                 7200.00        7200.00         0.00         0.00        7200.00         0.00         0.00
                         Fourniture                36000.00       36000.00         0.00         0.00       36000.00         0.00         0.00
         = Total HTVA de la période                53454.65       53639.34       184.69         0.35       53928.30       473.65         0.89
       Soutirage fixe annuel (€/an)                36400.00       40040.00      3640.00        10.00       43680.00      7280.00        20.00
                TURPE annuel (€/an)               116658.27      118248.31      1590.04         1.36      121089.59      4431.32         3.80
        = TURPE + CTA annuel (€/an)               122250.38      124386.42      2136.04         1.75      127773.70      5523.32         4.52

   === Par poste horaire : part fixe annuelle et prix variable ===
   Poste                                 Pointe   HPH   HCH   HPB   HCB    Total
   PS avant (kW)                           1000  1000  1000  1000  1000         
   Fixe annuel avant (€/an)             36400.0   0.0   0.0   0.0   0.0  36400.0
   Prix variable avant (€/MWh)             27.3  21.6  15.1   9.5   7.0   19.925
   PS après (+10 %) (kW)                   1100  1100  1100  1100  1100         
   Fixe annuel après (+10 %) (€/an)     40040.0   0.0   0.0   0.0   0.0  40040.0
   Δ fixe annuel (+10 %) (€/an)          3640.0   0.0   0.0   0.0   0.0   3640.0
   Prix variable après (+10 %) (€/MWh)     27.3  21.6  15.1   9.5   7.0   19.925
   Δ prix variable (+10 %) (€/MWh)          0.0   0.0   0.0   0.0   0.0      0.0
   PS après (+20 %) (kW)                   1200  1200  1200  1200  1200         
   Fixe annuel après (+20 %) (€/an)     43680.0   0.0   0.0   0.0   0.0  43680.0
   Δ fixe annuel (+20 %) (€/an)          7280.0   0.0   0.0   0.0   0.0   7280.0
   Prix variable après (+20 %) (€/MWh)     27.3  21.6  15.1   9.5   7.0   19.925
   Δ prix variable (+20 %) (€/MWh)          0.0   0.0   0.0   0.0   0.0      0.0

Ce qu'il faut lire :

- **Part fixe** : à +10 %, le soutirage fixe annuel passe de 36 400 à
  40 040 €/an, soit **+3 640 €/an** (b\ :sub:`1` = 36,40 €/kW/an × 100 kW ;
  grille Enedis au 01/08/2026, p. 10). Ici les cinq puissances sont égales :
  tout le fixe porte sur le poste Pointe.
- **Dépassements** : la CMDPS du mois tombe de 237,39 € à 66,56 € (+10 %), puis
  à 0 (+20 %). Vérification à la main : ΔP de 20, 50, 80 et 150 kW en HPH,
  ΣΔP² = 31 800 kW², 0,04 × 33,28 × √31 800 = 237,39 € ; à 1 100 kW il ne reste
  que 50 kW, 0,04 × 33,28 × 50 = 66,56 €.
- **Prix variable** : il ne bouge pas (**Δ 0 €/MWh** sur chaque poste). Les c\ :sub:`i`
  ne dépendent que de la version tarifaire, pas de la puissance. Pour comparer
  une autre version, ajoutez un scénario ``{"Passage CU_pf": {"version_utilisation":
  "CU_pf"}}`` : le tableau par poste donne alors le Δ €/MWh de chaque poste.
- **Bilan** : sur ce mois, +10 % coûte 138,32 € de TURPE (+1,41 %) car la
  CMDPS évitée compense la moitié de la hausse du fixe ; en annuel,
  +2 136,04 €/an de TURPE + CTA (+1,75 %).

Les annuels de la synthèse supposent douze mois identiques à celui facturé
(part variable et CMDPS × 12) : pour décider, refaites l'étude sur les mois
d'hiver et d'été, avec la courbe de charge de chacun.

.. _turpe_hausse_ps_contrat:

La hausse déclarée dans le contrat : ``hausse_PS_kW``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pour étudier une seule hausse (ou baisse) en kW, déclarez-la dans le contrat :
``input_Contrat(..., hausse_PS_kW=500)``. ``calculate_turpe()`` calcule alors la
facture du contrat actuel, **puis** la même facture avec les cinq puissances
augmentées de 500 kW, et range la comparaison dans ``df_simulation_PS``,
``df_comparaison_PS`` et ``df_postes_PS``, les tableaux décrits plus haut.
Aucun autre appel n'est nécessaire.

.. code-block:: python

   import pandas as pd
   from Facture.TURPE import input_Contrat, input_Facture, input_Tarif, TurpeCalculator

   pd.set_option("display.width", 200)
   postes = ["pointe", "HPH", "HCH", "HPB", "HCB"]

   # HTA LU pointe fixe, CARD, 5 852,2 kW ; la hausse étudiée est déclarée dans le contrat
   contrat = input_Contrat(domaine_tension="HTA", version_utilisation="LU_pf",
                           cadre_contractuel="CARD",
                           nb_cellules_secours=1, km_secours_souterrain=4.5,
                           **{f"PS_{p}": 5852.2 for p in postes},
                           hausse_PS_kW=500)          # +500 kW sur toutes les plages
   facture = input_Facture(start="2025-01-01", end="2025-01-31",
                           kWh_pointe=344414, kWh_HPH=1029406, kWh_HCH=798947)
   calc = TurpeCalculator(contrat, input_Tarif(c_euro_kWh_HPH=0.1, c_euro_kwh_CSPE_TICFE=0.0225), facture)
   calc.calculate_turpe()                             # facture + scénario « +500 kW »

   print(f"TURPE de la facture : {calc.euro_TURPE:.2f} EUR (contrat actuel, inchangé)")
   sim = calc.df_simulation_PS.set_index("Scénario")
   print(sim[["PS_HPH", "CS fixe annuel (€/an)", "TURPE période (€)",
              "Écart TURPE + CTA annuel (€/an)"]].to_string())

Sortie réelle (bibliothèque ``energysystemmodels`` 8a2c900b) :

.. code-block:: text

   TURPE de la facture : 63636.38 EUR (contrat actuel, inchangé)
                   PS_HPH  CS fixe annuel (€/an)  TURPE période (€)  Écart TURPE + CTA annuel (€/an)
   Scénario                                                                                         
   Contrat actuel  5852.2              187328.92           63636.38                              0.0
   +500 kW         6352.2              203333.92           64995.71                          19514.9

Ce qu'il faut lire :

- **La facture ne change pas** : ``euro_TURPE``, ``df_totaux`` et les sections
  de facture de ``df`` restent ceux du contrat actuel (63 636,38 €). Le
  scénario est ajouté à ``df`` en colonnes, sur les mêmes lignes (ci-dessous).
- **Part fixe** : +16 005 €/an = 500 kW × b\ :sub:`1` 32,01 €/kW/an (CRE,
  délibération n° 2024-122, annexe 2, HTA LU pointe fixe au 1er novembre
  2024). Les cinq puissances sont égales : tout le fixe porte sur la pointe.
- **Mois facturé** : +1 359,33 € de TURPE (64 995,71 − 63 636,38) ; en
  annuel, +19 514,90 €/an de TURPE + CTA. Ces annuels supposent douze mois
  identiques à janvier.

**La comparaison dans** ``df``

Quand ``hausse_PS_kW`` n'est pas nul, ``df`` garde ses lignes et reçoit des
**colonnes par scénario**, suffixées du nom du scénario (« [+500 kW] »). Le
même exemple, complet :

.. code-block:: python

   import pandas as pd
   from Facture.TURPE import input_Contrat, input_Facture, input_Tarif, TurpeCalculator

   pd.set_option("display.width", 250)
   postes = ["pointe", "HPH", "HCH", "HPB", "HCB"]
   contrat = input_Contrat(domaine_tension="HTA", version_utilisation="LU_pf",
                           cadre_contractuel="CARD",
                           nb_cellules_secours=1, km_secours_souterrain=4.5,
                           **{f"PS_{p}": 5852.2 for p in postes},
                           hausse_PS_kW=500)
   facture = input_Facture(start="2025-01-01", end="2025-01-31",
                           kWh_pointe=344414, kWh_HPH=1029406, kWh_HCH=798947)
   calc = TurpeCalculator(contrat, input_Tarif(c_euro_kWh_HPH=0.1, c_euro_kwh_CSPE_TICFE=0.0225), facture)
   calc.calculate_turpe()

   # colonnes du scénario « +500 kW » à côté de la facture actuelle
   scenario = [c for c in calc.df.columns if "[" in c]
   print(scenario)
   acheminement = calc.df[calc.df["Section"] == "Acheminement (TURPE)"]
   print(acheminement[["Ligne", "Résultat", "Annuel", "Δ Résultat [+500 kW]",
                       "Δ Annuel [+500 kW]", "Effet [+500 kW]"]].to_string(index=False))

Sortie réelle (bibliothèque ``energysystemmodels`` 1b3bb857) :

.. code-block:: text

   ['Entrée(s) [+500 kW]', 'Résultat [+500 kW]', 'Annuel [+500 kW]', 'Δ Résultat [+500 kW]', 'Δ Annuel [+500 kW]', 'Effet [+500 kW]']
                          Ligne  Résultat     Annuel Δ Résultat [+500 kW] Δ Annuel [+500 kW] Effet [+500 kW]
     Composante de Gestion (CG)     40.14     481.68                  0.0                0.0        inchangé
    Composante de Comptage (CC)     29.69     356.28                  0.0                0.0        inchangé
                 CS Fixe Pointe            187328.92                                 16005.0  hausse du coût
             CS Fixe HPH-Pointe                  0.0                                     0.0        inchangé
                CS Fixe HCH-HPH                  0.0                                     0.0        inchangé
                CS Fixe HPB-HCH                  0.0                                     0.0        inchangé
                CS Fixe HCB-HPB                  0.0                                     0.0        inchangé
          = CS Fixe (proratisé)  15910.13  187328.92              1359.33            16005.0  hausse du coût
             CS Variable Pointe  10091.33                             0.0                           inchangé
                CS Variable HPH  23058.69                             0.0                           inchangé
                CS Variable HCH   13582.1                             0.0                           inchangé
            = CS Variable total  46732.12                             0.0                           inchangé
         Dépassement PS (CMDPS)       0.0                             0.0                           inchangé
    Alimentation secours (CACS)     924.3   10882.85                  0.0                0.0        inchangé
   = TOTAL TURPE (acheminement)  63636.38  759835.17              1359.33            16005.0  hausse du coût

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Colonne
     - Contenu
   * - ``Entrée(s) [nom]``
     - Remplie seulement quand l'entrée change : puissances souscrites, kW par
       tranche, assiette de la CTA
   * - ``Résultat [nom]``, ``Annuel [nom]``
     - Montant de la ligne avec la hausse, sur la période et annualisé
   * - ``Δ Résultat [nom]``, ``Δ Annuel [nom]``
     - Écart au contrat actuel
   * - ``Effet [nom]``
     - « hausse du coût », « baisse du coût » ou « inchangé »

Pour voir toute la facture avec le scénario :
``calc.df[["Ligne", "Résultat", "Annuel"] + [c for c in calc.df.columns if "[" in c]]``.
Avec 0 kW (défaut) ou ``None``, ``df`` n'a aucune colonne de plus : il est
identique à celui d'une facture sans simulation.

**Ce qu'on règle**

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Valeur
     - Effet
   * - ``0`` (défaut)
     - Un scénario « +0 kW » identique au contrat : écarts nuls. La facture
       n'est calculée qu'une fois.
   * - ``500``
     - Scénario « +500 kW » ajouté à toutes les plages
   * - ``-200``
     - Une baisse : scénario « -200 kW »
   * - ``None``
     - Facture seule : ``df_simulation_PS`` n'est pas créé
   * - ``calculate_turpe(hausse_PS_kW=x)``
     - L'argument l'emporte sur la valeur du contrat
   * - ``calculate_turpe(courbe_10min=...)``
     - CMDPS recalculée pour chaque scénario depuis la courbe de charge
       (voir la variante précédente)

Variante et cas limite (``# variante`` : l'argument l'emporte ; défaut ;
``None`` ; baisse refusée) :

.. code-block:: python

   from Facture.TURPE import input_Contrat, input_Facture, input_Tarif, TurpeCalculator

   postes = ["pointe", "HPH", "HCH", "HPB", "HCB"]
   def calculateur(**options):
       contrat = input_Contrat(domaine_tension="HTA", version_utilisation="LU_pf",
                               cadre_contractuel="CARD",
                               nb_cellules_secours=1, km_secours_souterrain=4.5,
                               **{f"PS_{p}": 5852.2 for p in postes}, **options)
       facture = input_Facture(start="2025-01-01", end="2025-01-31",
                               kWh_pointe=344414, kWh_HPH=1029406, kWh_HCH=798947)
       return TurpeCalculator(contrat, input_Tarif(c_euro_kWh_HPH=0.1, c_euro_kwh_CSPE_TICFE=0.0225), facture)

   # variante : l'argument de calculate_turpe() l'emporte sur le contrat (ici une baisse)
   calc = calculateur(hausse_PS_kW=500)
   calc.calculate_turpe(hausse_PS_kW=-200)
   print(list(calc.df_simulation_PS["Scénario"]))

   # défaut (0 kW) : un scénario « +0 kW » identique, écarts nuls
   calc = calculateur()
   calc.calculate_turpe()
   print(list(calc.df_simulation_PS["Scénario"]),
         calc.df_simulation_PS["Écart TURPE + CTA annuel (€/an)"].tolist())

   # None : facture seule, pas de simulation
   calc = calculateur(hausse_PS_kW=None)
   calc.calculate_turpe()
   print("df_simulation_PS :", hasattr(calc, "df_simulation_PS"))

   # cas limite : une baisse qui rend une puissance négative est refusée
   try:
       calculateur(hausse_PS_kW=-6000).calculate_turpe()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   ['Contrat actuel', '-200 kW']
   ['Contrat actuel', '+0 kW'] [0.0, 0.0]
   df_simulation_PS : False
   refusé : Baisse de 6000 kW : puissances souscrites négatives {'PS_pointe': -147.80000000000018, 'PS_HPH': -147.80000000000018, 'PS_HCH': -147.80000000000018, 'PS_HPB': -147.80000000000018, 'PS_HCB': -147.80000000000018}.

**Pièges.**

- **La hausse s'ajoute à toutes les plages.** Pour ne relever que certains
  postes (HPB et HCB seulement, par exemple), passez par
  ``simuler_puissances_souscrites(scenarios={...})``.
- **Sans courbe de charge, la CMDPS du scénario reste celle du contrat
  actuel.** Une hausse qui supprime des dépassements est alors pénalisée à
  tort ; passez ``courbe_10min`` pour la recalculer.
- **Une baisse qui rendrait une puissance négative est refusée**
  (``ValueError``) ; une baisse qui casserait l'ordre P\ :sub:`pointe` ≤ … ≤
  P\ :sub:`HCB` aussi.

.. _turpe_rapport_ps_chaudiere:

Rapport : surcoût TURPE d'une chaudière électrique (+500 kW, HTA LU pointe fixe, CARD)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le même calcul, mis en forme de rapport pour un client qui ajoute une
chaudière électrique de 500 kW sur un site HTA LU pointe fixe en CARD de
5 852,2 kW (mois facturé : janvier 2025). Aucun chiffre n'est saisi à la main :
la part fixe vient de ``simuler_puissances_souscrites()``, les prix variables
de la grille TURPE de la date facturée (``df_postes_PS``). Changez la période
de la facture et le rapport prend la grille de cette date (27,30 / 21,60 /
15,10 / 9,50 / 7,00 €/MWh au 1er août 2026).

.. code-block:: python

   """Rapport : impact d'une hausse de puissance souscrite (chaudière électrique) sur le TURPE.

   Toutes les valeurs viennent de la bibliothèque (energysystemmodels >= 202612090005) :
   grille TURPE de la date facturée, simulation simuler_puissances_souscrites().
   """
   from Facture.TURPE import input_Contrat, input_Facture, input_Tarif, TurpeCalculator

   # ---------------------------------------------------------------- données du site
   PS_actuelle_kW = 5852.2
   chaudiere_elec_kW = 500                     # puissance ajoutée par la chaudière
   postes = ["pointe", "HPH", "HCH", "HPB", "HCB"]

   contrat = input_Contrat(domaine_tension="HTA", version_utilisation="LU_pf",
                           cadre_contractuel="CARD",
                           nb_cellules_secours=1, km_secours_souterrain=4.5,
                           **{f"PS_{p}": PS_actuelle_kW for p in postes})
   facture = input_Facture(start="2025-01-01", end="2025-01-31",
                           kWh_pointe=344414, kWh_HPH=1029406, kWh_HCH=798947)
   tarif = input_Tarif(c_euro_kWh_pointe=0.12, c_euro_kWh_HPH=0.12, c_euro_kWh_HCH=0.09)

   # Consommation annuelle de référence (hors chaudière), en MWh : mettez la valeur réelle.
   # None = mois facturé × 12, la même convention que les annuels de la bibliothèque.
   consommation_annuelle_MWh = None

   # ---------------------------------------------------------------- calcul
   calc = TurpeCalculator(contrat, tarif, facture)
   calc.calculate_turpe()
   nom = f"+{chaudiere_elec_kW} kW"
   calc.simuler_puissances_souscrites(
       variations=(),
       scenarios={nom: {f"PS_{p}": PS_actuelle_kW + chaudiere_elec_kW for p in postes}})

   sim = calc.df_simulation_PS.set_index("Scénario")
   par_poste = calc.df_postes_PS.set_index("Poste")
   gestion_comptage = calc.euro_an_CG + calc.euro_an_CC          # inchangés par la PS
   fixe_init_annuel = gestion_comptage + sim.loc["Contrat actuel", "CS fixe annuel (€/an)"]
   fixe_aug_annuel = gestion_comptage + sim.loc[nom, "CS fixe annuel (€/an)"]
   surcout_fixe_annuel = fixe_aug_annuel - fixe_init_annuel

   prix = par_poste["Prix variable avant (€/MWh)"]               # grille de la date facturée
   tarif_pointe_MWh, tarif_HPH_MWh, tarif_HCH_MWh, tarif_HPB_MWh, tarif_HCB_MWh = (
       prix[p] for p in ["Pointe", "HPH", "HCH", "HPB", "HCB"])

   if consommation_annuelle_MWh is None:
       kWh_mois = sum(getattr(facture, f"kWh_{p}") or 0 for p in postes)
       consommation_annuelle_MWh = kWh_mois * 12 / 1000
       origine_conso = "mois facturé × 12"
   else:
       origine_conso = "valeur saisie"
   effet_par_MWh = surcout_fixe_annuel / consommation_annuelle_MWh

   grille = calc.get_TURPE_coef(facture, contrat.version_utilisation, contrat.domaine_tension)
   libelle_grille = f"{grille['TURPE']} {contrat.domaine_tension} {contrat.version_utilisation}, grille du {grille['start_date']}"

   def fr(x, d=2):
       """Nombre au format français : 188 166,88."""
       return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")


   report_text = f"""======================================================================
   RAPPORT DYNAMIQUE : IMPACT DU CHANGEMENT DE PUISSANCE SOUSCRITE SUR UNE ANNÉE
   ======================================================================

   Dans le cadre de l'intégration d'une nouvelle chaudière électrique,
   la puissance souscrite (PS) a été augmentée de +{chaudiere_elec_kW} kW
   (passant de {fr(PS_actuelle_kW, 1)} kW à {fr(PS_actuelle_kW + chaudiere_elec_kW, 1)} kW).

   Cette analyse isole strictement les coûts d'acheminement Enedis (TURPE uniquement)
   et exclut totalement la fourniture d'énergie et les taxes.

   1. IMPACT SUR LA PART FIXE ANNUELLE D'ACHEMINEMENT (Soutirage fixe, Gestion & Comptage) :
      - Avant : {fr(fixe_init_annuel, 2)} € / an
      - Après : {fr(fixe_aug_annuel, 2)} € / an
      - DELTA : +{fr(surcout_fixe_annuel, 2)} € / an (Surcoût fixe net)

   2. STRUCTURE DE LA PART VARIABLE D'ACHEMINEMENT (Coût unitaire d'acheminement par MWh) :
      Puisque le coût variable total dépend strictement des volumes réels consommés,
      voici les barèmes d'acheminement de la composante de soutirage variable d'Enedis ({libelle_grille}) :
      - Heures de Pointe : {fr(tarif_pointe_MWh, 2)} €/MWh
      - Heures Pleines Haute Saison (HPH) : {fr(tarif_HPH_MWh, 2)} €/MWh
      - Heures Creuses Haute Saison (HCH) : {fr(tarif_HCH_MWh, 2)} €/MWh
      - Heures Pleines Basse Saison (HPB) : {fr(tarif_HPB_MWh, 2)} €/MWh
      - Heures Creuses Basse Saison (HCB) : {fr(tarif_HCB_MWh, 2)} €/MWh
      La hausse de PS ne modifie pas ces prix (Δ {fr(par_poste.loc['Total', f'Δ prix variable ({nom}) (€/MWh)'])} €/MWh).

   3. BILAN GLOBAL ANNUEL SUR LA PART FIXE D'ACHEMINEMENT (TURPE uniquement) :
      L'augmentation de la puissance souscrite se traduit par un coût fixe additionnel de {fr(surcout_fixe_annuel, 2)} € / an.
      Tout surcoût variable d'acheminement supplémentaire proviendra uniquement de la consommation propre à votre nouvelle chaudière électrique valorisée selon les tarifs unitaires ci-dessus (par exemple {fr(tarif_HPH_MWh, 2)} €/MWh en HPH).

   4. ANALYSE UNITAIRE DE L'EFFET FIXE (Ramené au MWh sur la base de consommation courante) :
      - Consommation annuelle de référence (hors chaudière) : {fr(consommation_annuelle_MWh, 3)} MWh ({origine_conso})
      - Incidence unitaire de la hausse de la part fixe sur la base actuelle : {fr(effet_par_MWh, 4)} €/MWh
   ======================================================================"""

   print(report_text)

Sortie réelle (``energysystemmodels`` 202612090005, grilles du commit 8747ca21) :

.. code-block:: text

   ======================================================================
   RAPPORT DYNAMIQUE : IMPACT DU CHANGEMENT DE PUISSANCE SOUSCRITE SUR UNE ANNÉE
   ======================================================================

   Dans le cadre de l'intégration d'une nouvelle chaudière électrique,
   la puissance souscrite (PS) a été augmentée de +500 kW
   (passant de 5 852,2 kW à 6 352,2 kW).

   Cette analyse isole strictement les coûts d'acheminement Enedis (TURPE uniquement)
   et exclut totalement la fourniture d'énergie et les taxes.

   1. IMPACT SUR LA PART FIXE ANNUELLE D'ACHEMINEMENT (Soutirage fixe, Gestion & Comptage) :
      - Avant : 188 166,88 € / an
      - Après : 204 171,88 € / an
      - DELTA : +16 005,00 € / an (Surcoût fixe net)

   2. STRUCTURE DE LA PART VARIABLE D'ACHEMINEMENT (Coût unitaire d'acheminement par MWh) :
      Puisque le coût variable total dépend strictement des volumes réels consommés,
      voici les barèmes d'acheminement de la composante de soutirage variable d'Enedis (TURPE 6 HTA LU_pf, grille du 2024-11-01) :
      - Heures de Pointe : 29,30 €/MWh
      - Heures Pleines Haute Saison (HPH) : 22,40 €/MWh
      - Heures Creuses Haute Saison (HCH) : 17,00 €/MWh
      - Heures Pleines Basse Saison (HPB) : 6,50 €/MWh
      - Heures Creuses Basse Saison (HCB) : 4,90 €/MWh
      La hausse de PS ne modifie pas ces prix (Δ 0,00 €/MWh).

   3. BILAN GLOBAL ANNUEL SUR LA PART FIXE D'ACHEMINEMENT (TURPE uniquement) :
      L'augmentation de la puissance souscrite se traduit par un coût fixe additionnel de 16 005,00 € / an.
      Tout surcoût variable d'acheminement supplémentaire proviendra uniquement de la consommation propre à votre nouvelle chaudière électrique valorisée selon les tarifs unitaires ci-dessus (par exemple 22,40 €/MWh en HPH).

   4. ANALYSE UNITAIRE DE L'EFFET FIXE (Ramené au MWh sur la base de consommation courante) :
      - Consommation annuelle de référence (hors chaudière) : 26 073,204 MWh (mois facturé × 12)
      - Incidence unitaire de la hausse de la part fixe sur la base actuelle : 0,6138 €/MWh
   ======================================================================

Vérification à la main : 500 kW × b\ :sub:`1` 32,01 €/kW/an = **16 005 €/an**
(CRE, délibération n° 2024-122, annexe 2, HTA LU pointe fixe au 1er novembre
2024) ; 16 005 / 26 073,204 MWh = 0,6138 €/MWh. La consommation annuelle
« mois facturé × 12 » surestime l'année quand le mois est un mois d'hiver :
renseignez ``consommation_annuelle_MWh`` avec la valeur réelle.

.. _turpe_cta_date:

Variante : la CTA suit la date, pas la grille
---------------------------------------------

Le taux de CTA sur la part fixe de distribution est passé de 21,93 % à 15 %
au 1er février 2026 (arrêté du 28 janvier 2026), en cours de grille TURPE 7.
La bibliothèque le choisit d'après la date de la facture :

.. code-block:: python

   from Facture.TURPE import input_Contrat, TurpeCalculator, input_Facture, input_Tarif

   contrat = input_Contrat(domaine_tension="HTA", version_utilisation="CU_pf",
                           PS_pointe=250, PS_HPH=250, PS_HCH=250, PS_HPB=250, PS_HCB=250)
   tarif = input_Tarif(c_euro_kwh_CSPE_TICFE=0.0225)

   # même grille TURPE 7, trois mois d'hiver : le taux de CTA suit la date
   for debut, fin in (("2026-01-01", "2026-01-31"), ("2026-02-01", "2026-02-28"),
                      ("2026-01-15", "2026-02-14")):
       facture = input_Facture(start=debut, end=fin, kWh_HPH=50000, kWh_HCH=30000)
       calc = TurpeCalculator(contrat, tarif, facture)
       calc.calculate_turpe()
       print(f"{debut} au {fin} : assiette {calc.euro_eligible_CTA:7.2f} EUR, "
             f"taux {calc.taux_CTA_applique:.2%}, CTA {calc.euro_CTA:6.2f} EUR")

Sortie réelle (lignes intermédiaires résumées) :

.. code-block:: text

   …
   2026-01-01 au 2026-01-31 : assiette  373.65 EUR, taux 21.93%, CTA  81.94 EUR
   …
   2026-02-01 au 2026-02-28 : assiette  344.04 EUR, taux 15.00%, CTA  51.61 EUR
   …
   2026-01-15 au 2026-02-14 : assiette  373.65 EUR, taux 15.00%, CTA  56.05 EUR

Janvier est à 21,93 %, février à 15 %. La troisième facture, du 15 janvier au
14 février, prend **15 % sur toute la période** : voir le piège 3 ci-dessous.

Variante : une facture à cheval sur deux grilles
------------------------------------------------

Un relevé du 15 juillet au 14 août 2025 chevauche l'entrée en vigueur de la
grille TURPE 7 (1er août 2025). En BT > 36 kVA, la facture est découpée à
cette date ; en HTA, elle est refusée :

.. code-block:: python

   from Facture.TURPE import (input_Contrat, TurpeCalculator, input_Facture, input_Tarif,
                              GrilleTURPEIntrouvableError)

   tarif = input_Tarif(c_euro_kwh_CSPE_TICFE=0.0225)
   # relevé du 15/07 au 14/08/2025 : la grille TURPE 7 prend effet le 01/08
   facture = input_Facture(start="2025-07-15", end="2025-08-14", kWh_HPB=20000, kWh_HCB=10000)

   # BT > 36 kVA : la facture est découpée à la date d'effet de la nouvelle grille
   bt = input_Contrat(domaine_tension="BT > 36 kVA", version_utilisation="CU",
                      PS_HPH=140, PS_HCH=140, PS_HPB=140, PS_HCB=140)
   calc = TurpeCalculator(bt, tarif, facture)
   calc.calculate_turpe()
   for debut, fin, grille in calc.segments:
       print(f"BT > 36 kVA : {debut} -> {fin}  {grille['TURPE']}")
   print(f"BT > 36 kVA : TURPE {calc.euro_TURPE} EUR")

   # HTA : pas de règle de découpage établie, la facture est refusée
   hta = input_Contrat(domaine_tension="HTA", version_utilisation="CU_pf",
                       PS_pointe=250, PS_HPH=250, PS_HCH=250, PS_HPB=250, PS_HCB=250)
   try:
       TurpeCalculator(hta, tarif, facture).calculate_turpe()
   except GrilleTURPEIntrouvableError as e:
       print("HTA refusée :", str(e)[:60], "…")
       print("…", str(e)[str(e).index("découpez"):])

Sortie réelle (lignes intermédiaires résumées) :

.. code-block:: text

   BT > 36 kVA : 2025-07-15 -> 2025-07-31  TURPE 6
   BT > 36 kVA : 2025-08-01 -> 2025-08-14  TURPE 7
   BT > 36 kVA : TURPE 899.44 EUR
   HTA refusée : Aucune grille TURPE HTA / CU_pf / contrat unique ne couvre t …
   … découpez-la en 2025-07-15 → 2025-07-31 et 2025-08-01 → 2025-08-14.

En BT > 36 kVA, les kWh sont répartis au prorata des jours entre les deux
grilles, comme sur une facture réelle de fournisseur (août 2026). Ailleurs,
aucune facture réelle n'a encore établi la règle : le message donne la date
où découper, et il faut calculer les deux morceaux séparément.

.. _turpe_accise_tarifs_reduits:

Accise sur l'électricité : tarif normal et tarifs réduits
---------------------------------------------------------

L'accise sur l'électricité (ex-CSPE / TICFE) se paie au MWh consommé. Son taux
dépend de la **catégorie fiscale du site**, pas de la grille TURPE. Un site
industriel peut bénéficier d'un **tarif réduit** s'il remplit une condition
d'**intensité énergétique en valeur ajoutée** (coût de l'électricité rapporté
à la valeur ajoutée), attestée auprès de son fournisseur.

**Source** (relue) : DGFiP, tableau « Accise sur l'électricité » 2026
(impots.gouv.fr, ``table_accise_electricite_2026.pdf``), articles L312-37
(tarifs normaux) et L312-65 / L312-71 / L312-72 (tarifs réduits) du code des
impositions sur les biens et services (CIBS).

**Les taux que la bibliothèque applique** (€/MWh) :

.. list-table::
   :header-rows: 1
   :widths: 30 14 22 34

   * - ``tarif_reduit_accise``
     - Code DGFiP
     - Condition d'intensité
     - Taux
   * - ``None`` (tarif normal)
     - —
     - —
     - PME et haute puissance : 25,79 (08/2025 – 01/2026), 26,58 (02 – 07/2026),
       26,35 (08/2026 – 01/2027) ; ménages et assimilés (BT ≤ 36 kVA) : 29,98,
       30,85, 30,62
   * - ``"grand consommateur"``
     - E23
     - ≥ 0,5 %
     - 5,50 à compter du 01/01/2026
   * - ``"électro-sensible"``
     - E24
     - ≥ 2,25 %
     - 3,00 à compter du 01/01/2026
   * - ``"électro-intensif"``
     - E25 (E08 avant 2026)
     - ≥ 6,75 %
     - 0,50
   * - ``"concurrence internationale"``
     - E30 (E11 à E13 avant 2026)
     - ≥ 0,5 %, secteur exposé
     - 0,50

Les tarifs normaux incluent la majoration ZNI depuis le 01/08/2025 (L312-37-1).
Avant le 1er janvier 2026, tous les tarifs réduits industriels valaient
0,50 €/MWh, et les profils « électro-sensible » et « grand consommateur »
n'existaient pas.

**Exemple : la même facture HTA de mars 2026 (900 MWh) selon le profil du
site.**

.. code-block:: python

   from Facture.TURPE import input_Contrat, input_Facture, input_Tarif, TurpeCalculator

   postes = ["pointe", "HPH", "HCH", "HPB", "HCB"]
   def facture_mars_2026(tarif_reduit_accise=None, taux_saisi=None):
       contrat = input_Contrat(domaine_tension="HTA", version_utilisation="LU_pf",
                               cadre_contractuel="CARD",
                               **{f"PS_{p}": 2000 for p in postes},
                               tarif_reduit_accise=tarif_reduit_accise)
       facture = input_Facture(start="2026-03-01", end="2026-03-31",
                               kWh_pointe=150000, kWh_HPH=450000, kWh_HCH=300000)
       calc = TurpeCalculator(contrat, input_Tarif(c_euro_kwh_CSPE_TICFE=taux_saisi), facture)
       calc.calculate_turpe(hausse_PS_kW=None)
       return calc

   print(f"{'profil':28s} {'EUR/MWh':>8s} {'accise EUR':>11s}  source")
   for profil in [None, "grand consommateur", "électro-sensible",
                  "électro-intensif", "concurrence internationale"]:
       c = facture_mars_2026(tarif_reduit_accise=profil)
       print(f"{str(profil):28s} {1000 * c.c_euro_kwh_CSPE_TICFE_applique:8.2f} "
             f"{c.euro_CSPE_TICFE:11.2f}  {c.source_accise}")

   c = facture_mars_2026(taux_saisi=0.0)          # exonération : taux de la facture saisi
   print(f"{'saisi 0 (exonération)':28s} {1000 * c.c_euro_kwh_CSPE_TICFE_applique:8.2f} "
         f"{c.euro_CSPE_TICFE:11.2f}  {c.source_accise}")

Sortie réelle (bibliothèque ``energysystemmodels`` e33f17fd) :

.. code-block:: text

   profil                        EUR/MWh  accise EUR  source
   None                            26.58    23922.00  tarif normal PME
   grand consommateur               5.50     4950.00  tarif réduit grand consommateur (E23, L312-65 / L312-71)
   électro-sensible                 3.00     2700.00  tarif réduit électro-sensible (E24, L312-65 / L312-71)
   électro-intensif                 0.50      450.00  tarif réduit électro-intensif (E25, L312-65 / L312-71)
   concurrence internationale       0.50      450.00  tarif réduit concurrence internationale (E30, L312-65 / L312-72)
   saisi 0 (exonération)            0.00        0.00  saisi

Ce qu'il faut lire :

- **Sans profil**, le site paie le tarif normal PME : 26,58 €/MWh, soit
  23 922 € sur le mois. Un électro-intensif paie 450 € : **53 fois moins**.
- ``source_accise`` dit d'où vient le taux : « tarif normal PME », « tarif
  réduit … (code, articles) », « saisi », ou « grille TURPE x, non vérifié »
  pour une facture d'avant le 01/08/2025.
- **Un taux saisi l'emporte toujours** sur le profil. C'est la voie pour les
  cas que les profils ne couvrent pas : exonérations (E01 à E07, E20 : 0 €/MWh),
  centres de stockage de données (E16 : 10,00 €/MWh en 2026), transports
  (E15, E19 : 0,50), aérodromes (E17 : 5,50)… Saisissez alors le taux de la
  facture.

**Variante et cas limites** : une facture à cheval sur un changement de tarif
est calculée au prorata des jours (détail dans ``accise_morceaux``) ; au-delà
du dernier tarif publié (31/01/2027), le dernier tarif est **prolongé** et
signalé ; un profil qui n'existait pas à la date de la facture est refusé.

.. code-block:: python

   from Facture.TURPE import input_Contrat, input_Facture, input_Tarif, TurpeCalculator

   postes = ["pointe", "HPH", "HCH", "HPB", "HCB"]
   def calcul(debut, fin, profil=None):
       contrat = input_Contrat(domaine_tension="HTA", version_utilisation="LU_pf",
                               cadre_contractuel="CARD", **{f"PS_{p}": 2000 for p in postes},
                               tarif_reduit_accise=profil)
       facture = input_Facture(start=debut, end=fin, kWh_HPB=600000, kWh_HCB=300000)
       calc = TurpeCalculator(contrat, input_Tarif(), facture)
       calc.calculate_turpe(hausse_PS_kW=None)
       return calc

   # variante : une facture à cheval sur le 1er février 2026 (25,79 puis 26,58 EUR/MWh)
   c = calcul("2026-01-16", "2026-02-15")
   print(f"taux moyen {1000 * c.c_euro_kwh_CSPE_TICFE_applique:.4f} EUR/MWh")
   for debut, fin, taux, libelle in c.accise_morceaux:
       print(f"  {debut} au {fin} : {taux:.2f} EUR/MWh ({libelle})")

   # au-delà du dernier tarif publié (31/01/2027) : dernier tarif prolongé, signalé
   import warnings
   with warnings.catch_warnings(record=True) as alertes:
       warnings.simplefilter("always")
       c = calcul("2027-01-01", "2027-12-31")
   print(f"2027 : {1000 * c.c_euro_kwh_CSPE_TICFE_applique:.2f} EUR/MWh, {c.source_accise}")
   print("alerte :", alertes[-1].category.__name__)

   # cas limite refusé : un profil qui n'existait pas à la date de la facture
   try:
       calcul("2025-09-01", "2025-09-30", "électro-sensible")
   except ValueError as e:
       print("refusé :", str(e)[:150], "…")

Sortie réelle :

.. code-block:: text

   taux moyen 26.1723 EUR/MWh
     2026-01-16 au 2026-01-31 : 25.79 EUR/MWh (PME)
     2026-02-01 au 2026-02-15 : 26.58 EUR/MWh (PME)
   2027 : 26.35 EUR/MWh, tarif normal PME, dernier tarif prolongé (non officiel)
   alerte : AcciseNonVerifieeWarning
   refusé : Accise électricité : aucun tarif réduit « électro-sensible » publié pour toute la période 2025-09-01 au 2025-09-30 (tableau DGFiP : 2026-01-01 au 2027 …

**Pièges.**

- **Au-delà du 31/01/2027, le taux n'est pas officiel** : le tarif du
  1er février 2027 n'est pas encore publié, la bibliothèque prolonge le
  dernier (26,35 €/MWh en PME, ou le tarif réduit du profil), lève
  ``AcciseNonVerifieeWarning`` et ajoute « dernier tarif prolongé (non
  officiel) » à ``source_accise`` et à la colonne ``Source`` de ``df``. Pour
  une étude 2027, c'est une hypothèse ; pour une facture réelle, saisissez son
  taux.
- **Le profil est une déclaration fiscale**, pas une option de calcul : il
  suppose que le site a attesté son intensité énergétique auprès de son
  fournisseur. Pour un audit, vérifiez le code tarif imprimé sur la facture.
- **Catégorie par défaut** : BT ≤ 36 kVA → « ménages et assimilés », sinon
  « PME » (même taux que « haute puissance » depuis le 01/08/2025).

Pièges
------

1. **Facture à cheval sur deux grilles.** En BT > 36 kVA, elle est découpée à
   la date d'effet de la nouvelle grille (depuis le 26/10/2026). Dans les
   autres domaines, elle lève ``GrilleTURPEIntrouvableError`` ; le message
   donne la date où la découper. Contrôlez ``calc.segments``.
2. **Grilles qui se chevauchent.** Si plusieurs grilles couvrent la période,
   la plus récente (date d'effet la plus tardive) l'emporte ; deux grilles de
   même date d'effet lèvent ``GrilleTURPEAmbigueError``. Avant le 28/09/2026,
   la première du fichier l'emportait. Contrôlez la ligne « Grille
   tarifaire » de ``calc.df_contrat``.
3. **Accise.** Sans taux saisi, une facture qui finit à partir du 01/08/2025
   est taxée au **tarif normal** DGFiP de sa catégorie : un site au tarif
   réduit doit le déclarer (``tarif_reduit_accise``) ou saisir son taux, sinon
   l'accise est surestimée d'un facteur 5 à 50. Avant le 01/08/2025, le taux
   vient de la grille, n'est pas sourcé (0,0005 à 0,0337 EUR/kWh selon la
   grille) et ``AcciseNonVerifieeWarning`` le rappelle : saisissez le taux de la
   facture. Le taux retenu s'applique partout : ligne accise, total des taxes,
   total HTVA et graphiques (:ref:`turpe_accise_tarifs_reduits`).
4. **Poste pointe en BT.** Les grilles BT ont quatre postes : des
   ``kWh_pointe`` saisis lèvent une ``ValueError`` (reportez-les en HPH) ; voir
   :doc:`exemples/exemple_bt_m36_cu4`.
5. **Gestion et comptage.** Pour un mois de 28 à 31 jours, CG et CC valent le
   douzième de l'annuel ; hors de cette plage, le prorata au jour. Le total
   TURPE est la somme des lignes de ``df_acheminement`` (depuis le 28/09/2026 ;
   il reproratisait auparavant CG et CC au jour). Si votre fournisseur
   facture au jour ou au mois, dites-le par ``facturation_fixe``.
6. **CTA d'une facture à cheval sur le 1er février 2026.** Avec
   ``facturation_fixe`` à ``None`` ou ``"mois"``, une facture de 28 à 31 jours
   prend le taux du **dernier jour** sur toute la période : du 15/01 au
   14/02/2026, 15 % au lieu de 21,93 % sur la moitié des jours (voir
   :ref:`turpe_cta_date`). Avec ``facturation_fixe="jour"``, le taux est la
   moyenne jour par jour. Défaut signalé dans ``BUGS_LIB.md``.
7. **Lignes de calcul.** Depuis la version 202612090003, ``calculate_turpe()``
   n'imprime plus ses calculs intermédiaires : ils passent par le module
   ``logging`` (niveau DEBUG, logger ``Facture.TURPE``). Les colonnes
   « Calcul » et « Source » de ``calc.df`` en sont la version lisible.

Exemples par option tarifaire
-----------------------------

.. toctree::
   :maxdepth: 1
   :titlesonly:

   exemples/exemple_hta_cu_pf
   exemples/exemple_hta_cu_pm
   exemples/exemple_hta_lu_pf
   exemples/exemple_hta_lu_pm

   exemples/exemple_bt_m36_cu4
   exemples/exemple_bt_p36_cu
   exemples/exemple_bt_p36_cu_facture_reelle
   

.. admonition:: Validation : facture réelle BT > 36 kVA, relue
   :class: validation

   **Source** : facture d'électricité d'un fournisseur, contrat unique
   BT > 36 kVA CU, 140 kVA, relevé du 09/12/2025 au 09/01/2026, 10 742 kWh ;
   grille TURPE 7 (délibération CRE n° 2025-78). **Montage** :
   ``facturation_fixe="mois"``, accise de la facture saisie.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié (facture)
        - Modèle
        - Écart
      * - Accès au réseau (TURPE)
        - 951,55 EUR
        - 951,55
        - 0
      * - CTA
        - 54,21 EUR
        - 54,21
        - 0
      * - Total TTC
        - 2 860,14 EUR
        - 2 860,14
        - 0

   **Conclusion.** Chaque montant imprimé est reproduit au centime (détail :
   :doc:`exemples/exemple_bt_p36_cu_facture_reelle`). En HTA longue utilisation,
   l'acheminement d'une facture d'avril 2023 est aussi retrouvé au centime
   (:doc:`guide_audit_facture`, section 10.3.7). Le BT < 36 kVA n'est pas encore
   confronté à une facture réelle.
