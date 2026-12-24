.. _economies-eau-chaude:

Économies d'eau chaude : douches, robinets, conduites
=====================================================

Pour chiffrer une pomme de douche économe, un mousseur ou des conduites calorifugées : donnez le débit et l'usage.
``Building.HotWaterSavings`` rend l'eau, l'énergie et le coût d'une année, avant et après.

.. math::

   E = \frac{V \, \rho \, \left[ h(T_{puisage} + \Delta T_{ligne}) - h(T_{froide}) \right]}{\eta}

- ``V`` : volume puisé par an ; *T*\ :sub:`puisage` : température de l'eau **mitigée**, au point d'usage ;
- ``ΔT_ligne`` : refroidissement entre le ballon et le point d'usage ;
- ``η`` : rendement de production, ou COP d'une pompe à chaleur.

Premier calcul : une pomme de douche
------------------------------------

.. code-block:: python

    from Building.HotWaterSavings import Object as EauChaude

    # Krarti (2011), exemple 15.1 : 2,5 puis 1,6 gal/min
    douche = EauChaude()
    douche.flow_L_min, douche.flow_after_L_min = 9.4635, 6.0567
    douche.minutes, douche.uses_per_day, douche.days = 10, 2, 300
    douche.T_use_C, douche.T_cold_C = 43.33, 12.78
    douche.efficiency = 0.95
    douche.energy_price, douche.water_price = 0.07, 1.0567     # $/kWh et $/m³
    douche.calculate()
    print(f"Eau : {douche.water_savings:.1f} m³/an")
    print(f"Énergie : {douche.energy_savings:.0f} kWh/an")
    print(f"Gain : {douche.annual_gain:.0f} $/an, dont eau {douche.water_gain:.0f} $")

Sortie réelle :

.. code-block:: text

   Eau : 20.4 m³/an
   Énergie : 757 kWh/an
   Gain : 75 $/an, dont eau 22 $

Le livre publie 5 400 gal (20,4 m³), 763 kWh et 75 $. N'oubliez pas le prix de l'eau : il fait ici 29 % du gain.

Calorifuger les conduites
-------------------------

Même volume, moins de refroidissement en ligne : le ballon peut être réglé plus bas.

.. code-block:: python

    # Krarti (2011), exemple 15.3 : bureaux de 1 000 personnes, chaudière au fioul
    bureaux = EauChaude()
    bureaux.volume_L_day, bureaux.days = 11356, 300
    bureaux.T_use_C, bureaux.T_cold_C = 48.89, 12.78
    bureaux.line_drop_K, bureaux.line_drop_after_K = 11.11, 5.56
    bureaux.efficiency = 0.75
    bureaux.energy_price = 0.02967                             # $/kWh de fioul
    bureaux.calculate()
    print(f"Avant : {bureaux.energy_year / 1000:.1f} MWh/an, {bureaux.cost_year:.0f} $/an")
    print(f"Gain : {bureaux.annual_gain:.0f} $/an ({bureaux.energy_savings_pct:.1f} %)")

Sortie réelle :

.. code-block:: text

   Avant : 246.3 MWh/an, 7308 $/an
   Gain : 859 $/an (11.8 %)

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 14 52

   * - Attribut
     - Défaut
     - Rôle
   * - ``flow_L_min``, ``minutes``, ``uses_per_day``
     - vide
     - Débit, durée et nombre de puisages
   * - ``volume_L_day``
     - vide
     - À la place des trois précédents : volume puisé par jour
   * - ``days``
     - vide
     - Jours d'usage par an
   * - ``T_use_C``, ``T_cold_C``
     - vide
     - Eau au point d'usage et eau froide
   * - ``line_drop_K``
     - 0
     - Refroidissement entre le ballon et le point d'usage
   * - ``T_hot_C``
     - vide
     - Eau chaude avant mélange : donne la part d'eau chaude ``hot_share``
   * - ``efficiency``
     - vide
     - Rendement (0,95) ou COP (3)
   * - ``flow_after_L_min``, ``minutes_after``, ``volume_after_L_day``
     - vide
     - Usage après ; vide = inchangé
   * - ``T_use_after_C``, ``line_drop_after_K``, ``efficiency_after``
     - vide
     - Températures et production après ; vide = inchangé
   * - ``energy_price``, ``water_price``, ``investment``
     - vide
     - Vide = non chiffré

