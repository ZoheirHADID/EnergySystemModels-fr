.. _purge-condensats-economies:

Purge de chaudière et retour de condensats : économies
======================================================

Vous réduisez la purge de déconcentration d'une chaudière, ou vous récupérez sa chaleur ? ``ThermodynamicCycles.FlashTank.BlowdownSavings``
compare avant et après : purge, eau, chaleur perdue, combustible. Vous rendez des condensats à la chaudière, ou vous utilisez
leur vapeur de détente ? ``CondensateReturnSavings`` rend la part revaporisée, la chaleur, le combustible et l'eau d'appoint
économisés.

Les deux classes font un bilan avant/après : débit de vapeur, pression et rendement de chaudière sont les mêmes des deux côtés.

Purge : passer de 8 à 6 %
-------------------------

.. math::

   \dot m_{purge} = b \, \dot m_{vapeur} \quad \text{(base vapeur)}, \qquad
   \dot m_{purge} = \frac{b \, \dot m_{vapeur}}{1 - b} \quad \text{(base eau alimentaire)}

.. math::

   E_{combustible} = \frac{\dot m_{purge} \, (h_{purge} - h_{appoint}) \, t}{\eta}

- *h*\ :sub:`purge` : eau saturée à la pression de la chaudière ;
- ``basis`` dit à quoi le taux ``b`` est rapporté : ``vapeur`` produite ou ``eau_alimentaire``.

.. code-block:: python

    from ThermodynamicCycles.FlashTank import BlowdownSavings

    # BREF ENE (2009), annexe 7.10.1, Example 1 : 25 t/h à 25 bar effectifs, purge de 8 à 6 % de la vapeur
    purge = BlowdownSavings.Object()
    purge.steam_flow = 25000 / 3600     # kg/s
    purge.P_boiler = 25e5 + 101325      # Pa absolus
    purge.rate_before = 0.08
    purge.rate_after = 0.06
    purge.basis = 'vapeur'              # taux rapportés à la vapeur produite
    purge.T_makeup_degC = 20.0
    purge.eta_boiler = 0.82
    purge.hours = 5500
    purge.calculate()
    print(f"Purge : {purge.blowdown_before:.0f} -> {purge.blowdown_after:.0f} kg/h")
    print(f"Eau économisée : {purge.water_saved:.0f} t/an")
    print(f"Chaleur perdue : {purge.heat_before:.1f} -> {purge.heat_after:.1f} GJ/an")
    print(f"Combustible économisé : {purge.fuel_saved:.1f} GJ/an")

Sortie réelle :

.. code-block:: text

   Purge : 2000 -> 1500 kg/h
   Eau économisée : 2750 t/an
   Chaleur perdue : 9765.7 -> 7324.3 GJ/an
   Combustible économisé : 2977.4 GJ/an

Le document publie 500 kg/h de purge en moins, 2 750 t/an d'eau et 2 978,7 GJ/an de combustible.

Donner les salinités à la place des taux
----------------------------------------

Avec ``tds_feedwater``, les taux sont ignorés : la purge vient des salinités de l'eau alimentaire et de la chaudière.

.. code-block:: python

    # mêmes purges données par les salinités : 180 mg/l à l'alimentation, 2250 puis 3000 mg/l en chaudière
    tds = BlowdownSavings.Object()
    tds.steam_flow = 45350 / 3600
    tds.P_boiler = 10e5 + 101325
    tds.tds_feedwater = 180.0
    tds.tds_before = 2250.0
    tds.tds_after = 3000.0
    tds.T_makeup_degC = 15.5
    tds.eta_boiler = 0.82
    tds.calculate()
    print(f"Purge : {tds.blowdown_before:.0f} -> {tds.blowdown_after:.0f} kg/h")
    print(f"Combustible économisé : {tds.fuel_saved:.0f} GJ/an")

Sortie réelle :

.. code-block:: text

   Purge : 3943 -> 2895 kg/h
   Combustible économisé : 8023 GJ/an

180/2250 = 8 % et 180/3000 = 6 % de l'eau alimentaire : c'est l'Example 2 du BREF (45 350 kg/h, 10 bar effectifs), qui publie
1 049 kg/h de purge en moins. Calculé : 1 048,8 kg/h. Les salinités sont des valeurs d'exemple choisies pour retrouver ces taux.

Récupérer la chaleur de la purge
--------------------------------

Donnez ``P_flash`` et ``T_drain_degC`` : la purge **après** passe par un ballon de détente, puis par un échangeur qui la
refroidit jusqu'à ``T_drain_degC``. La vapeur détendue et la chaleur de l'eau sont déduites de la perte.

