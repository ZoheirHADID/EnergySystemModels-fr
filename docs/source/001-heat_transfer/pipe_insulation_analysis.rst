Isolation des tuyauteries — PipeInsulationAnalysis
==================================================

.. figure:: ../images/schema_tuyauterie_isolee.svg
   :alt: Tuyauterie isolée : fluide, acier, isolant, cotes et déperditions calculées
   :width: 100%
   :align: center

   Simulation de l'exemple ci-dessous. ``DN`` fixe les diamètres intérieur
   ``di`` et extérieur ``de`` de l'acier ; ``insulation_thickness`` s'ajoute
   autour ; ``material`` et ``insulation`` sont lus dans les tables du module
   (une valeur absente lève ``ValueError``). Le flux part de la surface de
   l'isolant (``Tc``) vers l'ambiance, par convection naturelle et rayonnement,
   calculés par la bibliothèque.

Utilisation
-----------

.. code-block:: python

    from HeatTransfer import PipeInsulationAnalysis

    # Créer un objet d'analyse d'isolation de tuyau
    pipe = PipeInsulationAnalysis.Object(
        fluid='water', 
        T_fluid=70, 
        F_m3h=20, 
        DN=80, 
        L_tube=500, 
        material='Acier', 
        insulation='laine minérale', 
        insulation_thickness=0.04, 
        Tamb=20
    )
    
    # Calculer les déperditions
    pipe.calculate()
    
    # Afficher les résultats
    print(f"Déperditions totales: {pipe.q_total:.2f} W")
    print(f"Température de surface: {pipe.Tc:.2f} °C")
    print(pipe.df)

Résultats ::

  Déperditions totales: 8057.11 W
  Température de surface: 28.83 °C
                                                           0
  Fluid                                                water
  Regime                                           turbulent
  T_fluid (°C)                                            70
  v (m/s)                                           1.080788
  F_m3h (m3/h)                                            20
  DN                                                    80.0
  di (m)                                              0.0809
  de (m)                                              0.0889
  L_tube (m)                                             500
  Material                                             Acier
  Insulation                                  laine minérale
  Insulation Thickness (m)                              0.04
  Emissivity                                            0.01
  Tamb (°C)                                               20
  Humidity (%)                                            40
  Flow Regime                                      turbulent
  Tc (°C)                                          28.832852
  Tf (°C)                                          24.416426
  Outer Diameter with Insulation (m)                  0.1689
  Prandtl Number (Pr)                               2.562899
  External Surface Area (m²)                        265.3075
  Rayleigh Number                               4119028.5412
  Nusselt Number                                   21.776215
  Average Heat Transfer Coefficient (W/m².K)        3.378406
  Convective Heat Transfer (W)                   7917.030989
  Radiative Heat Transfer (W)                     140.077872
  Total Heat Transfer (W)                        8057.108861
  Convective Resistance (K/W)                       0.001116
  Radiative Resistance (K/W)                        0.063057
  Equivalent Resistance (K/W)                       0.001096
  Internal Surface Area (m²)                      127.077423
  Reynolds Number (Re_fluid)                    211849.78334
  velocity (m/s)                                    1.080788
  Nusselt Number (self.Nu_fluid)                  611.002334
  Heat Transfer Coefficient (self.h_fluid)       4982.865678
  Internal Convective Resistance (K/W)              0.000002
  Internal Wall Temperature (°C)                   69.987276
  External Wall Temperature (°C)                   69.982439
  Insulation Temperature (°C)                      28.832852
  Conductive Resistance of Bare Tube (K/W)          0.000001

Le calcul retourne :

- **Déperditions thermiques totales** (``q_total``) [W]
- **Température de surface externe** (``Tc``) [°C]
- **DataFrame détaillé** incluant :

  - Propriétés du fluide (viscosité, conductivité, densité, Cp)
  - Régime d'écoulement (laminaire/turbulent)
  - Nombres adimensionnels (Reynolds, Prandtl, Nusselt, Rayleigh)
  - Coefficients de transfert thermique [W/m²·K]
  - Résistances thermiques [K/W]
  - Températures aux interfaces [°C]
  - Déperditions par convection et rayonnement [W]

Paramètres possibles
--------------------

**Matériaux de tuyau disponibles (material)** :

- ``'Cuivre'`` (λ = 380 W/m·K)
- ``'Plomb'`` (λ = 35 W/m·K)
- ``'Acier'`` (λ = 50 W/m·K)
- ``'Aluminium 99%'`` (λ = 160 W/m·K)
- ``'Fonte'`` (λ = 50 W/m·K)
- ``'Zinc'`` (λ = 110 W/m·K)

**Matériaux d'isolation disponibles (insulation)** :

