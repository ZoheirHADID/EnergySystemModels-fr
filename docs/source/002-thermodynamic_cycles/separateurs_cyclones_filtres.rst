Séparateurs huile-eau, cyclones et filtres à gâteau
===================================================

À quoi ça sert
--------------

Le paquet ``ThermodynamicCycles.Separation`` traite trois séparations mécaniques. Chacune a
une classe pour l'appareil **existant** et une pour le **dimensionnement** :

.. list-table::
   :header-rows: 1
   :widths: 62 38

   * - Votre question
     - Classe
   * - Ma cuve existe : quelles gouttes d'huile laisse-t-elle passer, à quel débit ?
     - ``OilWaterSeparator``
   * - Quelle cuve et quels déversoirs pour séparer huile et eau ?
     - ``OilWaterSeparatorDesign``
   * - Mes cyclones existent : quel rendement, quelle perte de charge ?
     - ``CycloneSeparator``
   * - Combien de cyclones, et de quel diamètre ?
     - ``CycloneDesign``
   * - Mon filtre existe : combien de filtrat, quelle épaisseur de gâteau ?
     - ``CakeFiltration``
   * - Quelle surface filtrante, combien de cadres ?
     - ``CakeFiltrationDesign``

Unités SI : kg/s, m³/s, Pa, m, s. Seule exception : ``sizes_um``, les tailles de
poussières, en µm.

Ne confondez pas avec :doc:`separation`, qui fait le bilan matière des colonnes, de
l'extraction et de la cristallisation. Pour un filtre de centrale d'air, voir
:doc:`../005-aeraulic/filtre` ; pour un filtre à sable, :doc:`../004-hydraulic/lit_grains`.

Exemple
-------

Séparateur huile-eau
~~~~~~~~~~~~~~~~~~~~

Séparer 1 000 kg/h d'huile et 5 000 kg/h d'eau, puis voir ce que devient la cuve à une fois
et demie le débit :

.. code-block:: python

   from ThermodynamicCycles.Separation import OilWaterSeparator, OilWaterSeparatorDesign

   # 1 000 kg/h d'huile et 5 000 kg/h d'eau, gouttes de 150 µm à séparer (valeur par défaut)
   d = OilWaterSeparatorDesign.Object()
   d.m_dot_light, d.m_dot_heavy = 1000.0 / 3600, 5000.0 / 3600
   d.rho_light, d.rho_heavy = 900.0, 1000.0
   d.mu_light, d.mu_heavy = 3e-3, 1e-3
   d.calculate()
   print(f"cuve {d.D_vessel:.2f} m x {d.H:.2f} m, phase dispersée : {d.dispersed_used}")
   print(f"interface {d.z_interface:.2f} m, déversoir huile {d.z_light:.2f} m, déversoir eau {d.z_heavy:.2f} m")
   print(f"bande de dispersion traversée en {d.t_band:.0f} s, tubulure d'entrée {d.D_inlet * 1000:.0f} mm")

   # Le même séparateur, recevant 50 % de débit en plus
   s = OilWaterSeparator.Object()
   for k in ("rho_light", "rho_heavy", "mu_light", "mu_heavy"):
       setattr(s, k, getattr(d, k))
   s.D, s.z_light, s.z_interface = d.D_vessel, d.z_light, d.z_interface
   for facteur in (1.0, 1.5):
       s.m_dot_light, s.m_dot_heavy = facteur * d.m_dot_light, facteur * d.m_dot_heavy
       s.calculate()
       print(f"débit x {facteur:.1f} : charge {s.load:.0%}, gouttes d'huile séparées dès {s.d_min_light * 1e6:.0f} µm, "
             f"gouttes d'eau dès {s.d_min_heavy * 1e6:.0f} µm")

Sortie réelle :

