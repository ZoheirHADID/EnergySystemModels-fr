.. _chauffage-degres-jours:

Consommation de chauffage par les degrés-jours
==============================================

Pour estimer la consommation annuelle de chauffage d'un bâtiment sans simulation horaire : indiquez ses pertes, les
degrés-jours du lieu et le rendement du générateur. ``Building.DegreeDayHeating`` donne la consommation, le coût, puis
l'économie et le temps de retour d'une isolation, d'une consigne plus basse ou d'un meilleur générateur.

.. math::

   E = \frac{24 \, K \, DJ(T_b)}{1000 \, \eta} \, i, \qquad
   T_b = T_{int} - \frac{1000 \, \Phi_{apports}}{K}

- ``K`` : pertes par les parois **et** par le renouvellement d'air, en W/K ;
- ``DJ`` : degrés-jours annuels à la base ``Tb``, en K.j ;
- ``i`` : coefficient d'intermittence, 1 pour un chauffage continu ;
- ``Tb`` : température d'équilibre. Au-dessus, les apports gratuits (en kW) suffisent.

Premier calcul : un immeuble de bureaux
---------------------------------------

``K`` n'est pas connu ? Donnez la puissance de dimensionnement et les deux températures qui ont servi à la calculer.

.. code-block:: python

    from Building.DegreeDayHeating import Object as DegresJours

    # Beggs (2009), exemple 10.4 : bureaux de 190 kW à −3 °C dehors
    bureaux = DegresJours()
    bureaux.design_power_kW = 190      # kW de déperditions au dimensionnement
    bureaux.T_in_C = 21
    bureaux.T_out_design_C = -3
    bureaux.degree_days = 2354         # K.j/an
    bureaux.base_C = 15.5              # base de ces degrés-jours
    bureaux.week_factor = 0.85         # arrêt le week-end
    bureaux.response_factor = 0.85     # réactivité du chauffage
    bureaux.efficiency = 0.70
    bureaux.energy_price = 0.015       # livres sterling/kWh
    bureaux.calculate()
    print(f"K = {bureaux.loss_coefficient:.0f} W/K")
    print(f"Consommation : {bureaux.annual_use:.0f} kWh/an, {bureaux.annual_cost:.2f} livres/an")
    print(bureaux.message)

Sortie réelle :

.. code-block:: text

   K = 7917 W/K
   Consommation : 461636 kWh/an, 6924.54 livres/an
   Cette base suppose déjà 43,54 kW d'apports gratuits.

Le livre publie 461 636,21 kWh/an et 6 924,54 livres. Lisez le message : une base de 15,5 °C pour un bâtiment chauffé à
21 °C compte déjà 43,5 kW d'apports gratuits. Ne les déduisez pas une seconde fois.

Tenir compte des apports réels
------------------------------

Saisissez une table ``{base: degrés-jours}`` et les apports moyens. La classe calcule la base du bâtiment et interpole.
Les rapports ci-dessous sont ceux du livre, ramenés à 1 pour la base 15,5 °C.

.. code-block:: python

    rapports = {10: 0.33, 12: 0.57, 14: 0.82, 15: 0.94, 15.5: 1.0, 16: 1.06, 17: 1.18, 18: 1.30}
    bureaux.degree_days = bureaux.base_C = None      # la table les remplace
    bureaux.degree_days_table = {base: r * 2354 for base, r in rapports.items()}
    bureaux.gains_kW = 48                            # occupants, éclairage, machines, soleil
    bureaux.calculate()
    print(f"Base : {bureaux.balance_temperature:.2f} °C, {bureaux.degree_days_used:.0f} K.j/an")
    print(f"Consommation : {bureaux.annual_use:.0f} kWh/an, {bureaux.annual_cost:.2f} livres/an")

Sortie réelle :

.. code-block:: text

   Base : 14.94 °C, 2195 K.j/an
   Consommation : 430439 kWh/an, 6456.59 livres/an

Le livre publie 14,94 °C et 430 244,95 kWh/an.

Isoler : la base baisse aussi
-----------------------------

``degree_days_by_base`` construit la table depuis vos températures extérieures, horaires ou journalières
(``steps_per_day=1``). Avec cette table, la base est recalculée après travaux.

