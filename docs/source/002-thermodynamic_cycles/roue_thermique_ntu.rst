.. _roue-thermique-ntu:

Roue thermique : efficacité par la géométrie et la vitesse
==========================================================

Vous connaissez la roue (diamètre, épaisseur, matrice, vitesse de rotation) et les deux gaz qui la traversent à
contre-courant ? ``ThermodynamicCycles.HEX.RotaryRegenerator`` calcule son efficacité, la puissance récupérée et les deux
températures de sortie. Chaleur sensible seule.

La roue à efficacité **imposée** sur air humide est une autre classe : ``AHU.HeatRecovery.Thermal_wheel_exchanger``
(:doc:`../003-ahu_modules/composant_recuperateur_roue`).

.. math::

   NTU_o = \frac{1}{C_{min} \left( \dfrac{1}{(hA)_c} + \dfrac{1}{(hA)_f} \right)}, \qquad
   C^* = \frac{C_{min}}{C_{max}}, \qquad
   C_r^* = \frac{M \, c_w \, N}{C_{min}}

.. math::

   \varepsilon_{cc} = \frac{1 - e^{-NTU_o (1 - C^*)}}{1 - C^* e^{-NTU_o (1 - C^*)}}, \qquad
   \varepsilon = \varepsilon_{cc} \left[ 1 - \frac{1}{9 \, {C_r^*}^{1{,}93}} \right]

- ``c`` : côté chaud, ``f`` : côté froid ; ``M`` : masse de matrice, ``N`` : vitesse en tr/s ;
- surface d'échange : volume de matrice × compacité ``beta``, réduite des joints, partagée selon ``frac_hot`` ;
- ``method = "kays_london"`` : formule ci-dessus ; ``"razelos"`` : efficacité d'une roue équilibrée équivalente, ramenée à
  ``C*`` < 1.

Premier calcul : une roue de 2 m
--------------------------------

.. code-block:: python

    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
    from ThermodynamicCycles.HEX import RotaryRegenerator


    def brancher(port, debit, t_degC):
        port.fluid, port.F, port.P = "Air", debit, 101325.0
        port.h = ThermoPropsSI("H", "P", port.P, "T", t_degC + 273.15, "Air")


    # Shah et Sekulic (2003), Example 5.1 : roue de 2 m, gaz à 320 °C, air à 26 °C
    roue = RotaryRegenerator.Object()
    roue.D, roue.D_hub, roue.L = 2.0, 0.2, 0.4          # m
    roue.rpm = 4.0                                      # tr/min
    roue.beta = 1200.0                                  # m2/m3
    roue.porosity, roue.rho_w, roue.c_w = 0.76, 7800.0, 440.0
    roue.frac_seal = 0.1                                # 10 % de la face sous les joints
    roue.frac_hot = 195 / 360                           # secteur du gaz chaud
    roue.h_hot, roue.h_cold = 60.0, 50.0                # W/m2/K
    roue.cp_hot, roue.cp_cold = 1110.0, 1005.0          # J/kg/K
    brancher(roue.Hot_Inlet, 8.3, 320.0)
    brancher(roue.Cold_Inlet, 6.9, 26.0)
    roue.calculate()
    print(f"Surface {roue.A_total:.1f} m2, matrice {roue.m_matrix:.1f} kg")
    print(f"NTU {roue.NTU:.3f}, C* {roue.C_star:.4f}, Cr* {roue.Cr_star:.2f}")
    print(f"Efficacité {roue.eff:.4f} (vitesse infinie : {roue.eff_cf:.4f})")
    print(f"Puissance récupérée {roue.Q / 1000:.0f} kW")
    print(f"Gaz : 320 -> {roue.T_hot_out:.1f} °C ; air : 26 -> {roue.T_cold_out:.1f} °C")
    print("Avertissement :", roue.warning or "aucun")

Sortie réelle :