.. code-block:: python

    # variante : purge inchangée (6 %), mais détendue à 1,5 bar absolu puis refroidie à 40 °C
    purge.rate_before = 0.06
    purge.P_flash = 1.5e5
    purge.T_drain_degC = 40.0
    purge.calculate()
    print(f"Part détendue en vapeur : {purge.flash_fraction:.1%}")
    print(f"Chaleur récupérée : {purge.heat_recovered:.0f} GJ/an sur {purge.heat_before:.0f}")
    print(f"Combustible économisé : {purge.fuel_saved:.0f} GJ/an")

Sortie réelle :

.. code-block:: text

   Part détendue en vapeur : 22.7%
   Chaleur récupérée : 6791 GJ/an sur 7324
   Combustible économisé : 8282 GJ/an

La récupération rapporte ici près de trois fois la réduction du taux de 8 à 6 %. Une eau rejetée plus froide que l'eau d'appoint
qui la refroidit est refusée.

Condensats : utiliser la vapeur de détente
------------------------------------------

Les condensats saturés à la pression du procédé se détendent dans la bâche :

.. math::

   x = \frac{h_l(P_{\text{procédé}}) - h_l(P_{\text{bâche}})}{h_v(P_{\text{bâche}}) - h_l(P_{\text{bâche}})}

.. math::

   Q = \left[ x \, r_v \, (h_v - h_{appoint}) + (1 - x) \, r_c \, (h_{retour} - h_{appoint}) \right] \dot m \, t

- *r*\ :sub:`c` : part des condensats rendue à la chaudière (``return_before``, ``return_after``) ;
- *r*\ :sub:`v` : part de la vapeur de détente utilisée (``flash_before``, ``flash_after``).

.. code-block:: python

    from ThermodynamicCycles.FlashTank import CondensateReturnSavings

    # BREF ENE (2009), annexe 7.10.3, Example 2 : 2268 kg/h de condensats détendus de 10 à 2 bar effectifs
    cond = CondensateReturnSavings.Object()
    cond.condensate_flow = 2268 / 3600  # kg/s
    cond.P_process = 10e5 + 101325      # Pa absolus
    cond.P_receiver = 2e5 + 101325
    cond.return_before = 1.0            # les condensats reviennent déjà
    cond.return_after = 1.0
    cond.flash_before = 0.0             # vapeur de détente perdue avant
    cond.flash_after = 1.0              # utilisée après
    cond.T_makeup_degC = 21.1
    cond.eta_boiler = 1.0               # le BREF chiffre la chaleur, pas le combustible
    cond.calculate()
    print(f"Part revaporisée : {cond.flash_fraction:.2%}, soit {cond.flash_steam:.1f} kg/h")
    print(f"Chaleur économisée : {cond.heat_saved:.0f} GJ/an")
    print(f"Eau d'appoint économisée : {cond.water_saved:.0f} t/an")

Sortie réelle :

.. code-block:: text

   Part revaporisée : 10.13%, soit 229.8 kg/h
   Chaleur économisée : 5308 GJ/an
   Eau d'appoint économisée : 2013 t/an

Le document publie 10,3 %, 233,6 kg/h et 5 397 GJ/an : il lit le taux dans sa table 7.14, arrondie. Écart : −1,6 %.

Condensats : mettre en place un retour
--------------------------------------

.. code-block:: python

    # variante : aucun retour avant, tout rendu après, bâche à la pression atmosphérique, chaudière à 80 %
    cond.P_receiver = 101325.0
    cond.return_before, cond.return_after = 0.0, 1.0
    cond.flash_before, cond.flash_after = 0.0, 0.0
    cond.T_makeup_degC = 15.0
    cond.eta_boiler = 0.80
    cond.calculate()
    print(f"Part revaporisée : {cond.flash_fraction:.1%} (perdue à l'évent)")
    print(f"Combustible économisé : {cond.fuel_saved:.0f} GJ/an, eau : {cond.water_saved:.0f} t/an")
    print(f"Vers la chaudière : {cond.Condensate_Outlet.F * 3600:.0f} kg/h")

Sortie réelle :

