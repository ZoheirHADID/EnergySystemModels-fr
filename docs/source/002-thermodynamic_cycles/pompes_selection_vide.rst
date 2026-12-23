Adapter une pompe, circulateur, pompe volumétrique et vide
==========================================================

À quoi ça sert
--------------

Six classes de ``ThermodynamicCycles.Pump`` répondent aux questions que la pompe
centrifuge simple ne traite pas. Partez de votre question :

.. list-table::
   :header-rows: 1
   :widths: 62 38

   * - Votre question
     - Classe
   * - Ma pompe centrifuge est trop forte : quelle vitesse, ou quel diamètre de roue ?
     - ``PumpSelectionDesign``
   * - Que consomme un circulateur à pression constante ou proportionnelle ?
     - ``ControlledCirculator``
   * - Quel débit et quelle puissance pour une pompe à engrenages, à lobes ou à piston ?
     - ``VolumetricPump``
   * - Quel débit ma pompe à vide doit-elle aspirer ?
     - ``VacuumSuctionLoad``
   * - Ma pompe à anneau liquide suffit-elle, et que consomme-t-elle ?
     - ``LiquidRingVacuumPump``
   * - En combien de temps vider une enceinte ?
     - ``VacuumVesselPumpDown``

Pour le reste, voyez les pages existantes :

- pompe centrifuge, courbe constructeur et NPSH : :doc:`pompe` ;
- pompe dans un réseau, pompes en parallèle : :doc:`../004-hydraulic/pompe_reseau` ;
- rendement du moteur et du variateur : :doc:`../012-electrical/moteur_variateur`.

Débits en m³/h, hauteurs (HMT) en m, vitesses en tr/min, puissances en W **à l'arbre**.
Les pressions sont **absolues** : en Pa pour le vide, en bar pour ``VolumetricPump``.
Les débits massiques de ``VacuumSuctionLoad`` sont en kg/s. Exemples exécutés avec la
version 202612230430 de la bibliothèque.

Exemple : une pompe centrifuge trop forte
-----------------------------------------

Le réseau demande 80 m³/h sous 24 m, dont 5 m indépendants du débit. La pompe tourne à
1 450 tr/min avec une roue de 260 mm. Faut-il la ralentir ou rogner sa roue ? La courbe
est une donnée de l'exemple.

.. code-block:: python

   from ThermodynamicCycles.Pump import PumpSelectionDesign

   p = PumpSelectionDesign.Object()
   p.X_F   = [0, 20, 40, 60, 80, 100, 120]               # m3/h
   p.Y_hmt = [40, 39.6, 38.4, 36.4, 33.6, 30, 25.6]      # m
   p.Y_eta = [0, 0.42, 0.63, 0.74, 0.79, 0.78, 0.70]
   p.N_ref, p.D_ref = 1450.0, 0.260                      # tr/min, m
   p.Q_req, p.H_req = 80.0, 24.0                         # besoin du réseau
   p.H_static, p.rho = 5.0, 998.0
   p.calculate()
   print(f"sans réglage : {p.Q_op:.1f} m3/h sous {p.H_op:.1f} m")
   print(f"homologue    : {p.Q_eq:.1f} m3/h, {p.H_eq:.1f} m, rendement {p.eta:.3f}")
   print(f"vitesse      : {p.N_new:.0f} tr/min, {p.W_shaft / 1000:.2f} kW à l'arbre")
   print(f"vanne        : {p.W_throttled / 1000:.2f} kW à l'arbre")

   p.mode = "rognage"                                    # correction de Stepanoff par défaut
   p.calculate()
   print(f"rognage      : roue de {p.D_new * 1000:.0f} mm, soit {p.trim:.1%} ({p.trim_status})")

Sortie réelle :

.. code-block:: text

   sans réglage : 93.9 m3/h sous 31.2 m
   homologue    : 91.8 m3/h, 31.6 m, rendement 0.786
   vitesse      : 1264 tr/min, 6.64 kW à l'arbre
   vanne        : 9.25 kW à l'arbre
   rognage      : roue de 230 mm, soit 11.4% (important)

