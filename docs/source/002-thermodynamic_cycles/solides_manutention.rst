Broyage, extrusion et manutention des solides
=============================================

À quoi ça sert
--------------

Le paquet ``ThermodynamicCycles.SolidsHandling`` chiffre l'énergie de broyage et
d'extrusion, et la puissance des convoyeurs de solides en vrac. Partez de votre
question :

.. list-table::
   :header-rows: 1
   :widths: 62 38

   * - Votre question
     - Classe
   * - Quelle énergie pour broyer de telle à telle taille ?
     - ``SizeReduction``
   * - Quelle puissance et quelle température en sortie d'extrudeuse ?
     - ``ExtruderEnergy``
   * - Ma ligne pneumatique existe : perte de charge, puissance du surpresseur ?
     - ``PneumaticConveying``
   * - Quel diamètre de ligne pneumatique ?
     - ``PneumaticConveyingDesign``
   * - Ma vis existe : passe-t-elle le débit, quelle puissance, quel couple ?
     - ``ScrewConveyor``
   * - Quelle vis, à quelle vitesse, avec quel accouplement ?
     - ``ScrewConveyorDesign``
   * - Ma bande existe : passe-t-elle le débit, quelle puissance ?
     - ``BeltConveyor``
   * - Quelle largeur et quelle vitesse de bande ?
     - ``BeltConveyorDesign``
   * - Mon élévateur à godets existe : quel débit, quelle puissance ?
     - ``BucketElevator``
   * - Quelle tension pour choisir la courroie de l'élévateur ?
     - ``BucketElevatorDesign``

Débits en kg/s, puissances en W, températures en °C, rotation en tr/min. Exceptions :
les mailles de broyage en µm, l'indice de travail en kWh par tonne courte, la largeur
de courroie et les boulons de l'élévateur en mm.

Exemple
-------

Transporter 10 t/h d'un solide en poudre (961 kg/m³ en vrac) sur 30 m, avec 4 m de
levée : vis, bande ou transport pneumatique ? La classe de matière, le facteur F, le
talus et la masse volumique du grain sont des données de l'exemple.

.. code-block:: python

   from ThermodynamicCycles.SolidsHandling import (
       BeltConveyorDesign, PneumaticConveyingDesign, ScrewConveyorDesign)

   m_dot = 10.0 / 3.6                       # 10 t/h, en kg/s
   L, H = 30.0, 4.0                         # distance et levée, m

   vis = ScrewConveyorDesign.Object()
   vis.m_dot, vis.rho_bulk, vis.L, vis.H = m_dot, 961.0, L, H
   vis.material_class, vis.F_material = "IIX", 0.7
   vis.calculate()

   bande = BeltConveyorDesign.Object()
   bande.m_dot, bande.rho_bulk, bande.L, bande.H = m_dot, 961.0, L, H
   bande.surcharge_angle, bande.material = 20.0, "sable"
   bande.calculate()

   pneu = PneumaticConveyingDesign.Object()
   pneu.m_solid, pneu.L, pneu.dz, pneu.n_elbows = m_dot, L, H, 2
   pneu.diameters = [0.100, 0.125, 0.150]
   pneu.V_free, pneu.P2 = 30.0, 1.6e5       # air aspiré à 30 m/s, refoulé à 1,6 bar abs.
   pneu.rho_solid, pneu.efficiency = 2000.0, 0.5
   pneu.d_particle = 100e-6                 # grains de 0,1 mm
   pneu.calculate()

   print(f"vis   : {vis.D * 1000:.0f} mm à {vis.speed_min_rpm:.0f} tr/min, {vis.W_shaft / 1000:.2f} kW")
   print(f"bande : {bande.width * 1000:.0f} mm à {bande.speed:.2f} m/s, {bande.W_dot / 1000:.2f} kW")
   print(f"pneu  : {pneu.D * 1000:.0f} mm, {pneu.dP / 1e5:.2f} bar, {pneu.W_dot / 1000:.1f} kW, phase {pneu.phase}")
   for nom, W in (("vis", vis.W_shaft), ("bande", bande.W_dot), ("pneu", pneu.W_dot)):
       print(f"{nom:5s} : {W / m_dot / 3600:.2f} kWh/t")

