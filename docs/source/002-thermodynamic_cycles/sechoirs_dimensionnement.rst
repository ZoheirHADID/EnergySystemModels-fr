Séchoirs à tambour, à plateaux et à bande : dimensionnement
===========================================================

À quoi ça sert
--------------

Le paquet ``ThermodynamicCycles.ProcessDryer`` donne la taille d'un séchoir de produit et
la durée de séchage. Partez de votre question :

.. list-table::
   :header-rows: 1
   :widths: 62 38

   * - Votre question
     - Classe
   * - Quel diamètre et quelle longueur de tambour, quel débit d'air, quel réchauffeur ?
     - ``DrumDryerDesign``
   * - Mon tambour existe : combien de temps le produit y reste-t-il, quelle chaleur
       peut-il recevoir ?
     - ``DrumDryer``
   * - Combien d'heures pour sécher une couche de produit ?
     - ``DryingKinetics``
   * - Quelle surface, quelle longueur et quelle vitesse de bande ?
     - ``ConveyorDryerDesign``

Le tambour est ici un cylindre incliné à releveurs, traversé par l'air chaud (*rotary
dryer*). Ce n'est pas le cylindre chauffé à la vapeur sur lequel sèche un film
(*drum dryer*).

Pour le seul bilan d'air et de chaleur d'un séchoir, recyclage compris, et pour les
sécheurs d'air comprimé, voir :doc:`secheurs`.