.. code-block:: text

   cuve 1.20 m x 2.40 m, phase dispersée : legere
   interface 1.20 m, déversoir huile 2.16 m, déversoir eau 2.07 m
   bande de dispersion traversée en 196 s, tubulure d'entrée 46 mm
   débit x 1.0 : charge 100%, gouttes d'huile séparées dès 150 µm, gouttes d'eau dès 122 µm
   débit x 1.5 : charge 150%, gouttes d'huile séparées dès 184 µm, gouttes d'eau dès 150 µm

``load`` est la part de la capacité utilisée. À 150 %, les gouttes d'huile de 150 à 184 µm
partent avec l'eau. La bande de dispersion doit être traversée en 2 à 5 min (Towler 2022) :
196 s conviennent.

Cyclones
~~~~~~~~

Dépoussiérer 4 000 m³/h d'azote à 150 °C :

.. code-block:: python

   from ThermodynamicCycles.Separation import CycloneDesign, CycloneSeparator

   # 4 000 m3/h d'azote à 150 °C, poussières de 1 à 50 µm
   gaz = dict(Q=4000.0 / 3600, rho_gas=0.81, mu_gas=0.023e-3, rho_solid=2500.0,
              sizes_um=[50, 45, 35, 25, 15, 7.5, 3.5, 1],
              mass_fractions=[0.10, 0.15, 0.10, 0.10, 0.25, 0.20, 0.06, 0.04])

   d = CycloneDesign.Object()
   for k, v in gaz.items():
       setattr(d, k, v)
   d.efficiency_min, d.D_max = 0.80, 0.45         # rendement exigé, diamètre maximal (m)
   d.calculate()
   print(f"{d.n} cyclones de {d.D:.2f} m, hauteur {d.total_height:.2f} m")
   print(f"rendement {d.efficiency:.1%}, perte de charge {d.dP:.0f} Pa")

   # Batterie existante de quatre cyclones de 0,42 m
   c = CycloneSeparator.Object()
   for k, v in gaz.items():
       setattr(c, k, v)
   c.D, c.n_parallel, c.c_in = 0.42, 4, 0.01      # teneur d'entrée : 10 g/m3
   c.calculate()
   print(f"existant : {c.efficiency:.1%}, {c.dP:.0f} Pa, entrée à {c.u_inlet:.1f} m/s, "
         f"sortie {c.c_out * 1000:.2f} g/m3")
   for d_um, eta in zip(c.sizes_um, c.grade_efficiencies):
       print(f"  {d_um:4.1f} µm : {eta:.0%}")

Sortie réelle :

.. code-block:: text

   4 cyclones de 0.43 m, hauteur 1.72 m
   rendement 90.0%, perte de charge 451 Pa
   existant : 90.3%, 497 Pa, entrée à 15.7 m/s, sortie 0.97 g/m3
     50.0 µm : 99%
     45.0 µm : 98%
     35.0 µm : 97%
     25.0 µm : 96%
     15.0 µm : 93%
      7.5 µm : 88%
      3.5 µm : 71%
      1.0 µm : 32%

Les poussières de plus de 15 µm sont captées à plus de 90 %, celles de 1 µm au tiers
seulement. Pour des fines, prévoyez un filtre derrière le cyclone.

.. warning::
   **La perte de charge est sous-estimée par rapport à l'exemple publié : 497 Pa calculés
   pour 640 Pa dans Towler 2022 (−22 %).** La cause est expliquée au paragraphe
   `Perte de charge du cyclone : 497 Pa pour 640 publiés`_. Gardez une marge sur le
   ventilateur.

Filtre à gâteau
~~~~~~~~~~~~~~~

Le gâteau s'épaissit et freine le filtrat. Un filtre-presse de 7,68 m² sous 0,7 bar, puis
le dimensionnement pour 20 m³ par cycle :