Sortie réelle :

.. code-block:: text

   vis   : 305 mm à 28 tr/min, 1.59 kW
   bande : 406 mm à 0.18 m/s, 0.26 kW
   pneu  : 100 mm, 0.33 bar, 33.2 kW, phase diluee
   vis   : 0.16 kWh/t
   bande : 0.03 kWh/t
   pneu  : 3.32 kWh/t

Le transport pneumatique consomme ici environ 20 fois plus que la vis et 100 fois
plus que la bande. Ne le retenez que si le tracé, la poussière ou l'hygiène
l'imposent. Les trois puissances ne sont pas prises au même endroit : arbre de la
vis, tambour de la bande, mais entrée du surpresseur (rendement de 0,5 compris).
Ajoutez transmission et moteur aux deux premières avant de comparer finement.

Broyage et extrusion :

.. code-block:: python

   from ThermodynamicCycles.SolidsHandling import ExtruderEnergy, SizeReduction

   # Calcaire, 15 t/h, de 15 mm à 0,85 mm
   broyeur = SizeReduction.Object()
   broyeur.m_dot = 15.0 / 3.6
   broyeur.work_index = SizeReduction.WORK_INDEX["calcaire"]     # kWh par tonne courte
   broyeur.d1_um, broyeur.d2_um = 15000.0, 850.0
   broyeur.calculate()
   print(f"broyage : {broyeur.E_kWh_t:.2f} kWh/t, {broyeur.W_dot / 1000:.1f} kW")

   # Extrudeuse, 100 kg/h, 600 kJ/kg apportés par la vis
   ext = ExtruderEnergy.Object()
   ext.m_dot, ext.EMS = 100.0 / 3600, 600e3
   ext.T0, ext.T_barrel = 20.0, 150.0
   ext.cp_solid = ext.cp_liquid = 2000.0
   ext.dH_melt = 80e3
   ext.Q_barrel = -6000.0                   # W ; négatif : le fourreau refroidit
   ext.calculate()
   print(f"extrusion : {ext.W_dot / 1000:.1f} kW, sortie à {ext.T_out:.0f} °C")
   print({k: round(v) for k, v in ext.terms.items()})

Sortie réelle :

.. code-block:: text

   broyage : 3.34 kWh/t, 50.2 kW
   extrusion : 16.7 kW, sortie à 172 °C
   {'mecanique': 300, 'paroi': -108, 'fusion': -40, 'solide': -130}

``terms`` donne, en kelvins, la part de chaque poste de l'extrudeuse : la vis apporte
300 K, la chauffe du solide en prend 130, le fourreau 108 et la fusion 40.

Élévateur à godets de 28,5 m, courroie de 600 mm :

.. code-block:: python

   from ThermodynamicCycles.SolidsHandling import BucketElevatorDesign

   elev = BucketElevatorDesign.Object()
   elev.bucket_load, elev.buckets_per_m = 15.0, 2      # kg par godet plein, godets au mètre
   elev.speed, elev.H = 1.55, 28.5                     # m/s, entraxe des tambours en m
   elev.W_installed = 18500.0
   elev.bucket_mass, elev.belt_mass_per_m = 13.0, 8.0  # godet vide (kg), courroie (kg/m)
   elev.belt_width_mm = 600.0
   elev.bolt_diameter_mm, elev.bolts_per_row = 7.0, 4
   elev.state, elev.drum, elev.takeup = "humide_sale", "garni_rainure", "contrepoids"
   elev.calculate()
   print(f"débit {elev.m_dot * 3.6:.0f} t/h, puissance absorbée {elev.W_dot / 1000:.1f} kW")
   print(f"tension de service {elev.T_service:.1f} N/mm de largeur utile")

Sortie réelle :

.. code-block:: text

   débit 126 t/h, puissance absorbée 14.9 kW
   tension de service 48.9 N/mm de largeur utile

Choisissez la courroie au catalogue sur cette tension de service.

Paramètres à personnaliser
--------------------------

