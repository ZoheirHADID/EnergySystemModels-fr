.. _guide_audit_facture:

Auditer une facture d'énergie
=============================

Ce guide explique comment utiliser les modeles ``Facture`` de la bibliotheque
EnergySystemModels pour **verifier et auditer** une facture d'electricite ou
de gaz, que ce soit en France (TURPE, ATR) ou en Algerie (Sonalgaz).

.. admonition:: Tableaux auditables

   Chaque calculateur produit des **DataFrames auditables** (Option B)
   qui detaillent chaque ligne de calcul avec : la formule utilisee, les entrees,
   les coefficients et le resultat. L'objectif est de pouvoir controler chaque
   composante d'une facture.

Structure universelle d'une facture d'energie
-----------------------------------------------

.. figure:: ../images/schema_audit_facture.svg
   :alt: Une facture d'energie en trois blocs - fourniture, acheminement, taxes - puis deux totaux, et les DataFrames produits par chaque bloc
   :width: 100%
   :align: center

   Trois blocs, deux totaux. La **fourniture** se compte en kWh × prix par
   poste, l'**acheminement** mêle composantes fixes et variables (TURPE ou
   ATRD/ATRT), les **taxes** viennent après (CTA, TICFE ou TICGN, puis TVA).
   Ce découpage est celui du chiffrage comme celui de la vérification.

   À droite, ce que chaque bloc rend : un ``DataFrame`` par section, puis
   ``df`` en récapitulatif. C'est ce qui rend une facture **auditable** ligne
   à ligne.

.. code-block:: text

   …


Conversion d'unites
---------------------

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Unite
     - Conversion
     - Usage
   * - 1 thermie (th)
     - = 1,163 kWh = 0,001163 MWh
     - Gaz naturel en Algerie (Sonalgaz)
   * - 1 MWh
     - = 1 000 kWh
     - Standard international
   * - 1 m3(n) gaz
     - x PCS (~11,5 kWh/m3) = kWh
     - Conversion volume → energie (France)
   * - cDA/kWh
     - = centimes de Dinar par kWh
     - Tarif Sonalgaz (diviser par 100 pour DA/kWh)


Principe general
-----------------

Chaque calculateur produit plusieurs DataFrames par section :

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - DataFrame
     - Contenu
   * - ``df_contrat``
     - Parametres contractuels : tension, tarif, puissances souscrites, periode
   * - ``df_fourniture_detail``
     - Détail de la fourniture (TURPE, Sonalgaz) : kWh x prix par poste, capacité, ARENH ; ``df_fourniture`` pour le gaz ATR
   * - ``df_acheminement``
     - Detail du TURPE (France elec) : CG, CC, CS fixe/variable, CMDPS, CACS
   * - ``df_transport``
     - Detail ATRT (France gaz) : TCS, TCR, TCL, compensation stockage
   * - ``df_distribution``
     - Detail ATRD (France gaz) : fixe, capacite, variable
   * - ``df_taxes``
     - Taxes et contributions : CTA, TICFE/CSPE, TICGN, TVA
   * - ``df_totaux``
     - Synthèse : HT, TTC, coûts unitaires EUR/MWh
   * - ``df_charges``
     - Charges annexes du gaz Sonalgaz : entretien, taxe produits énergétiques
   * - ``df_simulation_tarifs``
     - Sonalgaz électricité HTA : comparaison des tarifs 41 à 44 (saisie par cadrans)
   * - ``df``
     - Tableau récapitulatif ; pour le gaz Sonalgaz, comparaison relevé / calculé

Colonnes des tableaux TURPE et Sonalgaz (``Facture.df_utils.STANDARD_COLUMNS``) :

.. list-table::
   :header-rows: 1
   :widths: 15 85

   * - Colonne
     - Rôle
   * - **Ligne**
     - Description du poste de calcul
   * - **Formule**
     - Équation utilisée (ex. ``kWh x prix``)
   * - **Entrée(s)**
     - Valeurs d'entrée formatées (ex. ``30,000 kWh``)
   * - **Coefficient**
     - Taux ou coefficient utilisé, avec sa grille (ex. ``0.06760 EUR/kWh (TURPE 6)``)
   * - **Résultat**
     - Montant de la période
   * - **Annuel**
     - Projection annuelle, quand elle a un sens

Le calculateur gaz français (``ATR_calculation``) a ses propres colonnes :
``Section``, ``Ligne``, ``Formule``, ``Quantite``, ``Taux / Coeff``,
``Montant (EUR)``, ``Annuel (EUR/an)``.


10.3.1. Auditer une facture d'électricité en France (TURPE)
-------------------------------------------------------------

On recopie la facture — contrat, prix, kWh par poste — puis on compare chaque
ligne de ``df_acheminement`` à la facture Enedis.

.. code-block:: python

   from Facture.TURPE import TurpeCalculator, input_Contrat, input_Tarif, input_Facture

   # 1. Entrées : recopier les données de la facture
   contrat = input_Contrat(
       domaine_tension="HTA",
       version_utilisation="CU_pf",
       cadre_contractuel="contrat unique",
       PS_pointe=100, PS_HPH=200, PS_HCH=200, PS_HPB=200, PS_HCB=200,   # kW
       # Profil fiscal pour l'accise (certificat de taux réduit du site) :
       tarif_reduit_accise="électro-intensif",             # E25, électro-intensité ≥ 6,75 % → 0,50 €/MWh
       # tarif_reduit_accise="électro-sensible",           # E24, ≥ 2,25 %                 → 3,00 €/MWh
       # tarif_reduit_accise="grand consommateur",         # E23, ≥ 0,5 %                  → 5,50 €/MWh
       # tarif_reduit_accise="concurrence internationale", # E30, ≥ 0,5 % + secteur exposé → 0,50 €/MWh
       # tarif_reduit_accise=None,                         # défaut : tarif normal (26,35 €/MWh au 01/08/2026)
   )
   tarif = input_Tarif(
       c_euro_kWh_pointe=0.12,
       c_euro_kWh_HPH=0.09,
       c_euro_kWh_HCH=0.07,
       c_euro_kWh_HPB=0.06,
       c_euro_kWh_HCB=0.05,
   )
   facture = input_Facture(
       start="2025-03-01", end="2025-03-31",
       kWh_pointe=5000, kWh_HPH=30000, kWh_HCH=20000,
       kWh_HPB=25000, kWh_HCB=15000,
   )

   # 2. Calcul
   calc = TurpeCalculator(contrat, tarif, facture)
   calc.calculate_turpe()

   # 3. Tableaux à comparer à la facture
   print("=== ACHEMINEMENT (TURPE) ===")
   print(calc.df_acheminement.to_string(index=False))
   print("\n=== TOTAUX ===")
   print(calc.df_totaux.to_string(index=False))
   # calc.df_contrat, calc.df_fourniture_detail et calc.df_taxes se lisent de même

   # 4. Graphiques
   calc.plot()          # anneau : fourniture / TURPE / taxes
   calc.plot_detail()   # cascades détaillées

Sortie réelle :