Sans réglage, la pompe débite 94 m³/h au lieu de 80. À 1 264 tr/min, elle demande 28 %
de puissance en moins qu'avec une vanne qui freine le débit. Le rognage donne le même
service sans variateur, mais il est définitif.

Le **point homologue** est le point de la courbe fournie qui devient le point demandé
quand la vitesse change. C'est lui qui fixe le réglage : 80 / 91,8 × 1 450 = 1 264 tr/min.

Variante : quelle correction pour le rognage
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les lois de similitude enlèvent trop de métal. Suite du bloc précédent :

.. code-block:: python

   # variante : même besoin, trois corrections du rognage
   for correction, k in (("aucune", None), ("stepanoff", None), ("rutschi", 0.6)):
       p.correction, p.k_rutschi = correction, k
       p.calculate()
       print(f"{correction:10s}: roue de {p.D_new * 1000:.0f} mm, rognage {p.trim:.1%}")

Sortie réelle :

.. code-block:: text

   aucune    : roue de 227 mm, rognage 12.8%
   stepanoff : roue de 230 mm, rognage 11.4%
   rutschi   : roue de 240 mm, rognage 7.7%

Gardez ``"stepanoff"`` pour une roue radiale. ``"rutschi"`` demande un coefficient lu
sur la figure 15 de Karassik ; 0,6 y vaut pour une vitesse spécifique de 1 953 (unités
américaines). Faites rogner en deux passes au moins, avec un essai après chacune.

Exemple : un circulateur régulé
-------------------------------

Un circuit de chauffage demande 6 m³/h sous 6 m au nominal. Que gagne-t-on à mi-débit
selon le mode de régulation ?

.. code-block:: python

   from ThermodynamicCycles.Pump import ControlledCirculator
   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Connect import Fluid_connect

   def circulateur(debit_m3h, **reglages):
       source = Source.Object()
       source.fluid, source.Ti_degC, source.Pi_bar = "water", 60, 2.0
       source.F = debit_m3h / 3600 * 983.2               # kg/s
       source.calculate()
       c = ControlledCirculator.Object()
       Fluid_connect(c.Inlet, source.Outlet)
       c.X_F   = [0, 2, 4, 6, 8]                         # m3/h, à vitesse maximale
       c.Y_hmt = [10, 9.6, 8.6, 7.0, 4.8]                # m
       c.Y_eta = [0, 0.35, 0.50, 0.55, 0.45]
       c.N_ref = 2900.0
       c.Q_set, c.H_set, c.H_zero = 6.0, 6.0, 3.0
       for nom, valeur in reglages.items():
           setattr(c, nom, valeur)
       c.calculate()
       return c

   for mode in ("pression_constante", "pression_proportionnelle", "quadratique"):
       for q in (6.0, 3.0):
           c = circulateur(q, mode=mode)
           print(f"{mode:25s} {q:.0f} m3/h : {c.hmt:.2f} m, {c.N_rpm:.0f} tr/min, {c.W_pump:.0f} W")

Sortie réelle :

.. code-block:: text

   pression_constante        6 m3/h : 6.00 m, 2748 tr/min, 176 W
   pression_constante        3 m3/h : 6.00 m, 2392 tr/min, 100 W
   pression_proportionnelle  6 m3/h : 6.00 m, 2748 tr/min, 176 W
   pression_proportionnelle  3 m3/h : 4.50 m, 2108 tr/min, 72 W
   quadratique               6 m3/h : 6.00 m, 2748 tr/min, 176 W
   quadratique               3 m3/h : 3.75 m, 1950 tr/min, 58 W

Au nominal, les trois modes se valent. À mi-débit, la pression proportionnelle demande
28 % de moins que la pression constante, et la consigne quadratique 42 % de moins.
Vérifiez que le circuit le plus éloigné garde assez de pression à faible débit : la
classe ne le contrôle pas.