.. code-block:: python

   from ThermodynamicCycles.Separation import CakeFiltration, CakeFiltrationDesign

   boue = dict(solid_fraction=0.008, rho_filtrate=1000.0, mu=1e-3,      # 0,8 % de solide
               alpha=9.5e9, R_medium=4.8e9,                             # mesurés sur pilote
               porosity=0.39, rho_solid=2300.0, moisture="negligee",
               dP=7e4)                                                  # 0,7 bar

   # Filtre-presse existant de 7,68 m2
   f = CakeFiltration.Object()
   for k, v in boue.items():
       setattr(f, k, v)
   f.area = 7.68
   for minutes in (10, 30, 60, 120):
       f.t = minutes * 60.0
       f.calculate()
       print(f"{minutes:3d} min : {f.V:.1f} m3 de filtrat, débit final {f.Q_end * 3600:.1f} m3/h, "
             f"gâteau {f.thickness * 1000:.1f} mm")

   # Dimensionnement : 20 m3 par cycle d'une heure, cadres de 1,28 m2
   d = CakeFiltrationDesign.Object()
   for k, v in boue.items():
       setattr(d, k, v)
   d.V, d.t_filtration, d.t_dead = 20.0, 3600.0, 1800.0
   d.area_per_element = 1.28
   d.calculate()
   print(f"{d.area_min:.2f} m2 nécessaires, {d.n_elements} cadres ({d.area:.2f} m2), filtration {d.t / 60:.0f} min")
   print(f"débit moyen {d.Q_mean * 3600:.1f} m3/h, temps mort compris")

Sortie réelle :

.. code-block:: text

    10 min : 7.6 m3 de filtrat, débit final 24.2 m3/h, gâteau 5.6 mm
    30 min : 13.5 m3 de filtrat, débit final 14.0 m3/h, gâteau 10.0 mm
    60 min : 19.3 m3 de filtrat, débit final 9.9 m3/h, gâteau 14.3 mm
   120 min : 27.5 m3 de filtrat, débit final 7.0 m3/h, gâteau 20.4 mm
   7.96 m2 nécessaires, 7 cadres (8.96 m2), filtration 48 min
   débit moyen 15.5 m3/h, temps mort compris

Quatre fois plus de temps ne donne qu'environ deux fois plus de filtrat. Le débit moyen
compte les 30 min de débâtissage.

Paramètres à personnaliser
--------------------------

``OilWaterSeparator`` et ``OilWaterSeparatorDesign``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Attribut
     - Rôle
   * - ``m_dot_light``, ``m_dot_heavy``
     - débits d'huile et d'eau (kg/s).
   * - ``rho_light``, ``rho_heavy``, ``mu_light``, ``mu_heavy``
     - masses volumiques (kg/m³) et viscosités (Pa·s).
   * - ``d_drop``
     - goutte à séparer (m), 150 µm par défaut.
   * - ``u_max``
     - plafond de la vitesse de décantation, 0,004 m/s par défaut.
   * - ``orientation``
     - ``"vertical"`` (par défaut) ou ``"horizontal"`` (ballon supposé plein).
   * - ``criterion``
     - en horizontal : ``"trajet"`` (par défaut, Couper) ou ``"aire_interface"`` (Towler).
   * - ``dispersed``
     - phase en gouttes : ``"auto"`` (par défaut), ``"legere"``, ``"lourde"`` ou
       ``"les_deux"``.
   * - ``drag_law``
     - ``"stokes"`` (par défaut) ou ``"schiller_naumann"`` pour les grosses gouttes.
   * - ``D``, ``L``
     - cuve existante : diamètre et longueur utile (m). En dimensionnement, ``D`` impose le
       diamètre et ``L`` est un résultat.
   * - ``z_light``, ``z_heavy``, ``z_interface``
     - cuve existante : hauteurs des déversoirs et de l'interface (m, depuis le fond).
       Donnez **soit** ``z_heavy``, **soit** ``z_interface``.
   * - ``interface_level``, ``H_D``, ``light_level``, ``band``
     - dimensionnement vertical : niveau de l'interface (mi-hauteur si vide), hauteur sur
       diamètre (2), déversoir léger (0,9) et bande de dispersion (0,1).
   * - ``Re_max``, ``L_ends``, ``V_inlet``
     - dimensionnement : Reynolds maximal (5 000) et longueur d'extrémités (0,61 m) en
       horizontal ; vitesse dans la tubulure d'entrée (1 m/s).