.. code-block:: text

   Part revaporisée : 16.1% (perdue à l'évent)
   Combustible économisé : 7422 GJ/an, eau : 16679 t/an
   Vers la chaudière : 1904 kg/h

Sur 2 268 kg/h, 1 904 reviennent : le reste part à l'évent de la bâche tant que ``flash_after`` vaut 0.

Paramètres à personnaliser
--------------------------

``BlowdownSavings`` :

.. list-table::
   :header-rows: 1
   :widths: 26 10 12 52

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``steam_flow``
     - kg/s
     - vide
     - Vapeur produite, sans raccord
   * - ``P_boiler``
     - Pa
     - vide
     - Pression absolue de chaudière, sans raccord
   * - ``rate_before``, ``rate_after``
     - —
     - vide
     - Taux de purge avant et après
   * - ``basis``
     - —
     - ``vapeur``
     - Base des taux : ``vapeur`` ou ``eau_alimentaire``
   * - ``tds_feedwater``
     - mg/l
     - vide
     - Salinité de l'eau alimentaire ; donnée, elle remplace les taux
   * - ``tds_before``, ``tds_after``
     - mg/l
     - vide
     - Salinité en chaudière avant et après
   * - ``T_makeup_degC``
     - °C
     - 15
     - Température de l'eau d'appoint
   * - ``eta_boiler``
     - —
     - vide
     - Rendement de la chaudière ; à donner
   * - ``hours``
     - h
     - 8 760
     - Durée annuelle
   * - ``P_flash``
     - Pa
     - vide
     - Pression absolue du ballon de détente après ; vide = sans récupération
   * - ``T_drain_degC``
     - °C
     - vide
     - Température de l'eau rejetée après récupération

Résultats : ``blowdown_before``, ``blowdown_after`` (kg/h), ``water_saved`` (t/an), ``heat_before``, ``heat_after``,
``heat_recovered`` (GJ/an), ``flash_fraction``, ``fuel_saved`` (GJ/an).

``CondensateReturnSavings`` :

.. list-table::
   :header-rows: 1
   :widths: 26 10 12 52

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``condensate_flow``
     - kg/s
     - vide
     - Débit de condensats, sans raccord
   * - ``P_process``
     - Pa
     - vide
     - Pression absolue du procédé, sans raccord
   * - ``P_receiver``
     - Pa
     - 101 325
     - Pression absolue de la bâche
   * - ``return_before``, ``return_after``
     - —
     - 0 et 1
     - Part de condensats rendue, avant et après
   * - ``flash_before``, ``flash_after``
     - —
     - 0 et 0
     - Part de vapeur de détente utilisée, avant et après
   * - ``T_return_degC``
     - °C
     - vide
     - Température d'arrivée à la chaudière ; vide = saturation de la bâche
   * - ``T_makeup_degC``
     - °C
     - 15
     - Température de l'eau d'appoint
   * - ``eta_boiler``
     - —
     - vide
     - Rendement de la chaudière ; à donner
   * - ``hours``
     - h
     - 8 760
     - Durée annuelle

Résultats : ``flash_fraction``, ``flash_steam`` (kg/h), ``heat_before``, ``heat_after``, ``heat_saved``, ``fuel_saved``
(GJ/an), ``water_saved`` (t/an).

Limites
-------

- **Avant et après à charge égale** : débit de vapeur, pression et rendement inchangés.
- **Condensats saturés** : un purgeur qui laisse passer de la vapeur vive n'est pas compté ici (:doc:`../004-hydraulic/releve_purgeurs`).
- **Bâche adiabatique.**
- **Retour de condensats** : l'économie de purge et de traitement d'eau qu'il entraîne n'est pas comptée par
  ``CondensateReturnSavings``.

Dans PyqtSimulator et sur le site
---------------------------------

- Nœud « Purge de chaudière : économie » (489) : entrée ``Steam_Inlet`` (vapeur produite, facultative), sortie
  ``Blowdown_Outlet`` (purge après, eau saturée à la pression de chaudière).
- Nœud « Retour de condensats : économie » (491) : entrée ``Condensate_Inlet`` (facultative), sorties ``Flash_Outlet`` (vapeur de
  détente) et ``Condensate_Outlet`` (condensats rendus).

Scène « Vapeur - purge, condensats, purgeurs et vannes nues (BREF 2009) », dans
**Exemples > 4 - Chaufferie, vapeur et combustion > Réseau de vapeur et condensats** : les deux exemples du BREF ci-dessus, avec
le relevé de purgeurs et la vanne nue.

Validation
----------

Purge :

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - BREF ENE 2009, p. 370 et 371, Example 1 : purge évitée
     - 500 kg/h
     - 500 kg/h
     - nul
   * - BREF, Example 1 : eau
     - 2 750 t/an
     - 2 750 t/an
     - nul
   * - BREF, Example 1 : combustible
     - 2 978,7 GJ/an
     - 2 977,4 GJ/an
     - −0,05 %
   * - BREF, p. 371, Example 2 (base eau alimentaire) : purge évitée
     - 1 049 kg/h
     - 1 048,8 kg/h
     - nul
   * - BREF, p. 162, Table 3.17, 1 % de purge à 2, 5, 10, 20 et 50 bar effectifs
     - 42 ; 52 ; 61 ; 74 ; 95 MJ/h
     - 42,1 ; 51,6 ; 61,4 ; 73,6 ; 94,8 MJ/h
     - 0,4 MJ/h au plus
   * - Taplin 2014, p. 217 (280 000 → 160 000 lb/j, 100 psig, 60 °F, 80 %)
     - 42,1 MMBtu/j
     - 42,1 MMBtu/j
     - nul
   * - Turner 2005, p. 115 (150 → 20 psig) : vapeur de détente
     - 12,5 %
     - 11,8 %
     - −0,7 point

Table 3.17 : 10 t/h de vapeur, eau à 20 °C, 88 % de la chaleur de purge récupérée. L'écart sur Turner est une lecture d'abaque.

Condensats :

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - BEE 2016, p. 84 (7 → 0 bar effectifs) : vapeur de détente
     - 13,4 %
     - 13,4 %
     - nul
   * - BREF, p. 375, Table 7.14, 10 bar eff. → 3,4 ; 2 ; 1 ; 0,34
     - 7,8 ; 10,3 ; 12,7 ; 14,9 %
     - 7,60 ; 10,13 ; 12,53 ; 14,64 %
     - −0,3 point au plus
   * - BREF, Table 7.14, 7 bar eff.
     - 4,6 ; 7,1 ; 9,6 ; 11,8 %
     - 4,76 ; 7,36 ; 9,79 ; 11,95 %
     - +0,3 point au plus
   * - BREF, Table 7.14, 5 bar eff.
     - 2,5 ; 5,1 ; 7,6 ; 9,9 %
     - 2,39 ; 5,02 ; 7,50 ; 9,69 %
     - −0,2 point au plus
   * - BREF, Table 7.14, 15 bar eff.
     - 10,4 ; 12,8 ; 15,2 ; 17,3 %
     - 11,24 ; 13,71 ; 16,04 ; 18,10 %
     - +0,8 à +0,9 point
   * - BREF, p. 374 et 375, Example 2 : part revaporisée
     - 10,3 %
     - 10,13 %
     - −0,2 point
   * - BREF, Example 2 : vapeur de détente
     - 233,6 kg/h
     - 229,8 kg/h
     - −1,6 %
   * - BREF, Example 2 : chaleur
     - 5 397 GJ/an
     - 5 308 GJ/an
     - −1,6 %
   * - Taplin 2014, p. 217 (700 000 gal/mois à 180 °F, appoint à 50 °F, 80 %)
     - 944 MMBtu/mois
     - 948 MMBtu/mois
     - +0,5 %

- **Commission européenne**, *Reference Document on Best Available Techniques for Energy Efficiency* (BREF ENE), 2009,
  § 3.2.5, Table 3.17, p. 162 ; § 3.2.14 et 3.2.15 ; annexe 7.10.1, Examples 1 et 2, p. 370 et 371 ; annexe 7.10.3, Table 7.14
  et Example 2, p. 374 et 375.
- **H. R. Taplin**, *Boiler Plant and Distribution System Optimization Manual*, 3e éd., 2014, ch. 11, p. 217.
- **W. C. Turner** (éd.), *Energy Management Handbook*, 5e éd., The Fairmont Press, 2005, ch. 5, p. 115.
- **Bureau of Energy Efficiency**, *Energy Efficiency in Thermal Utilities*, BEE, Inde, 2016, ch. 3, p. 84.
- Tests : ``test/Reference/test_vb154_steam_savings.py``.

.. warning::

   Trois écarts viennent des sources.

   - BREF, Table 7.14, ligne 15 bar : le calcul est 0,8 à 0,9 point au-dessus de l'imprimé. La source ne l'explique pas ; les
     trois autres lignes sont retrouvées à 0,3 point.
   - BREF, annexe 7.10.1, Example 2 : l'enthalpie de purge imprimée (787,4 kJ/kg) est celle de 10 bar, et non de 1 bar comme
     écrit.
   - Taplin, p. 217 : la masse est arrondie à 5,81 Mlb ; 700 000 × 8,34 = 5,84.

Voir aussi
----------

- :doc:`melangeur_flash_stockage` : la bouteille de détente elle-même ;
- :doc:`../004-hydraulic/releve_purgeurs` : vapeur perdue par les purgeurs défaillants ;
- :doc:`../001-heat_transfer/vannes_brides_nues` : chaleur perdue par les vannes et brides nues ;
- :doc:`../010-achat-energie/rentabilite_actions` : VAN et TRI de l'action.
