.. _sechage-lit-epais:

Séchage en lit épais : grains traversés par l'air chaud
=======================================================

Vous séchez du grain en couche épaisse et fixe, soufflée par de l'air chaud ? Donnez le lit, le grain et l'air.
``ThermodynamicCycles.ProcessDryer.DeepBedDryer`` rend la teneur en eau à l'entrée d'air, à mi-hauteur, à la sortie et en
moyenne, l'air de sortie, l'eau évaporée, ou la durée pour atteindre une teneur moyenne visée.

.. math::

   M_R = \frac{M - M_e}{M_0 - M_e} = \frac{e^{D}}{e^{D} + e^{Y} - 1}, \qquad
   T_R = \frac{T - T_e}{T_0 - T_e} = \frac{e^{Y}}{e^{D} + e^{Y} - 1}, \qquad
   \overline{M_R} = \frac{\ln\left[1 + (e^{D_L} - 1)\, e^{-Y}\right]}{D_L}

.. math::

   Y = k\,t, \qquad D = \frac{L_g \, k \, \rho_d \, (M_0 - M_e) \, z}{G_a \, c_{pa} \, (T_0 - T_e)}

- ``Y`` : temps réduit ; ``D`` : profondeur réduite à la cote ``z``, comptée depuis l'entrée d'air ; *D*\ :sub:`L` : ``D`` à la
  profondeur totale ;
- le front de séchage avance de l'entrée d'air vers la sortie ; la moyenne est l'intégrale exacte de *M*\ :sub:`R` sur la
  profondeur ;
- teneurs ``M`` en kg d'eau par kg de solide **sec**.

Premier calcul : un lit de riz après 5 h
----------------------------------------

.. code-block:: python

    from ThermodynamicCycles.ProcessDryer import DeepBedDryer

    # Bala (2017), Example 7.1 : riz en lit de 0,27 m, air à 43 °C
    riz = DeepBedDryer.Object()
    riz.depth = 0.27                 # m
    riz.rho_d = 600.0                # kg de solide sec par m3 de lit
    riz.M_0, riz.M_e = 0.25, 0.0823  # kg d'eau par kg sec
    riz.k_dry = 0.426 / 3600         # 1/s
    riz.L_g = 2758e3                 # J/kg
    riz.T_e = 25.0                   # °C
    riz.T_air, riz.G_air = 43.0, 16.8 / 60   # °C, kg d'air sec/s/m2
    riz.c_pa = 1004.8                # J/kg/K
    riz.t_drying = 5 * 3600          # s
    riz.calculate()
    print(f"Profondeur réduite du lit : {riz.D_L:.3f}")
    print(f"Teneur après {riz.t / 3600:.0f} h : entrée d'air {100 * riz.M_in:.2f} %, mi-hauteur {100 * riz.M_mid:.2f} %, "
          f"sortie {100 * riz.M_out:.2f} %")
    print(f"Moyenne du lit : {100 * riz.M_mean:.2f} %")
    print(f"Air en sortie : {riz.T_out:.1f} °C, {riz.w_out:.1f} g/kg, HR {riz.RH_out:.0f} %")
    print(f"Eau évaporée : {riz.m_water:.1f} kg par m2 de lit, encore {3600 * riz.E_rate:.2f} kg/h")
    print("Avertissement :", riz.warning or "aucun")

Sortie réelle :

.. code-block:: text

   Profondeur réduite du lit : 1.751
   Teneur après 5 h : entrée d'air 10.22 %, mi-hauteur 12.33 %, sortie 15.56 %
   Moyenne du lit : 12.52 %
   Air en sortie : 36.5 °C, 12.4 g/kg, HR 32 %
   Eau évaporée : 20.2 kg par m2 de lit, encore 2.39 kg/h
   Avertissement : aucun

Le livre publie 12,25 % à mi-hauteur après 5 h ; la classe donne 12,33 %. L'écart de 0,08 point vient de la source, qui
arrondit *M*\ :sub:`R` à deux chiffres. Le grain côté sortie d'air a 5 points de plus que celui côté entrée : ne jugez pas
un lit épais sur un seul prélèvement.

Durée pour une teneur moyenne
-----------------------------