.. code-block:: text

   Surface 1343.6 m2, matrice 2328.9 kg
   NTU 2.604, C* 0.7527, Cr* 9.85
   Efficacité 0.7842 (vitesse infinie : 0.7852)
   Puissance récupérée 1599 kW
   Gaz : 320 -> 133.1 °C ; air : 26 -> 253.7 °C
   Avertissement : aucun

Le livre publie 1 343,6 m², 2 328,9 kg, NTU 2,606, *C*\ :sub:`r`\ * 9,86, efficacité 0,7844 et 1 598 kW. À 4 tr/min, la
roue est à 0,1 % de l'échangeur à contre-courant de même NTU.

.. warning::

   **Températures de sortie.** L'efficacité et la puissance utilisent ``cp_hot`` et ``cp_cold``. Les températures de
   sortie, elles, viennent de l'enthalpie du fluide relié au port (ici ``Air``) : 133,1 et 253,7 °C. Avec les ``cp``
   saisis, ``T − Q/(F·cp)`` donnerait 146,5 et 256,5 °C. Reliez le vrai gaz, ou laissez les ``cp`` vides, pour que les
   deux lectures concordent.

La vitesse de rotation
----------------------

.. code-block:: python

    # la vitesse de rotation
    for rpm in (0.5, 1, 2, 4, 8):
        roue.rpm = rpm
        roue.calculate()
        print(f"{rpm:>4} tr/min : Cr* {roue.Cr_star:5.2f}, efficacité {roue.eff:.4f}, {roue.Q / 1000:.0f} kW  {roue.warning}")

Sortie réelle :

.. code-block:: text

    0.5 tr/min : Cr*  1.23, efficacité 0.7268, 1482 kW  C_r* trop faible pour une précision de 1 %
      1 tr/min : Cr*  2.46, efficacité 0.7699, 1570 kW
      2 tr/min : Cr*  4.93, efficacité 0.7812, 1593 kW
      4 tr/min : Cr*  9.85, efficacité 0.7842, 1599 kW
      8 tr/min : Cr* 19.70, efficacité 0.7849, 1600 kW

Au-delà de *C*\ :sub:`r`\ * = 5, tourner plus vite ne rapporte plus rien : doubler de 4 à 8 tr/min ajoute 1 kW. En dessous
de 1,5 à 2, l'efficacité chute et la corrélation perd sa précision : ``warning`` le dit.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 12 14 52

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``D``
     - m
     - vide
     - Diamètre de la roue
   * - ``D_hub``
     - m
     - 0,0
     - Diamètre du moyeu
   * - ``L``
     - m
     - vide
     - Épaisseur de matrice, dans le sens des gaz
   * - ``n_wheels``
     - —
     - 1
     - Roues en parallèle
   * - ``rpm``
     - tr/min
     - vide
     - Vitesse de rotation
   * - ``beta``
     - m²/m³
     - vide
     - Compacité : surface d'échange par volume de matrice
   * - ``porosity``
     - —
     - vide
     - Porosité de la matrice ; inutile si ``M_w`` est donné
   * - ``rho_w``
     - kg/m³
     - vide
     - Masse volumique du matériau ; inutile si ``M_w`` est donné
   * - ``M_w``
     - kg
     - vide
     - Masse de matrice ; vide = volume × (1 − porosité) × ``rho_w``
   * - ``c_w``
     - J/kg/K
     - vide
     - Chaleur massique du matériau
   * - ``frac_seal``
     - —
     - 0,0
     - Part de la face couverte par les joints
   * - ``frac_hot``
     - —
     - 0,5
     - Part de la face côté chaud
   * - ``h_hot``, ``h_cold``
     - W/m²/K
     - vide
     - Coefficients d'échange côté chaud et côté froid
   * - ``cp_hot``, ``cp_cold``
     - J/kg/K
     - vide
     - Chaleurs massiques des gaz ; vide = moyenne entre les deux températures d'entrée
   * - ``method``
     - —
     - ``kays_london``
     - ``kays_london`` ou ``razelos``