- ``'aucun isolant'`` (λ = 0 W/m·K)
- ``'laine minérale'`` (λ = 0.04 W/m·K)
- ``'polyuréthanne PUR'`` (λ = 0.03 W/m·K)
- ``'polystyrène'`` (λ = 0.036 W/m·K)
- ``'polyéthylène'`` (λ = 0.038 W/m·K)
- ``'Liège (ICB)'`` (λ = 0.05 W/m·K)
- ``'Laine minérale (MW)'`` (λ = 0.045 W/m·K)
- ``'Polystyrène expansé (EPS)'`` (λ = 0.045 W/m·K)
- ``'Polyéthylène extrudé (PEF)'`` (λ = 0.045 W/m·K)
- ``'Mousse phénolique – revêtu (PF)'`` (λ = 0.045 W/m·K)
- ``'Polyuréthane – revêtu (PUR/PIR)'`` (λ = 0.035 W/m·K)
- ``'Polystyrène extrudé (XPS)'`` (λ = 0.04 W/m·K)
- ``'Verre cellulaire (CG)'`` (λ = 0.055 W/m·K)
- ``'Perlite (EPB)'`` (λ = 0.06 W/m·K)
- ``'Vermiculite'`` (λ = 0.065 W/m·K)
- ``'Vermiculite expansée (panneaux)'`` (λ = 0.09 W/m·K)

**Diamètres nominaux (DN) disponibles** :

DN de 6 à 1050 mm (voir table complète dans le code source)

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 26 50

   * - Paramètre
     - Valeurs essayées
     - Effet mesuré (eau 70 °C, DN 80, 500 m, ``Tamb`` = 20 °C)
   * - ``insulation_thickness``
     - 0,02 / 0,04 / 0,08 m
     - 11 996,2 / 8 057,1 / 5 489,0 W ; surface à 34,5 / 28,8 / 25,0 °C
   * - ``insulation``
     - ``'aucun isolant'`` (épaisseur 0)
     - 41 431,7 W, surface à 69,9 °C : le tuyau nu perd 5 fois plus
   * - ``insulation``
     - nom de la table ci-dessous
     - fixe la conductivité ; un nom inconnu lève ``ValueError``
   * - ``DN``, ``L_tube``
     - 80 mm, 500 m
     - la perte est proportionnelle à la longueur
   * - ``T_fluid``, ``Tamb``
     - 70 °C, 20 °C
     - écart moteur de la perte
   * - ``F_m3h``
     - 20 m3/h
     - débit : fixe la vitesse (1,08 m/s) et le régime
   * - ``air_properties``
     - ``'film'`` (défaut) / ``'ambiante'``
     - 8 057,1 / 8 051,4 W ; ``'ambiante'`` ne sert qu'à retrouver un ancien calcul

Variante : épaisseur d'isolant
------------------------------

.. code-block:: python

    # variante : laine minérale 2, 4 et 8 cm, puis tuyau nu
    from HeatTransfer import PipeInsulationAnalysis

    for e, ins in [(0.02, 'laine minérale'), (0.04, 'laine minérale'),
                   (0.08, 'laine minérale'), (0.0, 'aucun isolant')]:
        p = PipeInsulationAnalysis.Object(
            fluid='water', T_fluid=70, F_m3h=20, DN=80, L_tube=500,
            material='Acier', insulation=ins, insulation_thickness=e, Tamb=20)
        p.calculate()
        print(e, ins, round(p.q_total, 1), round(p.Tc, 2))

Sortie réelle :

.. code-block:: text

   0.02 laine minérale 11996.2 34.51
   0.04 laine minérale 8057.1 28.83
   0.08 laine minérale 5489.0 25.02
   0.0 aucun isolant 41431.7 69.91

Doubler l'isolant de 4 à 8 cm retire 32 % de la perte ; l'isolation d'une ligne de
500 m évite 33,4 kW de perte par rapport au tuyau nu (à 2 cm : 29,4 kW évités).

Pièges d'usage
--------------

- **Un nom absent des tables lève ``ValueError``** (``'laine de roche'`` :
  « not found in the INSULATION_MATERIALS table ») : prendre l'un des noms listés.
- **``humidity`` ne change rien** au calcul par défaut : l'air est pris sec. Elle
  n'agit qu'avec ``air_properties='ambiante'``.
- **Sans isolant, passer ``'aucun isolant'`` et une épaisseur nulle** : la surface
  rejoint alors la température du fluide (69,9 °C), perte maximale.

Explication du modèle
----------------------

Ce modèle calcule les déperditions thermiques d'un tuyau isolé transportant un fluide chaud ou froid.

Le calcul prend en compte :

1. **Convection interne** : Transfert entre le fluide et la paroi interne du tuyau
2. **Conduction dans le tuyau** : Transfert à travers la paroi métallique
3. **Conduction dans l'isolant** : Transfert à travers l'isolation
4. **Convection externe** : Transfert entre la surface et l'air ambiant (convection naturelle)
5. **Rayonnement** : Émission thermique vers l'environnement

Les propriétés de l'air sont prises à la **température de film**, moyenne entre la
surface et l'ambiance (``Tf``), comme dans Çengel & Ghajar.

Le modèle détermine automatiquement :

- Le régime d'écoulement (laminaire ou turbulent)
- Les propriétés thermophysiques du fluide via CoolProp
- Les coefficients de transfert thermique appropriés
- La température de surface par itération (équilibre thermique)

.. _validation_conduite_cengel_9_1:

Validation chiffrée : Çengel & Ghajar, exemple 9-1
--------------------------------------------------

**Résultat.** La corrélation de convection extérieure du module retrouve
l'exemple 9-1 à 0,1 % près (Nu 17,39, Q 442 W), quand on lui donne les propriétés
de l'air de l'énoncé.

**Source** (relue) : Y. A. Çengel & A. J. Ghajar, *Heat and Mass Transfer*, 5ᵉ éd.
SI, McGraw-Hill, 2015, **exemple 9-1 p. 545** (cylindre horizontal, Churchill & Chu,
éq. 9-25).

.. code-block:: python

   import math
   from HeatTransfer import PipeInsulationAnalysis

   # Çengel & Ghajar, Heat and Mass Transfer, 5e éd. SI (2015), exemple 9-1 p. 545 :
   # tube horizontal de 8 cm sur 6 m, surface à 70 °C, air de la pièce à 20 °C.
   # Propriétés de l'air à T_film = 45 °C, telles que l'énoncé les donne.
   D, L, TS, TA = 0.08, 6.0, 70.0, 20.0
   K, PR, NU = 0.02699, 0.7241, 1.750e-5

   beta = 1 / ((TS + TA) / 2 + 273.15)
   Ra = 9.81 * beta * (TS - TA) * D**3 / NU**2 * PR          # éq. 9-17
   Nu = PipeInsulationAnalysis.nusselt_cylindre_horizontal(Ra, PR)   # éq. 9-25
   h = Nu * K / D
   Q = h * math.pi * D * L * (TS - TA)
   print(f"Ra : publié 1.867e6 / calculé {Ra:.4g}")
   print(f"Nu : publié 17.39   / modèle {Nu:.4f}")
   print(f"h  : publié 5.867   / modèle {h:.3f} W/m².K")
   print(f"Q  : publié 442     / modèle {Q:.1f} W")

   # Même tube, calcul complet : la bibliothèque cherche elle-même les propriétés de l'air
   from HeatTransfer.ThermalNetwork import (FixedTemperature, Heat_connect, ThermalNetwork,
                                            NaturalConvectionHorizontalCylinder)
   for air in ("film", "ambiante"):
       surface, piece = FixedTemperature(TS), FixedTemperature(TA)
       tube = NaturalConvectionHorizontalCylinder(D, L, air_properties=air)
       Heat_connect(surface.port, tube.port_a)
       Heat_connect(tube.port_b, piece.port)
       ThermalNetwork(surface).solve()
       print(f"calcul complet, air_properties={air!r:10s} : {surface.Q_W:.1f} W ({surface.Q_W / 442 - 1:+.1%})")

Sortie réelle :

.. code-block:: text

   Ra : publié 1.867e6 / calculé 1.866e+06
   Nu : publié 17.39   / modèle 17.3917
   h  : publié 5.867   / modèle 5.868 W/m².K
   Q  : publié 442     / modèle 442.4 W
   calcul complet, air_properties='film'     : 449.5 W (+1.7%)
   calcul complet, air_properties='ambiante' : 432.2 W (-2.2%)

**Calcul complet.** Par défaut (``air_properties='film'``), ``PipeInsulationAnalysis.Object``
et ``NaturalConvectionHorizontalCylinder`` prennent l'air à T_film, comme le livre.
L'écart de +1,7 % vient de la conductivité de l'air : 0,02772 W/m·K pour CoolProp,
0,02699 dans la table du livre.

**Ancien calcul.** ``air_properties='ambiante'`` fixe β à 0,0034 1/K et prend µ, k et
Cp à la température ambiante, ρ en air humide. Son écart sur le coefficient extérieur h,
mesuré par ``test/HeatTransfer/test_conduite_calorifugee_cengel.py``, croît avec la
température de surface :

.. list-table::
   :header-rows: 1
   :widths: 40 30

   * - Surface (air à 20 °C)
     - Écart sur h, ``'ambiante'``
   * - 70 °C (exemple 9-1)
     - −0,2 %
   * - 200 °C
     - −15 %
   * - 300 °C
     - −76 %

**Consigne.** Gardez le défaut ``'film'``, surtout pour un tuyau nu et chaud. Une étude
faite avec l'ancien calcul reste juste sur une surface isolée : sur l'exemple de cette
page, la perte ne bouge que de +0,1 %.

.. admonition:: Validation : Çengel & Ghajar, exemple 9-1 p. 545, relu
   :class: validation

   **Source** : Çengel & Ghajar, *Heat and Mass Transfer*, 5ᵉ éd. SI (2015), exemple 9-1.
   **Montage** : corrélation extérieure du module, propriétés de l'air de l'énoncé.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Nu
        - 17,39
        - 17,39
        - 0
      * - Q convection
        - 442 W
        - 442,4 W
        - +0,1 %
      * - Q, calcul complet
        - 442 W
        - 449,5 W
        - +1,7 %

   **Conclusion.** Corrélation validée. Le calcul complet prend l'air à T_film ; ses
   +1,7 % viennent de la conductivité de l'air de CoolProp
   (détail : :ref:`validation_conduite_cengel_9_1`).