.. code-block:: text

   === ACHEMINEMENT (TURPE) ===
                          Ligne                                         Formule       Entrée(s)                 Coefficient Résultat    Annuel
     Composante de Gestion (CG) CG_annuel x 1/12 (grille TURPE 6 du 2025-02-01)   440.76 EUR/an                    31 jours    36.73    440.76
    Composante de Comptage (CC) CC_annuel x 1/12 (grille TURPE 6 du 2025-02-01)   383.76 EUR/an                    31 jours    31.98    383.76
                 CS Fixe Pointe                                  b0 x PS_Pointe          100 kW 14.1300 EUR/kW/an (TURPE 6)             1413.0
             CS Fixe HPH-Pointe                       b1 x (PS_HPH - PS_Pointe)          100 kW 14.1300 EUR/kW/an (TURPE 6)             1413.0
                CS Fixe HCH-HPH                          b2 x (PS_HCH - PS_HPH)            0 kW 14.1300 EUR/kW/an (TURPE 6)                0.0
                CS Fixe HPB-HCH                          b3 x (PS_HPB - PS_HCH)            0 kW 14.1300 EUR/kW/an (TURPE 6)                0.0
                CS Fixe HCB-HPB                          b4 x (PS_HCB - PS_HPB)            0 kW 14.1300 EUR/kW/an (TURPE 6)                0.0
          = CS Fixe (proratisé)                       CS_annuel x nb_jour / 365 2,826.00 EUR/an                    31 jours   240.02    2826.0
             CS Variable Pointe                           c_Pointe x kWh_Pointe       5,000 kWh   0.06760 EUR/kWh (TURPE 6)    338.0
                CS Variable HPH                                 c_HPH x kWh_HPH      30,000 kWh   0.04840 EUR/kWh (TURPE 6)   1452.0
                CS Variable HCH                                 c_HCH x kWh_HCH      20,000 kWh   0.02830 EUR/kWh (TURPE 6)    566.0
                CS Variable HPB                                 c_HPB x kWh_HPB      25,000 kWh   0.00820 EUR/kWh (TURPE 6)    205.0
                CS Variable HCB                                 c_HCB x kWh_HCB      15,000 kWh   0.00540 EUR/kWh (TURPE 6)     81.0
            = CS Variable total                                   Somme c x kWh                                               2642.0
         Dépassement PS (CMDPS)                                   CMDPS mensuel                                                  0.0
   = TOTAL TURPE (acheminement)       CG + CC + CS_fixe + CS_var + CMDPS + CACS                                              2950.73  35354.52

   === TOTAUX ===
                         Ligne                    Formule Entrée(s) Coefficient  Résultat Annuel
                    Fourniture                                                    6950.00
          Acheminement (TURPE)                                                    2950.73
        Taxes et contributions                                                     115.20
                  = Total HTVA Fourniture + TURPE + Taxes                        10015.93
                       TVA 20%           Total_HTVA x 20%                         2003.19
                   = Total TTC                 HTVA + TVA                        12019.12
           Coût HTVA (EUR/MWh)           Total_HTVA / MWh 95.00 MWh                105.43
     Coût fourniture (EUR/MWh)           Fourniture / MWh                           73.16
   Coût distribution (EUR/MWh)                TURPE / MWh                           31.06
          Coût taxes (EUR/MWh)                Taxes / MWh                            1.21

**L'accise du site électro-intensif.** Le contrat déclare
``tarif_reduit_accise="électro-intensif"`` : la facture de mars 2025 est taxée
à 0,50 €/MWh (code E08 avant 2026, ``calc.source_accise`` le dit), soit
95 MWh × 0,50 = 47,50 € ; les taxes valent 115,20 € avec la CTA. Commentez la
ligne pour revenir au défaut, décommentez-en une autre pour un autre profil.
Taux et conditions : :ref:`turpe_accise_tarifs_reduits`.

**Lecture du tableau** : chaque ligne montre le coefficient *b* (part
puissance) ou *c* (part énergie) et la grille dont il vient, la formule
exacte (``b1 x (PS_HPH - PS_Pointe)``, ``c_HPH x kWh_HPH``) et les sous-totaux.
Pour contrôler une facture Enedis, comparez ligne à ligne ; un écart sur un
coefficient signale une grille différente, un écart sur une quantité une
erreur de relève ou de puissance souscrite.


10.3.2. Auditer une facture de gaz en France (ATR)
---------------------------------------------------

.. code-block:: python

   from Facture.ATR_Transport_Distribution import (
       ATR_calculation, input_Contrat as Contrat_gaz,
       input_Facture as Facture_gaz, input_Tarif as Tarif_gaz,
   )

   # 1. Entrées
   contrat_gaz = Contrat_gaz(
       type_tarif_acheminement="T4",
       CAR_MWh=8920,              # consommation annuelle de référence (MWh)
       CJA_MWh_j=93,              # capacité journalière souscrite (MWh/j)
       station_meteo="PARIS-MONTSOURIS",
       profil="P016",
       reseau_transport="naTran",
       niv_tarif_region=2,
   )
   facture_gaz = Facture_gaz(start="2024-01-01", end="2024-01-31", kWh_total=1358713)
   tarif_gaz = Tarif_gaz(prix_kWh=0.03171)   # prix de la molécule (EUR/kWh)

   # 2. Calcul
   atr = ATR_calculation(contrat_gaz, facture_gaz, tarif_gaz)
   atr.calculate()

   # 3. Tableaux par section
   for titre, df in (("TRANSPORT (ATRT)", atr.df_transport),
                     ("DISTRIBUTION (ATRD)", atr.df_distribution),
                     ("TAXES", atr.df_taxes),
                     ("TOTAUX", atr.df_totaux)):
       print(f"=== {titre} ===")
       print(df.drop(columns="Section").to_string(index=False))

   # 4. Graphiques
   atr.plot()            # anneau : acheminement / molécule / taxes
   atr.plot_detail()     # cascades ATRD, ATRT, taxes
   atr.plot_euro_MWh()   # coûts unitaires EUR/MWh

Sortie réelle :