``SizeReduction.Object``
~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``law``
     - ``"bond"`` (par défaut), ``"kick"`` ou ``"rittinger"``.
   * - ``m_dot``
     - débit de solide (kg/s).
   * - ``d1_um``, ``d2_um``
     - mailles laissant passer 80 % de l'alimentation et du produit (µm).
   * - ``work_index``
     - indice de Bond (kWh par tonne **courte**). ``SizeReduction.WORK_INDEX`` en
       donne 23 : ``"calcaire"``, ``"clinker"``, ``"charbon"``, ``"granite"``…
   * - ``E_test``, ``d1_test_um``, ``d2_test_um``
     - essai qui cale Kick ou Rittinger : énergie (kWh/t) et mailles (µm).

``ExtruderEnergy.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``m_dot``, ``EMS``
     - débit (kg/s) et énergie mécanique spécifique (J/kg), mesurée ou donnée par le
       constructeur.
   * - ``T0``, ``T_barrel``
     - température d'entrée (20 °C par défaut) et du fourreau (°C).
   * - ``cp_solid``, ``cp_liquid``, ``dH_melt``
     - chaleurs massiques du solide et du fondu (J/(kg·K)), enthalpie de fusion (J/kg).
   * - ``Q_barrel``
     - chaleur reçue du fourreau (W) : négative s'il refroidit, 0 si adiabatique.
   * - ``S``, ``h``, ``T_mean``
     - à la place de ``Q_barrel`` : surface (m²), coefficient d'échange (W/(m²·K)) et
       température moyenne de la matière (°C).

``PneumaticConveying`` et ``PneumaticConveyingDesign``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``m_solid``, ``rho_solid``
     - débit (kg/s) et masse volumique **du grain**, pas du vrac (kg/m³).
   * - ``D``
     - diamètre intérieur (m) de la ligne existante.
   * - ``diameters``, ``dP_max``
     - en dimensionnement : diamètres proposés (m) et perte de charge admise (Pa).
   * - ``L``, ``dz``, ``n_elbows``
     - longueur et levée (m), nombre de coudes longs à 90°.
   * - ``n_cyclones``, ``n_filters``
     - étages de cyclone (1 par défaut) et filtres (0 par défaut).
   * - ``V_free``
     - vitesse de l'air ramené à la pression d'aspiration (m/s).
   * - ``P1``, ``P2``, ``T1``
     - pressions absolues à l'aspiration et à l'entrée de ligne (Pa), température
       d'aspiration (°C).
   * - ``f_solid``, ``efficiency``
     - frottement du solide (1 par défaut) et rendement du surpresseur.
   * - ``d_particle``
     - diamètre des grains (m). Renseigné, il déclenche le contrôle de saltation.

``ScrewConveyor`` et ``ScrewConveyorDesign``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``m_dot``, ``rho_bulk``
     - débit (kg/s) et masse volumique en vrac (kg/m³).
   * - ``L``, ``H``
     - longueur **de la vis** et levée (m).
   * - ``material_class``, ``F_material``
     - classe ``"I"``, ``"II"``, ``"IIX"`` ou ``"III"``, et facteur F de la matière
       (Couper 2010, table 5.4). La bibliothèque ne fournit pas les valeurs de F.
   * - ``bearing``
     - palier : ``"billes"``, ``"regule_bronze_bois"``, ``"bronze_autolubrifiant"``
       (par défaut) ou ``"fonte_dure"``.
   * - ``D``, ``speed_rpm``
     - diamètre (m) et vitesse (tr/min). En dimensionnement, ``D`` est un résultat et
       ``speed_rpm`` est facultative.
   * - ``motor_factor``, ``efficiency``
     - vis existante : facteur de service et rendement, à donner ensemble pour obtenir
       ``W_motor``.
   * - ``method``
     - vis existante : ``"couper"`` (par défaut) ou ``"saudemont"``. Cette dernière
       demande ``resistance`` et utilise ``pitch``, ``fill`` et ``hanger_loss``.

``BeltConveyor`` et ``BeltConveyorDesign``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``m_dot``, ``rho_bulk``
     - débit (kg/s) et masse volumique en vrac (kg/m³).
   * - ``L``, ``H``
     - distance **horizontale** et levée (m).
   * - ``surcharge_angle``
     - angle de talus en marche, de 0 à 30°.
   * - ``width``, ``speed``
     - bande existante : largeur (m) et vitesse (m/s).
   * - ``material``
     - en dimensionnement, fixe la vitesse maximale :
       ``"pierre_minerai_morceaux"`` (par défaut), ``"gravier"``,
       ``"charbon_morceaux"``, ``"minerai_pierre_concasses"``, ``"charbon_menu"``,
       ``"sable"`` ou ``"copeaux_grain"``.