.. warning::
   **Deux bases de teneur en eau.** ``DrumDryerDesign`` attend une teneur en base
   **humide** (kg d'eau par kg de produit humide). ``DryingKinetics`` et
   ``ConveyorDryerDesign`` attendent une base **sèche** (kg d'eau par kg de solide sec).
   Pour convertir : ``x = X / (1 + X)``.

Exemple
-------

Tambour
~~~~~~~

Sécher 0,35 kg/s de solide sec, de 0,15 à 0,005 kg d'eau par kg sec, avec de l'air à
127 °C. On dimensionne, puis on relit le tambour obtenu avec ``DrumDryer``. Pente, taille
et masses volumiques des grains, ``a_dense`` et propriétés de l'air sont des données de
l'exemple.

.. code-block:: python

   from ThermodynamicCycles.ProcessDryer import DrumDryer, DrumDryerDesign

   # Dimensionnement : 0,35 kg/s de solide sec, de 0,15 à 0,005 kg d'eau par kg sec
   d = DrumDryerDesign.Object()
   d.F_produit_kg_s = 0.35 * 1.15                 # débit HUMIDE à l'entrée
   d.x_eau_in, d.x_eau_out = 0.15 / 1.15, 0.005 / 1.005      # base humide
   d.cp_solide_J_kgK = 2180.0
   d.T_produit_in_degC, d.T_produit_out_degC = 26.85, 51.85
   d.T_air_in_degC, d.w_air_in_gkg = 126.85, 10.0
   d.G_max = 0.95                                 # kg/m2/s, limite d'envol du produit
   d.calculate()
   print(f"tambour {d.D:.2f} m x {d.L:.1f} m (L/D {d.L_over_D:.1f}), {d.N_rpm:.1f} tr/min")
   print(f"eau évaporée {d.E_kg_s * 3600:.0f} kg/h, air sec {d.Ga_kg_s:.2f} kg/s")
   print(f"air : {d.T_air_in_degC:.0f} -> {d.T_out_degC:.0f} °C, bulbe humide {d.T_wb_degC:.1f} °C")
   print(f"chaleur au produit {d.Q_transfer / 1000:.0f} kW, réchauffeur {d.Q_heater / 1000:.0f} kW")

   # Contrôle : ce tambour garde-t-il le produit assez longtemps ?
   t = DrumDryer.Object()
   t.D, t.L, t.N_rpm, t.slope = d.D, d.L, d.N_rpm, 0.04
   t.m_product = 0.35 * 1.005                     # produit SÉCHÉ
   t.m_gas = d.Ga_kg_s * 1.010                    # air humide
   t.d_p, t.rho_bulk = 0.002, 800.0               # grains de 2 mm
   t.dT_m = d.dT_lm
   try:
       t.calculate()                              # corrélation par défaut : friedman_marshall
   except ValueError as e:
       print("refusé :", e)
   t.model = "matchett_baker"
   t.rho_p, t.rho_gas, t.mu_gas, t.a_dense = 1500.0, 0.95, 2.1e-5, 2.5
   t.calculate()
   print(f"séjour {t.tau / 60:.1f} min, charge {t.holdup:.0f} kg, remplissage {t.fill:.1%}")
   print(f"chaleur échangeable {t.Q / 1000:.0f} kW")

Sortie réelle :

.. code-block:: text

   tambour 1.69 m x 10.1 m (L/D 6.0), 4.0 tr/min
   eau évaporée 183 kg/h, air sec 2.10 kg/s
   air : 127 -> 59 °C, bulbe humide 39.4 °C
   chaleur au produit 146 kW, réchauffeur 230 kW
   refusé : temps de séjour négatif : l'entraînement par le gaz à co-courant sort du domaine de la corrélation de Friedman et Marshall ; essayer matchett_baker
   séjour 10.4 min, charge 220 kg, remplissage 1.2%
   chaleur échangeable 146 kW

Lisez trois choses :

- **le réchauffeur (230 kW) dépasse la chaleur reçue par le produit (146 kW)** : le reste
  part avec l'air à 59 °C ;
- **la corrélation par défaut refuse ce cas** : à co-courant, avec 6 kg d'air par kg de
  produit, elle donne un séjour négatif. ``matchett_baker`` prend le relais, mais demande
  quatre données de plus ;
- **le remplissage de 1,2 % est trop faible** : les tambours à releveurs travaillent
  entre 5 et 17,5 % (AIChE 2006, § 604.3). Réduisez la pente ou la vitesse de rotation
  avant de retenir ce tambour.

Les 146 kW retrouvés ne sont pas une preuve indépendante : les deux classes utilisent la
même loi d'échange, et cette loi ignore le remplissage.

Durée de séchage
~~~~~~~~~~~~~~~~

Le produit sèche d'abord à vitesse constante, jusqu'à la teneur critique ``X_c``, puis de
plus en plus lentement vers la teneur d'équilibre ``X_e``. Un essai de 15 000 s, de 0,25 à
0,10, sert à prévoir un séchage de 0,30 à 0,08 :

.. code-block:: python

   from ThermodynamicCycles.ProcessDryer import DryingKinetics

   k = DryingKinetics.Object()
   k.rate_from = "essai"                          # calé sur un essai, même couche et même air
   k.X_c, k.X_e = 0.15, 0.05                      # teneurs critique et d'équilibre, base sèche
   k.t_test, k.X_in_test, k.X_out_test = 15000.0, 0.25, 0.10
   k.X_in, k.X_out = 0.30, 0.08
   k.calculate()
   print(f"durée {k.t_total / 3600:.2f} h : {k.t_constant / 3600:.2f} h à vitesse constante, "
         f"{k.t_falling / 3600:.2f} h à vitesse décroissante")
   print(f"constante de temps {k.tau / 3600:.2f} h")

Sortie réelle :

.. code-block:: text

   durée 6.65 h : 3.69 h à vitesse constante, 2.96 h à vitesse décroissante
   constante de temps 2.46 h

Séchoir à bande
~~~~~~~~~~~~~~~

100 kg/h de solide sec, séché de 10 à 0,1 kg d'eau par kg sec :

.. code-block:: python

   from ThermodynamicCycles.ProcessDryer import ConveyorDryerDesign

   b = ConveyorDryerDesign.Object()
   b.F_dry = 100.0 / 3600                         # 100 kg/h de solide SEC
   b.X_in, b.X_out, b.X_e = 10.0, 0.1, 0.05       # kg d'eau par kg sec
   b.tau_product = 0.54 * 3600                    # constante de temps, mesurée sur la même couche
   b.Z, b.width = 0.20, 2.0                       # épaisseur de couche et largeur de bande, m
   b.rho_s, b.void = 1750.0, 0.40
   b.u_air = 1.5                                  # air traversant la couche, m/s
   b.calculate()
   print(f"séchage {b.t_drying / 3600:.2f} h, charge {b.holdup / 1000:.2f} t")
   print(f"bande {b.A_belt:.1f} m2 : {b.width:.0f} m x {b.L:.1f} m, à {b.u_belt * 3600:.1f} m/h")
   print(f"eau évaporée {b.m_evap * 3600:.0f} kg/h, air traversant {b.V_air:.1f} m3/s")

Sortie réelle :

.. code-block:: text

   séchage 2.86 h, charge 3.14 t
   bande 25.2 m2 : 2 m x 12.6 m, à 4.4 m/h
   eau évaporée 990 kg/h, air traversant 37.8 m3/s

Les 37,8 m³/s traversent la couche. Ce n'est pas le débit d'air neuf : l'air est
largement recyclé. Calculez l'air neuf et la chaleur avec ``ConvectiveDryer``
(:doc:`secheurs`).

Paramètres à personnaliser
--------------------------

``DrumDryerDesign.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Attribut
     - Rôle
   * - ``F_produit_kg_s``
     - débit de produit **humide** à l'entrée (kg/s).
   * - ``x_eau_in``, ``x_eau_out``
     - teneurs en eau, base **humide**.
   * - ``cp_solide_J_kgK``
     - chaleur massique du solide sec (J/(kg·K)).
   * - ``T_produit_in_degC``, ``T_produit_out_degC``
     - températures du produit (°C).
   * - ``T_air_neuf_degC``, ``T_air_in_degC``
     - air avant réchauffeur (20 °C par défaut) et à l'entrée du tambour (°C).
   * - ``w_air_in_gkg``, ``P``
     - humidité de l'air entrant (g/kg d'air sec) et pression (101 325 Pa par défaut).
   * - ``Q_pertes_W``
     - pertes thermiques du tambour (W), 0 par défaut.
   * - ``outlet_from``
     - sortie d'air : ``"unites_transfert"`` (par défaut) avec ``N_t`` (1,5 par défaut, 1,5
       à 2,5 conseillé), ou ``"temperature"`` avec ``T_air_out_degC``.
   * - ``G_max``
     - vitesse massique admissible de l'air humide (kg/(m²·s)). Elle fixe le diamètre.
   * - ``free_section``
     - part de la section offerte à l'air, 1 par défaut.
   * - ``D_imposed``
     - diamètre du commerce (m). Refusé s'il est trop petit pour ``G_max``.
   * - ``length_from``
     - longueur : ``"transfert"`` (par défaut) avec ``K_ua``, ou ``"temps_sejour"`` avec
       ``tau_required`` (s), ``fill`` et ``rho_bulk`` (kg/m³).
   * - ``K_ua``
     - coefficient d'échange volumique, 250 par défaut, 250 à 350 selon les releveurs.
   * - ``u_shell``
     - vitesse périphérique, 0,35 m/s par défaut. Elle fixe la rotation.
   * - ``flow``
     - ``"co-courant"`` (par défaut) ou ``"contre-courant"``.