.. code-block:: text

   === TRANSPORT (ATRT) ===
                        Ligne              Formule         Quantite       Taux / Coeff Montant (EUR) Annuel (EUR/an)
       TCS (reseau principal)       CJA x TCS / 12         93 MWh/j  95.2 EUR/MWh/j/an         737.8          8853.6
        TCR (reseau regional) CJA x TCR x NTR / 12 93 MWh/j x NTR=2 84.29 EUR/MWh/j/an        1306.5        15677.94
         TCL (livraison PITD)       CJA x TCL / 12         93 MWh/j 49.52 EUR/MWh/j/an        383.78         4605.36
         = ATRT hors stockage      TCS + TCR + TCL                                           2428.08         29136.9
   Compensation stockage (TS)       Mod x TTS / 12      68.56 MWh/j 186.7 EUR/MWh/j/an        1066.7        12800.46
     = TOTAL TRANSPORT (ATRT)   Hors stock + Stock                                           3494.78        41937.36
   === DISTRIBUTION (ATRD) ===
                         Ligne                 Formule        Quantite       Taux / Coeff Montant (EUR) Annuel (EUR/an)
               Abonnement fixe          ATRD_fixe / 12 16069.56 EUR/an           31 jours       1339.13        16069.56
     Souscription capacite CJA CJA x 1000 x tarif / 12 93 x 1000 kWh/j 0.213 EUR/kWh/j/an       1650.75         19809.0
             = ATRD fixe total     Abon + Souscription                                          2989.88        35878.56
     Terme quantite (variable)         kWh x prix_prop   1,358,713 kWh    0.00087 EUR/kWh       1182.08
   = TOTAL DISTRIBUTION (ATRD)         Fixe + Variable                                          4171.96        37060.64
   === TAXES ===
                   Ligne                  Formule                                    Quantite    Taux / Coeff Montant (EUR) Annuel (EUR/an)
   CTA part distribution        Assiette x 20.80%          Assiette = 2989.88 EUR (ATRD fixe)          20.80%        621.89         7462.74
      CTA part transport         Assiette x 4.71% Assiette = 2496.85 EUR (ATRD fixe x 83.51%)           4.71%         117.6         1411.22
             = CTA total CTA_distrib + CTA_transp                                                                    739.49         8873.96
   Accise gaz (ex-TICGN)        kWh x taux_accise                               1,358,713 kWh 0.01637 EUR/kWh      22242.13
           = TOTAL TAXES             CTA + Accise                                                                  22981.62
   === TOTAUX ===
                              Ligne                           Formule Quantite Taux / Coeff Montant (EUR) Annuel (EUR/an)
   Acheminement (Transport+Distrib)                       ATRT + ATRD                             7666.74
                           Total HT      Fourniture + Achemin + Taxes                            73733.15
              TVA 5,5% (fixe + CTA)               (Fixe + CTA) x 5,5%                              397.33
      TVA 20% (var+molecule+accise)        (Var + Mol + Accise) x 20%                             13301.8
                          Total TVA TVA abonnement + TVA consommation                            13699.13
                        = TOTAL TTC                          HT + TVA                            87432.28
              Distribution variable                    ATRD_var / MWh                                0.87
                         Accise gaz                      Accise / MWh                               16.37
                       Molecule gaz                    Molecule / MWh                               31.71
                       = Total HTVA                    Total_HT / MWh                               54.27

**Points clés à vérifier :**

- **Capacité** : pour T4 et TP, la capacité facturée est la CJA souscrite ; la
  CJN calculée (CAR × Zi × A) n'est donnée qu'à titre de référence dans
  ``atr.df_contrat``.
- **ATRT** : transport = TCS + TCR × NTR + TCL, plus la compensation de
  stockage (modulation hivernale × terme de stockage).
- **ATRD** : distribution = abonnement fixe + souscription de capacité + terme
  proportionnel.
- **TVA** : taux lus dans ``coefficients_gaz_TVA.json`` (5,5 % sur la part
  fixe jusqu'au 31 juillet 2025, 20 % ensuite ; 20 % sur la part variable).
  Les libellés du tableau reprennent le taux appliqué (« TVA 20% (fixe +
  CTA) » pour une facture postérieure au 1er août 2025 ; ils restaient
  « 5,5% » avant le 28/09/2026).

Le détail des termes (CAR, CJA, Zi, modulation) est dans :doc:`contrat_gaz`.


10.3.3. Auditer une facture d'électricité en Algérie (Sonalgaz)
-----------------------------------------------------------------

.. code-block:: python

   from Facture.SONALGAZ_Elec import (
       Sonalgaz_Elec, input_Contrat as Contrat_dz, input_Facture as Facture_dz,
   )

   # 1. Entrées (relevées sur la facture Sonalgaz) — tarif 41 : pointe, pleine, nuit
   facture_dz = Facture_dz(
       start="2025-01-01", end="2025-01-31",
       kWh_pointe=5000,
       kWh_pleine=10000,
       kWh_nuit=6000,
       kvarh_reactif=5000,    # énergie réactive mesurée
       PMA_kW=100,            # puissance maximale atteinte
   )
   contrat_dz = Contrat_dz(code_tarif="41", PMD_kW=120)   # PMD : puissance mise à disposition

   # 2. Calcul
   calc_dz = Sonalgaz_Elec(contrat_dz, facture_dz)
   calc_dz.calculate()

   # 3. Résultats détaillés
   print(calc_dz.df_fourniture_detail.to_string(index=False))
   print(calc_dz.df_totaux.to_string(index=False))

   # 4. Graphiques
   calc_dz.plot()
   calc_dz.plot_detail()

Sortie réelle :

.. code-block:: text

   …
   dépassement réactif : -5500.0 kvarh (seuil : 10500.0 kvarh)
                          Ligne                          Formule       Entrée(s)         Coefficient  Résultat Annuel
                 Redevance fixe                     fixe_DA_mois                   38,673.35 DA/mois 38,673.35
      PMD (puissance souscrite)               PMD x souscription          120 kW  25.8500 DA/kW/mois  3,102.00
   PMA (puissance max atteinte)                   PMA x absorbée          100 kW 116.1500 DA/kW/mois 11,615.00
                 Énergie Pointe              kWh x cDA/kWh / 100  5,000 kWh/mois    872.0200 cDA/kWh 43,601.00
                 Énergie Pleine              kWh x cDA/kWh / 100 10,000 kWh/mois    193.7600 cDA/kWh 19,376.00
                   Énergie Nuit              kWh x cDA/kWh / 100  6,000 kWh/mois    102.4000 cDA/kWh  6,144.00
                Réactif (bonus) (kvarh - seuil_50%) x taux / 100     5,000 kvarh    9.1100 cDA/kvarh   -501.05
         = Total énergie active                     Somme postes                                     69,121.00
                              Ligne                                                  Formule Entrée(s) Coefficient   Résultat Annuel
                         Total HTVA                                                                                122,010.30
                                TVA                                                                                 23,181.96
                        = Total TTC                                               HTVA + TVA                       145,192.26
                    Taxe habitation                                                                                    200.00
   Taxe vente produits énergétiques                                                                                    630.00
                    = Total Facture Total TTC + taxe habitation + taxe produits énergétiques                       146,022.26
                 Coût DA/MWh (HTVA)                                           Total_HT / MWh                         5,810.01

**Codes tarif Sonalgaz électricité** (postes lus dans
``coefficients_sonalgaz_elec.json``) :

.. list-table::
   :header-rows: 1
   :widths: 15 15 70

   * - Code
     - Tension
     - Postes facturés
   * - 41
     - HTA
     - Pointe, pleine, nuit
   * - 42
     - HTA
     - Pointe, hors pointe
   * - 43
     - HTA
     - Jour, nuit
   * - 44
     - HTA
     - Poste unique
   * - 31
     - HTB
     - Pointe, pleine, nuit
   * - 32
     - HTB
     - Poste unique
   * - 51M, 51NM
     - BT
     - Pointe, pleine, nuit (facturation trimestrielle)
   * - 52M, 52NM
     - BT
     - Pointe, hors pointe (trimestrielle)
   * - 53M, 53NM
     - BT
     - Jour, nuit (trimestrielle)
   * - 54M, 54NM
     - BT
     - Poste unique (``kWh_poste_unique``) facturé par tranches progressives
       de la moyenne mensuelle du trimestre ; détail dans
       ``df_fourniture_detail`` (lignes « Énergie tranche i »)

**Énergie réactive** : le seuil gratuit vaut 50 % de l'énergie active. Au-delà,
un malus s'applique au dépassement ; en deçà, l'écart négatif donne un bonus
(ici 5 000 − 10 500 = −5 500 kvarh, soit −501,05 DA).


10.3.4. Auditer une facture de gaz en Algérie (Sonalgaz Gaz)
--------------------------------------------------------------

Le calculateur gaz Sonalgaz compare directement les montants relevés sur la
facture aux montants recalculés. Les relevés ci-dessous sont **construits
pour l'exemple** : ils reprennent les montants calculés, sauf l'énergie,
volontairement surfacturée.

.. code-block:: python

   from Facture.SONALGAZ_gaz import (
       Sonalgaz_Gaz, input_Contrat as Contrat_gz, input_Facture as Facture_gz,
   )

   facture_gz = Facture_gz(
       start="2025-01-01", end="2025-01-31",
       thermies=50000,           # consommation en thermies
       DMA_thermie_h=30,         # débit maximal absorbé (thermie/h)
       # montants relevés sur la facture (construits pour l'exemple)
       releve_fixe=72423.80,
       releve_DMD=146.50,
       releve_DMA=869.10,
       releve_energie=6458.40,   # 52 000 thermies facturées au lieu de 50 000
       releve_total_ht=79897.80,
       releve_tva=15180.58,
       redevance_entretien=250,
   )
   contrat_gz = Contrat_gz(code_tarif="11", DMD_thermie_h=25)   # DMD souscrit (thermie/h)

   calc_gz = Sonalgaz_Gaz(contrat_gz, facture_gz)
   calc_gz.calculate()

   # Tableau de comparaison relevé / calculé
   print(calc_gz.df.to_string(index=False))

Sortie réelle :

.. code-block:: text

   …
                      Composante Relevé (facture) Calculé (Python)            Écart
          Energie Gaz (thermies)        50,000.00
               Energie Gaz (MWh)            58.11
    Prix moyen HTVA (DA/thermie)                            1.5930
        Prix moyen HTVA (DA/MWh)                          1,370.64
                  Redevance Fixe        72,423.80        72,423.80               OK
   DMD (Débit mis à disposition)           146.50           146.50               OK
     DMA (Débit maximal absorbé)           869.10           869.10               OK
                         Energie         6,458.40         6,210.00 +248.40 (+3.85%)
                Total Energie HT        79,897.80        79,649.40 +248.40 (+0.31%)
                         TVA 19%        15,180.58        15,133.39  +47.19 (+0.31%)
       Redevance entretien poste                            250.00
              TVA prestation 19%                             47.50
     Taxes produits énergétiques                            115.00
               Taxe d'Habitation                              0.00
                   TOTAL FACTURE                —        95,195.29                —

La colonne « Écart » isole le poste fautif : seule l'énergie (et donc le total
HT et la TVA) s'écarte, de 248,40 DA, soit exactement 2 000 thermies à
12,42 cDA. Les tableaux détaillés sont dans ``calc_gz.df_contrat``,
``calc_gz.df_fourniture_detail``, ``calc_gz.df_charges`` et
``calc_gz.df_totaux``.