.. code-block:: python

    from Building.DegreeDayHeating import degree_days_by_base
    from Building.meteo import TemperatureExterieure

    # année synthétique ; remplacez-la par vos températures horaires
    annee = TemperatureExterieure(t_min_hiver_C=-3, t_max_hiver_C=7, t_min_ete_C=13, t_max_ete_C=27)
    table = degree_days_by_base(annee.t_horaire_C, [b / 2 for b in range(16, 41)])   # bases de 8 à 20 °C

    atelier = DegresJours()
    atelier.heat_loss_W_K = 1000
    atelier.heat_loss_after_W_K = 600       # après isolation
    atelier.T_in_C = 20
    atelier.gains_kW = 4.5
    atelier.degree_days_table = table
    atelier.efficiency = 0.90
    atelier.energy_price = 0.08             # prix d'exemple
    atelier.investment = 30000
    atelier.calculate()
    print(f"Avant : base {atelier.balance_temperature:.1f} °C, {atelier.annual_use:.0f} kWh/an")
    print(f"Après : base {atelier.balance_temperature_after:.1f} °C, {atelier.annual_use_after:.0f} kWh/an")
    print(f"Économie : {atelier.savings:.0f} kWh/an ({atelier.savings_pct:.1f} %), retour {atelier.payback:.1f} ans")

    constants = DegresJours()               # même action, degrés-jours gardés à la base d'avant
    constants.heat_loss_W_K, constants.heat_loss_after_W_K = 1000, 600
    constants.degree_days, constants.efficiency = atelier.degree_days_used, 0.90
    constants.calculate()
    print(f"À degrés-jours constants : {constants.savings:.0f} kWh/an ({constants.savings_pct:.1f} %)")

Sortie réelle :

.. code-block:: text

   Avant : base 15.5 °C, 54735 kWh/an
   Après : base 12.5 °C, 21942 kWh/an
   Économie : 32793 kWh/an (59.9 %), retour 11.4 ans
   À degrés-jours constants : 21894 kWh/an (40.0 %)

Les pertes baissent de 40 %, la consommation de 60 %. Avec moins de pertes, les mêmes apports couvrent une plus grande
part du besoin : le chauffage démarre à 12,5 °C dehors au lieu de 15,5 °C. Une seule valeur de degrés-jours ne voit pas
cet effet et sous-estime l'économie.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 14 52

   * - Attribut
     - Défaut
     - Rôle
   * - ``heat_loss_W_K``
     - vide
     - Pertes ``K`` en W/K
   * - ``design_power_kW``, ``T_out_design_C``
     - vide
     - À la place de ``K`` : puissance de dimensionnement et température extérieure de base
   * - ``T_in_C``
     - vide
     - Température intérieure ; obligatoire avec la table
   * - ``degree_days``, ``base_C``
     - vide
     - Une valeur de degrés-jours et sa base
   * - ``degree_days_table``, ``gains_kW``
     - vide
     - À la place des deux précédents : table par base et apports moyens (0 si aucun)
   * - ``week_factor``, ``day_factor``, ``response_factor``
     - 1,0
     - Intermittence : semaine, journée, réactivité. Prenez les valeurs du guide que vous suivez
   * - ``efficiency``
     - vide
     - Rendement saisonnier (0,85) ou COP (3,5)
   * - ``heat_loss_after_W_K``, ``T_in_after_C``, ``gains_after_kW``, ``intermittence_after``, ``efficiency_after``
     - vide
     - État après travaux ; un champ vide reprend la valeur d'avant. ``intermittence_after`` est le produit des trois coefficients
   * - ``energy_price``, ``investment``
     - vide
     - Vide = coût ou temps de retour non chiffré
   * - ``energy_price_after``
     - vide
     - Prix de la nouvelle énergie ; vide = inchangé

Variante : quatre actions sur le même atelier, chacune comparée à l'état actuel.

.. code-block:: python

    # variante : même atelier, quatre actions comparées une par une
    actions = {
        "consigne 19 °C": {"T_in_after_C": 19},
        "réduit de nuit, coefficient 0,85": {"intermittence_after": 0.85},
        "générateur à 0,98": {"efficiency_after": 0.98},
        "isolation et générateur": {"heat_loss_after_W_K": 600, "efficiency_after": 0.98},
    }
    for nom, champs in actions.items():
        essai = DegresJours()
        essai.heat_loss_W_K, essai.T_in_C, essai.gains_kW = 1000, 20, 4.5
        essai.degree_days_table, essai.efficiency = table, 0.90
        for champ, valeur in champs.items():
            setattr(essai, champ, valeur)
        essai.calculate()
        print(f"{nom} : {essai.savings:.0f} kWh/an ({essai.savings_pct:.1f} %)")