``BucketElevator`` et ``BucketElevatorDesign``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``bucket_load``, ``buckets_per_m``
     - charge d'un godet plein (kg) et nombre de godets au mètre.
   * - ``speed``, ``H``
     - vitesse de courroie (m/s) et entraxe des tambours (m).
   * - ``fill``
     - remplissage des godets, 0,75 par défaut.
   * - ``loading``, ``material``
     - ``"espaces_piochage"`` ou ``"jointifs_goulotte"`` ;
       ``"blocs_ou_non_coulant"`` ou ``"fines_coulantes"``.
   * - ``W_installed``
     - courroie : puissance installée (W).
   * - ``bucket_mass``, ``belt_mass_per_m``
     - courroie : masse d'un godet vide (kg) et masse linéique (kg/m).
   * - ``belt_width_mm``, ``bolt_diameter_mm``, ``bolts_per_row``
     - courroie : largeur et diamètre des boulons (mm), boulons par ligne.
   * - ``state``, ``drum``, ``takeup``
     - courroie : état des surfaces (``"sec_propre"``, ``"sec_poussiereux"``,
       ``"humide_propre"``, ``"humide_sale"``), tambour (``"nu_lisse"``,
       ``"nu_non_lisse"``, ``"garni_lisse"``, ``"garni_rainure"``) et tendeur
       (``"vis"`` ou ``"contrepoids"``).

Variante : augmenter le débit d'une vis existante
-------------------------------------------------

La vis de 305 mm de l'exemple tourne à 40 tr/min. Jusqu'où peut-on la charger ?

.. code-block:: python

   from ThermodynamicCycles.SolidsHandling import ScrewConveyor

   # variante : la vis de 305 mm existe déjà ; que devient-elle à 14 t/h ?
   vis = ScrewConveyor.Object()
   vis.rho_bulk, vis.D, vis.L, vis.H = 961.0, 0.3048, 30.0, 4.0
   vis.material_class, vis.F_material = "IIX", 0.7
   vis.motor_factor, vis.efficiency = 1.25, 0.93
   vis.speed_rpm = 40.0
   for debit in (10.0, 14.0, 16.0):
       vis.m_dot = debit / 3.6
       try:
           vis.calculate()
           print(f"{debit:.0f} t/h : charge {vis.load:.0%}, arbre {vis.W_shaft / 1000:.2f} kW, "
                 f"moteur {vis.W_motor / 1000:.2f} kW")
       except ValueError as e:
           print(f"{debit:.0f} t/h refusé :", e)

Sortie réelle :

.. code-block:: text

   10 t/h : charge 69%, arbre 1.74 kW, moteur 2.35 kW
   14 t/h : charge 97%, arbre 2.24 kW, moteur 3.01 kW
   16 t/h refusé : vis engorgée : 16.65 m3/h demandés, capacité 15.06 m3/h

Variante : vitesse d'air trop faible
------------------------------------

Baisser la vitesse d'air réduit la puissance, mais le solide finit par se déposer.
Avec ``d_particle``, la classe refuse une ligne sous la vitesse de saltation :

.. code-block:: python

   from ThermodynamicCycles.SolidsHandling import PneumaticConveying

   # variante : ligne pneumatique existante de 100 mm, contrôle de saltation pour des grains de 0,1 mm
   ligne = PneumaticConveying.Object()
   ligne.m_solid, ligne.D, ligne.L, ligne.dz, ligne.n_elbows = 10.0 / 3.6, 0.100, 30.0, 4.0, 2
   ligne.P2, ligne.rho_solid, ligne.efficiency = 1.6e5, 2000.0, 0.5
   ligne.d_particle = 100e-6
   for v in (20.0, 25.0, 30.0):
       ligne.V_free = v
       try:
           ligne.calculate()
           print(f"{v:.0f} m/s : saltation {ligne.V_saltation:.1f} m/s, ligne {ligne.u:.1f} m/s, "
                 f"{ligne.W_dot / 1000:.1f} kW")
       except ValueError as e:
           print(f"{v:.0f} m/s refusé :", e)