**Codes tarif Sonalgaz gaz** :

.. list-table::
   :header-rows: 1
   :widths: 15 15 70

   * - Code
     - Pression
     - Composantes
   * - 11
     - HP
     - Fixe + débit mis à disposition (DMD) + débit maximal absorbé (DMA) + énergie
   * - 21T
     - HP
     - Fixe + DMD + énergie
   * - 21
     - MP
     - Fixe + DMD + énergie
   * - 22
     - MP
     - Fixe + DMD + énergie (fixe réduit, énergie plus chère)
   * - 23M
     - BP
     - Fixe + énergie par tranches progressives, facturation trimestrielle
   * - 23NM
     - BP
     - Idem 23M, trois tranches


10.3.5. Module utilitaire : df_utils
--------------------------------------

Le module ``Facture.df_utils`` fournit les fonctions partagées par les
calculateurs TURPE et Sonalgaz pour construire leurs tableaux ; on peut s'en
servir pour ses propres contrôles :

.. code-block:: python

   from Facture.df_utils import (
       add_row, build_section_df, format_number, smart_round,
       ecart, STANDARD_COLUMNS, COMPARISON_COLUMNS,
   )

   print(STANDARD_COLUMNS)
   print(COMPARISON_COLUMNS)
   print(format_number(150000, 0, "kWh"), "|", smart_round(0.0082731), "|", smart_round(1234.5678))
   print(ecart(1000.00, 1000.004), "|", ecart(1000.00, 950.00))

   # un tableau de contrôle maison, aux colonnes standard
   lignes = []
   add_row(lignes, "Abonnement", formule="12 x 35", resultat=420.0)
   add_row(lignes, "Énergie", formule="kWh x prix", entrees=format_number(8500, 0, "kWh"),
           coefficient="0.15 EUR/kWh", resultat=8500 * 0.15)
   print(build_section_df(lignes).to_string(index=False))

Sortie réelle :

.. code-block:: text

   ['Ligne', 'Formule', 'Entrée(s)', 'Coefficient', 'Résultat', 'Annuel']
   ['Composante', 'Relevé (facture)', 'Calculé (Python)', 'Écart']
   150,000 kWh | 0.008273 | 1234.57
   OK | +50.00 (+5.00%)
        Ligne    Formule Entrée(s)  Coefficient  Résultat Annuel
   Abonnement    12 x 35                           420.00
      Énergie kWh x prix 8,500 kWh 0.15 EUR/kWh  1,275.00


10.3.6. Récupérer tous les tableaux en une fois
-------------------------------------------------

Chaque calculateur expose ``get_dataframes()``, qui renvoie un dictionnaire
de tous ses tableaux :

.. code-block:: python

   for nom, calculateur in (("TURPE", calc), ("ATR gaz", atr), ("Sonalgaz élec", calc_dz)):
       tailles = {cle: len(df) for cle, df in calculateur.get_dataframes().items()
                  if df is not None}
       print(nom, tailles)

Sortie réelle :

.. code-block:: text

   TURPE {'df_contrat': 17, 'df_fourniture_detail': 6, 'df_acheminement': 16, 'df_taxes': 3, 'df_totaux': 10, 'df': 56, 'df_simulation_PS': 2, 'df_comparaison_PS': 14, 'df_postes_PS': 6}
   ATR gaz {'df_contrat': 17, 'df_fourniture': 1, 'df_transport': 6, 'df_distribution': 5, 'df_taxes': 5, 'df_totaux': 10, 'df_results': 44}
   Sonalgaz élec {'df_contrat': 8, 'df_fourniture_detail': 8, 'df_taxes': 3, 'df_totaux': 7, 'df_simulation_tarifs': 0}

Paramètres à personnaliser
--------------------------

Ce qu'il faut recopier de la facture, pour chaque calculateur.

.. list-table::
   :header-rows: 1
   :widths: 22 40 38

   * - Calculateur
     - Entrées à recopier
     - Où les trouver
   * - ``TurpeCalculator``
     - ``domaine_tension``, ``version_utilisation``, ``PS_*``, ``kWh_*``, prix par poste, accise
     - En-tête du contrat, relevé par poste horosaisonnier, ligne accise
   * - ``ATR_calculation``
     - ``type_tarif_acheminement``, ``CAR_MWh``, ``CJA_MWh_j``, ``profil``, ``station_meteo``, ``niv_tarif_region``, ``kWh_total``, ``prix_kWh``
     - Caractéristiques du PCE, consommation relevée, prix molécule
   * - ``Sonalgaz_Elec``
     - ``code_tarif``, ``PMD_kW``, ``PMA_kW``, kWh par poste (ou les trois cadrans), ``kvarh_reactif``
     - Rubriques « puissance » et « index » de la facture
   * - ``Sonalgaz_Gaz``
     - ``code_tarif``, ``DMD_thermie_h``, ``DMA_thermie_h``, ``thermies``, montants ``releve_*``
     - Rubriques « débit » et « énergie » de la facture