``CycloneSeparator`` et ``CycloneDesign``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Attribut
     - Rôle
   * - ``Q``
     - débit **total** de gaz (m³/s), réparti également entre les cyclones.
   * - ``rho_gas``, ``mu_gas``, ``rho_solid``
     - gaz et solide (kg/m³, Pa·s).
   * - ``sizes_um``, ``mass_fractions``
     - une taille (µm) et une fraction massique par tranche ; la somme vaut 1.
   * - ``geometry``
     - ``"high_efficiency"`` (par défaut) ou ``"high_throughput"``. La seconde exige le rayon
       d'entrée.
   * - ``D``, ``n_parallel``, ``c_in``
     - existant : diamètre (m), nombre (1 par défaut), teneur d'entrée (kg/m³).
   * - ``tangent_radius``
     - existant : rayon du cercle tangent à l'axe de l'entrée (m).
   * - ``inlet_velocity``
     - dimensionnement : vitesse d'entrée, 15 m/s par défaut, de 9 à 27 m/s.
   * - ``efficiency_min``, ``D_max``, ``dP_max``
     - dimensionnement : exigences de rendement, diamètre (m) et perte de charge (Pa).
   * - ``n_parallel``, ``n_max``, ``tangent_radius_ratio``
     - dimensionnement : nombre imposé, nombre maximal (50), rayon d'entrée rapporté au
       diamètre.

``CakeFiltration`` et ``CakeFiltrationDesign``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Attribut
     - Rôle
   * - ``solid_fraction``, ``rho_filtrate``, ``mu``
     - fraction massique de solide, masse volumique (kg/m³) et viscosité (Pa·s) du filtrat.
   * - ``alpha``, ``R_medium``
     - résistances mesurées du gâteau (m/kg) et du support (1/m, 0 par défaut).
   * - ``d_particle``, ``porosity``, ``rho_solid``
     - si ``alpha`` est vide, elle est calculée avec ces trois données (Kozeny-Carman,
       porosité de 0,3 à 0,6).
   * - ``moisture``
     - liquide retenu par le gâteau : ``"calculee"`` (par défaut) ou ``"negligee"``
       (suspension diluée).
   * - ``dP``
     - pression de filtration (Pa).
   * - ``thickness_max``
     - épaisseur maximale du gâteau (m) : la **moitié** du cadre.
   * - ``area``, ``t``, ``mode``, ``Q``
     - existant : surface (m²), durée (s), ``"pression_constante"`` (par défaut) ou
       ``"debit_constant"`` avec ``Q`` (m³/s).
   * - ``V``, ``cycle``, ``t_filtration``, ``t_dead``
     - dimensionnement : filtrat par cycle (m³), cycle ``"duree"`` (par défaut) ou
       ``"optimal"``, durée et temps mort (s).
   * - ``area_per_element``
     - dimensionnement : surface d'un cadre, deux faces (m²). Arrondit au cadre entier.

Variante : taille de goutte et ballon horizontal
------------------------------------------------

.. code-block:: python

   from ThermodynamicCycles.Separation import OilWaterSeparatorDesign

   # variante : taille de goutte, cuve verticale
   d = OilWaterSeparatorDesign.Object()
   d.m_dot_light, d.m_dot_heavy = 1000.0 / 3600, 5000.0 / 3600
   d.rho_light, d.rho_heavy, d.mu_light, d.mu_heavy = 900.0, 1000.0, 3e-3, 1e-3
   for goutte in (75e-6, 150e-6, 250e-6, 500e-6):
       d.d_drop = goutte
       try:
           d.calculate()
           print(f"{goutte * 1e6:.0f} µm : {d.D_vessel:.2f} m x {d.H:.2f} m, bande {d.t_band:.0f} s")
       except ValueError as e:
           print(f"{goutte * 1e6:.0f} µm refusé :", e)

   d.drag_law = "schiller_naumann"
   d.calculate()
   print(f"{d.d_drop * 1e6:.0f} µm, Schiller et Naumann : {d.D_vessel:.2f} m x {d.H:.2f} m, bande {d.t_band:.0f} s")

   # Ballon horizontal, diamètre imposé
   d.d_drop, d.drag_law, d.orientation = 150e-6, "stokes", "horizontal"
   for D in (0.8, 1.0, 1.2):
       d.D = D
       d.calculate()
       print(f"horizontal {D:.1f} m : longueur totale {d.L_total:.2f} m, Reynolds {d.Re:.0f}, {d.separator.quality}")

