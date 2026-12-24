.. _bain-chaud-ouvert:

Bain chaud ouvert : pertes de surface et couverture
===================================================

Pour chiffrer une cuve de traitement, de lavage ou de teinture sans couvercle : indiquez la température du bain, sa surface
et l'air autour. ``HeatTransfer.OpenTankLoss`` donne l'évaporation, la convection et le rayonnement, puis le gain d'une
couverture ou de boules flottantes.

.. math::

   \dot Q = \dot m_{év}\,L_v + h\,A\,(T_{bain} - T_{air}) + \varepsilon\,\sigma\,A\,(T_{bain}^4 - T_{parois}^4)

Choisissez le modèle d'évaporation selon l'air :

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - ``model``
     - Quand et comment
   * - ``'convection naturelle'``
     - Air calme. Sh = 0,15 (Gr Sc)\ :sup:`1/3`, puis :math:`\dot m_{év} = h_m A (\rho_{v,surface} - \rho_{v,air})`.
       ``air_velocity`` n'est pas lue ; le message le signale si elle est saisie.
   * - ``"vitesse d'air"``
     - Air soufflé ou aspiré sur le bain. Flux évaporé = (0,089 + 0,0782 V)(p\ :sub:`w` − p\ :sub:`a`), en W/m² et Pa.

Premier calcul : un bain à 50 °C
--------------------------------

.. code-block:: python

    from HeatTransfer.OpenTankLoss import Object as BainOuvert

    # Çengel et Ghajar (2015), exemple 14-14, p. 885-888
    bain = BainOuvert()
    bain.T_bath_C = 50
    bain.length, bain.width = 3.5, 1.0     # m
    bain.T_air_C, bain.RH = 25, 0.52       # humidité de 0 à 1
    bain.T_walls_C = 20
    bain.P_Pa = 92000
    bain.calculate()
    print(f"Évaporation {bain.Q_evaporation_W:.0f} W ({bain.evaporation_kg_h:.2f} kg/h)")
    print(f"Convection {bain.Q_convection_W:.0f} W, rayonnement {bain.Q_radiation_W:.0f} W")
    print(f"Total {bain.Q_total_W:.0f} W, soit {bain.q_W_m2:.0f} W/m²")
    print(bain.message)

Sortie réelle :

.. code-block:: text

   Évaporation 3473 W (5.25 kg/h)
   Convection 487 W, rayonnement 664 W
   Total 4624 W, soit 1321 W/m²
   Évaporation : 75 % de la perte.

Le livre publie 3 479, 479 et 663 W, soit 4 621 W, et 5,24 kg/h d'eau. L'évaporation domine : c'est elle qu'il faut couper.

Air soufflé sur le bain
-----------------------

Un ventilateur ou une hotte augmente l'évaporation. Passez au modèle ``"vitesse d'air"`` et saisissez la vitesse mesurée.

.. code-block:: python

    # Doty (2016), p. 999 du PDF : bain de 10 × 10 ft à 150 °F, air à 85 °F
    for vitesse in (0.0, 0.889):
        v = BainOuvert()
        v.model = "vitesse d'air"
        v.T_bath_C, v.length, v.width = 65.5556, 3.048, 3.048
        v.T_air_C, v.RH, v.air_velocity = 29.4444, 0.5, vitesse
        v.calculate()
        print(f"{vitesse:.2f} m/s : évaporation {v.Q_evaporation_W / 1000:.1f} kW, total {v.Q_total_W / 1000:.1f} kW")

Sortie réelle :

.. code-block:: text

   0.00 m/s : évaporation 19.5 kW, total 23.8 kW
   0.89 m/s : évaporation 34.8 kW, total 40.5 kW

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Attribut
     - Défaut
     - Rôle
   * - ``model``
     - convection naturelle
     - ``'convection naturelle'`` ou ``"vitesse d'air"``
   * - ``T_bath_C``
     - vide
     - Température du bain, en °C
   * - ``length``, ``width``
     - vide
     - Côtés de la surface libre, en m
   * - ``T_air_C``, ``RH``
     - vide
     - Température de l'air et humidité relative, de 0 à 1 (0,52 et non 52)
   * - ``T_walls_C``
     - vide
     - Température des parois du local ; vide = celle de l'air
   * - ``air_velocity``
     - 0 m/s
     - Vitesse d'air, lue seulement par le modèle ``"vitesse d'air"``
   * - ``emissivity``, ``P_Pa``
     - 0,95 et 101 325 Pa
     - Émissivité de l'eau et pression atmosphérique
   * - ``T_makeup_C``
     - vide
     - Température de l'eau d'appoint ; vide = chauffage de l'appoint non compté
   * - ``cover_evaporation_cut``
     - 0
     - Part de l'évaporation évitée par la couverture, de 0 à 1
   * - ``cover_dry_cut``
     - 0
     - Part de la convection et du rayonnement évitée, de 0 à 1
   * - ``hours``
     - vide
     - Heures par an à cette température ; vide = pas de bilan annuel
   * - ``heating_efficiency``
     - 1,0
     - Rendement (0,80) ou COP du chauffage
   * - ``energy_price``, ``investment``
     - vide
     - Prix par kWh et coût de la couverture ; vides = gain et retour non chiffrés