Variante : quel tarif Sonalgaz HTA est le moins cher ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Si l'on saisit les **trois cadrans** du compteur au lieu des postes,
``Sonalgaz_Elec`` refait la facture dans les quatre tarifs HTA (41 à 44) et
désigne le moins cher.

.. code-block:: python

   # variante : mêmes 21 000 kWh, saisis sur les trois cadrans du compteur
   facture_cadrans = Facture_dz(
       start="2025-01-01", end="2025-01-31",
       cadran_1_kWh=6000,     # T41 : nuit
       cadran_2_kWh=5000,     # T41 : pointe
       cadran_3_kWh=10000,    # T41 : pleine
       kvarh_reactif=5000, PMA_kW=100,
   )
   calc_cadrans = Sonalgaz_Elec(Contrat_dz(code_tarif="41", PMD_kW=120), facture_cadrans)
   calc_cadrans.calculate()
   print(calc_cadrans.df_simulation_tarifs[["Ligne", "Entrée(s)", "Résultat"]].to_string(index=False))

Sortie réelle (une ligne « dépassement réactif » par tarif simulé, résumées par « … ») :

.. code-block:: text

   …
                                     Ligne                                   Entrée(s)   Résultat
   Scenarios autres tarifs HTA (3 cadrans)
              Scenario T41 - Total Facture                                         T41 146,022.26
              Scenario T42 - Total Facture                                         T42 114,141.80
              Scenario T43 - Total Facture                                         T43 108,529.28
              Scenario T44 - Total Facture                                         T44 121,730.19
                        Tarif de reference                                         T41
                         Montant reference                                             146,022.26
                          Tarif recommande                                         T43
                        Montant recommande                                             108,529.28
                            Gain potentiel                                              37,492.97
                        Gain potentiel (%)                                                  25.68
                                Suggestion Modifier vers T43 pour optimiser la facture

Sur ce profil, le tarif 43 (jour / nuit) coûterait 37 493 DA de moins par mois
que le 41. L'essentiel de l'écart vient de la redevance fixe du tarif 41
(38 673,35 DA/mois, contre 515,65 DA/mois pour les tarifs 42 à 44, valeurs
publiées par la CREG). Le tarif 41 ne devient intéressant que pour une grosse
consommation de nuit et d'heures pleines.

Les postes suivent l'horaire de la CREG : pointe de 17 h à 21 h, nuit de 22 h 30 à
6 h, heures pleines le reste du temps.

Pièges
------

1. **Contrôlez la grille retenue.** La ligne « Grille tarifaire » de
   ``calc.df_contrat`` dit quelle grille a servi. Quand plusieurs grilles
   couvrent la période, la plus récente l'emporte. Jusqu'au 28/09/2026, une
   grille étiquetée « TURPE 5 » aux coefficients uniformes (b = 6,44,
   c = 0,0369) masquait la TURPE 6 HTA CU_pf d'août 2021 à janvier 2025 ; elle
   est retirée. Une période sans grille lève ``GrilleTURPEIntrouvableError``.

2. **Accise.** Vérifiez le **code tarif** imprimé sur la facture. Sans
   saisie, une facture qui finit à partir du 01/08/2025 est calculée au tarif
   normal DGFiP (26,58 €/MWh en PME de février à juillet 2026) : un site
   électro-intensif (0,50 €/MWh), électro-sensible (3,00) ou grand consommateur
   (5,50) doit déclarer ``input_Contrat(tarif_reduit_accise=...)``, sinon
   l'accise est surestimée de 5 à 53 fois. Un taux saisi dans
   ``c_euro_kwh_CSPE_TICFE`` l'emporte toujours (exonérations, centres de
   données…). Avant le 01/08/2025, le taux vient de la grille, non sourcé
   (``AcciseNonVerifieeWarning``) : saisissez-le. Détail et taux :
   :ref:`turpe_accise_tarifs_reduits`.

3. **Gaz : grilles jusqu'à début 2027.** L'accise s'arrête au 31 janvier 2027, le transport au
   31 mars 2027 et la distribution au 30 juin 2027 ; au-delà, le calcul est refusé. Une facture à
   cheval sur deux grilles est répartie au nombre de jours : si le fournisseur applique la grille du premier
   jour, saisissez ``gas_grid_split="premier_jour"`` dans ``EnergyBill``. Contrôle des grilles : section 4.5 de
   :doc:`contrat_gaz`.

4. **Option TP.** ``type_tarif_acheminement="TP"`` exige
   ``input_Contrat(distance=...)`` en km : abonnement, souscription de
   capacité (CJA × tarif annuel) et terme à la distance (EUR/m/an) sont
   proratisés ; l'option TP n'a pas de terme proportionnel. Saisissez aussi
   ``densite_commune_hab_km2`` (``commune_density_hab_km2`` dans ``EnergyBill``) : au-delà de 400 hab/km², le
   terme à la distance est multiplié par 1,75, puis par 3 au-delà de 4 000.

5. **Gaz : un seul seuil de proratisation.** ATRD, ATRT, compensation de
   stockage et CTA suivent la même règle : une facture de 28 à 35 jours porte
   le douzième de l'annuel, toute autre durée le prorata au jour.

6. **Sonalgaz BT : montants trimestriels.** Pour les codes 51 à 54, les
   montants sont calculés sur un trimestre et libellés « DA/trimestre » dans
   ``calc.df``.