Sortie réelle :

.. code-block:: text

   75 µm : 2.40 m x 4.80 m, bande 1568 s
   150 µm : 1.20 m x 2.40 m, bande 196 s
   250 µm : 0.72 m x 1.44 m, bande 42 s
   500 µm refusé : plus petite goutte séparée (calculée), de 271 um à 4.00 mm/s : Reynolds 1.1, hors de la loi de Stokes (1) ; choisir drag_law='schiller_naumann'
   500 µm, Schiller et Naumann : 0.66 m x 1.33 m, bande 33 s
   horizontal 0.8 m : longueur totale 2.29 m, Reynolds 2335, peu de gêne
   horizontal 1.0 m : longueur totale 1.95 m, Reynolds 1868, peu de gêne
   horizontal 1.2 m : longueur totale 1.73 m, Reynolds 1556, peu de gêne

La goutte à séparer décide de tout : la diviser par deux double le diamètre et la hauteur.
Mesurez-la, surtout après une pompe. Les temps de bande de 1 568 s et de 42 s sortent des 2 à 5 min
conseillées : la classe ne le refuse pas, contrôlez ``t_band``.

Variante : régler l'interface avec les déversoirs
-------------------------------------------------

.. code-block:: python

   from ThermodynamicCycles.Separation import OilWaterSeparator

   # variante : l'interface d'une cuve réglée par ses deux déversoirs
   s = OilWaterSeparator.Object()
   s.m_dot_light, s.m_dot_heavy = 1000.0 / 3600, 5000.0 / 3600
   s.rho_light, s.rho_heavy, s.mu_light, s.mu_heavy = 900.0, 1000.0, 3e-3, 1e-3
   s.D, s.z_light = 1.2153, 2.16
   for z in (2.064, 2.00, 1.90):
       s.z_heavy = z
       try:
           s.calculate()
           print(f"déversoir d'eau à {z:.3f} m : interface à {s.z_i:.2f} m")
       except ValueError as e:
           print(f"déversoir d'eau à {z:.3f} m refusé :", e)

Sortie réelle :

.. code-block:: text

   déversoir d'eau à 2.064 m : interface à 1.20 m
   déversoir d'eau à 2.000 m : interface à 0.56 m
   déversoir d'eau à 1.900 m refusé : interface à -0.44 m, hors du liquide (0 à 2.16 m) : une phase sort par le déversoir de l'autre

6 cm d'erreur sur le déversoir d'eau font descendre l'interface de 64 cm : avec 100 kg/m³
d'écart entre les liquides, elle bouge dix fois plus. Prévoyez un déversoir réglable.

Variante : rendement et perte de charge des cyclones
----------------------------------------------------

