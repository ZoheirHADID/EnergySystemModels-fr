Exemple HTA — LU à pointe mobile
--------------------------------

**Contexte** : une usine chimique raccordée en HTA (20 kV), en fonctionnement
continu, option **LU_pm** (longue utilisation, pointe mobile), puissance
souscrite 500 kW. Facture de février 2025, 350 MWh.

La version LU (longue utilisation) convient aux sites qui appellent leur
puissance une grande partie de l'année : la part puissance (coefficients *b*)
est plus chère, la part énergie (coefficients *c*) moins chère qu'en CU.

.. code-block:: python

   from Facture.TURPE import input_Contrat, TurpeCalculator, input_Facture, input_Tarif

   # Contrat HTA LU_pm — usine chimique 500 kW, fonctionnement continu
   contrat = input_Contrat(
       domaine_tension="HTA",
       PS_pointe=500, PS_HPH=500, PS_HCH=500, PS_HPB=500, PS_HCB=500,   # kW
       version_utilisation="LU_pm",
       pourcentage_ENR=0,
   )

   tarif = input_Tarif(
       c_euro_kWh_pointe=0.13,
       c_euro_kWh_HPH=0.12,
       c_euro_kWh_HCH=0.10,
       c_euro_kWh_HPB=0.11,
       c_euro_kWh_HCB=0.09,
       c_euro_kWh_ARENH=0.042,
       c_euro_kwh_CSPE_TICFE=0.02250,   # accise « haute puissance » (> 250 kVA), 02/2025
   )

   # Consommations du mois (kWh)
   facture = input_Facture(
       start="2025-02-01",
       end="2025-02-28",
       kWh_pointe=40000,
       kWh_HPH=80000,
       kWh_HCH=70000,
       kWh_HPB=85000,
       kWh_HCB=75000,
   )

   calc = TurpeCalculator(contrat, tarif, facture)
   calc.calculate_turpe()

   print(calc.df_totaux.to_string(index=False))

   calc.plot()
   calc.plot_detail()

Sortie réelle (étapes intermédiaires ``euro_…`` résumées par « … ») :

.. code-block:: text

   …
                         Ligne                    Formule  Entrée(s) Coefficient  Résultat Annuel
                    Fourniture                                                    52600.00
          Acheminement (TURPE)                                                     6995.03
        Taxes et contributions                                                     8205.16
                  = Total HTVA Fourniture + TURPE + Taxes                         67800.19
                       TVA 20%           Total_HTVA x 20%                         13560.04
                   = Total TTC                 HTVA + TVA                         81360.23
           Coût HTVA (EUR/MWh)           Total_HTVA / MWh 350.00 MWh                193.71
     Coût fourniture (EUR/MWh)           Fourniture / MWh                           150.29
   Coût distribution (EUR/MWh)                TURPE / MWh                            19.99
          Coût taxes (EUR/MWh)                Taxes / MWh                            23.44

Figures produites par l'exemple
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les figures ci-dessous sont les tracés de ``calc.plot()`` et
``calc.plot_detail()`` pour les données de l'exemple.

.. figure:: ../../images/010_turpe_hta_lu_pm_plot.svg
   :alt: Répartition Fourniture TURPE Taxes pour l'exemple HTA LU pointe mobile
   :align: center

   Répartition HTVA entre fourniture, acheminement TURPE et taxes.

.. figure:: ../../images/010_turpe_hta_lu_pm_plot_detail.svg
   :alt: Détail des composantes de facture pour l'exemple HTA LU pointe mobile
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
   * - ``version_utilisation``
     - ``"LU_pm"`` ou ``"CU_pm"`` : arbitrage part puissance / part énergie
     - selon la durée d'utilisation
   * - ``PS_pointe`` … ``PS_HCB``
     - Puissances souscrites (kW)
     - 250 kW à 12 MW
   * - ``c_euro_kWh_ARENH``
     - Complément de prix appliqué à tous les kWh
     - selon le contrat
   * - ``start``, ``end``
     - Période entière dans une grille LU_pm livrée
     - 2017-08-01 à 2021-07-31, 2025-02-01 à 2025-12-31

Variante : comparer avec la courte utilisation (CU_pm)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # variante : même usine en CU_pm
   contrat_cu = input_Contrat(
       domaine_tension="HTA",
       PS_pointe=500, PS_HPH=500, PS_HCH=500, PS_HPB=500, PS_HCB=500,
       version_utilisation="CU_pm",
   )
   calc_cu = TurpeCalculator(contrat_cu, tarif, facture)
   calc_cu.calculate_turpe()

   for nom, c in (("LU_pm", calc), ("CU_pm", calc_cu)):
       print(f"{nom}: TURPE du mois {c.euro_TURPE:8.2f} EUR  "
             f"soit {1000 * c.euro_TURPE / c.kWh_Total:5.2f} EUR/MWh")

Sortie réelle (étapes intermédiaires résumées par « … ») :

.. code-block:: text

   …
   LU_pm: TURPE du mois  6995.03 EUR  soit 19.99 EUR/MWh
   CU_pm: TURPE du mois 10641.68 EUR  soit 30.40 EUR/MWh