**Les deux réductions sont à saisir** : aucune valeur n'est supposée. Repères publiés : boules flottantes, évaporation réduite
de moitié au mieux (Doty, p. 126 du PDF) ; pertes réduites de 70 % par une couche de boules de 45 mm sur un liquide à
90 °C (BEE, p. 195 du PDF).

Variante : le même bain, 4 000 h par an, chauffage à 80 %, trois couvertures. Les réductions et les prix sont des valeurs
d'exemple.

.. code-block:: python

    # variante : trois couvertures, appoint d'eau froide à 15 °C compris
    for nom, humide, sec, cout in (("boules", 0.5, 0.2, 400), ("bâche", 0.8, 0.4, 900), ("couvercle isolé", 0.95, 0.8, 2500)):
        bain.T_makeup_C = 15
        bain.cover_evaporation_cut, bain.cover_dry_cut = humide, sec
        bain.hours, bain.heating_efficiency = 4000, 0.80
        bain.energy_price, bain.investment = 0.08, cout
        bain.calculate()
        print(f"{nom} : {bain.Q_total_W:.0f} -> {bain.Q_covered_W:.0f} W, {bain.annual_savings:.0f} kWh/an, "
              f"{bain.annual_gain:.0f} EUR/an, retour {bain.payback:.1f} ans")

Sortie réelle :

.. code-block:: text

   boules : 4838 -> 2764 W, 10368 kWh/an, 829 EUR/an, retour 0.5 ans
   bâche : 4838 -> 1428 W, 17049 kWh/an, 1364 EUR/an, retour 0.7 ans
   couvercle isolé : 4838 -> 415 W, 22116 kWh/an, 1769 EUR/an, retour 1.4 ans

Limites
-------

- **Eau pure.** Un bain salé ou gras évapore moins.
- **Surface seule.** Pour le fond et les parois de la cuve, ajoutez :doc:`corps_parallelepipedique`.
- **Bain agité par injection d'air** : pertes plus fortes, non calculées.
- **Au-delà de 70 °C environ**, l'évaporation réelle dépasse le calcul ; le message le signale.
- **Modèle « vitesse d'air »** : corrélation établie pour des piscines en activité. Elle majore une eau immobile. La convection
  s'en déduit par analogie (Chilton et Colburn) : c'est une hypothèse de la classe, pas une donnée de la source.
- **Cas refusés** : bain qui bout, air plus humide que la surface, très grande surface en air calme (Rayleigh au-delà de
  10\ :sup:`11`). Pour ce dernier cas, prenez le modèle « vitesse d'air ».

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Pertes d'un bain chaud ouvert » (844). Scène « Audit - tirage thermique et bain ouvert », dans
**Exemples > 10 - Audit, comptage et tarifs > Économies : chaleur et vapeur**.
Elle rejoue le bain de Çengel, le même avec des boules flottantes, et le bain ventilé de Doty.

.. warning::

   Doty (p. 999 du PDF) imprime 13 464 Btu/h pour le bain ventilé. Son propre produit, 822 × 1,8 × 0,91 × 100, vaut
   134 644 Btu/h, soit 39,5 kW : le résultat imprimé est dix fois trop faible.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 52 16 16 16

   * - Cas
     - Calculé
     - Publié
     - Écart
   * - Çengel et Ghajar 14-14 : évaporation
     - 3 473 W
     - 3 479 W
     - −0,2 %
   * - Convection
     - 487 W
     - 479 W
     - +1,8 %
   * - Rayonnement
     - 664 W
     - 663 W
     - < 0,2 %
   * - Total
     - 4 624 W
     - 4 621 W
     - +0,1 %
   * - Doty, p. 999 : effet de la vitesse d'air, 0 à 4,5 m/s
     - 11 facteurs
     - 11 facteurs
     - 0,05 au plus
   * - Doty, p. 999 : bain ventilé, produit corrigé
     - 40,5 kW
     - 39,5 kW
     - +2,7 %

**Écart déclaré.** Le tableau de Doty (p. 998 du PDF), repris par Desai (tableau 7.10, p. 161 du PDF), donne les pertes d'un bain en
air sec et calme de 43 à 88 °C, sans publier sa formule. La somme des trois pertes calculées le dépasse de 2 à 41 %, l'écart
le plus fort étant à 43 °C. Il sert d'ordre de grandeur, pas de validation.

- **Y. A. Çengel et A. J. Ghajar**, *Heat and Mass Transfer*, 5e éd. SI, 2015, exemple 14-14, p. 885-888.
- **ASHRAE**, *Handbook — HVAC Applications*, 2007, p. 4.6, éq. 1 : évaporation selon la vitesse d'air.
- **S. Doty**, *Commercial Energy Auditing Reference Handbook*, 3e éd., The Fairmont Press, 2016,
  p. 998-999 du PDF.
- **S. Desai**, *Handbook of Energy Audit*, 2015, p. 161 du PDF.
- Test : ``test/Reference/test_vb164_mesures_audit.py``.

Voir aussi
----------

- :doc:`corps_parallelepipedique` — pertes des parois de la cuve ;
- :doc:`epaisseur_economique` — isoler les parois au juste prix ;
- :doc:`../010-achat-energie/rentabilite_actions` — VAN et TRI de la couverture.