Variante : laisser le circuit fixer le débit
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Donnez ``R_sys``, la résistance du circuit en m/(m³/h)², égale à HMT / débit². Suite du
bloc précédent :

.. code-block:: python

   # variante : le débit n'est plus imposé, il résulte du circuit H = R_sys Q2
   for nom, R in (("vannes ouvertes", 0.10), ("nominal", 6.0 / 6.0**2), ("vannes refermées", 0.60)):
       c = circulateur(1.0, mode="pression_proportionnelle", R_sys=R, N_min=2100.0)
       print(f"{nom:16s}: {c.F_m3h:.2f} m3/h, {c.hmt:.2f} m, {c.N_rpm:.0f} tr/min, {c.regime}")

Sortie réelle :

.. code-block:: text

   vannes ouvertes : 7.42 m3/h, 5.50 m, 2900 tr/min, vitesse_maximale
   nominal         : 6.00 m3/h, 6.00 m, 2748 tr/min, regulation
   vannes refermées: 2.76 m3/h, 4.57 m, 2100 tr/min, vitesse_minimale

Lisez toujours ``regime``. En ``vitesse_maximale``, la pompe ne tient plus la consigne.
En ``vitesse_minimale``, elle donne plus de hauteur que demandé.

Exemple : une pompe à engrenages
--------------------------------

La cylindrée et la vitesse fixent le débit ; le réseau impose la pression. Le glissement
(fuite interne) et la puissance visqueuse viennent du constructeur. Ce sont ici des
données de l'exemple.

.. code-block:: python

   from ThermodynamicCycles.Pump import VolumetricPump
   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Connect import Fluid_connect

   def doseuse(N_rpm, P_bar):
       source = Source.Object()
       source.fluid, source.Ti_degC, source.Pi_bar, source.F = "water", 20, 1.0, 1.0
       source.calculate()
       p = VolumetricPump.Object()
       Fluid_connect(p.Inlet, source.Outlet)
       p.V_rev = VolumetricPump.gear_displacement(0.0762, 0.0508, 0.1016)   # m3/tr
       p.N_rpm, p.Pdischarge_bar = N_rpm, P_bar
       p.slip_m3h, p.dp_ref_bar = 0.8, 5.0       # glissement lu à 5 bar d'écart
       p.P_visc = 300.0                          # W, constructeur
       p.calculate()
       return p

   for N, P in ((1000, 6.0), (500, 6.0), (500, 11.0)):
       p = doseuse(N, P)
       print(f"{N} tr/min, {P:.0f} bar : {p.Q_m3h:.2f} m3/h, eta_vol {p.eta_vol:.3f}, "
             f"eta {p.eta:.3f}, {p.W_pump / 1000:.2f} kW, {p.torque:.1f} N.m")

Sortie réelle :

.. code-block:: text

   1000 tr/min, 6 bar : 14.64 m3/h, eta_vol 0.948, eta 0.832, 2.45 kW, 23.3 N.m
   500 tr/min, 6 bar : 6.92 m3/h, eta_vol 0.896, eta 0.700, 1.37 kW, 26.2 N.m
   500 tr/min, 11 bar : 6.12 m3/h, eta_vol 0.793, eta 0.696, 2.45 kW, 46.7 N.m

- **Vitesse divisée par deux** : le débit baisse de 53 %, car le glissement ne change pas.
- **Écart de pression doublé** : le débit ne baisse que de 12 %, mais le couple
  augmente de 78 %.

``P_visc`` est ici la même aux deux vitesses. En réalité elle varie : demandez une valeur
par vitesse au constructeur.

La cylindrée se calcule aussi pour une pompe à piston ou à plongeur :
``VolumetricPump.piston_displacement(alésage, course, n_cylinders)``, en mètres. Ajoutez
``rod_diameter`` pour un double effet.

Exemple : une installation de vide
----------------------------------

Aspirer 12 kg/h d'air saturé en vapeur d'eau, à 100 mbar et 35 °C, puis vérifier la
pompe et le temps de mise sous vide. La courbe de la pompe est une donnée de l'exemple.

