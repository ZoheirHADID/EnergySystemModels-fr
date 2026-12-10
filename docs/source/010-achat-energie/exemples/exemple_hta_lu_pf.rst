Exemple HTA — LU à pointe fixe
------------------------------

**Contexte** : un poste HTA souscrit en **LU_pf** (longue utilisation, pointe
fixe) à 500 kW, presque à l'arrêt en février 2025 (10 kWh par poste) et qui a
légèrement dépassé sa puissance souscrite en heures pleines de saison basse. Le
cas isole ce que coûte un raccordement **qui ne consomme pas** : la part fixe
du TURPE et la pénalité de dépassement.

.. code-block:: python

   from Facture.TURPE import input_Contrat, TurpeCalculator, input_Facture, input_Tarif

   contrat = input_Contrat(
       domaine_tension="HTA",
       PS_pointe=500, PS_HPH=500, PS_HCH=500, PS_HPB=500, PS_HCB=500,   # kW
       version_utilisation="LU_pf",
       pourcentage_ENR=0,
   )
   tarif = input_Tarif(
       c_euro_kWh_pointe=0.13,
       c_euro_kWh_HPB=0.11,
       c_euro_kWh_HCB=0.09,
       c_euro_kWh_HPH=0.12,
       c_euro_kWh_HCH=0.10,
       c_euro_kwh_CSPE_TICFE=0.02250,        # accise saisie (remplace celle de la grille)
       c_euro_kWh_certif_capacite_pointe=0.001,
       c_euro_kWh_certif_capacite_HPH=0.001,
       c_euro_kWh_certif_capacite_HCH=0.001,
       c_euro_kWh_certif_capacite_HPB=0.001,
       c_euro_kWh_certif_capacite_HCB=0.001,
       c_euro_kWh_ENR=0.01,
       c_euro_kWh_ARENH=0.042,
   )
   facture = input_Facture(
       start="2025-02-01",
       end="2025-02-28",
       heures_depassement=0,
       depassement_PS_HPB=10,     # somme des carrés des dépassements 10 min en HPB (kW²)
       kWh_pointe=0,
       kWh_HPH=10,
       kWh_HCH=10,
       kWh_HPB=10,
       kWh_HCB=10,
   )
   turpe_calculator = TurpeCalculator(contrat, tarif, facture)
   turpe_calculator.calculate_turpe()
   print(turpe_calculator.df_totaux.to_string(index=False))

   turpe_calculator.plot()          # répartition fourniture / TURPE / taxes
   turpe_calculator.plot_detail()   # cascades détaillées

Sortie réelle (étapes intermédiaires ``euro_…`` résumées par « … ») :

.. code-block:: text

   …
                         Ligne                    Formule Entrée(s) Coefficient  Résultat Annuel
                    Fourniture                                                       5.92
          Acheminement (TURPE)                                                    1393.69
        Taxes et contributions                                                     306.00
                  = Total HTVA Fourniture + TURPE + Taxes                         1705.61
                       TVA 20%           Total_HTVA x 20%                          341.12
                   = Total TTC                 HTVA + TVA                         2046.73
           Coût HTVA (EUR/MWh)           Total_HTVA / MWh  0.04 MWh              42640.25
     Coût fourniture (EUR/MWh)           Fourniture / MWh                          148.00
   Coût distribution (EUR/MWh)                TURPE / MWh                        34842.25
          Coût taxes (EUR/MWh)                Taxes / MWh                         7650.00

Les trois sections se somment au total HTVA : 5,92 + 1 393,69 + 306,00 =
1 705,61 EUR. La fourniture n'inclut pas d'ENR : ``pourcentage_ENR=0``, le prix
``c_euro_kWh_ENR`` ne s'applique à aucun kWh.

Avec 40 kWh consommés, la facture est presque entièrement fixe : le coût
unitaire en EUR/MWh n'a pas de sens ici. Pour un site en activité, voir
:doc:`exemple_hta_lu_pm`.

Figures produites par l'exemple
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les figures ci-dessous sont les tracés de ``turpe_calculator.plot()``
et ``turpe_calculator.plot_detail()`` pour les données de l'exemple.