.. code-block:: python

   from ThermodynamicCycles.Separation import CycloneDesign, CycloneSeparator

   gaz = dict(Q=4000.0 / 3600, rho_gas=0.81, mu_gas=0.023e-3, rho_solid=2500.0,
              sizes_um=[50, 45, 35, 25, 15, 7.5, 3.5, 1],
              mass_fractions=[0.10, 0.15, 0.10, 0.10, 0.25, 0.20, 0.06, 0.04])

   # variante : rayon d'entrée de l'exemple publié
   c = CycloneSeparator.Object()
   for k, v in gaz.items():
       setattr(c, k, v)
   c.D, c.n_parallel = 0.42, 4
   for rayon in (None, 0.19):
       c.tangent_radius = rayon
       c.calculate()
       print(f"rayon {rayon} : {c.dP:.0f} Pa, soit {c.dP / 640 - 1:+.0%} sur les 640 Pa publiés")

   # variante : rendement exigé, sans diamètre maximal, puis perte de charge limitée
   d = CycloneDesign.Object()
   for k, v in gaz.items():
       setattr(d, k, v)
   for eta in (0.80, 0.90, 0.92, 0.99):
       d.efficiency_min = eta
       try:
           d.calculate()
           print(f"{eta:.0%} exigés : {d.n} cyclone(s) de {d.D:.2f} m, {d.efficiency:.1%}, {d.dP:.0f} Pa")
       except ValueError as e:
           print(f"{eta:.0%} refusé :", e)

   d.efficiency_min, d.dP_max = 0.80, 300.0
   for v in (15.0, 11.0):
       d.inlet_velocity = v
       try:
           d.calculate()
           print(f"{v:.0f} m/s : {d.n} cyclone(s) de {d.D:.2f} m, {d.efficiency:.1%}, {d.dP:.0f} Pa")
       except ValueError as e:
           print(f"{v:.0f} m/s refusé :", e)

Sortie réelle :

.. code-block:: text

   rayon None : 497 Pa, soit -22% sur les 640 Pa publiés
   rayon 0.19 : 580 Pa, soit -9% sur les 640 Pa publiés
   80% exigés : 1 cyclone(s) de 0.86 m, 86.7%, 451 Pa
   90% exigés : 5 cyclone(s) de 0.38 m, 90.4%, 451 Pa
   92% exigés : 11 cyclone(s) de 0.26 m, 92.1%, 451 Pa
   99% refusé : 50 cyclone(s) de 0.122 m : rendement 94.4 %, exigences non tenues (rendement 0.99, diamètre maximal None)
   15 m/s refusé : perte de charge 451 Pa pour 300 Pa admis : réduire la vitesse d'entrée (15 m/s)
   11 m/s : 1 cyclone(s) de 1.01 m, 83.9%, 243 Pa

À vitesse d'entrée égale, ajouter des cyclones ne change pas la perte de charge : seul le
rendement monte, et lentement. Pour réduire la perte de charge, réduisez la vitesse
d'entrée ; le rendement baisse aussi.

Variante : conduite du filtre
-----------------------------

.. code-block:: python

   from ThermodynamicCycles.Separation import CakeFiltration, CakeFiltrationDesign

   boue = dict(solid_fraction=0.008, rho_filtrate=1000.0, mu=1e-3, alpha=9.5e9, R_medium=4.8e9,
               porosity=0.39, rho_solid=2300.0, moisture="negligee", dP=7e4)

   # variante : cadre plein à 25 mm, puis cycle qui filtre le plus par jour
   d = CakeFiltrationDesign.Object()
   for k, v in boue.items():
       setattr(d, k, v)
   d.V, d.t_filtration, d.t_dead, d.thickness_max = 33.7, 36000.0, 1800.0, 0.025
   d.calculate()
   print(f"10 h permises : {d.area:.2f} m2, fixés par {d.governing}, cadre plein en {d.t / 3600:.1f} h")

   d.V, d.cycle = 20.0, "optimal"
   d.calculate()
   print(f"cycle optimal : {d.area:.2f} m2, filtration {d.t / 60:.0f} min, "
         f"débit moyen {d.Q_mean * 3600:.1f} m3/h, gâteau {d.thickness * 1000:.0f} mm")

   # Filtre existant laissé trop longtemps en service
   f = CakeFiltration.Object()
   for k, v in boue.items():
       setattr(f, k, v)
   f.area, f.t, f.thickness_max = 7.68, 4 * 3600.0, 0.025
   try:
       f.calculate()
   except ValueError as e:
       print("refusé :", e)

   # Pompe volumétrique : débit constant, la pression monte
   f.mode, f.Q, f.thickness_max = "debit_constant", 10.0 / 3600, None
   for minutes in (30, 60, 120):
       f.t = minutes * 60.0
       f.calculate()
       print(f"10 m3/h pendant {minutes} min : {f.dP_end / 1e5:.2f} bar")