``DrumDryer.Object``
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Attribut
     - Rôle
   * - ``D``, ``L``, ``slope``, ``N_rpm``
     - diamètre et longueur (m), pente (m/m), rotation (tr/min).
   * - ``m_product``, ``m_gas``
     - débits de produit **séché** et de gaz humide (kg/s).
   * - ``d_p``, ``rho_bulk``
     - diamètre des grains (**m**) et masse volumique en vrac (kg/m³).
   * - ``model``
     - ``"friedman_marshall"`` (par défaut) ou ``"matchett_baker"``.
   * - ``rho_p``, ``rho_gas``, ``mu_gas``, ``a_dense``
     - pour ``"matchett_baker"`` : masses volumiques du grain et du gaz (kg/m³), viscosité
       (Pa·s), nombre de vitesse en couche dense (1 à 4, sans valeur par défaut).
   * - ``K_ua``, ``dT_m``
     - coefficient d'échange (250 par défaut) et écart moyen gaz-produit (K). Sans
       ``dT_m``, la chaleur n'est pas calculée.
   * - ``flow``
     - ``"co-courant"`` (par défaut) ou ``"contre-courant"``.

``DryingKinetics.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Attribut
     - Rôle
   * - ``X_in``, ``X_out``, ``X_c``, ``X_e``
     - teneurs initiale, finale, critique et d'équilibre, base **sèche**.
   * - ``m_s``, ``A``
     - masse de solide sec (kg) et surface de séchage (m²).
   * - ``rate_from``
     - origine de la vitesse : ``"vitesse"`` (par défaut), ``"transfert"``, ``"essai"`` ou
       ``"constante_temps"``.
   * - ``R_c``
     - mode ``"vitesse"`` : vitesse constante mesurée (kg/(m²·s)).
   * - ``T_air_degC``, ``T_wb_degC``, ``u_air``, ``D_e``, ``flow``
     - mode ``"transfert"`` : air sec et bulbe humide (°C), vitesse (m/s), diamètre
       équivalent du canal (m), air ``"parallele"`` (par défaut) ou ``"perpendiculaire"``.
   * - ``t_test``, ``X_in_test``, ``X_out_test``
     - mode ``"essai"`` : durée (s) et teneurs de l'essai.
   * - ``tau_product``
     - mode ``"constante_temps"`` : constante de temps du produit (s).