.. figure:: ../../images/010_turpe_hta_lu_pf_plot.svg
   :alt: Répartition Fourniture TURPE Taxes pour l'exemple HTA LU pointe fixe
   :align: center

   Répartition HTVA entre fourniture, acheminement TURPE et taxes.

.. figure:: ../../images/010_turpe_hta_lu_pf_plot_detail.svg
   :alt: Détail des composantes de facture pour l'exemple HTA LU pointe fixe
   :align: center

   Cascades détaillées par composante de fourniture, distribution et taxes.

Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :widths: 28 44 28
   :header-rows: 1

   * - Entrée
     - Effet
     - Plage usuelle
   * - ``depassement_PS_pointe`` … ``depassement_PS_HCB``
     - **Somme des carrés** des dépassements 10 minutes du mois (kW²) ; le calcul en prend la racine : CMDPS = Σ 0,04 × b × √(entrée)
     - 0 si la souscription couvre l'appel
   * - ``c_euro_kwh_CSPE_TICFE``
     - Accise saisie ; prioritaire sur le taux de la grille
     - taux légal en vigueur
   * - ``cadre_contractuel``
     - ``"contrat unique"``, ``"CARD"`` ou ``"injection"`` (LU_pf seulement)
     - ``"contrat unique"``
   * - ``nb_cellules_secours``, ``km_secours_aerien``, ``km_secours_souterrain``
     - Alimentation de secours (composante CACS) ; prix à 0 dans les grilles livrées
     - 0

Variante : sans dépassement
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # variante : même mois, sans dépassement de puissance
   facture_ok = input_Facture(
       start="2025-02-01", end="2025-02-28",
       kWh_HPH=10, kWh_HCH=10, kWh_HPB=10, kWh_HCB=10,
   )
   calc_ok = TurpeCalculator(contrat, tarif, facture_ok)
   calc_ok.calculate_turpe()

   print(f"CMDPS avec 10 kW de dépassement : {turpe_calculator.euro_mois_CMDPS:.2f} EUR")
   print(f"CMDPS sans dépassement          : {calc_ok.euro_mois_CMDPS:.2f} EUR")
   print(f"TURPE du mois : {turpe_calculator.euro_TURPE:.2f} -> {calc_ok.euro_TURPE:.2f} EUR")

Sortie réelle (étapes intermédiaires résumées par « … ») :

.. code-block:: text

   …
   CMDPS avec 10 kW de dépassement : 1.92 EUR
   CMDPS sans dépassement          : 0.00 EUR
   TURPE du mois : 1393.69 -> 1391.77 EUR

Une somme de carrés de 10 kW² (par exemple un seul pas de 10 minutes à
3,2 kW au-dessus de la souscription) coûte 0,04 × 15,18 × √10 = 1,92 EUR.

Contrôle
~~~~~~~~

L'acheminement refait à la main, avec les coefficients relus dans le texte officiel :

.. code-block:: python

   # coefficients recopiés de la délibération, pas de la bibliothèque
   b = [34.48, 31.12, 18.61, 15.18, 14.19]      # €/kW/an
   c = [3.16, 2.41, 1.83, 0.70, 0.53]           # c€/kWh
   P = [500] * 5
   E = [0, 10, 10, 10, 10]
   gestion, comptage = 440.76, 383.76           # €/an

   fixe_an = b[0] * P[0] + sum(b[i] * (P[i] - P[i - 1]) for i in range(1, len(P)))
   a_la_main = {
       "Gestion et comptage": (gestion + comptage) / 12,
       "Soutirage fixe": fixe_an * 28 / 365,
       "Soutirage variable": sum(ci * ei for ci, ei in zip(c, E)) / 100,
       "Dépassement": 0.04 * b[3] * 10 ** 0.5,                     # somme des carrés : 10 kW²
   }
   modele = {
       "Gestion et comptage": turpe_calculator.euro_CG + turpe_calculator.euro_CC,
       "Soutirage fixe": turpe_calculator.euro_CS_fixe,
       "Soutirage variable": turpe_calculator.euro_CS_variable,
       "Dépassement": turpe_calculator.euro_mois_CMDPS,
   }
   for ligne, euros in a_la_main.items():
       print(f"{ligne} : {euros:.2f} à la main, {modele[ligne]:.2f} par la bibliothèque")
   print(f"Acheminement : {sum(a_la_main.values()):.2f} à la main, {turpe_calculator.euro_TURPE:.2f} par la bibliothèque")