Sortie réelle :

.. code-block:: text

   20 m/s refusé : 12.7 m/s en entrée de ligne, saltation à 16.2 m/s
   25 m/s refusé : 15.8 m/s en entrée de ligne, saltation à 16.2 m/s
   30 m/s : saltation 16.2 m/s, ligne 19.0 m/s, 33.2 kW

La vitesse comparée est celle de l'entrée de ligne, où l'air est comprimé : 30 m/s à
l'aspiration n'en font plus que 19.

Variante : broyer plus fin
--------------------------

.. code-block:: python

   from ThermodynamicCycles.SolidsHandling import SizeReduction

   # variante : broyer le calcaire plus fin
   broyeur = SizeReduction.Object()
   broyeur.m_dot, broyeur.work_index, broyeur.d1_um = 15.0 / 3.6, 11.61, 15000.0
   for d2 in (850.0, 200.0, 75.0):
       broyeur.d2_um = d2
       broyeur.calculate()
       print(f"produit à {d2:.0f} µm : {broyeur.E_kWh_t:.1f} kWh/t, {broyeur.W_dot / 1000:.0f} kW")

Sortie réelle :

.. code-block:: text

   produit à 850 µm : 3.3 kWh/t, 50 kW
   produit à 200 µm : 8.0 kWh/t, 120 kW
   produit à 75 µm : 13.7 kWh/t, 206 kW

De 850 à 75 µm, l'énergie est multipliée par quatre. Ne broyez pas plus fin que ce
que le procédé demande.

Variante : bande de forte capacité
----------------------------------

.. code-block:: python

   from ThermodynamicCycles.SolidsHandling import BeltConveyorDesign

   # variante : 300 t/h de gravier, 150 m et 10 m de levée
   bande = BeltConveyorDesign.Object()
   bande.m_dot, bande.rho_bulk, bande.L, bande.H = 300.0 / 3.6, 1600.0, 150.0, 10.0
   bande.surcharge_angle, bande.material = 20.0, "gravier"
   bande.calculate()
   b = bande.belt
   print(f"{bande.width * 1000:.0f} mm à {bande.speed:.2f} m/s (maximum {bande.speed_max:.2f}), "
         f"{bande.W_dot / 1000:.1f} kW au tambour")
   print(f"à vide {b.W_empty / 1000:.1f}, translation {b.W_horizontal / 1000:.1f}, "
         f"levée {b.W_lift / 1000:.1f} kW")

   # La même bande, ralentie à 1 m/s
   b.speed = 1.0
   try:
       b.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   610 mm à 1.27 m/s (maximum 2.03), 15.9 kW au tambour
   à vide 2.8, translation 5.0, levée 8.1 kW
   refusé : bande débordée : 300.0 t/h demandés, capacité 235.5 t/h

Variante : couple trop élevé pour la vis
----------------------------------------

``ScrewConveyorDesign`` part de la vitesse minimale, donc du couple maximal. Si aucun
accouplement ne tient ce couple, elle accélère la vis juste assez, puis essaie le
diamètre suivant. Lisez ``speed_used_rpm`` :

.. code-block:: python

   from ThermodynamicCycles.SolidsHandling import ScrewConveyorDesign

   # variante : vis de 45 m, matière plus résistante (F = 2), 3 t/h
   vis = ScrewConveyorDesign.Object()
   vis.m_dot, vis.rho_bulk, vis.L = 3.0 / 3.6, 961.0, 45.0
   vis.material_class, vis.F_material = "IIX", 2.0
   vis.calculate()
   print(f"{vis.D * 1000:.0f} mm, débit assuré dès {vis.speed_min_rpm:.1f} tr/min, "
         f"vitesse retenue {vis.speed_used_rpm:.1f} tr/min")
   print(f"couple {vis.torque:.0f} N.m, puissance {vis.W_shaft / 1000:.2f} kW")
   vis.L = 900.0                            # beaucoup trop long pour une seule vis
   try:
       vis.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   229 mm, débit assuré dès 19.7 tr/min, vitesse retenue 22.8 tr/min
   couple 712 N.m, puissance 1.70 kW
   refusé : couple 7581 N.m : aucun accouplement de la table ne le tient, quels que soient le diamètre et la vitesse admis ; raccourcir la vis ou changer de convoyeur