.. code-block:: python

   from ThermodynamicCycles.Pump import (
       LiquidRingVacuumPump, VacuumSuctionLoad, VacuumVesselPumpDown)

   # 1. Débit à aspirer : 12 kg/h d'air saturé en vapeur d'eau, 100 mbar absolus, 35 °C
   charge = VacuumSuctionLoad.Object()
   charge.m_dot, charge.M = [12 / 3600], [29.0]          # kg/s, kg/kmol
   charge.P_suction, charge.T_suction = 1e4, 35.0        # Pa absolus, °C
   charge.saturation = "sature"
   charge.calculate()
   print(f"à aspirer : {charge.V_dot_m3h:.0f} m3/h, dont {charge.m_vapor * 3600:.1f} kg/h de vapeur")

   # 2. La pompe suffit-elle ?
   pompe = LiquidRingVacuumPump.Object()
   pompe.X_P = [5000, 10000, 20000, 40000]               # Pa absolus
   pompe.Y_S = [180, 250, 290, 310]                      # m3/h, catalogue
   pompe.eta_input = 0.30
   pompe.P_suction = charge.P_suction
   pompe.f1, pompe.f2 = 1.10, 1.27                       # lus sur les figures 1-34 et 1-35
   pompe.V_required_m3h = charge.V_dot_m3h
   pompe.calculate()
   print(f"pompe     : {pompe.S_actual:.0f} m3/h, marge {pompe.margin:.2f}, {pompe.W_shaft / 1000:.2f} kW à l'arbre")

   # 3. Temps pour vider une cuve de 5 m3 jusqu'à 100 mbar
   cuve = VacuumVesselPumpDown.Object()
   cuve.V, cuve.P_start, cuve.P_end = 5.0, 101325.0, 1e4
   cuve.X_P, cuve.Y_S = [5000, 10000, 20000, 40000], [180, 250, 290, 310]
   cuve.calculate()
   print(f"vidage    : {cuve.t / 60:.1f} min")

Sortie réelle :

.. code-block:: text

   à aspirer : 243 m3/h, dont 9.6 kg/h de vapeur
   pompe     : 289 m3/h, marge 1.19, 5.36 kW à l'arbre
   vidage    : 2.4 min

Les 12 kg/h d'air entraînent 9,6 kg/h de vapeur. Dimensionner sur l'air sec seul
sous-estimerait donc le débit.

Variantes : condenseur en amont, fuite
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from ThermodynamicCycles.Pump import VacuumSuctionLoad, VacuumVesselPumpDown

   # variante : condenseur à 30 °C avant la pompe
   for T in (35.0, 30.0):
       charge = VacuumSuctionLoad.Object()
       charge.m_dot, charge.M = [12 / 3600], [29.0]
       charge.P_suction, charge.T_suction, charge.saturation = 1e4, T, "sature"
       charge.calculate()
       print(f"{T:.0f} °C : {charge.V_dot_m3h:.0f} m3/h, vapeur {charge.m_vapor * 3600:.1f} kg/h")

   # variante : cuve de 2 m3, 60 m3/h, pression limite 3 Pa, avec ou sans fuite
   for fuite in (0.0, 0.05):
       cuve = VacuumVesselPumpDown.Object()
       cuve.V, cuve.P_start, cuve.P_end = 2.0, 1e5, 10.0
       cuve.X_P, cuve.Y_S, cuve.P_ultimate = [0], [60], 3.0
       cuve.q_leak = fuite
       cuve.calculate()
       print(f"fuite {fuite} Pa.m3/s : {cuve.t / 60:.1f} min, plancher {cuve.P_floor:.1f} Pa")

Sortie réelle :

.. code-block:: text

   35 °C : 243 m3/h, vapeur 9.6 kg/h
   30 °C : 181 m3/h, vapeur 5.5 kg/h
   fuite 0.0 Pa.m3/s : 19.1 min, plancher 3.0 Pa
   fuite 0.05 Pa.m3/s : 20.3 min, plancher 6.0 Pa