Sortie réelle :

.. code-block:: text

   consigne 19 °C : 6490 kWh/an (11.9 %)
   réduit de nuit, coefficient 0,85 : 8210 kWh/an (15.0 %)
   générateur à 0,98 : 4468 kWh/an (8.2 %)
   isolation et générateur : 34584 kWh/an (63.2 %)

Les économies ne s'additionnent pas : calculez ensemble les actions que vous réaliserez ensemble.

Limites
-------

- **Température intérieure et apports constants, régime établi.** Pour un bâtiment à forte inertie ou à apports variables,
  utilisez :doc:`avant_projet` ou :doc:`buildingrc`.
- **Apports toujours utiles.** Ils sont surestimés si le bâtiment surchauffe.
- **Chauffage seulement**, sans eau chaude sanitaire ni froid.
- **Table assez large.** Une base hors de la table est refusée. Une table au pas de 1 K surestime la consommation de
  0,12 % entre deux bases, sur l'année synthétique du test.
- **Changement d'énergie** (gaz vers pompe à chaleur) : saisissez le nouveau prix dans ``energy_price_after``. Vide, le prix
  d'avant sert aux deux états.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Chauffage par degrés-jours » (845). Scène « Audit - degres-jours et cogeneration (Beggs et Krarti) », dans
**Exemples > 10 - Audit, comptage et tarifs > Économies : froid et bâtiment** : bureaux avec et sans apports, toiture isolée,
infiltrations réduites. La même scène contient les cas de :doc:`../010-achat-energie/bilan_cogeneration`.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas (pages du PDF)
     - Publié
     - Calculé
     - Écart
   * - Beggs 10.4, p. 201-203, base 15,5 °C
     - 461 636,21 kWh/an
     - 461 636,2 kWh/an
     - nul
   * - Beggs 10.4, 48 kW d'apports
     - 430 244,95 kWh/an
     - 430 439 kWh/an
     - +0,05 %
   * - Beggs 10.5, p. 203, toiture
     - 68,486 kWh/m².an
     - 68,486 kWh/m².an
     - nul
   * - Krarti 6.3, p. 163, toiture de 500 m²
     - 35 413 kWh/an ; 3,0 ans
     - 35 413 kWh/an ; 3,03 ans
     - arrondi
   * - Krarti 6.4, p. 164, vitrages
     - 27 897 kWh/an
     - 27 897 kWh/an
     - nul
   * - Krarti 6.5, p. 165-166, infiltrations
     - 19 920 kWh/an ; 1,5 an
     - 19 920 kWh/an ; 1,51 an
     - arrondi

- **C. Beggs**, *Energy: Management, Supply and Conservation*, 2e éd., Butterworth-Heinemann, 2009, éq. 10.20 à 10.23, p. 199 à 201.
- **M. Krarti**, *Energy Audit of Building Systems*, 2e éd., CRC Press, 2011, éq. 6.13 à 6.22, p. 146 à 148.
- L'écart de 0,05 % vient du livre, qui arrondit à 0,932 le rapport lu dans sa table.
- Base recalculée : égale à la somme heure par heure de ``K (Tb − Te)`` sur une année synthétique.
- Tests : ``test/Reference/test_vb164_bilans_audit.py``.

.. warning::

   Beggs présente le calcul à 15,5 °C comme un bâtiment sans apports. C'est inexact : à 21 °C intérieurs, cette base en
   suppose 43,5 kW. L'écart entre ses deux calculs ne mesure donc pas l'effet des 48 kW, mais celui des 4,5 kW restants.

Voir aussi
----------

- :doc:`../008-meteo/degres_jours` : calculer les degrés-jours d'une journée à partir de ses extrêmes ;
- :doc:`../010-achat-energie/remplacement_equipement` : économie d'un générateur à besoin constant ;
- :doc:`../010-achat-energie/rentabilite_actions` : VAN et TRI de l'action.