Pièges
------

- **Tonne courte.** ``work_index`` est en kWh par tonne courte (907 kg), comme dans les
  tables ; ``E_kWh_t`` est en kWh par tonne métrique. Ne convertissez pas l'indice.
- **Énergie de broyage nue.** Ni broyage à sec, ni circuit ouvert, ni surbroyage, ni
  rendement du moteur : ajoutez-les.
- **Kick et Rittinger** ne valent que pour la matière et la plage de tailles de
  l'essai.
- **EMS est une donnée.** ``ExtruderEnergy`` ne calcule ni le débit de la vis, ni la
  pression de filière.
- **Phase dense non refusée.** Au-delà de 15 kg de solide par kg d'air, ``phase`` vaut
  ``"dense"`` et la méthode sort de son domaine. ``PneumaticConveyingDesign`` émet alors un
  avertissement, sans refuser.
- **Saltation non contrôlée par défaut.** Sans ``d_particle``, aucun contrôle n'est
  fait.
- **Puissance pneumatique majorée.** La source additionne la compression et les
  frottements, alors que la compression fournit déjà la pression perdue en ligne.
- **Vis dimensionnée sans marge.** À la vitesse calculée, elle est pleine. Imposez
  ``speed_rpm`` pour garder une réserve.
- **Vis en pente.** Au-delà de 8°, la capacité chute : 55 % à 20°, 30 % à 30°, nulle à
  45°. Au-delà de 45 m environ, la source conseille un autre convoyeur.
- **Bande existante : donnez la matière.** Avec ``material`` (``"sable"``, ``"gravier"``…),
  ``BeltConveyor`` refuse une vitesse supérieure au maximum conseillé. Sans elle, la
  vitesse n'est pas contrôlée. La pente ne l'est que si vous donnez la limite de la
  matière, ``slope_max_deg``.
- **Bande longue et peu chargée.** La largeur peut être fixée par la longueur et non par
  le débit : l'abaque de puissance s'arrête à 244 m pour 406 mm. ``BeltConveyorDesign``
  passe alors à la largeur suivante.
- **Dimensions en pouces.** Vis et bandes n'existent que dans les tailles des tables
  (152, 229, 305 mm… pour les vis), à 2 mm près.
- **Débit de l'élévateur.** C'est un résultat, pas une entrée : ajustez godets et
  vitesse pour l'atteindre.
- **Après un refus**, les résultats valent ``None`` : ceux du calcul précédent sont
  effacés.

Validation
----------

Test ``test/Reference/test_vb113_solids.py`` de la bibliothèque. Les unités sont celles
des ouvrages.

.. list-table::
   :header-rows: 1
   :widths: 52 24 24

   * - Grandeur
     - Calculé
     - Publié
   * - Couper 2010, ex. 12.1 p. 365 : clinker, 1 500 → 75 µm
     - 12,09
     - 12,1 kWh/tonne courte
   * - Coulson et Richardson vol. 2, 2002, ex. 2.1 p. 101-102 : Rittinger
     - 4,33
     - 4,33 kJ/kg
   * - Même exemple : Kick
     - 8,87
     - 8,88 kJ/kg
   * - Vergnes et Puissant 2002, AM 3 650 p. 11 : échauffement du fondu, terme de paroi
       imposé
     - 21,0
     - 21 K
   * - Couper, ex. 5.2 p. 69 : perte de charge, lignes de 3, 4, 5 et 6 in
     - 10,18 ; 6,13 ; 4,05 ; 2,91
     - 10,2 ; 6,1 ; 4,1 ; 2,9 psi
   * - Même exemple : puissance par tonne courte/h
     - 3,58 ; 5,28 ; 7,60 ; 10,42
     - 3,58 ; 5,29 ; 7,60 ; 10,44 HP
   * - Couper, ex. 5.3 p. 72 : vitesse minimale, vis de 12 in
     - 37,6
     - 37,6 tr/min
   * - Même exemple, à 40 tr/min : puissance à l'arbre et au moteur
     - 2,97 ; 3,99
     - 2,97 ; 3,99 HP
   * - Même exemple : couple
     - 4 676
     - 4 678 in·lb
   * - Saudemont 2002, AG 7 511 p. 14 : capacité, vis de 250 mm
     - 12,76
     - 12,75 m³/h
   * - Même source : puissance, 7 t/h sur 20 m
     - 1,036
     - 1,036 ch
   * - Couper, ex. 5.4 p. 76, rejoué à 100 lb/ft³ : largeur et vitesse de bande
     - 24 in ; 303
     - 24 in ; 303 ft/min
   * - Même exemple : puissance
     - 69,0
     - 69,0 HP
   * - Saudemont, tableau 2 p. 15 : puissance absorbée, élévateur
     - 14,84
     - 14,8 kW
   * - Même tableau : effort en marche et au démarrage
     - 9 577 ; 16 113
     - 9 548 ; 16 112 N
   * - Même tableau : tension de service
     - 48,9
     - 48,8 N/mm

