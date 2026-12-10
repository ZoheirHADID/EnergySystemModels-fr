Exemple BT > 36 kVA — CU
------------------------

**Contexte** : un supermarché de taille moyenne raccordé en basse tension,
puissance souscrite 80 kVA, option **CU** (courte utilisation). On reconstitue
sa facture de janvier 2025.

.. code-block:: python

   from Facture.TURPE import input_Contrat, TurpeCalculator, input_Facture, input_Tarif

   # Contrat BT > 36 kVA, option CU
   contrat = input_Contrat(
       domaine_tension="BT > 36 kVA",
       PS_pointe=0,          # pas de poste pointe en BT > 36 kVA
       PS_HPH=80, PS_HCH=80, PS_HPB=80, PS_HCB=80,   # kVA
       version_utilisation="CU",
       pourcentage_ENR=0,
   )

   # Prix du fournisseur (EUR/kWh HTVA) et accise lue sur la facture
   tarif = input_Tarif(
       c_euro_kWh_HPH=0.15,
       c_euro_kWh_HCH=0.13,
       c_euro_kWh_HPB=0.14,
       c_euro_kWh_HCB=0.12,
       c_euro_kwh_CSPE_TICFE=0.02050,   # tarif « PME » de janvier 2025
   )

   # Consommations du mois (froid, éclairage, climatisation)
   facture = input_Facture(
       start="2025-01-01",
       end="2025-01-31",
       kWh_HPH=8500,         # heures pleines hiver
       kWh_HCH=6200,         # heures creuses hiver
       kWh_HPB=0,            # pas de saison basse en janvier
       kWh_HCB=0,
   )

   calc = TurpeCalculator(contrat, tarif, facture)
   calc.calculate_turpe()

   print(calc.df_totaux.to_string(index=False))

   calc.plot()
   calc.plot_detail()

Sortie réelle :

.. code-block:: text

                         Ligne                    Formule Entrée(s) Coefficient  Résultat Annuel
                    Fourniture                                                    2081.00
          Acheminement (TURPE)                                                     934.71
        Taxes et contributions                                                     334.57
                  = Total HTVA Fourniture + TURPE + Taxes                         3350.28
                       TVA 20%           Total_HTVA x 20%                          670.06
                   = Total TTC                 HTVA + TVA                         4020.34
           Coût HTVA (EUR/MWh)           Total_HTVA / MWh 14.70 MWh                227.91
     Coût fourniture (EUR/MWh)           Fourniture / MWh                          141.56
   Coût distribution (EUR/MWh)                TURPE / MWh                           63.59
          Coût taxes (EUR/MWh)                Taxes / MWh                           22.76

Les trois sections se somment au total HTVA : 2 081,00 + 934,71 + 334,57 =
3 350,28 EUR. L'accise (14 700 kWh × 0,0205 = 301,35 EUR) fait l'essentiel des
taxes ; la CTA en ajoute 33,22.

Figures produites par l'exemple
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les figures ci-dessous sont les tracés de ``calc.plot()`` et
``calc.plot_detail()`` pour les données de l'exemple.

.. figure:: ../../images/010_turpe_bt_p36_cu_plot.svg
   :alt: Répartition Fourniture TURPE Taxes pour l'exemple BT > 36 kVA CU
   :align: center

   Répartition HTVA entre fourniture, acheminement TURPE et taxes.

.. figure:: ../../images/010_turpe_bt_p36_cu_plot_detail.svg
   :alt: Détail des composantes de facture pour l'exemple BT > 36 kVA CU
   :align: center

   Cascades détaillées par composante de fourniture, distribution et taxes.

Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :widths: 25 45 30
   :header-rows: 1

   * - Entrée
     - Effet
     - Plage usuelle
   * - ``PS_HPH`` … ``PS_HCB``
     - Puissances souscrites par poste, **croissantes** (HPH ≤ HCH ≤ HPB ≤ HCB)
     - 36 à 250 kVA
   * - ``version_utilisation``
     - ``"CU"`` (courte utilisation) ou ``"LU"`` (longue utilisation)
     - ``"CU"``, ``"LU"``
   * - ``heures_depassement``
     - Heures de dépassement de la puissance souscrite (composante CMDPS)
     - 0 à quelques dizaines
   * - ``c_euro_kWh_<poste>``
     - Prix de fourniture du contrat
     - 0,10 à 0,25 EUR/kWh
   * - ``c_euro_kwh_CSPE_TICFE``
     - Accise (EUR/kWh) lue sur la facture ; ``None`` = taux de la grille, avec avertissement
     - 0,0205 (01/2025), 0,02623 (PME, 02/2025)
   * - ``start``, ``end``
     - Période facturée, entière dans une grille livrée
     - 2014-01-01 à 2029-07-31

Variante : même site en longue utilisation (LU)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La version LU échange une part puissance plus chère contre une part énergie
moins chère. On compare les deux options sur le même mois.