Variante : trois actions sur la même douche, comparées à l'état actuel.

.. code-block:: python

    # variante : trois actions
    actions = {
        "douche plus longue, 12 min": {"minutes_after": 12},
        "eau à 40 °C": {"flow_after_L_min": None, "T_use_after_C": 40},
        "chauffe-eau thermodynamique, COP 3": {"flow_after_L_min": None, "efficiency_after": 3},
    }
    for nom, champs in actions.items():
        essai = EauChaude()
        for champ in ("flow_L_min", "flow_after_L_min", "minutes", "uses_per_day", "days", "T_use_C", "T_cold_C", "efficiency",
                      "energy_price", "water_price"):
            setattr(essai, champ, getattr(douche, champ))
        for champ, valeur in champs.items():
            setattr(essai, champ, valeur)
        essai.calculate()
        print(f"{nom} : {essai.energy_savings:.0f} kWh/an, {essai.annual_gain:.0f} $/an")

Sortie réelle :

.. code-block:: text

   douche plus longue, 12 min : 488 kWh/an, 48 $/an
   eau à 40 °C : 226 kWh/an, 16 $/an
   chauffe-eau thermodynamique, COP 3 : 1436 kWh/an, 101 $/an

Deux minutes de douche en plus font perdre plus d'un tiers du gain : saisissez la durée réelle après travaux.

Limites
-------

- **N'appliquez pas la part d'eau chaude une seconde fois.** L'énergie est déjà comptée sur tout le débit mitigé.
- **Pertes du ballon et de la boucle non comprises** : voir :doc:`../002-thermodynamic_cycles/ballon_stratifie`.
- **Aucun usage n'est supposé** : durée, nombre de puisages et jours viennent de vous.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Économies d'eau chaude » (856). Scène « Audit - etancheite, degres-jours et eau chaude (Krarti, ASHRAE, Shapiro) », dans
**Exemples > 10 - Audit, comptage et tarifs > Économies : froid et bâtiment** : douche, bureaux et robinet.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas (pages du PDF)
     - Publié
     - Calculé
     - Écart
   * - Krarti 15.1, p. 326, eau économisée
     - 5 400 gal/an
     - 5 400 gal/an
     - nul
   * - Krarti 15.1, p. 326, énergie
     - 763 kWh/an
     - 757 kWh/an
     - −0,8 %
   * - Krarti 15.1, p. 326, gain
     - 75 $/an
     - 75 $/an
     - arrondi
   * - Krarti 15.3, p. 330, coût du fioul
     - 7 388 $/an
     - 7 308 $/an
     - −1,1 %
   * - Krarti 15.3, p. 330, conduites calorifugées
     - 869 $/an
     - 860 $/an
     - −1,0 %
   * - Shapiro, p. 211, part d'eau chaude
     - 60 %
     - 60 %
     - nul

- **M. Krarti**, *Energy Audit of Building Systems*, 2e éd., CRC Press, 2011, éq. 15.1, p. 326 à 330.
- **I. Shapiro**, *Energy Audits and Improvements for Commercial Buildings*, Wiley, 2016, p. 211.
- L'écart d'environ 1 % vient du livre : il compte la masse volumique de l'eau froide pour de l'eau puisée chaude.
- Tests : ``test/Reference/test_vb164_etancheite_eau_chaude.py``.

Voir aussi
----------

- :doc:`../002-thermodynamic_cycles/chauffage_eau_chaude` : production et boucle d'eau chaude ;
- :doc:`../010-achat-energie/remplacement_equipement` : remplacer le générateur ;
- :doc:`../010-achat-energie/rentabilite_actions` : VAN et TRI de l'action.