``ConveyorDryerDesign.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Attribut
     - Rôle
   * - ``F_dry``
     - débit de solide **sec** (kg/s).
   * - ``X_in``, ``X_out``, ``X_e``, ``X_c``
     - teneurs en base **sèche**. ``X_c`` vide : vitesse décroissante dès le départ.
   * - ``time_from``
     - ``"cinetique"`` (par défaut) avec ``tau_product`` (s), ou ``"duree"`` avec
       ``t_imposed`` (s).
   * - ``Z``, ``width``
     - épaisseur de la couche et largeur de la bande (m).
   * - ``rho_layer``
     - masse volumique de la couche **humide** (kg/m³). Vide : calculée avec ``rho_s``,
       ``rho_w`` (1 000 par défaut) et ``void``, la fraction de vide.
   * - ``u_air``
     - vitesse de l'air à travers la couche (m/s), facultative.

Variante : changer la température d'air ou le diamètre
------------------------------------------------------

.. code-block:: python

   from ThermodynamicCycles.ProcessDryer import DrumDryerDesign

   # variante : trois températures d'air pour le même produit
   d = DrumDryerDesign.Object()
   d.F_produit_kg_s, d.x_eau_in, d.x_eau_out = 0.35 * 1.15, 0.15 / 1.15, 0.005 / 1.005
   d.cp_solide_J_kgK, d.T_produit_in_degC, d.T_produit_out_degC = 2180.0, 26.85, 51.85
   d.w_air_in_gkg, d.G_max = 10.0, 0.95
   for T in (110.0, 126.85, 160.0, 200.0):
       d.T_air_in_degC = T
       try:
           d.calculate()
           print(f"{T:.0f} °C : air {d.Ga_kg_s:.2f} kg/s, tambour {d.D:.2f} x {d.L:.1f} m, "
                 f"réchauffeur {d.Q_heater / 1000:.0f} kW, {d.Q_heater / d.E_kg_s / 3.6e6:.2f} kWh/kg d'eau")
       except ValueError as e:
           print(f"{T:.0f} °C refusé :", e)

   d.T_air_in_degC, d.D_imposed = 126.85, 1.5     # diamètre du commerce, trop petit
   try:
       d.calculate()
   except ValueError as e:
       print("refusé :", e)
   d.D_imposed = 1.8
   d.calculate()
   print(f"1,80 m imposé : longueur {d.L:.1f} m, L/D {d.L_over_D:.1f}")
   d.T_produit_out_degC = 70.0
   try:
       d.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   110 °C : air 2.50 kg/s, tambour 1.84 x 11.0 m, réchauffeur 231 kW, 1.26 kWh/kg d'eau
   127 °C : air 2.10 kg/s, tambour 1.69 x 10.1 m, réchauffeur 230 kW, 1.26 kWh/kg d'eau
   160 °C : air 1.59 kg/s, tambour 1.47 x 8.8 m, réchauffeur 227 kW, 1.24 kWh/kg d'eau
   200 °C : air 1.22 kg/s, tambour 1.29 x 7.7 m, réchauffeur 225 kW, 1.23 kWh/kg d'eau
   refusé : diamètre imposé 1.500 m : la vitesse massique dépasse 0.95 kg/m2/s, il faut au moins 1.685 m
   1,80 m imposé : longueur 10.3 m, L/D 5.7
   refusé : produit sorti à 70.0 °C : à co-courant il reste plus froid que l'air de son côté (58.9 °C)