.. code-block:: python

   # variante : option LU au lieu de CU, consommations identiques
   contrat_lu = input_Contrat(
       domaine_tension="BT > 36 kVA",
       PS_pointe=0, PS_HPH=80, PS_HCH=80, PS_HPB=80, PS_HCB=80,
       version_utilisation="LU",
   )
   calc_lu = TurpeCalculator(contrat_lu, tarif, facture)
   calc_lu.calculate_turpe()

   for nom, c in (("CU", calc), ("LU", calc_lu)):
       print(f"{nom}: CS fixe annuel {c.euro_an_CS_fixe:8.2f} EUR/an  "
             f"CS variable {c.euro_CS_variable:7.2f}  TURPE du mois {c.euro_TURPE:7.2f} EUR")

Sortie réelle :

.. code-block:: text

   CU: CS fixe annuel  1315.20 EUR/an  CS variable  783.21  TURPE du mois  934.71 EUR
   LU: CS fixe annuel  2148.00 EUR/an  CS variable  663.56  TURPE du mois  885.79 EUR

En janvier, LU coûte 48,92 EUR de moins : la part énergie baisse de 119,65 EUR,
la part fixe monte de 832,80 EUR/an (70,73 EUR sur 31 jours). Le choix se fait
**sur douze mois de relevés**, pas sur un seul : relancez la comparaison avec
vos consommations d'été, où la part énergie pèse moins.

Contrôle
~~~~~~~~

L'acheminement refait à la main, avec les coefficients relus dans le texte officiel :

.. code-block:: python

   # coefficients recopiés de la délibération, pas de la bibliothèque
   b = [16.44, 13.70, 13.28, 12.92]             # €/kVA/an
   c = [5.91, 4.53, 2.43, 1.68]                 # c€/kWh
   P = [80] * 4
   E = [8500, 6200, 0, 0]
   gestion, comptage = 209.40, 268.20           # €/an

   fixe_an = b[0] * P[0] + sum(b[i] * (P[i] - P[i - 1]) for i in range(1, len(P)))
   a_la_main = {
       "Gestion et comptage": (gestion + comptage) / 12,
       "Soutirage fixe": fixe_an * 31 / 365,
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

Sortie réelle :

.. code-block:: text

   Gestion et comptage : 39.80 à la main, 39.80 par la bibliothèque
   Soutirage fixe : 111.70 à la main, 111.70 par la bibliothèque
   Soutirage variable : 783.21 à la main, 783.21 par la bibliothèque
   Acheminement : 934.71 à la main, 934.71 par la bibliothèque

.. admonition:: Validation : délibération de la CRE, recalcul à la main
   :class: validation

   **Sources.** Coefficients au 1er novembre 2024 : `délibération CRE n° 2024-122 <https://cre.fr/fileadmin/Documents/Deliberations/2024/240626_2024-122_Evolution_TURPE_6_HTA-BT_1er_aout_2024.pdf>`__, p. 21, 23 et 26. Formule : `brochure Enedis au 01/08/2026 <https://www.enedis.fr/media/4717/download>`__, p. 15.

   **Montage.** Mêmes puissances et mêmes kWh que l'exemple. Gestion et comptage au douzième, soutirage fixe sur
   31 jours : c'est la règle par défaut de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 43 19 19 19

      * - Ligne (EUR HTVA)
        - À la main
        - Bibliothèque
        - Écart
      * - Gestion et comptage
        - 39,80
        - 39,80
        - nul
      * - Soutirage fixe
        - 111,70
        - 111,70
        - nul
      * - Soutirage variable
        - 783,21
        - 783,21
        - nul
      * - Acheminement
        - 934,71
        - 934,71
        - nul

   **Conclusion.** La grille et la formule d'acheminement sont justes, au centime près. Le découpage au jour ou au
   mois dépend du fournisseur : voir :doc:`exemple_bt_p36_cu_facture_reelle`, comparée à une vraie facture. Les prix
   de fourniture et l'accise sont des données saisies ; le taux de la CTA n'est pas contrôlé ici.

Pièges
~~~~~~

1. **Puissances croissantes.** Le TURPE impose une puissance au moins égale à celle du poste précédent
   (HPH ≤ HCH ≤ HPB ≤ HCB). La bibliothèque ne le vérifie pas : avec 80 puis 60 kVA, elle rend une part fixe trop
   basse, sans message.
2. **Accise.** Sans ``c_euro_kwh_CSPE_TICFE``, le taux porté par la grille
   s'applique (0,0005 EUR/kWh ici) et ``AcciseNonVerifieeWarning`` le signale :
   ces taux de grille ne sont pas sourcés. Saisissez celui de votre facture —
   ici 0,02050 EUR/kWh, tarif des catégories « PME » et « haute puissance » en
   janvier 2025 (impots.gouv.fr ; 0,02623 pour les PME à partir du
   1er février 2025).
3. **Facture à cheval sur deux grilles.** En BT > 36 kVA, la bibliothèque la découpe seule (par exemple du
   15 janvier au 14 février 2025) et répartit les kWh au prorata des jours. Avec les index relevés au changement
   de grille, faites plutôt deux factures. En HTA et en BT ≤ 36 kVA, elle lève ``GrilleTURPEIntrouvableError``.
4. **Gestion et comptage au douzième.** Pour une facture de 28 à 31 jours, CG
   et CC valent le douzième de l'annuel et le total TURPE est la somme des
   lignes de ``calc.df_acheminement`` (depuis le 28/09/2026).

Voir aussi : :doc:`../contrat_electricite`, :doc:`exemple_bt_m36_cu4`.