À 350 MWh par mois sous 500 kW (environ 8 400 heures d'utilisation par an), la
longue utilisation économise **3 646,65 EUR d'acheminement** sur le mois, soit
un tiers du TURPE : c'est l'option naturelle d'un site en continu.

Contrôle
~~~~~~~~

L'acheminement refait à la main, avec les coefficients relus dans le texte officiel :

.. code-block:: python

   # coefficients recopiés de la délibération, pas de la bibliothèque
   b = [37.46, 33.15, 18.61, 15.18, 14.19]      # €/kW/an
   c = [3.66, 2.19, 1.83, 0.70, 0.53]           # c€/kWh
   P = [500] * 5
   E = [40000, 80000, 70000, 85000, 75000]
   gestion, comptage = 440.76, 383.76           # €/an

   fixe_an = b[0] * P[0] + sum(b[i] * (P[i] - P[i - 1]) for i in range(1, len(P)))
   a_la_main = {
       "Gestion et comptage": (gestion + comptage) / 12,
       "Soutirage fixe": fixe_an * 28 / 365,
       "Soutirage variable": sum(ci * ei for ci, ei in zip(c, E)) / 100,
   }
   modele = {
       "Gestion et comptage": calc.euro_CG + calc.euro_CC,
       "Soutirage fixe": calc.euro_CS_fixe,
       "Soutirage variable": calc.euro_CS_variable,
   }
   for ligne, euros in a_la_main.items():
       print(f"{ligne} : {euros:.2f} à la main, {modele[ligne]:.2f} par la bibliothèque")
   print(f"Acheminement : {sum(a_la_main.values()):.2f} à la main, {calc.euro_TURPE:.2f} par la bibliothèque")

   # puissances différentes selon le poste : 300, 400, 450, 500 et 600 kW
   P = [300, 400, 450, 500, 600]
   contrat_5p = input_Contrat(domaine_tension="HTA", version_utilisation="LU_pm", pourcentage_ENR=0,
                              PS_pointe=300, PS_HPH=400, PS_HCH=450, PS_HPB=500, PS_HCB=600)
   calc_5p = TurpeCalculator(contrat_5p, tarif, facture)
   calc_5p.calculate_turpe()
   fixe_an = b[0] * P[0] + sum(b[i] * (P[i] - P[i - 1]) for i in range(1, 5))
   print(f"Soutirage fixe annuel, 5 puissances : {fixe_an:.2f} à la main, {calc_5p.euro_an_CS_fixe:.2f} par la bibliothèque")

Sortie réelle :

.. code-block:: text

   Gestion et comptage : 68.71 à la main, 68.71 par la bibliothèque
   Soutirage fixe : 1436.82 à la main, 1436.82 par la bibliothèque
   Soutirage variable : 5489.50 à la main, 5489.50 par la bibliothèque
   Acheminement : 6995.03 à la main, 6995.03 par la bibliothèque
   Soutirage fixe annuel, 5 puissances : 17661.50 à la main, 17661.50 par la bibliothèque

.. admonition:: Validation : délibération de la CRE, recalcul à la main
   :class: validation

   **Sources.** Coefficients au 1er février 2025 : `délibération CRE n° 2025-08 <https://www.cre.fr/fileadmin/Documents/Deliberations/2025/250115__2025-08_Evolution_TURPE_6_HTA-BT.pdf>`__, p. 6, 9 et 11. Formule : `brochure Enedis au 01/08/2026 <https://www.enedis.fr/media/4717/download>`__, p. 10.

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
        - 1 436,82
        - 1 436,82
        - nul
      * - Soutirage variable
        - 5 489,50
        - 5 489,50
        - nul
      * - Acheminement
        - 6 995,03
        - 6 995,03
        - nul
      * - Soutirage fixe annuel, 5 puissances
        - 17 661,50
        - 17 661,50
        - nul

   **Conclusion.** La grille et la formule d'acheminement sont justes, au centime près. Le découpage au jour ou au
   mois dépend du fournisseur : voir :doc:`exemple_bt_p36_cu_facture_reelle`, comparée à une vraie facture. Les prix
   de fourniture et l'accise sont des données saisies ; le taux de la CTA n'est pas contrôlé ici.

Pièges
~~~~~~

1. **Facture à cheval sur deux grilles.** En HTA, elle lève ``GrilleTURPEIntrouvableError`` : découpez-la à la
   date indiquée par le message. Les grilles LU_pm vont jusqu'en juillet 2029, TURPE 7 compris
   (:doc:`../grilles_turpe`).
2. **Accise.** Saisissez le taux de votre facture (ici 0,02250 EUR/kWh, tarif
   « haute puissance » au 1er février 2025, impots.gouv.fr). Sans
   ``c_euro_kwh_CSPE_TICFE``, le taux de la grille (0,0005 EUR/kWh) s'applique
   et ``AcciseNonVerifieeWarning`` le signale.
3. **Puissances croissantes.** Le TURPE impose Pointe ≤ HPH ≤ HCH ≤ HPB ≤ HCB. La bibliothèque ne le vérifie
   pas : une puissance qui baisse d'un poste au suivant donne un montant faux, sans message.

Voir aussi : :doc:`../contrat_electricite`, :doc:`exemple_hta_cu_pm`.