De 110 à 200 °C, le débit d'air est divisé par deux et le tambour rétrécit. La
consommation par kg d'eau ne baisse que de 2 % environ : à nombre d'unités de transfert
égal, l'air plus chaud entre et sort plus chaud. Vérifiez que le produit supporte la
température.

Variante : longueur fixée par un essai pilote
---------------------------------------------

Quand la diffusion dans le grain commande, la longueur vient du temps de séjour et non de
l'échange :

.. code-block:: python

   from ThermodynamicCycles.ProcessDryer import DrumDryerDesign

   # variante : longueur fixée par un temps de séjour mesuré sur pilote
   d = DrumDryerDesign.Object()
   d.F_produit_kg_s = 350.0 * 1.65 / 3600         # 350 kg/h de solide sec
   d.x_eau_in, d.x_eau_out = 0.65 / 1.65, 0.05 / 1.05
   d.cp_solide_J_kgK, d.T_produit_in_degC, d.T_produit_out_degC = 1000.0, 25.0, 45.0
   d.T_air_neuf_degC, d.T_air_in_degC, d.w_air_in_gkg = 15.0, 160.0, 10.0
   d.Q_pertes_W = 14583.0
   d.outlet_from, d.T_air_out_degC = "temperature", 65.0
   d.G_max, d.free_section = 3.0, 0.85
   d.length_from = "temps_sejour"
   d.tau_required, d.fill, d.rho_bulk = 0.35 * 3600, 0.075, 570.0
   d.calculate()
   print(f"tambour {d.D:.2f} m x {d.L:.2f} m, volume {d.V:.2f} m3, {d.N_t_used:.2f} unité de transfert")
   print(f"air sec {d.Ga_kg_s * 3600:.0f} kg/h, réchauffeur {d.Q_heater / 1000:.0f} kW, Ua : {d.Ua}")

Sortie réelle :

.. code-block:: text

   tambour 0.92 m x 4.52 m, volume 3.01 m3, 1.69 unité de transfert
   air sec 6057 kg/h, réchauffeur 250 kW, Ua : None

``Ua`` reste vide : il n'intervient pas dans ce mode.

Variante : vitesse de rotation d'un tambour existant
----------------------------------------------------