Sortie réelle :

.. code-block:: text

   Gestion et comptage : 68.71 à la main, 68.71 par la bibliothèque
   Soutirage fixe : 1322.52 à la main, 1322.52 par la bibliothèque
   Soutirage variable : 0.55 à la main, 0.54 par la bibliothèque
   Dépassement : 1.92 à la main, 1.92 par la bibliothèque
   Acheminement : 1393.70 à la main, 1393.69 par la bibliothèque

.. admonition:: Validation : délibération de la CRE, recalcul à la main
   :class: validation

   **Sources.** Coefficients au 1er février 2025 : `délibération CRE n° 2025-08 <https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf>`__, p. 6, 9 et 10. Formules : `brochure Enedis au 01/08/2026 <https://www.enedis.fr/media/4717/download>`__, p. 10 et 11.

   **Montage.** Mêmes puissances et mêmes kWh que l'exemple. Gestion et comptage au douzième, soutirage fixe sur
   28 jours : c'est la règle par défaut de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 43 19 19 19

      * - Ligne (EUR HTVA)
        - À la main
        - Bibliothèque
        - Écart
      * - Gestion et comptage
        - 68,71
        - 68,71
        - nul
      * - Soutirage fixe
        - 1 322,52
        - 1 322,52
        - nul
      * - Soutirage variable
        - 0,55
        - 0,54
        - −0,01
      * - Dépassement
        - 1,92
        - 1,92
        - nul
      * - Acheminement
        - 1 393,70
        - 1 393,69
        - −0,01

   **Conclusion.** La grille et la formule d'acheminement sont justes, au centime près. Le découpage au jour ou au
   mois dépend du fournisseur : voir :doc:`exemple_bt_p36_cu_facture_reelle`, comparée à une vraie facture. Les prix
   de fourniture et l'accise sont des données saisies ; le taux de la CTA n'est pas contrôlé ici.

Pièges
~~~~~~

1. **Grilles qui se chevauchent.** Quand plusieurs grilles couvrent la
   période, la plus récente l'emporte ; deux grilles de même date d'effet
   lèvent ``GrilleTURPEAmbigueError``. Avant le 28/09/2026 la première du
   fichier l'emportait : d'août à décembre 2025, une facture LU_pf recevait la
   grille TURPE 6 au lieu du TURPE 7 (en vigueur le 1er août 2025,
   délibération CRE n° 2025-78). Contrôlez la ligne « Grille tarifaire » de
   ``turpe_calculator.df_contrat``.
2. **Dépassements HTA en kW², pas en kW ni en heures.** ``depassement_PS_<poste>``
   attend la somme des carrés des dépassements relevés au pas de 10 minutes ;
   saisir un dépassement en kW sous-estime la pénalité. ``heures_depassement``
   ne sert qu'en BT > 36 kVA.
3. **Accise saisie.** ``c_euro_kwh_CSPE_TICFE=0.02250`` s'applique à la ligne
   accise de ``df_taxes`` **et** au total des taxes (40 kWh × 0,0225 =
   0,90 EUR). Jusqu'au 28/09/2026, la ligne « Taxes et contributions » gardait
   le taux de la grille et les sections ne se sommaient pas au total HTVA.
4. **Gestion et comptage au douzième.** Sur une facture de 28 à 31 jours, CG
   et CC valent le douzième de l'annuel, et le total TURPE est la somme des
   lignes de ``df_acheminement``.
5. **Puissances croissantes.** Le TURPE impose Pointe ≤ HPH ≤ HCH ≤ HPB ≤ HCB. La bibliothèque ne le vérifie
   pas : une puissance qui baisse d'un poste au suivant donne un montant faux, sans message.

Voir aussi : :doc:`../contrat_electricite`, :doc:`exemple_hta_cu_pf`.