Refroidir le gaz de 35 à 30 °C réduit d'un quart le débit à aspirer. La fuite allonge
peu le vidage, mais elle relève la pression la plus basse accessible, ``P_floor``.

Paramètres à personnaliser
--------------------------

``PumpSelectionDesign.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``X_F``, ``Y_hmt``, ``Y_eta``
     - courbe : débits (m³/h), HMT (m), rendements de 0 à 1. Sans ``Y_eta``, pas de
       puissance à l'arbre.
   * - ``N_ref``, ``D_ref``
     - vitesse (tr/min) et diamètre de roue (m) de cette courbe. ``D_ref`` ne sert qu'au
       rognage.
   * - ``Q_req``, ``H_req``
     - point demandé (m³/h et m).
   * - ``H_static``, ``exponent``
     - part de HMT indépendante du débit (0 par défaut) et exposant du réseau (2 par
       défaut). Ils ne changent que le point sans réglage, ``Q_op`` et ``H_op``.
   * - ``mode``
     - ``"vitesse"`` (par défaut) ou ``"rognage"``.
   * - ``correction``, ``k_rutschi``
     - ``"stepanoff"`` (par défaut), ``"rutschi"`` ou ``"aucune"`` ; coefficient de
       Rütschi.
   * - ``trim_max``, ``N_max``
     - rognage maximal (0,2 par défaut) et vitesse maximale du constructeur (aucune par
       défaut).
   * - ``N_motor``
     - en rognage, vitesse du moteur si elle diffère de ``N_ref``.
   * - ``rho``
     - masse volumique, 1 000 kg/m³ par défaut.

``X_F_new`` et ``Y_hmt_new`` donnent la courbe adaptée, à reporter dans un réseau.

``ControlledCirculator.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``Inlet``
     - port d'entrée : fluide, pression, enthalpie et débit.
   * - ``X_F``, ``Y_hmt``, ``Y_eta``, ``N_ref``
     - courbe à la vitesse **maximale**. Remplacez les valeurs par défaut par celles de
       votre appareil.
   * - ``mode``
     - ``"pression_constante"`` (par défaut), ``"pression_proportionnelle"`` ou
       ``"quadratique"``.
   * - ``Q_set``, ``H_set``
     - point nominal de la consigne (m³/h et m).
   * - ``H_zero``
     - HMT de consigne à débit nul (m). Obligatoire sauf en pression constante.
   * - ``exponent``
     - exposant de la consigne quadratique, 2 par défaut.
   * - ``N_min``
     - vitesse minimale (tr/min) ; sans limite par défaut.
   * - ``R_sys``
     - résistance du circuit. Renseignée, elle fixe le débit à la place d'``Inlet``.

``VolumetricPump.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``Inlet``
     - port d'entrée : fluide, pression et enthalpie. Le débit y est recalculé.
   * - ``V_rev``, ``N_rpm``
     - cylindrée (m³ par tour) et vitesse (tr/min).
   * - ``Pdischarge_bar``
     - pression de refoulement (bar absolus).
   * - ``slip_m3h`` **ou** ``slip_fraction``
     - glissement en m³/h, ou en part du débit théorique.
   * - ``dp_ref_bar``
     - écart de pression auquel ``slip_m3h`` a été lu. Renseigné, le glissement varie en
       proportion de l'écart réel ; sinon il est constant.
   * - ``P_visc`` **ou** ``eta_mech``
     - pertes visqueuses et mécaniques (W), ou rendement mécanique.