.. code-block:: python

   from ThermodynamicCycles.ProcessDryer import DrumDryer

   # variante : tambour existant de 3,35 m x 18,3 m, à contre-courant
   t = DrumDryer.Object()
   t.D, t.L, t.slope = 3.35, 18.30, 0.026
   t.m_product, t.m_gas = 2.924, 17.79 / 0.880
   t.d_p, t.rho_bulk = 250e-6, 640.0
   t.K_ua, t.dT_m, t.flow = 350.0, 51.0, "contre-courant"
   for N in (1.5, 2.52, 4.0):
       t.N_rpm = N
       t.calculate()
       print(f"{N:.2f} tr/min : séjour {t.tau / 60:.0f} min, charge {t.holdup / 1000:.1f} t, "
             f"remplissage {t.fill:.1%}, échange {t.Q / 1000:.0f} kW")

   t.N_rpm, t.flow = 2.52, "co-courant"
   try:
       t.calculate()
   except ValueError as e:
       print("refusé :", e)
   print("séjour après refus :", t.tau)

Sortie réelle :

.. code-block:: text

   1.50 tr/min : séjour 113 min, charge 19.8 t, remplissage 19.1%, échange 1499 kW
   2.52 tr/min : séjour 100 min, charge 17.5 t, remplissage 17.0%, échange 1499 kW
   4.00 tr/min : séjour 93 min, charge 16.3 t, remplissage 15.8%, échange 1499 kW
   refusé : temps de séjour négatif : l'entraînement par le gaz à co-courant sort du domaine de la corrélation de Friedman et Marshall ; essayer matchett_baker
   séjour après refus : None

Ralentir le tambour allonge le séjour et charge davantage. La chaleur échangeable ne bouge
pas : la corrélation ne dépend que du débit de gaz et du diamètre. À 1,5 tr/min, le
remplissage dépasse la plage de 5 à 17,5 %.

Variante : vitesse d'air sur des plateaux
-----------------------------------------

.. code-block:: python

   from ThermodynamicCycles.ProcessDryer import DryingKinetics

   # variante : vitesse calculée par l'échange avec l'air, pour plusieurs vitesses d'air
   k = DryingKinetics.Object()
   k.rate_from = "transfert"
   k.X_in, k.X_out, k.X_c, k.X_e = 0.20, 0.10, 0.09, 0.0
   k.m_s, k.A = 36.29, 0.7432                     # kg de solide sec, m2 de plateau
   k.T_air_degC, k.T_wb_degC = 71.1, 26.7
   k.D_e = 0.1524                                 # diamètre équivalent du canal d'air, m
   for u in (1.0, 1.5, 2.44, 3.5):
       k.u_air = u
       try:
           k.calculate()
           print(f"{u:.2f} m/s : h {k.h:.1f} W/m2/K, {k.R_c_used * 3600:.2f} kg/m2/h, durée {k.t_total / 3600:.2f} h")
       except ValueError as e:
           print(f"{u:.2f} m/s refusé :", e)

   k.flow, k.u_air = "perpendiculaire", 1.5       # air soufflé face au produit
   k.calculate()
   print(f"perpendiculaire, 1.50 m/s : h {k.h:.1f} W/m2/K, durée {k.t_total / 3600:.2f} h")

Sortie réelle :

.. code-block:: text

   1.00 m/s : h 13.8 W/m2/K, 0.90 kg/m2/h, durée 5.41 h
   1.50 m/s : h 19.0 W/m2/K, 1.25 kg/m2/h, durée 3.91 h
   2.44 m/s : h 28.1 W/m2/K, 1.84 kg/m2/h, durée 2.65 h
   3.50 m/s refusé : Re = 29785 hors du domaine de l'éq. 24.11 (2 600 à 22 000)
   perpendiculaire, 1.50 m/s : h 29.1 W/m2/K, durée 2.56 h

Toute la durée est ici à vitesse constante, car ``X_out`` reste au-dessus de ``X_c`` :
souffler plus fort paie. Sous ``X_c``, le séchage ralentit ; mesurez alors plutôt que
d'extrapoler.