Sortie réelle :

.. code-block:: text

   10 h permises : 7.69 m2, fixés par epaisseur, cadre plein en 3.0 h
   cycle optimal : 10.98 m2, filtration 32 min, débit moyen 19.3 m3/h, gâteau 10 mm
   refusé : filtre plein : gâteau de 29.0 mm pour 25.0 mm admis, réduire la durée
   10 m3/h pendant 30 min : 0.20 bar
   10 m3/h pendant 60 min : 0.38 bar
   10 m3/h pendant 120 min : 0.73 bar

Dans le premier cas, c'est la place du gâteau qui fixe la surface, pas la durée. Le cycle
optimal maximise la production, pas le coût. À débit constant, la pression augmente
presque en proportion du volume filtré : vérifiez la pression maximale de la pompe.

Pièges
------

- **Séparateur sans émulsion.** Ni turbulence, ni coalescence, ni rendement par
  granulométrie : une huile émulsionnée ne se sépare pas ainsi.
- **Une seule goutte dimensionne**, celle de la phase dispersée. Lisez l'autre dans
  ``d_min_heavy`` ou ``d_min_light``.
- **Longueur utile.** En horizontal, ``L`` ne compte pas les zones d'entrée et de sortie ;
  ``L_total`` les ajoute.
- **Cyclone : gaz propre.** La perte de charge est celle du gaz sans solides, dont la
  présence l'augmente en général. Le réentraînement des poussières est ignoré.
- **Vitesse d'entrée.** ``CycloneSeparator`` ne refuse pas une vitesse hors de 9 à 27 m/s :
  lisez ``velocity_ok``. ``CycloneDesign`` la refuse.
- **Nombre de cyclones.** Sans ``D_max``, ``CycloneDesign`` retient le plus petit nombre qui
  tient le rendement, donc de grands cyclones.
- **Gâteau incompressible.** S'il se tasse, saisissez ``alpha`` mesurée à la pression de
  service. Ni lavage ni essorage.
- **Épaisseur.** Sans ``porosity`` ni ``rho_solid``, elle n'est pas calculée ; sans
  ``thickness_max``, le filtre plein n'est pas détecté.
- **Après un refus**, les résultats valent ``None``.

Validation
----------

Test ``test/Reference/test_vb112_separators.py``, bibliothèque version 202612230430. Les
unités sont celles des ouvrages.

.. list-table::
   :header-rows: 1
   :widths: 52 24 24

   * - Grandeur
     - Calculé
     - Publié
   * - Towler et Sinnott 2022, ex. 16.4 p. 607-608 : diamètre et hauteur de cuve
     - 1,20 ; 2,40
     - 1,2 ; 2,4 m
   * - Même exemple : aire de l'interface
     - 1,133
     - 1,16 m²
   * - Même exemple : déversoirs d'huile et d'eau
     - 2,16 ; 2,07
     - 2,16 ; 2,06 m
   * - Même exemple : goutte d'eau entraînée, cuve de 1,16 m²
     - 121
     - 120 µm
   * - Couper 2010, ex. 18.1 p. 644 : longueur utile, ballons de 3, 3,5 et 5 ft
     - 12,26 ; 10,51 ; 7,35
     - 12,25 ; 10,50 ; 7,35 ft
   * - Towler, ex. 18.2 p. 771-773 : facteur d'échelle du cyclone
     - 1,42
     - 1,42
   * - Même exemple : rendement, quatre cyclones de 0,42 m
     - 90,3
     - 88,7 %
   * - Même exemple : diamètre calculé pour quatre cyclones
     - 0,430
     - 0,42 m
   * - Même exemple : **perte de charge, réglage par défaut**
     - **497**
     - **640 Pa**
   * - Même exemple : perte de charge, avec ``tangent_radius = 0.19``
     - 580
     - 640 Pa
   * - Leclerc 1999, J 3 501, § 4.1 p. 13 : filtrat et épaisseur
     - 2,47 ; 4,64
     - 2,4 m³ ; 4,5 cm
   * - Leclerc, § 4.2 p. 14 : filtrat en 5, 30, 60 et 120 min
     - 5,24 ; 13,5 ; 19,3 ; 27,5
     - 5,2 ; 13,5 ; 19,2 ; 27,4 m³
   * - Même exemple à l'envers : surface pour 27,4 m³ en 2 h
     - 7,66
     - 7,68 m²