Les débits et les températures d'entrée viennent des ports ``Hot_Inlet`` et ``Cold_Inlet`` (``FluidPort``) : ils sont
obligatoires. Résultats : ``eff``, ``Q`` (W), ``T_hot_out``, ``T_cold_out`` (°C), ``NTU``, ``C_star``, ``Cr_star``,
``eff_cf``, ``A_total`` (m²), ``m_matrix`` (kg), ``warning`` et le tableau ``df``.

Variante : méthode et chaleurs massiques
----------------------------------------

.. code-block:: python

    # les deux méthodes, puis les chaleurs massiques calculées
    roue.rpm = 4.0
    for methode in ("kays_london", "razelos"):
        roue.method = methode
        roue.calculate()
        print(f"{methode} : {roue.eff:.4f}")
    roue.method, roue.cp_hot, roue.cp_cold = "kays_london", None, None
    roue.calculate()
    print(f"cp calculés : efficacité {roue.eff:.4f}, {roue.Q / 1000:.0f} kW, air à {roue.T_cold_out:.1f} °C")

Sortie réelle :

.. code-block:: text

   kays_london : 0.7842
   razelos : 0.7839
   cp calculés : efficacité 0.7608, 1579 kW, air à 250.9 °C

Les deux méthodes s'accordent à 0,0003 près. Avec les ``cp`` vides, les deux courants sont de l'air : le rapport ``C*``
change, donc l'efficacité. Saisissez le ``cp`` de vos fumées, ou reliez leur vrai mélange.

Variante : deux disques, masse de matrice donnée
------------------------------------------------

.. code-block:: python

    # Shah et Sekulic (2003), Example 5.3 : deux disques, masse de matrice donnée
    turbine = RotaryRegenerator.Object()
    turbine.D, turbine.D_hub, turbine.L, turbine.n_wheels = 0.683, 0.076, 0.0715, 2
    turbine.rpm, turbine.M_w, turbine.c_w = 15.0, 34.93, 1130.0
    turbine.beta, turbine.frac_seal = 5250.0, 0.07
    turbine.h_hot, turbine.h_cold = 240.5, 220.5
    turbine.cp_hot, turbine.cp_cold = 1084.0, 1050.0
    brancher(turbine.Hot_Inlet, 2.094, 960.0)
    brancher(turbine.Cold_Inlet, 2.029, 480.0)
    turbine.calculate()
    print(f"NTU {turbine.NTU:.3f}, Cr* {turbine.Cr_star:.2f}, efficacité {turbine.eff:.4f}, {turbine.Q / 1000:.0f} kW")

Sortie réelle :

.. code-block:: text

   NTU 6.821, Cr* 4.63, efficacité 0.8893, 909 kW

Le livre publie NTU 6,819 et une efficacité de 0,8893.

Refus
-----

.. code-block:: python

    roue.rpm = 0.05
    try:
        roue.calculate()
    except ValueError as e:
        print("refusé :", e)

Sortie réelle :

.. code-block:: text

   refusé : C_r* = 0.121 : roue trop lente ou trop légère pour la corrélation

Autres refus : entrées chaude et froide inversées, ``porosity`` de 1 ou plus, ``frac_hot`` hors de 0 à 1, ``method``
inconnue.

Limites
-------

- **Chaleur sensible seule** : ni condensation ni dessiccation.
- **Non comptés** : fuites aux joints, gaz entraîné par la rotation, conduction axiale dans la matrice.
- **Précision de 1 %** (éq. 5.62) pour *C*\ :sub:`r`\ * ≥ 1,5 à ``C*`` = 0,9 et *C*\ :sub:`r`\ * ≥ 2 à ``C*`` = 0,7, avec une
  efficacité de 0,9 au plus ; *(hA)*\ * de 0,25 à 4. ``warning`` signale la sortie de ce domaine.
- **Coefficients d'échange donnés** : la classe ne les calcule pas.
- **Températures de sortie par le fluide du port**, voir l'avertissement plus haut.

Dans PyqtSimulator
------------------