Variante : ne pas trop sécher
-----------------------------

.. code-block:: python

   from ThermodynamicCycles.ProcessDryer import ConveyorDryerDesign

   # variante : teneur en eau finale
   b = ConveyorDryerDesign.Object()
   b.F_dry, b.X_in, b.X_e, b.tau_product = 100.0 / 3600, 10.0, 0.05, 0.54 * 3600
   b.Z, b.width, b.rho_s, b.void = 0.20, 2.0, 1750.0, 0.40
   for X in (0.50, 0.10, 0.06, 0.05):
       b.X_out = X
       try:
           b.calculate()
           print(f"X = {X:.2f} : {b.t_drying / 3600:.2f} h, {b.A_belt:.1f} m2, {b.m_evap * 3600:.0f} kg/h d'eau")
       except ValueError as e:
           print(f"X = {X:.2f} refusé :", e)

Sortie réelle :

.. code-block:: text

   X = 0.50 : 1.67 h, 14.7 m2, 950 kg/h d'eau
   X = 0.10 : 2.86 h, 25.2 m2, 990 kg/h d'eau
   X = 0.06 : 3.73 h, 32.8 m2, 994 kg/h d'eau
   X = 0.05 refusé : il faut X_e < X_out < X_in (reçu 0.05, 0.05, 10) ; l'équilibre X_e ne s'atteint qu'en un temps infini

Passer de 0,10 à 0,06 n'évapore que 4 kg/h de plus, mais demande 30 % de bande en plus.
Fixez la teneur finale au plus haut admissible.

Pièges
------

- **Données d'essai.** ``X_c``, ``X_e``, ``tau_product``, ``a_dense`` et ``G_max`` n'ont pas de
  valeur par défaut. ``X_c`` dépend de l'épaisseur : un essai ne vaut que pour la même couche
  et le même air.
- **Échange volumique très incertain.** Perry (table 12-31) relève un rapport de 1 à 17
  entre corrélations. Recalez ``K_ua`` sur un essai avant de commander un tambour.
- **Débits différents.** ``DrumDryerDesign`` prend le produit humide, ``DrumDryer`` le produit
  séché, ``ConveyorDryerDesign`` le solide sec.
- **Remplissage non refusé.** ``DrumDryer`` ne refuse qu'à partir de 100 %. La ligne
  « Remplissage entre 5 et 17,5 % » de ``df`` répond oui ou non.
- **L/D non refusé.** Un rapport de 4 à 10 est conseillé (Mujumdar 2006, § 7.9).
  Contrôlez ``L_over_D``.
- **Fumées.** Elles sont assimilées à de l'air humide.
- **Tambours non traités :** sans releveurs, à tubes de vapeur, à persiennes.
- **Bande.** Ni retrait du produit, ni étages, ni perte de charge, ni ventilateur.
- **Après un refus**, les résultats valent ``None``.

Validation
----------

Test ``test/Reference/test_vb105_dryer_design.py``, bibliothèque version 202612230430. Les
unités sont celles des ouvrages.