Perte de charge du cyclone : 497 Pa pour 640 publiés
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

L'écart de −22 % est documenté et volontairement non corrigé. Il vient surtout du rayon du
cercle tangent à l'axe de l'entrée, que le livre calcule de deux façons :

- **sa définition, p. 770** : (diamètre − largeur d'entrée) / 2, soit 168 mm. La
  bibliothèque la suit : 497 Pa ;
- **son exemple 18.2** : (diamètre − largeur / 2) / 2, soit 190 mm. Avec
  ``tangent_radius = 0.19``, la bibliothèque donne 580 Pa, soit −9 %.

Le reste a deux causes. La largeur d'entrée est de 84 mm ici, contre 80 mm imprimés. Et
l'équation 18.24, avec les nombres mêmes du livre, donne 621 Pa et non 640 (−3 %).

Pour un choix prudent de ventilateur, saisissez le rayon de l'exemple
(``tangent_radius_ratio = 0.45`` dans ``CycloneDesign``) et demandez la perte de charge au
fabricant.

Autres écarts avec les sources
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Rendement du cyclone, +1,6 point** : l'exemple lit 10 % à 1 µm et 72 % à 3 µm, alors que
  les courbes tracées du livre passent à 41 % et 78 %. La bibliothèque suit les courbes.
- **Nombre de cyclones** : un seul de 0,86 m atteint déjà 86,7 % pour 80 % exigés. Le livre
  l'écarte sans calcul et en retient quatre ; il faut saisir ``D_max`` pour le suivre.
- **Reynolds de Couper, ex. 18.1** : 8 358 publié, 10 719 ici pour 3 ft. Le livre divise le
  débit d'eau par la section entière du ballon, et non par celle de l'eau. Pour un
  Reynolds de 5 000, il faut donc 6,43 ft et non 5 ft.
- **Déversoir de Towler, ex. 16.4** : le livre arrondit 2,06 à 2,0 m. Cet arrondi
  abaisserait l'interface de 1,20 à 0,56 m.

Ce qui n'est pas validé
~~~~~~~~~~~~~~~~~~~~~~~

- **La géométrie** ``"high_throughput"`` : aucune perte de charge publiée comparée, le rayon
  d'entrée manque dans la source.
- **Le critère** ``"aire_interface"`` en ballon horizontal : vérifié en cohérence interne
  seulement.
- **Le débit constant et le cycle optimal avec support** : vérifiés en cohérence interne.
  Sans support, la durée optimale égale le temps mort, comme l'écrit Leclerc (p. 6).

Dans PyqtSimulator
------------------

Six nœuds reprennent ces classes, préremplis avec un cas publié :

- « Séparateur huile / eau (existant) » et « Séparateur huile / eau (dimensionnement) » ;
- « Cyclone (existant) » et « Cyclones (dimensionnement) » ;
- « Filtre à gâteau (existant) » et « Filtre à gâteau (dimensionnement) ».

La scène *Separateurs - huile et eau, cyclones et gateau (Towler 2022, Leclerc 1999)*, dans
*File > Exemples > Composants et utilités*, montre un décanteur, une batterie de cyclones
dimensionnée, les quatre cyclones de 0,42 m et un filtre à gâteau.

Voir aussi
----------

- :doc:`separation` — bilans matière des opérations de séparation ;
- :doc:`sechoirs_dimensionnement` — sécher le gâteau après filtration ;
- :doc:`solides_manutention` — transport pneumatique et ses cyclones ;
- :doc:`../004-hydraulic/lit_grains` — filtre à sable et lit de grains ;
- :doc:`../005-aeraulic/ventilateur` — choisir le ventilateur.