Erreurs relevées dans les sources
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Towler et Sinnott 2022, ex. 18.5 p. 811** (calcaire, 15 → 0,85 mm) : le livre
  imprime 30,3 × 10³ kWh par tonne courte et 33,3 MWh/t, soit 10 000 fois trop. Le
  facteur 100 de son éq. 18.33, avec des tailles en mètres, devrait être 0,01. La
  bibliothèque donne 3,03 kWh par tonne courte et 3,34 kWh/t.
- **Couper 2010, ex. 5.4 p. 76** : la vitesse de 303 ft/min oublie la masse volumique
  (60 lb/ft³, contre 100 pour la table). La bande de 24 in devrait tourner à
  505 ft/min, pour 350 admis. Avec les 60 lb/ft³ de l'énoncé, la bibliothèque retient
  30 in à 310 ft/min.
- **Saudemont 2002, tableau 2 p. 15** : trois tensions sont mal imprimées. « 78 367 » et
  « 87 915 » N comptent 60 000 N de trop, « 62 986 » en compte 40 000 de trop. La
  tension maximale est 27 915 N, seule valeur compatible avec les 48,8 N/mm publiés. Le
  texte p. 14 donne aussi « 12,5 t/h » pour 125 t/h.

Ce qui n'est pas validé
~~~~~~~~~~~~~~~~~~~~~~~

- **Vitesse de saltation** (corrélation de Rizk, bibliothèque ``fluids``) : comparée à
  aucun exemple publié. Avec des grains de 0,01 à 0,1 mm, elle refuserait les lignes de
  3 à 5 in de l'exemple 5.2, que Couper accepte sans faire ce contrôle.
- **Terme de paroi de l'extrudeuse** (``S``, ``h``, ``T_mean``) : la source publie
  −109 K sans donner la surface ni la température moyenne. Le test impose donc
  ``Q_barrel``.
- **Choix du diamètre pneumatique** : Couper retient 4 in sans critère calculé. La
  bibliothèque retient 3 in, ou 4 in si la perte admise est de 8 psi.
- **Bande de 30 in** de l'exemple 5.4 corrigé : aucune valeur publiée.

Dans PyqtSimulator
------------------

Dix nœuds reprennent ces classes, préremplis avec les cas publiés :

- « Broyeur (énergie de fragmentation) » et « Extrudeuse (bilan d'énergie) » ;
- « Transport pneumatique (ligne existante) » et « Transport pneumatique (choix du
  diamètre) » ;
- « Convoyeur à vis (existant) » et « Convoyeur à vis (dimensionnement) » ;
- « Convoyeur à bande (existant) » et « Convoyeur à bande (dimensionnement) » ;
- « Élévateur à godets (existant) » et « Élévateur à godets (tension de bande) ».

Pour un exemple prêt à calculer, ouvrez *File > Exemples > Composants et utilités >
Manutention des solides (Couper 2010)* : broyage, transport pneumatique, vis et bande.

Voir aussi
----------

- :doc:`separation` — bilans matière des opérations de séparation ;
- :doc:`centrale_air_comprime` — production d'air comprimé ;
- :doc:`chaudiere_biomasse` — chaudière à combustible solide ;
- :doc:`../005-aeraulic/ventilateur` — ventilateurs.