.. list-table::
   :header-rows: 1
   :widths: 52 24 24

   * - Grandeur
     - Calculé
     - Publié
   * - Coulson et Richardson vol. 2, 2002, ex. 16.5 p. 930-931 : diamètre et longueur
     - 1,69 ; 10,08
     - 1,67 ; 10,1 m
   * - Même exemple : air sec et chaleur
     - 2,10 ; 146,0
     - 2,05 kg/s ; 146 kW
   * - McCabe 2001, ex. 24.3 p. 798-800 : diamètre et longueur
     - 5,56 ; 35,1
     - 5,50 ; 35,4 ft
   * - Même exemple : air sec
     - 16 812
     - 16 495 lb/h
   * - Mujumdar 2006, tables 7.7 et 7.8 : diamètre et longueur
     - 0,92 ; 4,52
     - 0,9 ; 4,6 m
   * - Couper 2010, ex. 9.6 p. 245 : diamètre et volume
     - 4,44 ; 751
     - 4,44 ft ; 750 ft³
   * - AIChE 2006, § 802 p. 31-37 : séjour dans un tambour de 3,35 × 18,3 m
     - 5 996
     - 5 967 s
   * - Même séchoir : charge et remplissage
     - 17 533 ; 17,0
     - 17 448 kg ; 16,9 %
   * - Même séchoir : chaleur
     - 1 499
     - 1 507 kW (mesurés)
   * - Perry 2008, ex. 23 p. 12-76 et 12-77 : séjour total
     - 1 010
     - 1 010 s
   * - Coulson et Richardson, ex. 16.1 p. 909 : durée
     - 23,95
     - 23,9 ks
   * - Couper, ex. 9.2 p. 225 : durée, sable
     - 6,41
     - 6,42 h
   * - McCabe, ex. 24.1 p. 786-787 : durée
     - 2,65
     - 2,64 h
   * - Perry, ex. 22 p. 12-70 : vitesse constante, puis décroissante
     - 2,78 ; 5,98
     - 2,78 ; 5,98 h
   * - Dincer et Zamfirescu 2015, ex. 3.2 p. 150-151 : durée
     - 8,80
     - 8,89 h
   * - Mujumdar, fig. 5.5 : surface et longueur de bande
     - 25,2 ; 12,6
     - 25 ; 12,6 m
   * - Même figure : durée et charge
     - 2,86 ; 3,14
     - 2,87 h ; 3,16 t

Écarts relevés dans les sources
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Perry 2008, ex. 23** : le livre imprime 30 s de séjour par mètre, mais son expression
  vaut 39,7. La longueur est donc de 25,4 m, et non 34,2 m.
- **AIChE 2006, éq. 19** : le coefficient imprimé est 0,3. L'exemple et la forme anglaise
  donnent 0,35, retenu ici.
- **Mujumdar 2006, table 5.10** : la formule de charge utilise le solide sec et donnerait
  3,0 m³. La figure 5.5 (5,06 m³) n'est retrouvée qu'avec le produit humide, retenu ici.
- **Mujumdar 2006, table 7.8** : bulbe humide de 40 °C retenu par le livre, 43,5 °C
  calculé. D'où 1,69 unité de transfert au lieu de 1,6.

Ce qui n'est pas validé
~~~~~~~~~~~~~~~~~~~~~~~

- **L'enchaînement** dimensionnement puis relecture par ``DrumDryer`` : un test vérifie que
  la même chaleur est retrouvée, sans valeur publiée.
- **L'air perpendiculaire** (``flow = "perpendiculaire"``) : aucun exemple publié comparé.
- **Le contre-courant avec** ``length_from = "transfert"`` : l'exemple de Couper est à
  contre-courant, mais sa longueur vient du temps de séjour.

Dans PyqtSimulator
------------------

Quatre nœuds reprennent ces classes, préremplis avec un cas publié : « Séchoir à tambour
(existant) », « Séchoir à tambour (dimensionnement) », « Durée de séchage (cinétique) » et
« Séchoir à bande (dimensionnement) ».

La scène *Sechoirs - tambour, cinetique et bande (Coulson 2002, Mujumdar 2006)*, dans
*File > Exemples > Composants et utilités*, les réunit.

Voir aussi
----------

- :doc:`secheurs` — bilan d'un séchoir convectif, recyclage de l'air, air comprimé ;
- :doc:`separateurs_cyclones_filtres` — filtrer avant de sécher, dépoussiérer l'air sorti ;
- :doc:`solides_manutention` — convoyeurs et broyage ;
- :doc:`dessalement_evaporation` — atomisation et évaporation ;
- :doc:`../003-ahu_modules/air_humide` — propriétés de l'air humide.