7. **Poste non tarifé.** Un poste saisi qui n'existe pas dans le code tarif
   (``kWh_jour`` en tarif 41, par exemple) lève une ``ValueError`` qui liste
   les postes du tarif (il était facturé 0 DA et comptait dans le seuil
   d'énergie réactive).

8. **Sonalgaz gaz 23M/23NM.** La tranche 4 du 23M est facturée en cDA comme
   les autres (elle l'était cent fois trop cher avant le 28/09/2026), et la
   dernière tranche du 23NM (au-delà de 2 500 thermies/mois) est facturée.

9. **Sonalgaz HTA : saisissez 0 si la taxe ne figure pas sur la facture.** Sans saisie
   (``None``), la taxe sur les produits énergétiques vaut 3 cDA/kWh en HTA et 0 en basse tension. Sur la
   facture de février 2025 de la section suivante, l'oublier rend le total trop haut de 392,47 DA. Une valeur
   négative est refusée.

10. **Sonalgaz : TVA à 19 % partout.** Ce taux est vérifié sur des factures HTA et
    haute pression. Il ne l'est pas pour les ménages (codes 5x et 23) : comparez la
    ligne TVA de la facture.

10.3.7. Contrôler une facture complète avec EnergyBill
--------------------------------------------------------

``Facture.EnergyBill`` donne les **mêmes noms de postes** à toutes les factures :
``fixed_charge``, ``capacity_charge``, ``peak_demand_charge``, ``energy_charge``,
``reactive_charge``, ``total_excl_vat``, ``vat``, ``total_bill``. Il délègue le calcul
aux modules précédents. C'est le nœud 982 de l'interface.

Le bloc recalcule quatre factures réelles et affiche, pour chaque poste, le montant
imprimé, le montant calculé et l'écart :

.. code-block:: python

   from Facture.EnergyBill import Object as Facture

   def facture(**entrees):
       f = Facture()
       for nom, valeur in entrees.items():
           if not hasattr(f, nom):
               raise AttributeError(f"entrée inconnue : {nom}")
           setattr(f, nom, valeur)
       f.calculate()
       return f

   # 1) Électricité HTA LU_pf, avril 2023 (acheminement et CTA ; prix de fourniture non saisis)
   elec_fr = dict(family="TURPE", start="2023-04-01", end="2023-04-30",
                  voltage_domain="HTA", usage_version="LU_pf",
                  PS_pointe_kW=129, PS_HPH_kW=129, PS_HCH_kW=129, PS_HPB_kW=129, PS_HCB_kW=250,
                  kWh_HPB=15998, kWh_HCB=9287, fixed_billing="jour",
                  electricity_excise_EUR_kWh=0.0005)
   # 2) Gaz T4, octobre 2025
   gaz_fr = dict(family="ATR_gaz", start="2025-10-01", end="2025-10-31",
                 gas_access_tariff="T4", CAR_MWh=15466.8, CJA_MWh_j=109,
                 gas_profile="P016", weather_station="PARIS-MONTSOURIS",
                 transport_network="GRTgaz", regional_tariff_level=2,
                 modulation_MWh_j=29.015, gas_kWh=1028546, gas_price_EUR_kWh=0.05036)
   # 3) Électricité Sonalgaz, tarif 42, février 2025
   elec_dz = dict(family="SONALGAZ_elec", tariff_code="42", start="2025-02-01", end="2025-02-28",
                  PMD_kW=80, PMA_kW=37, kWh_hors_pointe=9665.97, kWh_pointe=3416.34,
                  kvarh_reactif=11540.32, housing_tax_DA=100,
                  energy_products_tax_cDA_kWh=0)   # taxe absente de la facture (piège 9)
   # 4) Gaz Sonalgaz, tarif 11, mars 2025
   gaz_dz = dict(family="SONALGAZ_gaz", tariff_code="11", start="2025-03-01", end="2025-03-31",
                 DMD_thermie_h=40000, DMA_thermie_h=37079, thermies=23177817.83,
                 maintenance_fee_DA=18000)

   # Montants imprimés sur les quatre factures
   RELEVES = [
       ("Élec. HTA", elec_fr, {"fixed_charge": 30.97 + 26.24, "capacity_charge": 308.44,
                               "energy_charge": 127.98 + 62.22}),
       ("Gaz T4", gaz_fr, {"network_charge": 4176.67 + 5638.49, "total_excl_vat": 78576.98,
                           "vat": 15715.39, "total_bill": 94292.37}),
       ("Élec. 42", elec_dz, {"fixed_charge": 515.65, "capacity_charge": 3096.00,
                              "peak_demand_charge": 6681.46, "energy_charge": 17460.61 + 29791.17,
                              "reactive_charge": 2276.12, "total_excl_vat": 59821.01,
                              "vat": 11365.99, "total_bill": 71287.00}),
       ("Gaz 11", gaz_dz, {"capacity_charge": 234400.00, "peak_demand_charge": 1074178.63,
                           "energy_charge": 2878684.97, "total_excl_vat": 4259687.40,
                           "vat": 809340.61, "total_bill": 5143756.99}),
   ]
   for nom, entrees, releve in RELEVES:
       f = facture(**entrees)
       for poste, montant in releve.items():
           calcule = getattr(f, poste)
           print(f"{nom:9s} {poste:18s} {montant:12.2f} {calcule:12.2f} {calcule - montant:+7.2f} {f.currency}")

Sortie réelle :

.. code-block:: text

   Élec. HTA fixed_charge              57.21        57.21   +0.00 EUR
   Élec. HTA capacity_charge          308.44       308.44   +0.00 EUR
   Élec. HTA energy_charge            190.20       190.20   +0.00 EUR
   Gaz T4    network_charge          9815.16      9815.16   +0.00 EUR
   Gaz T4    total_excl_vat         78576.98     78576.98   +0.00 EUR
   Gaz T4    vat                    15715.39     15715.39   +0.00 EUR
   Gaz T4    total_bill             94292.37     94292.37   +0.00 EUR
   Élec. 42  fixed_charge             515.65       515.65   +0.00 DA
   Élec. 42  capacity_charge         3096.00      3096.00   +0.00 DA
   Élec. 42  peak_demand_charge      6681.46      6681.46   +0.00 DA
   Élec. 42  energy_charge          47251.78     47251.78   -0.00 DA
   Élec. 42  reactive_charge         2276.12      2276.12   -0.00 DA
   Élec. 42  total_excl_vat         59821.01     59821.01   -0.00 DA
   Élec. 42  vat                    11365.99     11365.99   +0.00 DA
   Élec. 42  total_bill             71287.00     71287.00   -0.00 DA
   Gaz 11    capacity_charge       234400.00    234400.00   +0.00 DA
   Gaz 11    peak_demand_charge   1074178.63   1074178.63   +0.00 DA
   Gaz 11    energy_charge        2878684.97   2878684.97   +0.00 DA
   Gaz 11    total_excl_vat       4259687.40   4259687.40   +0.00 DA
   Gaz 11    vat                   809340.61    809340.61   -0.00 DA
   Gaz 11    total_bill           5143756.99   5143756.99   +0.00 DA

Pour votre facture, recopiez un des quatre dictionnaires et changez les valeurs. Un
écart sur ``energy_charge`` vient d'un prix ou d'une relève ; un écart sur
``capacity_charge``, d'une puissance souscrite ou d'une grille.

**Coût marginal, dépassements et refus.** La suite du même script :

.. code-block:: python

   # variante : 100 MWh de gaz en plus, puis des dépassements de puissance
   base = facture(**gaz_fr)
   plus = facture(**{**gaz_fr, "gas_kWh": gaz_fr["gas_kWh"] + 100_000})
   print(f"gaz : coût moyen {base.average_price_excl_vat:.2f}, coût marginal "
         f"{base.marginal_price_excl_vat_EUR_MWh:.2f} EUR/MWh "
         f"(pente mesurée {(plus.total_excl_vat - base.total_excl_vat) / 100:.2f})")

   depassement = facture(**{**elec_fr, "PS_overrun_sq_pointe_kW2": 400, "PS_overrun_sq_HCB_kW2": 2500})
   print(f"HTA : dépassements {depassement.peak_demand_charge:.2f} EUR")

   # cas refusés
   for entrees in ({"PS_overrun_hours": 2}, {"end": "2023-05-31", "PS_overrun_sq_HPB_kW2": 100}):
       try:
           facture(**{**elec_fr, **entrees})
       except ValueError as e:
           print("refusé :", e)

Sortie réelle :

.. code-block:: text

   gaz : coût moyen 76.40, coût marginal 66.97 EUR/MWh (pente mesurée 66.97)
   HTA : dépassements 31.72 EUR
   refusé : Facture TURPE : en HTA, la CMDPS se calcule sur Σ ΔP² par classe temporelle (kW²), pas sur des heures de dépassement
   refusé : Facture TURPE : la CMDPS est mensuelle ; saisir les dépassements mois par mois (période de 61 jours)

* **Une économie de gaz se chiffre au coût marginal**, 66,97 EUR/MWh, pas au coût moyen,
  76,40 : l'abonnement et la capacité restent dus.
* **Les dépassements** suivent le barème de la CRE (délibération 2022-158) :
  0,04 × (22,75 × √400 + 6,76 × √2 500) = 31,72 EUR. En HTA on saisit Σ ΔP² par plage ;
  en BT > 36 kVA, des heures (``PS_overrun_hours``).
* **TVA de l'électricité française** : elle n'est calculée que si vous donnez
  ``vat_rate``. Sinon ``vat`` et ``total_bill`` valent ``None``.

.. _facture_hta_complete:

Facture d'électricité HTA complète : fourniture, réactif, TVA
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Même fonction ``facture``, cette fois avec les prix du fournisseur et le réactif relevé en pointe et en heures pleines
de saison haute (``kvarh_pointe_HPH``).

.. code-block:: python

   # facture HTA complète de janvier 2026 (prix de fourniture inventés : reprenez ceux du contrat)
   site = dict(family="TURPE", start="2026-01-01", end="2026-01-31", voltage_domain="HTA", usage_version="LU_pf",
               PS_pointe_kW=400, PS_HPH_kW=450, PS_HCH_kW=450, PS_HPB_kW=450, PS_HCB_kW=450,
               kWh_pointe=20_000, kWh_HPH=90_000, kWh_HCH=60_000,
               supply_price_pointe_EUR_kWh=0.14, supply_price_HPH_EUR_kWh=0.11, supply_price_HCH_EUR_kWh=0.08,
               supplier_subscription_EUR_year=600, vat_rate=0.20)

   f = facture(**site, kvarh_pointe_HPH=70_000)
   for nom, montant in (("part fixe", f.fixed_charge), ("puissance souscrite", f.capacity_charge),
                        ("énergie et réseau variable", f.energy_charge), ("CTA et accise", f.taxes_excl_vat),
                        ("réactif", f.reactive_charge), ("total hors TVA", f.total_excl_vat),
                        ("total TTC", f.total_bill)):
       print(f"{nom:27s} {montant:10.2f} EUR")
   print(f"prix moyen, réactif compris : {f.average_price_excl_vat:.1f} EUR/MWh")

   # prix d'un MWh économisé, plage par plage, réactif non compté
   f = facture(**site)
   for plage in ("kWh_pointe", "kWh_HPH", "kWh_HCH"):
       moins = facture(**{**site, plage: site[plage] - 10_000})
       print(f"1 MWh économisé, {plage[4:]:6s} : {(f.total_excl_vat - moins.total_excl_vat) / 10:.1f} EUR")

Sortie réelle :

.. code-block:: text

   part fixe                       118.64 EUR
   puissance souscrite            1337.42 EUR
   énergie et réseau variable    20802.00 EUR
   CTA et accise                  4692.44 EUR
   réactif                         634.40 EUR
   total hors TVA                27584.90 EUR
   total TTC                     33101.88 EUR
   prix moyen, réactif compris : 162.3 EUR/MWh
   1 MWh économisé, pointe : 192.3 EUR
   1 MWh économisé, HPH    : 156.8 EUR
   1 MWh économisé, HCH    : 120.5 EUR

* **Chiffrez une économie plage par plage.** Ici, un MWh économisé vaut 192 EUR en pointe et 120 EUR en
  heures creuses. Le prix moyen, 162 EUR, se trompe dans les deux cas.
* **Réactif.** En HTA, de novembre à mars, en pointe et en heures pleines, 0,4 kvarh par kWh est
  gratuit ; le reste coûte 2,44 c€/kvarh. Source : CRE, délibération 2025-78, § 5.2.1.15 p. 165, grille
  d'août 2025 à juillet 2026. Prenez le prix de votre grille pour une autre période. Ce texte supprime ce
  poste au soutirage en BT > 36 kVA (p. 127). Il en ajoute un en HTA pour le réactif **injecté** en
  heures creuses de saison basse, non calculé ici.

.. list-table::
   :header-rows: 1
   :widths: 46 54

   * - Réglage
     - Valeur à saisir
   * - ``supply_price_pointe_EUR_kWh``, ``…_HPH_…``, ``…_HCH_…``, ``…_HPB_…``, ``…_HCB_…``
     - Prix du fournisseur par plage, hors réseau et hors taxes. Défaut : 0
   * - ``supplier_subscription_EUR_year``
     - Abonnement du fournisseur, par an
   * - ``contract_framework``
     - ``"contrat unique"`` (défaut) ou ``"CARD"``, si le contrat de réseau est signé avec Enedis
   * - ``electricity_excise_reduced_profile``
     - Tarif réduit d'accise du site (:doc:`contrat_electricite`)
   * - ``PS_increase_kW``
     - Changement de puissance souscrite à simuler, négatif pour une baisse
   * - ``vat_rate``
     - 0,20 et non 20

.. code-block:: python

   # variante : puissance souscrite, contrat séparé, accise réduite
   baisse = facture(**{**site, "PS_increase_kW": -50})
   print(f"50 kW souscrits en moins : {baisse.PS_change_network_cta_annual_delta_EUR_year:+.0f} EUR/an ; "
         f"total affiché {baisse.total_excl_vat:.2f} EUR, inchangé")
   for nom, reglage in (("contrat réseau séparé (CARD)", {"contract_framework": "CARD"}),
                        ("accise « électro-sensible »", {"electricity_excise_reduced_profile": "électro-sensible"})):
       v = facture(**{**site, **reglage})
       print(f"{nom} : {v.total_excl_vat - f.total_excl_vat:+.2f} EUR sur le mois")

   print("réactif non saisi :", f.diagnostics)

   # saisies refusées
   for reglage in ({"kvarh_reactif": 70_000}, {"kWh_pleine": 50_000}, {"PMA_kW": 480},
                   {"PS_pointe_kW": 500}, {"vat_rate": 20}, {"electricity_excise_reduced_profile": "industriel"}, {"PS_increase_kW": -500}):
       try:
           facture(**{**site, **reglage})
       except ValueError as e:
           print("refusé :", e)

Sortie réelle :

.. code-block:: text

   50 kW souscrits en moins : -2154 EUR/an ; total affiché 26950.50 EUR, inchangé
   contrat réseau séparé (CARD) : +6.51 EUR sur le mois
   accise « électro-sensible » : -3874.30 EUR sur le mois
   réactif non saisi : énergie réactive non saisie (kvarh_pointe_HPH) : CER comptée à 0
   refusé : Facture : kvarh_reactif = 70000 non lu par la famille TURPE, la facture l'omettrait ; en TURPE le réactif se saisit dans kvarh_pointe_HPH (pointe et heures pleines de saison haute seulement)
   refusé : Facture : kWh_pleine = 50000 non lu par la famille TURPE, la facture l'omettrait
   refusé : Facture TURPE : PMA_kW = 480 dépasse toutes les puissances souscrites (450 kW au plus), mais aucun dépassement n'est saisi ; la CMDPS se calcule sur PS_overrun_sq_*_kW2 (HTA) ou PS_overrun_hours (BT > 36 kVA)
   refusé : Facture TURPE : Puissances souscrites décroissantes (PS_pointe = 500 > PS_HPH = 450) : le TURPE exige Pointe ≤ HPH ≤ HCH ≤ HPB ≤ HCB (CRE, délibération n° 2025-78, p. 150 et 154). La part fixe calculée est trop basse ; vérifiez les puissances du contrat.
   refusé : Facture TURPE : taux de TVA attendu entre 0 et 1 (reçu 20)
   refusé : tarif_reduit_accise 'industriel' inconnu : concurrence internationale, grand consommateur, électro-intensif, électro-sensible.
   refusé : Baisse de 500 kW : puissances souscrites négatives {'PS_pointe': -100, 'PS_HPH': -50, 'PS_HCH': -50, 'PS_HPB': -50, 'PS_HCB': -50}.

* **Un changement de puissance ne modifie pas la facture affichée.** Lisez les résultats
  ``PS_change_…``. Ils ne comptent pas les dépassements qu'une baisse peut provoquer.
* **Une énergie saisie dans un champ de Sonalgaz est refusée** (``kvarh_reactif``, ``kWh_pleine``). Jusqu'à la version
  202612230530, elle était ignorée sans message : vérifiez les factures faites avant.
* **Puissances souscrites** : chacune doit être au moins égale à la précédente, de la pointe aux heures
  creuses de saison basse (même délibération, p. 150). Une suite décroissante est refusée ; ``Facture.TURPE`` employé
  seul avertit seulement.
* **Réactif** : laissé vide en HTA, il est compté à 0 et ``diagnostics`` le dit. Hors d'août 2025 à juillet 2026, le
  prix n'est pas dans la bibliothèque : la saisie est refusée. Une facture couvre un mois, car la part gratuite ne
  se reporte pas d'un mois sur l'autre.

Les prix de fourniture sont inventés : cet exemple montre la méthode. Il ne valide pas le total.

10.3.8. Grilles Sonalgaz contrôlées sur les fiches de la CREG
---------------------------------------------------------------

Les tarifs algériens sont fixés par la décision CREG D/22-15/CD du 29 décembre 2015,
hors taxes, depuis le 1er janvier 2016. Le bloc compare la grille livrée aux deux
fiches tarifaires de la CREG (HTA et moyenne pression ; BT et basse pression) :

.. code-block:: python

   import json
   from pathlib import Path
   import Facture.EnergyBill as module_facture

   # Fiche HTA-MP p. 4, 5 et 10 ; fiche BT-BP p. 4, 5, 6 et 10.
   # Ordre : redevance fixe, puissance ou débit souscrit, puissance absorbée, prix de l'énergie
   CREG = {"elec": {
       "41": (38673.35, 25.85, 116.15, 872.02, 193.76, 102.40),
       "42": (515.65, 38.70, 180.58, 872.02, 180.64),
       "43": (515.65, 38.70, 154.56, 428.30, 102.40),
       "44": (515.65, 38.70, 180.58, 375.62),
       "51M": (286.44, 29.85, 811.47, 216.45, 120.50), "51NM": (286.44, 29.85, 811.47, 216.45, 120.50),
       "52M": (66.40, 29.85, 811.47, 178.07), "52NM": (66.40, 29.85, 811.47, 178.07),
       "53M": (66.40, 14.81, 486.98, 120.50), "53NM": (66.40, 14.81, 486.98, 120.50),
       "54M": (4.37, 177.87, 417.89, 481.20, 547.96), "54NM": (4.37, 417.89, 481.20, 547.96)},
       "gaz": {
       "21": (7882.73, 12.42, 20.55), "22": (788.23, 3.02, 42.63),
       "23M": (28.50, 16.82, 32.45, 40.25, 45.99), "23NM": (28.50, 32.45, 40.25, 45.99)}}

   dossier = Path(module_facture.__file__).parent
   for energie, publie in CREG.items():
       grille = json.loads((dossier / f"coefficients_sonalgaz_{energie}.json").read_text(encoding="utf-8"))
       grille = grille["coefficients"] if isinstance(grille, dict) else grille
       livre = {g["code_tarif"]: tuple(v for k, v in g.items() if isinstance(v, (int, float)) and v
                                       and "reactive" not in k and "_lim_" not in k) for g in grille}
       exacts = [code for code, valeurs in publie.items() if livre[code] == valeurs]
       print(f"{energie} : {len(exacts)} codes exacts sur {len(publie)}",
             "| non contrôlés :", ", ".join(c for c in livre if c not in publie))

Sortie réelle :

.. code-block:: text

   elec : 12 codes exacts sur 12 | non contrôlés : 31, 32
   gaz : 4 codes exacts sur 4 | non contrôlés : 11, 21T

Les bornes de tranches (125, 250 et 1 000 kWh, 1 125, 2 500 et 7 500 thermies par
trimestre) et les prix du réactif (45,53 et 9,11 cDA/kvarh en HTA) sont aussi ceux des
fiches.

Voir aussi : :doc:`contrat_electricite`, :doc:`contrat_gaz`,
:doc:`exemples/exemple_hta_cu_pf`, :doc:`exemples/exemple_bt_p36_cu_facture_reelle`.

**Module documenté :** ``Facture.EnergyBill``.

.. admonition:: Validation : quatre factures réelles et les fiches tarifaires de la CREG
   :class: validation

   **Source** : quatre factures réelles rendues anonymes, dont les montants sont relevés
   dans les tests de la bibliothèque ; fiches tarifaires de la CREG, HTA et moyenne
   pression (p. 4, 5, 10), BT et basse pression (p. 4 à 6, 10), relues.
   **Montage** : ``EnergyBill``, sections 10.3.7 et 10.3.8 (codes exécutés).

   .. list-table::
      :header-rows: 1

      * - Facture
        - Relevé
        - Modèle
      * - Électricité HTA LU, avril 2023 : gestion, comptage et soutirage
        - 555,85 EUR
        - 555,85
      * - Gaz T4, octobre 2025 : total TTC
        - 94 292,37 EUR
        - 94 292,37
      * - Électricité Sonalgaz 42, février 2025 : total
        - 71 287,00 DA
        - 71 287,00 (392 de trop si la taxe n'est pas saisie)
      * - Gaz Sonalgaz 11, mars 2025 : total
        - 5 143 756,99 DA
        - 5 143 756,99
      * - Grilles Sonalgaz, 16 codes
        - CREG
        - 16 exacts

   **Ce que disent les chiffres.** Les quatre calculateurs retrouvent une facture émise
   au centime, à condition de recopier ses conventions : composantes fixes au jour,
   modulation du gaz, taxes locales.

   **Conclusion.** Validé pour ces quatre types de contrat. Ne sont pas contrôlés : les
   codes Sonalgaz 31, 32 et 21T (fiche haute tension non obtenue) et la TVA des ménages
   algériens. Le TURPE et le gaz français ont leurs propres validations
   (:doc:`contrat_electricite`, :doc:`contrat_gaz`).