Classes de vide
~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``m_dot``, ``M``
     - ``VacuumSuctionLoad`` : débits (kg/s) et masses molaires (kg/kmol) de chaque gaz,
       fuites d'air comprises.
   * - ``P_suction``, ``T_suction``
     - pression d'aspiration (Pa) et, pour ``VacuumSuctionLoad``, température (°C).
   * - ``saturation``, ``vapor``
     - ``"sec"`` (par défaut) ou ``"sature"`` ; vapeur ajoutée, ``"Water"`` par défaut.
   * - ``X_P``, ``Y_S``
     - courbe de la pompe : pressions d'aspiration croissantes (Pa) et débits aspirés
       (m³/h).
   * - ``Y_W`` **ou** ``eta_input``
     - ``LiquidRingVacuumPump`` : puissances de la courbe (W), ou rendement isotherme.
       La source donne 0,25 à 0,40 au mieux.
   * - ``P_discharge``
     - ``LiquidRingVacuumPump`` : refoulement, 101 325 Pa par défaut.
   * - ``f1``, ``f2``
     - ``LiquidRingVacuumPump`` : facteurs d'eau plus chaude que 15 °C et de condensation
       (1 par défaut). Le débit réel vaut catalogue × f2 / f1.
   * - ``V_required_m3h``
     - ``LiquidRingVacuumPump`` : débit à aspirer. Renseigné, il donne ``margin``.
   * - ``V``, ``P_start``, ``P_end``
     - ``VacuumVesselPumpDown`` : volume (m³), pressions initiale (101 325 par défaut) et
       visée (Pa).
   * - ``curve``
     - ``VacuumVesselPumpDown`` : ``"paliers"`` (par défaut, chaque débit vaut jusqu'à la
       pression suivante) ou ``"lineaire"``.
   * - ``P_ultimate``, ``q_leak``
     - ``VacuumVesselPumpDown`` : pression limite de la pompe (Pa) et fuite (Pa·m³/s),
       nulles par défaut.

Cas refusés
-----------

.. code-block:: python

   from ThermodynamicCycles.Pump import PumpSelectionDesign, VacuumSuctionLoad, VacuumVesselPumpDown

   def essai(nom, objet):
       try:
           objet.calculate()
           print(nom, ": accepté")
       except ValueError as erreur:
           print(f"{nom} : {erreur}")

   p = PumpSelectionDesign.Object()
   p.X_F, p.Y_hmt = [0, 20, 40, 60, 80, 100, 120], [40, 39.6, 38.4, 36.4, 33.6, 30, 25.6]
   p.N_ref, p.D_ref, p.mode = 1450.0, 0.260, "rognage"
   p.Q_req, p.H_req = 60.0, 15.0
   essai("rognage", p)

   p.Q_req, p.H_req = 100.0, 35.0
   essai("roue trop petite", p)

   p.mode, p.N_max = "vitesse", 1500.0
   essai("survitesse", p)

   v = VacuumSuctionLoad.Object()
   v.m_dot, v.M, v.P_suction, v.T_suction, v.saturation = [12 / 3600], [29.0], 5000.0, 35.0, "sature"
   essai("ébullition", v)

   c = VacuumVesselPumpDown.Object()
   c.V, c.P_end, c.X_P, c.Y_S, c.P_ultimate, c.q_leak = 2.0, 10.0, [0], [60], 3.0, 0.2
   essai("fuite", c)

Sortie réelle :

.. code-block:: text

   rognage : rognage de 28.3 % : au-delà des 20 % admis, choisir une autre pompe ou réduire la vitesse
   roue trop petite : rapport de diamètre 1.061 > 1 : la roue fournie est trop petite, augmenter la vitesse ou choisir une autre pompe
   survitesse : vitesse 1538 tr/min : maximum admis 1500 tr/min
   ébullition : pression de vapeur 5629 Pa >= pression d'aspiration : le liquide bout, aucun débit fini
   fuite : pression 10 Pa inatteignable : la pompe plafonne à 15 Pa (pression limite et fuite)

Pièges
------

- **Ne divisez pas par le débit nominal.** Le rapport de vitesse est le débit demandé
  sur le débit **homologue**. Avec le débit nominal, le réglage est faux.
- **Survitesse signalée, pas refusée.** Sans ``N_max``, une vitesse supérieure à ``N_ref``
  est calculée avec un simple avertissement. Donnez dans ``N_max`` la vitesse maximale du
  constructeur : au-delà, le calcul est refusé.