``solve = "duree"`` cherche la durée qui amène la **moyenne** du lit à ``M_target``. ``profile`` rend onze points
(profondeur en m, teneur, température de l'air).

.. code-block:: python

    # durée pour 15 % en moyenne
    riz.solve, riz.M_target = "duree", 0.15
    riz.calculate()
    print(f"15 % en moyenne après {riz.t / 3600:.2f} h")
    print(f"À cet instant : entrée d'air {100 * riz.M_in:.2f} %, sortie {100 * riz.M_out:.2f} %")
    for z, M, T in riz.profile[::2]:
        print(f"  z = {z:.3f} m : {100 * M:.2f} %, air à {T:.1f} °C")

Sortie réelle :

.. code-block:: text

   15 % en moyenne après 3.60 h
   À cet instant : entrée d'air 11.85 %, sortie 18.51 %
     z = 0.000 m : 11.85 %, air à 43.0 °C
     z = 0.054 m : 12.94 %, air à 41.5 °C
     z = 0.108 m : 14.21 %, air à 39.8 °C
     z = 0.162 m : 15.62 %, air à 37.8 °C
     z = 0.216 m : 17.08 %, air à 35.8 °C
     z = 0.270 m : 18.51 %, air à 33.9 °C

La moyenne est à 15 %, mais le haut du lit est encore à 18,5 % : brassez le grain ou prolongez le séchage si la couche de
sortie doit elle aussi se conserver.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 16 12 50

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``area``
     - m²
     - 1,0
     - Section du lit
   * - ``depth``
     - m
     - vide
     - Profondeur du lit
   * - ``rho_d``
     - kg/m³
     - vide
     - Masse de solide sec par volume de lit
   * - ``M_0``, ``M_e``
     - kg/kg sec
     - vide
     - Teneur en eau initiale et teneur d'équilibre
   * - ``k_dry``
     - 1/s
     - vide
     - Constante de séchage en couche mince
   * - ``L_g``
     - J/kg
     - vide
     - Chaleur de vaporisation de l'eau du grain
   * - ``T_e``
     - °C
     - vide
     - Température d'équilibre de l'air dans le grain humide
   * - ``T_air``
     - °C
     - vide
     - Température de l'air ; sans effet si un courant d'air est relié
   * - ``w_air``
     - g/kg air sec
     - 10,0
     - Humidité de l'air ; sans effet si relié
   * - ``G_air``
     - kg/s/m²
     - vide
     - Débit d'air sec par m² de lit ; sans effet si relié
   * - ``c_pa``
     - J/kg/K
     - vide
     - Chaleur massique de l'air ; vide = air humide, ``1006 + 1860 w``
   * - ``t_drying``
     - s
     - vide
     - Durée, lue quand ``solve = "etat"``
   * - ``M_target``
     - kg/kg sec
     - vide
     - Teneur moyenne visée, lue quand ``solve = "duree"``
   * - ``solve``
     - —
     - ``etat``
     - ``etat`` : état après ``t_drying`` ; ``duree`` : durée pour ``M_target``

Résultats : ``t``, ``M_mean``, ``M_in``, ``M_mid``, ``M_out``, ``T_mid``, ``T_out`` (°C), ``w_out`` (g/kg air sec),
``RH_out`` (%), ``D_L``, ``m_water`` (kg), ``E_rate`` (kg/s), ``warning``, ``profile`` et le tableau ``df``.

Variante : air relié, lit de 2 m²
---------------------------------

Un courant d'air humide relié à ``Inlet`` (``AHU.AirPort``) remplace ``T_air``, ``w_air`` et ``G_air``. Le débit du port
est celui du lit entier : la classe le divise par ``area``. Ici le blé de l'exemple 7.2 du même livre, sur 2 m².

.. code-block:: python

    # variante : air relié, lit de 2 m2
    from AHU.air_humide import air_humide

    ble = DeepBedDryer.Object()
    ble.area, ble.depth, ble.rho_d = 2.0, 0.5, 600.0
    ble.M_0, ble.M_e = 0.20, 0.14225
    ble.k_dry, ble.L_g, ble.T_e, ble.c_pa = 0.795 / 3600, 2562.86e3, 29.0, 1004.8
    ble.t_drying = 3 * 3600
    w = 12.0                                              # g/kg air sec
    ble.Inlet.w = w
    ble.Inlet.h = air_humide.Air_h(T_db=45, w=w)
    ble.Inlet.F = 0.56 * (1 + w / 1e3)                    # kg/s d'air humide
    ble.calculate()
    print(f"Air à mi-hauteur : {ble.T_mid:.2f} °C, en sortie : {ble.T_out:.2f} °C, HR {ble.RH_out:.0f} %")
    print(f"Sortie : {ble.Outlet.F_dry:.2f} kg/s d'air sec à {ble.Outlet.w:.2f} g/kg")
    print(f"Eau évaporée en 3 h : {ble.m_water:.1f} kg")

Sortie réelle :

.. code-block:: text

   Air à mi-hauteur : 42.54 °C, en sortie : 38.30 °C, HR 35 %
   Sortie : 0.56 kg/s d'air sec à 14.63 g/kg
   Eau évaporée en 3 h : 26.0 kg

Le livre publie 42,55 °C à mi-hauteur après 3 h. ``Outlet`` porte l'air de sortie : reliez-le à un capteur ou à un
récupérateur.

Une ``T_e`` trop basse se voit
------------------------------

``T_e`` est une donnée, pas un résultat. Si elle est trop basse pour l'air soufflé, l'air de sortie calculé dépasse la
saturation. La classe ne corrige pas : elle le dit.

.. code-block:: python

    # une T_e trop basse
    riz.solve, riz.t_drying, riz.w_air = "etat", 0.0, 27.6
    riz.calculate()
    print(f"HR en sortie : {riz.RH_out:.0f} %")
    print(riz.warning)

Sortie réelle :

.. code-block:: text

   HR en sortie : 134 %
   air de sortie sursaturé : T_e trop basse pour cet air

Relevez ``T_e`` jusqu'à faire disparaître le message.

Limites
-------

- **T_e à donner** : température d'équilibre de l'air avec le grain humide. Lisez ``warning`` et ``RH_out``.
- **k et M_e constants**, donc air d'entrée constant.
- **Non comptés** : chaleur sensible du grain, retrait du lit, condensation en tête de lit.
- **Perte de charge non comptée** : placez ``Hydraulic.ErgunPackedBed`` en amont ou en aval
  (:doc:`../004-hydraulic/lit_grains`).

Dans PyqtSimulator
------------------

Nœud « Séchage en lit épais (grains) » (834). Une entrée d'air humide ``Inlet``, facultative, à gauche ; une sortie d'air
humide ``Outlet`` à droite. Le nœud s'ouvre sur le riz de l'exemple 7.1 après 5 h.

Scène « Sechage - lit epais et diffusion (Bala 2017, Seader 2011) », dans **Exemples > 7 - Air comprimé et vide** : trois
nœuds 834 (« Riz, après 5 h », « Blé, après 3 h », « Riz, jusqu'à 15 % en moyenne »), chacun suivi d'un capteur d'air sur
sa sortie, et deux nœuds 835 (:doc:`sechage_diffusion_interne`).

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - Bala 7.1, p. 153 et 154, riz 0,27 m : ``D`` à mi-hauteur
     - 0,875
     - 0,875
     - nul
   * - Bala 7.1 : teneur à mi-hauteur après 1 h
     - 21,98 %
     - 21,96 %
     - −0,02 point
   * - Bala 7.1 : après 3 h
     - 16,28 %
     - 16,30 %
     - +0,02 point
   * - Bala 7.1 : après 5 h
     - 12,25 %
     - 12,33 %
     - +0,08 point
   * - Bala 7.1 : après 7 h
     - 10,07 %
     - 10,13 %
     - +0,07 point
   * - Bala 7.1 : après 10 h
     - 8,78 %
     - 8,79 %
     - +0,01 point
   * - Bala 7.1 : après 15 h
     - 8,29 %
     - 8,30 %
     - +0,01 point
   * - Bala 7.2, p. 154 à 156, blé 0,50 m : air à mi-hauteur au départ
     - 34,28 °C
     - 34,38 °C
     - +0,10 K
   * - Bala 7.2 : après 1 h
     - 37,48 °C
     - 37,46 °C
     - −0,02 K
   * - Bala 7.2 : après 3 h
     - 42,55 °C
     - 42,54 °C
     - −0,01 K
   * - Bala 7.2 : après 5 h
     - 44,44 °C
     - 44,43 °C
     - −0,01 K

Les seize valeurs horaires de l'exemple 7.1 (0 à 15 h) sont retrouvées à 0,08 point au plus, les six de l'exemple 7.2
(0 à 5 h) à 0,10 K au plus. Bilan : l'eau perdue par le lit égale l'intégrale de l'eau emportée par l'air.

- **B. K. Bala**, *Drying and Storage of Cereal Grains*, 2e éd., Wiley Blackwell, 2017, ch. 7, § 7.3.1, éq. 7.3 à 7.20,
  Examples 7.1 et 7.2, p. 150 à 156 (modèle de Hukill modifié par Baughman et al.).
- Tests : ``test/Reference/test_vb145_deep_bed_dryer.py``.

Voir aussi
----------

- :doc:`sechage_diffusion_interne` : un seul morceau de produit, séchage limité par la diffusion de l'eau ;
- :doc:`sechoirs_dimensionnement` : tambour, plateaux, bande et durée de séchage d'une couche mince ;
- :doc:`secheurs` : bilan d'air et de chaleur d'un séchoir ;
- :doc:`../004-hydraulic/lit_grains` : perte de charge de l'air dans le lit.