Nœud « Roue thermique (efficacité-NTU) » (839). Deux entrées à gauche, dans l'ordre ``Hot_Inlet`` puis ``Cold_Inlet``. Deux
sorties à droite, dans l'ordre ``Hot_Outlet`` puis ``Cold_Outlet``. Les deux entrées sont obligatoires. Le nœud s'ouvre sur
la roue de 2 m de l'exemple 5.1.

Scène « Roue thermique - efficacite et NTU (Shah et Sekulic 2003) », dans **Exemples > 5 - Bâtiment, ventilation et ECS >
Batteries et récupération de chaleur** : deux roues, « Roue de 2 m » (8,3 kg/s à 320 °C contre 6,9 kg/s à 26 °C) et
« Deux disques de turbine » (2,094 kg/s à 960 °C contre 2,029 kg/s à 480 °C). Chacune a ses deux sources, ses deux puits
et un capteur sur chaque sortie.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 50 16 16 18

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - Shah et Sekulic 5.1, p. 327 à 330, roue de 2 m : surface
     - 1 343,6 m²
     - 1 343,6 m²
     - nul
   * - Shah et Sekulic 5.1 : masse de matrice
     - 2 328,9 kg
     - 2 328,9 kg
     - nul
   * - Shah et Sekulic 5.1 : NTU
     - 2,606
     - 2,604
     - −0,1 %
   * - Shah et Sekulic 5.1 : *C*\ :sub:`r`\ *
     - 9,86
     - 9,85
     - −0,1 %
   * - Shah et Sekulic 5.1 : efficacité, ``kays_london``
     - 0,7844
     - 0,7842
     - −0,0002
   * - Shah et Sekulic 5.1 : efficacité, ``razelos``
     - 0,7842
     - 0,7839
     - −0,0003
   * - Shah et Sekulic 5.1 : puissance
     - 1 598 kW
     - 1 599 kW
     - +0,04 %
   * - Shah et Sekulic 5.2, p. 330 à 334 : efficacité à 5, 10 et 20 tr/min
     - 0,4297 ; 0,4697 ; 0,4803
     - 0,4297 ; 0,4698 ; 0,4803
     - 0,0001 au plus
   * - Shah et Sekulic 5.2 : puissance à 5, 10 et 20 tr/min
     - 1 036 ; 1 133 ; 1 158 kW
     - 1 036 ; 1 133 ; 1 158 kW
     - nul
   * - Shah et Sekulic 5.3, p. 334 à 336, deux disques : NTU
     - 6,819
     - 6,821
     - +0,02 %
   * - Shah et Sekulic 5.3 : efficacité
     - 0,8893
     - 0,8893
     - nul
   * - Table 5.1, p. 323, ``C*`` = 1 : NTU 3, *C*\ :sub:`r`\ * 1 ; 2 ; 5
     - 0,6672 ; 0,7279 ; 0,7463
     - 0,6667 ; 0,7281 ; 0,7463
     - −0,08 % à +0,03 %
   * - Table 5.1 : NTU 5, *C*\ :sub:`r`\ * 2 et NTU 10, *C*\ :sub:`r`\ * 5
     - 0,8080 ; 0,9038
     - 0,8090 ; 0,9046
     - +0,13 % au plus

La table 5.1 est la solution exacte de Bačlić pour une roue équilibrée : la corrélation s'en écarte de 0,13 % au plus sur
ces cinq points. Conservation : la chaleur cédée par le gaz chaud égale la chaleur reçue par le gaz froid et ``Q``.

- **R. K. Shah, D. P. Sekulic**, *Fundamentals of Heat Exchanger Design*, 1re éd., John Wiley & Sons, Hoboken, 2003,
  § 5.2, éq. 5.55 à 5.68, table 5.1, Examples 5.1 à 5.3, p. 319 à 336.
- Tests : ``test/Reference/test_vb145_rotary_regenerator.py``.

Voir aussi
----------

- :doc:`../003-ahu_modules/composant_recuperateur_roue` : roue à efficacité imposée sur air humide, chaleur et humidité ;
- :doc:`echangeurs` : échangeurs à surface, méthode efficacité-NTU ;
- :doc:`echangeur_plaques` : récupération entre deux fluides sans matrice tournante.