- **Puissance optimiste après rognage.** Le rendement est supposé conservé. Dans l'essai
  de Karassik, il passe de 84 à 82 % pour 7 % de rognage, et à 79 % pour 14 %.
- **Roue radiale seulement.** Une roue hélico-centrifuge ne supporte que 3 à 4 % de
  rognage : ce cas n'est pas traité.
- **NPSH non contrôlé**, ni après un changement de vitesse, ni pour une pompe
  volumétrique. Voyez :doc:`pompe`.
- **Moteur et variateur non comptés.** Les puissances sont à l'arbre. À basse vitesse, le
  rendement électrique d'un circulateur chute.
- **Aucune extrapolation des courbes de pompe.** Un débit ou une pression d'aspiration
  hors de la courbe est refusé. Exception : le vidage par paliers prolonge le dernier
  débit vers les hautes pressions.
- **Glissement à la bonne viscosité.** La classe ne le corrige pas. La proportionnalité à
  l'écart de pression est exacte à 30 SSU dans l'exemple de Karassik, pas à 4 000 SSU.
- **Facteurs f1 et f2 à lire** sur les figures 1-34 et 1-35 de Bannwarth ou chez le
  constructeur. Laissés à 1, ils supposent de l'air sec à 20 °C et de l'eau à 15 °C. La
  puissance n'en tient pas compte.
- **Vidage sans marge ni dégazage.** L'enceinte est supposée propre, sèche et à
  température constante. Bannwarth ajoute 35 % dans son exemple 6.2.
- **Après un refus**, les résultats valent ``None``, y compris le débit, la pression et
  l'enthalpie du port ``Outlet``. Jusqu'à la version 202612230300, ce port gardait les
  valeurs du calcul précédent.

Validation
----------

Tests ``test/Reference/test_vb103_pump_selection.py`` et
``test/Reference/test_karassik_2008_pompe_volumetrique.py`` de la bibliothèque. Les
unités sont celles des ouvrages.

.. list-table::
   :header-rows: 1
   :widths: 52 24 24

   * - Grandeur
     - Calculé
     - Publié
   * - Rishel 2006, p. 602-604 (800 gal/min, 85 ft) : débit homologue
     - 886
     - 889 gal/min
   * - Même exemple : vitesse, ou roue sans correction
     - 1 598 ; 9,03
     - 1 593 tr/min ; 9,0 in
   * - Karassik 2008, p. 2.133-2.137 : roue sans correction, Stepanoff, Rütschi
     - 15,12 ; 15,26 ; 15,60
     - 15,125 ; 15,25 ; 15,60 in
   * - Même exemple : puissance à l'arbre
     - 215,4
     - 215,5 hp
   * - Volk 2005, p. 125 : vitesse pour 3 000 gal/min et 225 ft
     - 2 013
     - 2 000 tr/min
   * - Volk, p. 153 : roue pour 2 000 gal/min et 150 ft, Stepanoff
     - 13,35
     - 13,375 in
   * - Rishel, table 10.1 p. 285, circulateur à 600, 900 et 1 200 gal/min : HMT
     - 24,9 ; 30,7 ; 38,7
     - 24,9 ; 30,7 ; 38,7 ft
   * - Même table : vitesse
     - 831 ; 1 004 ; 1 201
     - 829 ; 1 001 ; 1 188 tr/min
   * - Même table : puissance
     - 4,4 ; 8,1 ; 14,6
     - 4,5 ; 8,2 ; 14,7 hp
   * - Karassik, p. 3.144-3.150, pompe volumétrique, 550 tr/min, 50 psi, 30 SSU : débit
       net
     - 85,1
     - 85,1 gal/min
   * - Même point : puissance et rendement global
     - 3,727 ; 66,6
     - 3,728 hp ; 66,6 %
   * - Karassik, p. 3.141 : cylindrée d'une pompe à engrenages
     - 257,4
     - 257,4 cm³/tr
   * - Badr et Ahmed 2015, ex. 7.1 et 7.2 p. 235-239 : pompes à piston
     - 1,663 ; 0,857
     - 1,66 ; 0,857 L/s
   * - Bannwarth 2005, ex. 1.17 p. 82-85 : débit à aspirer
     - 1 189,4
     - 1 188,5 m³/h
   * - Bannwarth, ex. 1.18 p. 86-96 : débit à 35 °C, puis à 30 °C
     - 242,5 ; 181,3
     - 241,84 ; 180,71 m³/h
   * - Bannwarth, fig. 3-38 p. 193, anneau liquide : puissance isotherme
     - 2,61 ; 3,53 ; 3,02
     - 2,7 ; 3,6 ; 3,1 kW
   * - Même figure : rendement isotherme
     - 0,28 ; 0,40 ; 0,36
     - 0,30 ; 0,41 ; 0,37
   * - Bannwarth, ex. 6.1 p. 333 : vidage de 0,5 m³
     - 9,87
     - 9,86 min
   * - Bannwarth, ex. 6.2 p. 333-335 : vidage de 2 m³
     - 19,1
     - 18,5 min (abaque à 15 % près)

