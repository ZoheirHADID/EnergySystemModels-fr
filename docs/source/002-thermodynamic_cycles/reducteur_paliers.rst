.. _reducteur_paliers:

Réducteur, paliers et roulements
================================

À quoi ça sert
--------------

Le paquet ``ThermodynamicCycles.MechanicalDrive`` calcule les pertes entre un moteur et la machine qu'il entraîne :

.. list-table::
   :header-rows: 1
   :widths: 46 26 28

   * - Question
     - Module
     - Résultat principal
   * - Combien perd un réducteur ou un multiplicateur ? Quel débit d'huile le refroidit ?
     - ``SpeedGear``
     - ``eta``, ``oil_flow``
   * - Combien perd un palier lisse ? À quelle température sort son huile ?
     - ``JournalBearing``
     - ``power_loss``, ``T_oil_out``
   * - Combien perd un roulement ?
     - ``rolling_bearing``
     - deux fonctions : moment, puis puissance

Exemple : un réducteur à deux trains
------------------------------------

La machine demande 500 kW à 150 tr/min ; le moteur tourne à 1 500 tr/min :

.. code-block:: python

   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
   from ThermodynamicCycles.MechanicalDrive import SpeedGear

   def huile(port, fluide, T_C, P):
       port.fluid, port.P = fluide, P
       port.h = ThermoPropsSI("H", "P", P, "T", T_C + 273.15, fluide)

   r = SpeedGear.Object()
   r.P_kW = 500.0                 # puissance demandée par la machine, côté sortie
   r.speed_in_rpm = 1500.0
   r.ratio = 10.0                 # vitesse d'entrée / vitesse de sortie
   r.eta_mesh, r.stages = 0.985, 2
   r.P_bearings_kW = 3.0          # paliers, joints, barbotage
   huile(r.Inlet, "Oil_ISO_VG46", 45.0, 3e5)      # débit laissé vide : il est calculé pour dT_oil
   r.calculate()
   print(r.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                                          SpeedGear
   Puissance d'entrée (kW)               518.344379
   Puissance de sortie (kW)                   500.0
   Rendement                                0.96461
   Pertes totales (kW)                    18.344379
   Chaleur à évacuer par l'huile (kW)     18.344379
   Vitesse de sortie (tr/min)                 150.0
   Couple de sortie (N.m)              31830.988618
   Débit d'huile (kg/s)                    0.614815
   Bain d'huile (°C)                           None

* **Rendement** : 96,5 %. Chaque train rend 98,5 % ; deux trains donnent 0,985², puis les paliers retirent 3 kW.
* **Puissance d'entrée** : 518 kW. C'est la puissance à demander au moteur.
* **Débit d'huile** : 0,61 kg/s pour 15 K d'échauffement. Si vous donnez ``Inlet.F``, c'est la température de sortie qui est
  calculée.

Une roue et vis
---------------

Pour une roue et vis, le rendement n'est pas une donnée : il est calculé par l'inclinaison du filet et la vitesse.

.. code-block:: python

   def vis(**reglages):
       v = SpeedGear.Object()
       v.kind, v.P_kW, v.speed_in_rpm, v.ratio = "roue et vis", 3.4, 1800.0, 24.0
       v.d_worm, v.lead_angle, v.pressure_angle = 0.0762, 4.764, 14.5
       v.A_case, v.T_ambient, v.fan = 0.387, 294.0, "oui"
       for nom, valeur in reglages.items():
           setattr(v, nom, valeur)
       v.calculate()
       return v

   for nom, reglages in (("vis à 1 800 tr/min", {}), ("sans ventilateur", dict(fan="non")),
                         ("filet incliné à 12°", dict(lead_angle=12.0)), ("900 tr/min", dict(speed_in_rpm=900.0))):
       v = vis(**reglages)
       print(f"{nom:20s} rendement {100*v.eta:4.1f} %   pertes {v.losses_kW:.2f} kW   bain d'huile {v.T_sump-273.15:3.0f} °C")

Sortie réelle :

.. code-block:: text

   vis à 1 800 tr/min   rendement 81.8 %   pertes 0.76 kW   bain d'huile  74 °C
   sans ventilateur     rendement 81.8 %   pertes 0.76 kW   bain d'huile  97 °C
   filet incliné à 12°  rendement 91.8 %   pertes 0.31 kW   bain d'huile  42 °C
   900 tr/min           rendement 76.6 %   pertes 1.04 kW   bain d'huile 140 °C

* **Inclinaison du filet** : le premier réglage à regarder. De 4,8° à 12°, les pertes sont divisées par 2,4.
* **Bain d'huile** : sans ventilateur, il passe de 74 à 97 °C. À 900 tr/min et même puissance, il atteindrait 140 °C : ce
  réducteur demande un carter plus grand ou une circulation d'huile.

Un palier lisse
---------------

.. code-block:: python

   from ThermodynamicCycles.MechanicalDrive import JournalBearing

   def palier(**reglages):
       p = JournalBearing.Object()
       p.load, p.speed_rpm = 11000.0, 1500.0                  # N, tr/min
       p.D, p.L, p.C = 0.102, 0.0765, 63.75e-6                # diamètre, longueur, jeu RADIAL (m)
       p.groove_length, p.groove_width = 0.067, 4.76e-3       # rainure à l'opposé de la charge (m)
       huile(p.Inlet, "Oil_ISO_VG32", 36.8, 101325 + 0.276e6)
       for nom, valeur in reglages.items():
           setattr(p, nom, valeur)
       p.calculate()
       return p

   print(palier().df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                               JournalBearing
   Puissance perdue (W)             558.15733
   Débit d'huile (L/min)             1.426017
   Échauffement de l'huile (K)      14.063335
   Huile en sortie (°C)             50.863335
   Excentricité relative             0.565583
   Film minimal (µm)                27.694082
   Pression maximale (MPa)           3.742542
   Couple de frottement (N.m)         3.55334

La perte chauffe l'huile, l'huile chaude est moins visqueuse, et la perte baisse : le modèle résout cet équilibre. Le
**film minimal** se compare à la rugosité de l'arbre et du coussinet.

Variante : jeu, vitesse et charge
---------------------------------

.. code-block:: python

   # variante : jeu, vitesse et charge
   print("cas                    perte     huile          film minimal   excentricité")
   for nom, reglages in (("référence", {}), ("jeu de 100 µm", dict(C=100e-6)), ("3 000 tr/min", dict(speed_rpm=3000.0)),
                         ("charge de 5 500 N", dict(load=5500.0)), ("charge de 22 000 N", dict(load=22000.0))):
       p = palier(**reglages)
       print(f"{nom:20s} {p.power_loss:5.0f} W   {6e4*p.oil_volume_flow:4.2f} L/min à {p.T_oil_out-273.15:2.0f} °C   "
             f"{1e6*p.h_min:5.1f} µm       {p.eccentricity:.2f}")

Sortie réelle :

.. code-block:: text

   cas                    perte     huile          film minimal   excentricité
   référence              558 W   1.43 L/min à 51 °C    27.7 µm       0.57
   jeu de 100 µm          569 W   3.34 L/min à 43 °C    30.9 µm       0.69
   3 000 tr/min          1510 W   2.34 L/min à 60 °C    33.6 µm       0.47
   charge de 5 500 N      462 W   1.04 L/min à 53 °C    37.4 µm       0.41
   charge de 22 000 N     684 W   1.80 L/min à 50 °C    18.7 µm       0.71

* **Jeu** : à 100 µm, le débit d'huile fait plus que doubler et l'huile sort plus froide, pour la même perte.
* **Vitesse** : doubler la vitesse multiplie la perte par 2,7.
* **Charge** : doubler la charge n'ajoute que 23 % de pertes, mais amincit le film d'un tiers.

Un roulement
------------

.. code-block:: python

   from ThermodynamicCycles.MechanicalDrive import rolling_bearing

   M, charge, lubrifiant, joints = rolling_bearing.friction_moment(
       "rigide à billes", load_N=2000.0, bore_mm=50.0, outer_mm=110.0, speed_rpm=1500.0, nu_cSt=20.0, f_L=2.0)
   print(f"moment {M:.0f} N.mm (charge {charge:.0f}, lubrifiant {lubrifiant:.0f}) : "
         f"{rolling_bearing.power_loss(M, 1500.0):.0f} W par roulement")

Sortie réelle :

.. code-block:: text

   moment 174 N.mm (charge 75, lubrifiant 99) : 27 W par roulement

``f_L`` dépend du roulement et de la lubrification (Khonsari et Booser 2008, table 15.2 p. 464). Sans ``f_L``, seul le frottement
dû à la charge est compté. Avec joints frottants, ajoutez ``seal=(f1, f2)`` (table 15.3 p. 465).

La puissance de tous les roulements s'ajoute dans ``P_bearings_kW`` du réducteur, en kW.

Paramètres à personnaliser
--------------------------

``SpeedGear.Object`` :

.. list-table::
   :header-rows: 1
   :widths: 28 20 52

   * - Attribut
     - Défaut
     - Rôle
   * - ``kind``
     - ``'engrenages parallèles'``
     - ``'engrenages parallèles'`` ou ``'roue et vis'``
   * - ``P_kW``, ``known_side``
     - à saisir ; ``'sortie'``
     - Puissance connue, côté ``'sortie'`` ou ``'entree'``
   * - ``speed_in_rpm``, ``ratio``
     - à saisir
     - Vitesse d'entrée (tr/min) ; vitesse d'entrée / vitesse de sortie. Moins de 1 : multiplicateur.
   * - ``eta_mesh``, ``stages``
     - ``0.99`` ; ``1``
     - Rendement d'un engrènement et nombre de trains. Denture rectifiée de précision : 0,99 ; denture commerciale : 0,98 à 0,99
       (Henriot, BM 5 624 p. 16)
   * - ``d_worm``, ``lead_angle``, ``pressure_angle``
     - à saisir ; ``20``
     - Vis : diamètre primitif (m), inclinaison du filet et angle de pression (degrés)
   * - ``P_bearings_kW``
     - ``0``
     - Pertes des paliers, des joints et du barbotage
   * - ``P_case_kW``
     - ``0``
     - Chaleur cédée par le carter, retirée de la chaleur à l'huile
   * - ``A_case``, ``fan``, ``T_ambient``
     - ``None`` ; ``'non'`` ; ``293.15``
     - Roue et vis sans circulation d'huile : surface du carter (m²), ventilateur, ambiance (K). Donnent ``T_sump``.
   * - ``Inlet``, ``dT_oil``
     - vide ; ``15``
     - Huile de circulation, facultative ; échauffement visé (K) si le débit n'est pas donné

``JournalBearing.Object`` :

.. list-table::
   :header-rows: 1
   :widths: 28 20 52

   * - Attribut
     - Défaut
     - Rôle
   * - ``load``, ``speed_rpm``
     - à saisir
     - Charge radiale (N) et vitesse (tr/min)
   * - ``D``, ``L``, ``C``
     - à saisir
     - Diamètre, longueur et jeu **radial** (m)
   * - ``feed``
     - ``'rainure opposée à la charge'``
     - Ou ``'trou opposé à la charge'``, ``'rainure au film maximal'``, ``'deux rainures à 90°'``
   * - ``groove_length``, ``groove_width``
     - à saisir
     - Longueur et largeur de la rainure (m). Pour un trou, ``groove_length`` est son diamètre.
   * - ``Inlet``
     - à saisir
     - Huile : fluide, pression d'alimentation, enthalpie. Le débit est un résultat.
   * - ``P_drain``
     - ``101325``
     - Pression à la sortie de l'huile (Pa)
   * - ``mu_inlet``, ``beta``
     - ``None``
     - Viscosité mesurée à l'entrée (Pa.s) et sa baisse par kelvin, à donner ensemble. Vides : viscosité du fluide.

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("roue menante, filet à 1°", lambda: vis(ratio=1/24, speed_in_rpm=75.0, lead_angle=1.0)),
       ("filet à 20°", lambda: vis(lead_angle=20.0)),
       ("palier à 500 kN", lambda: palier(load=5e5)),
       ("palier à 50 N", lambda: palier(load=50.0)),
       ("huile sans pression", lambda: palier(P_drain=5e5)),
       ("palier trop long", lambda: palier(L=0.3)),
   ]
   for nom, essai in essais:
       try:
           essai()
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   roue menante, filet à 1° : roue menante autobloquante : f = 0.0178, inclinaison 1° ; la vis ne peut pas être entraînée
   filet à 20° : inclinaison de 20° pour un angle de pression de 14.5° : au-delà de la table 15-9 (maximum 16°)
   palier à 500 kN : palier surchargé : S = 0.00793 sous 0.0094, excentricité au-dessus de 0,95
   palier à 50 N : Oil_ISO_VG32 : 151.80 degC hors du domaine [-10 ; 150] degC
   huile sans pression : huile à 3.77 bar, sans surpression sur la sortie (5 bar) : palier non alimenté
   palier trop long : L/D = 2.94 : la table 8.6 couvre 0,125 à 2

Après un refus, les résultats sont vides.

Pièges
------

* **Jeu radial, pas diamétral.** Un plan donne souvent le jeu au diamètre : divisez-le par deux.
* **``eta_mesh`` ne dépend pas de la charge.** À faible charge, un réducteur réel rend moins : ajoutez ses pertes à vide dans
  ``P_bearings_kW``.
* **Roue menante** : avec un filet peu incliné, la roue ne peut pas entraîner la vis. Le modèle refuse ce cas.
* **Palier très peu chargé** : le message peut parler de la température de l'huile (« hors du domaine ») au lieu du manque de
  charge. Vérifiez d'abord ``load``.
* **Palier : toute la chaleur part avec l'huile.** La température de sortie est donc un peu haute (tableau ci-dessous).
* **Pas de critère de vibration.** Un palier rapide et peu chargé peut devenir instable ; le modèle ne le dit pas.

Dans PyqtSimulator
------------------

Deux nœuds : **« Réducteur ou multiplicateur »** (op 794) et **« Palier lisse hydrodynamique »** (op 795). Les roulements n'ont
pas de nœud. L'huile est facultative pour le réducteur, obligatoire pour le palier.

La scène :doc:`../interface/scenes/alternateur_et_reducteur_pertes_bernot_2003_shigley_2024` contient la roue et vis de Shigley.

.. admonition:: Validation : Shigley 2024, Khonsari et Booser 2008
   :class: validation

   Valeurs reprises du test ``test/Reference/test_vb127_mechanical_drive.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 52 18 18 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Roue et vis, rendement (Shigley 2024, ex. 15-3 p. 837 à 839)
        - 0,818
        - 0,818
        - 0
      * - Même cas, bain d'huile
        - 166 °F
        - 165,3 °F
        - −0,7 °F
      * - Roulement 306, 3 600 tr/min, 712 N (Khonsari et Booser 2008, ex. 15.1 p. 463)
        - 6,03 W
        - 6,04 W
        - +0,2 %
      * - Roulement 7220, 10 000 tr/min (ex. 15.2 p. 464)
        - 5 447 N.mm
        - 5 447 N.mm
        - 0

   .. list-table:: Palier de 102 mm, 11 000 N, 1 500 tr/min (Khonsari et Booser 2008, ex. 8.4 p. 237 à 242)
      :header-rows: 1
      :widths: 34 22 22 22

      * - Grandeur
        - Modèle
        - Calcul publié
        - Mesuré (Dowson 1966)
      * - Puissance perdue
        - 544 W
        - 538 W
        - —
      * - Débit d'huile
        - 24,2 cm³/s
        - 24,2 cm³/s
        - 26,2 cm³/s
      * - Huile en sortie
        - 50,2 °C
        - 50 °C
        - 47 °C
      * - Couple de frottement
        - 3,46 N.m
        - 3,42 N.m
        - 3,39 N.m
      * - Pression maximale
        - 3,77 MPa
        - 3,60 MPa
        - 3,5 MPa

   L'exemple publié impose la viscosité (``mu_inlet`` = 0,03 Pa.s, ``beta`` = 0,0414 par K) ; l'exemple de cette page prend celle de
   ``Oil_ISO_VG32``, d'où 558 W au lieu de 544.

   **Non validé** : le débit d'huile d'un réducteur à engrenages parallèles, faute de cas publié.

Voir aussi
----------

* :doc:`../012-electrical/moteur_variateur` : le moteur et son variateur ;
* :doc:`../012-electrical/alternateur` : l'alternateur au bout de la ligne d'arbres ;
* :doc:`pertes_cycle` : pertes mécaniques d'un groupe turbine.