L'exemple de Karassik p. 3.144-3.150 compte 12 points, tous rejoués : débit net à
0,06 gal/min près et rendement global à 0,35 point près.

Erreurs relevées dans les sources
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Rishel 2006, p. 282** : le livre imprime 1 636 tr/min, car il divise le débit homologue
  par 600 gal/min. Son éq. 10.1 donne 500 / 561 × 1 750 = 1 560 tr/min. La bibliothèque
  trouve 1 567 tr/min.
- **Karassik 2008, p. 3.150** : le résumé imprime un rendement de 55,9 %. Le calcul
  détaillé p. 3.149 donne 57,9 %, comme la bibliothèque (57,8 %).

Ce qui n'est pas validé
~~~~~~~~~~~~~~~~~~~~~~~

- **Pression constante et proportionnelle** : ces lois de consigne viennent d'ASHRAE 2024,
  ch. 44, sans exemple chiffré publié. Seule la consigne quadratique est comparée à un
  cas publié.
- **Facteurs f1 et f2** : la bibliothèque ne les calcule pas.
- **Fuite et courbe linéaire du vidage** : aucun exemple publié. La courbe linéaire est
  seulement comparée à la solution exacte.
- **Courbes lues sur des figures** : Karassik fig. 13B, Volk fig. 2.7 et Bannwarth
  fig. 3-38. L'accord dépend de cette lecture.
- **Rendement après rognage** : les essais de Karassik montrent une baisse que le modèle
  ne reproduit pas.

Dans PyqtSimulator
------------------

Six nœuds reprennent ces classes, préremplis avec un cas publié :

- « Adaptation de pompe (vitesse ou rognage) » et « Circulateur à pression régulée » ;
- « Pompe volumétrique » ;
- « Débit à aspirer sous vide », « Pompe à vide à anneau liquide » et « Vidage d'une
  enceinte sous vide ».

Deux scènes sont prêtes à calculer dans *File > Exemples > Composants et utilités* :

- *Pompe - vitesse, rognage et circulateur regule (Rishel 2006)* : la même pompe ralentie
  puis rognée, et un circulateur alimenté par une source d'eau ;
- *Vide - debit a aspirer, pompe a anneau et vidage (Bannwarth 2005)* : trois nœuds
  indépendants, un par classe de vide.

Aucune des deux ne contient la pompe volumétrique : ajoutez son nœud à la main.

Voir aussi
----------

- :doc:`pompe` — pompe centrifuge, courbe constructeur et NPSH ;
- :doc:`../004-hydraulic/pompe_reseau` — courbe d'une pompe dans un réseau ;
- :doc:`../004-hydraulic/equilibrage_reseau` — équilibrage des circuits ;
- :doc:`../012-electrical/moteur_variateur` — moteur et variateur ;
- :doc:`ejecteur_tour_refroidissement` — éjecteurs ;
- :doc:`secheurs` — séchage.
