Cuve discontinue et agitation
=============================

À quoi ça sert
--------------

Quatre modules de ``ThermodynamicCycles.Tank`` traitent une cuve chauffée ou
refroidie par lots, et son agitateur :

- ``BatchVessel`` : la cuve existe ; **combien de temps** pour atteindre une
  température, ou **quelle température** après une durée donnée ;
- ``BatchVesselDesign`` : la durée est imposée ; **quelle surface** d'échange, quel
  coefficient d'échange ;
- ``Agitator`` : l'agitateur existe ; **puissance**, débit de pompage, temps de
  mélange ;
- ``AgitatorDesign`` : **quelle vitesse** pour un besoin donné, comparaison de
  mobiles, passage du pilote à la cuve industrielle.

La cuve est à double enveloppe, à serpentin, ou reliée à un échangeur externe par
une boucle de recirculation. Pour un ballon de stockage d'eau à strates, voir
:doc:`ballon_stratifie`.

Exemple
-------

Une cuve de 5 000 kg de produit aqueux, à chauffer de 20 à 80 °C par une double
enveloppe de 8 m² alimentée en vapeur saturée à 4 bar absolus. U = 500 W/(m²·K)
est une donnée de l'exemple.

.. code-block:: python

   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
   from ThermodynamicCycles.Tank import BatchVessel, BatchVesselDesign

   cuve = BatchVessel.Object()
   cuve.Inlet.fluid, cuve.Inlet.P = "Water", 4e5
   cuve.Inlet.h = ThermoPropsSI("H", "P", 4e5, "Q", 1, "Water")   # vapeur saturée
   cuve.milieu = "isotherme"                # la vapeur se condense
   cuve.disposition = "interne"             # double enveloppe ou serpentin
   cuve.M_kg, cuve.cp_J_kgK = 5000.0, 4180.0
   cuve.U, cuve.A_m2 = 500.0, 8.0
   cuve.T_init_degC, cuve.T_cible_degC = 20.0, 80.0
   cuve.calculate()

   print(f"durée {cuve.duree_calculee_s / 60:.0f} min, chaleur {cuve.Q_total_J / 3.6e6:.0f} kWh")
   print(f"puissance : {cuve.Q_initial_W / 1e3:.0f} kW au départ, {cuve.Q_moyen_W / 1e3:.0f} kW en moyenne")
   print(f"vapeur : {cuve.F_milieu_pointe_kg_s * 3600:.0f} kg/h au départ, "
         f"{cuve.F_milieu_moyen_kg_s * 3600:.0f} kg/h en moyenne")

   # Même chauffe en 45 min : quelle surface ?
   A = BatchVesselDesign.surface_pour_duree(45 * 60, 500.0, 5000.0, 4180.0,
                                            cuve.T_milieu_degC, 20.0, 80.0)
   print(f"surface pour 45 min : {A:.1f} m2")

Sortie réelle :

.. code-block:: text

   durée 58 min, chaleur 348 kWh
   puissance : 494 kW au départ, 361 kW en moyenne
   vapeur : 834 kg/h au départ, 610 kg/h en moyenne
   surface pour 45 min : 10.3 m2

Dimensionnez la conduite de vapeur et le purgeur sur le débit **au départ**, pas
sur la moyenne : l'écart de température est maximal quand la charge est froide.

L'agitateur de la même cuve : hélice marine de 0,6 m à 200 tr/min, dans 1,8 m de
diamètre et 1,8 m de hauteur de liquide.

.. code-block:: python

   from ThermodynamicCycles.Tank import Agitator

   agit = Agitator.Object()
   agit.mobile = "helice_marine"
   agit.d_m, agit.D_cuve_m, agit.H_m = 0.6, 1.8, 1.8
   agit.N_tr_min = 200.0
   agit.rho, agit.mu = 1100.0, 5e-3
   agit.calculate()

   print(f"Re {agit.Re:.3g}, puissance {agit.P_W:.0f} W soit {agit.P_V_W_m3:.0f} W/m3")
   print(f"couple {agit.couple_Nm:.1f} N.m, vitesse périphérique {agit.Vp_m_s:.2f} m/s")
   print(f"pompage {agit.Qp_m3_s * 3600:.0f} m3/h, temps de mélange {agit.tM_s:.0f} s")

Sortie réelle :

.. code-block:: text

   Re 2.64e+05, puissance 1172 W soit 256 W/m3
   couple 56.0 N.m, vitesse périphérique 6.28 m/s
   pompage 1426 m3/h, temps de mélange 16 s

Paramètres à personnaliser
--------------------------

``BatchVessel.Object``
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``mode``
     - ``"duree"`` (vers ``T_cible_degC``) ou ``"temperature"`` (après ``duree_s``).
   * - ``milieu``
     - ``"isotherme"`` : vapeur qui se condense ou fluide qui s'évapore ;
       ``"non_isotherme"`` : eau chaude, huile, eau glacée (``Inlet.F`` obligatoire).
   * - ``disposition``
     - ``"interne"``, ``"externe_contre_courant"``, ``"externe_1_2"`` ou
       ``"externe_2_4"``.
   * - ``agitee``
     - ``True`` par défaut. ``False`` : cuve non agitée, échangeur externe seulement.
   * - ``M_kg``, ``cp_J_kgK``
     - masse (kg) et chaleur massique (J/(kg·K)) de la charge.
   * - ``U``, ``A_m2``
     - coefficient global (W/(m²·K)) et surface (m²).
   * - ``F_boucle_kg_s``
     - débit de recirculation, obligatoire avec un échangeur externe.

``Agitator.Object``
~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``mobile``
     - ``"helice_marine"``, ``"turbine_4_pales_inclinees"``,
       ``"turbine_disque_6_pales"``, ou ``"personnalise"`` avec ``Np`` ou
       ``courbe_Np`` du constructeur.
   * - ``d_m``, ``D_cuve_m``, ``H_m``
     - diamètre du mobile, de la cuve, hauteur de liquide (m). Pour un mobile du
       catalogue : 0,2 ≤ d/D ≤ 0,5 et 2 ≤ H/d ≤ 4.
   * - ``N_tr_min``
     - vitesse de rotation (tr/min).
   * - ``rho``, ``mu``
     - masse volumique et viscosité ; vides, elles sont lues sur ``Inlet``.
   * - ``degre_melange``
     - degré visé (0,99 par exemple) pour le temps de mélange ; vide : formule
       globale, degré supérieur à 99 %.
   * - ``n_mobiles``
     - nombre de mobiles sur l'arbre. Au-delà d'un, seule la puissance est rendue.

Fonctions de dimensionnement
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Fonction
     - Résultat
   * - ``BatchVesselDesign.surface_pour_duree``
     - surface (m²) qui tient la durée demandée.
   * - ``BatchVesselDesign.film_charge_agitee``
     - coefficient d'échange côté charge, pale plate, et Reynolds.
   * - ``BatchVesselDesign.coefficient_global``
     - U encrassé à partir des deux films.
   * - ``BatchVesselDesign.spires_serpentin``
     - nombre de spires pour une surface donnée.
   * - ``AgitatorDesign.dimensionner``
     - vitesse et puissance pour **un** besoin : ``P_W``, ``P_V`` ou
       ``temps_melange_s``.
   * - ``AgitatorDesign.comparer_mobiles``
     - mobiles à puissance égale, du plus pompant au plus turbulent.
   * - ``AgitatorDesign.extrapoler``
     - vitesse et puissance d'une cuve F fois plus grande que le pilote.

Variante : eau chaude au lieu de vapeur
---------------------------------------

La même cuve, chauffée par 3 kg/s d'eau à 95 °C. Le débit d'eau limite alors la
puissance : ajouter de la surface ne suffit plus.

.. code-block:: python

   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
   from ThermodynamicCycles.Tank import AgitatorDesign, BatchVessel, BatchVesselDesign

   # variante : eau chaude à 95 °C au lieu de vapeur
   cuve = BatchVessel.Object()
   cuve.Inlet.fluid, cuve.Inlet.P, cuve.Inlet.F = "Water", 3e5, 3.0
   cuve.Inlet.h = ThermoPropsSI("H", "P", 3e5, "T", 95 + 273.15, "Water")
   cuve.milieu = "non_isotherme"
   cuve.M_kg, cuve.cp_J_kgK, cuve.U, cuve.A_m2 = 5000.0, 4180.0, 500.0, 8.0
   cuve.T_init_degC, cuve.T_cible_degC = 20.0, 80.0
   cuve.calculate()
   print(f"eau à 95 °C : {cuve.duree_calculee_s / 60:.0f} min")

   # Après 1 h seulement
   cuve.mode, cuve.duree_s = "temperature", 3600.0
   cuve.calculate()
   print(f"après 1 h : {cuve.T_finale_degC:.1f} °C")

   # Cas limite : 30 min avec ce débit d'eau
   try:
       BatchVesselDesign.surface_pour_duree(30 * 60, 500.0, 5000.0, 4180.0, 95.0, 20.0, 80.0,
                                            C_milieu=3.0 * 4200.0)
   except ValueError as e:
       print("refusé :", e)

   # Agitateur : vitesse pour 100 W/m3, puis produit 1 000 fois plus visqueux
   r = AgitatorDesign.dimensionner("helice_marine", 1.8, 1.8, 1 / 3, 1100.0, 5e-3, P_V=100.0)
   print(f"100 W/m3 : {r['N_tr_min']:.0f} tr/min, {r['P_W']:.0f} W")
   try:
       AgitatorDesign.dimensionner("helice_marine", 1.8, 1.8, 1 / 3, 1100.0, 5.0, P_V=100.0)
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   eau à 95 °C : 164 min
   après 1 h : 53.4 °C
   refusé : durée de 1800 s inatteignable quelle que soit la surface : il faut 18687 W/K, le débit le plus faible en permet au plus 12600.
   100 W/m3 : 146 tr/min, 458 W
   refusé : Re = 193 à 2.44 tr/s : régime non turbulent, Np0 ne s'applique pas.

Du pilote à la cuve industrielle
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Choisissez d'abord la grandeur à conserver : la puissance installée en dépend. Ici,
un pilote de 1 m à 180 tr/min et 610 W, porté à une cuve quatre fois plus grande.

.. code-block:: python

   from ThermodynamicCycles.Tank import AgitatorDesign

   for invariant in ("N", "P/V", "Vp"):
       N2, P2 = AgitatorDesign.extrapoler(180.0, 610.0, 4.0, invariant)
       print(f"{invariant:4s} conservé : {N2:5.0f} tr/min, {P2 / 1000:6.1f} kW")

Sortie réelle :

.. code-block:: text

   N    conservé :   180 tr/min,  624.6 kW
   P/V  conservé :    71 tr/min,   39.0 kW
   Vp   conservé :    45 tr/min,    9.8 kW

Pièges
------

- **Pertes thermiques négligées.** La durée calculée est optimiste : ni pertes à
  l'ambiance, ni chaleur stockée dans la cuve et son enveloppe.
- **U est constant.** Il est à fournir. ``film_charge_agitee`` ne le calcule que
  pour une pale plate, entre Re = 400 et 300 000 ; hors de ce domaine, elle refuse.
- **La puissance d'agitation n'entre pas dans** ``BatchVessel``. Pour un long palier
  ou un produit visqueux, ajoutez-la au bilan.
- **Puissance au mobile, pas au moteur.** Garniture, réducteur, moteur et marge de
  sécurité restent à ajouter.
- **Le nombre de puissance est dispersé** : pour une même turbine à 6 pales, les
  constructeurs donnent de 4,6 à 6,4. Prenez leur valeur dès que vous l'avez.
- **Produit visqueux** (Re ≤ 10 000) **ou cuve sans chicanes** : les mobiles du
  catalogue sont refusés. Passez à ``mobile = "personnalise"`` avec ``Np`` ou
  ``courbe_Np``.
- **Palier incertain** : entre Re = 10 000 et 100 000, ``palier_incertain`` vaut
  ``True``. Le nombre de puissance peut ne pas être stabilisé.

Validation
----------

Tests ``test/Reference/test_kern_1950_cuve_discontinue.py`` et
``test/Reference/test_roustan_2002_agitation.py`` de la bibliothèque.

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Grandeur
     - Calculé
     - Publié
     - Écart
   * - Kern 1950, ex. 18.1 p. 635-637 : durée, contre-courant
     - 5,21 h
     - 5,18 h
     - +0,5 %
   * - Même exemple, échangeur 2-4
     - 5,36 h
     - 5,33 h
     - +0,5 %
   * - Même exemple, charge non agitée
     - 4,45 h
     - 4,44 h
     - +0,2 %
   * - Même exemple, échangeur 1-2
     - 5,86 h
     - 5,63 h
     - +4,1 %
   * - Kern, ex. 20.1 p. 719-720 : U encrassé, enveloppe
     - 134,2
     - 136 Btu/(h·ft²·°F)
     - −1,3 %
   * - Kern, ex. 20.2 p. 723 : film, serpentin
     - 774
     - 900 Btu/(h·ft²·°F)
     - −14 %
   * - Même exemple, nombre de spires
     - 9,85
     - 9,6
     - +2,6 %
   * - Roustan 2002, J 3 800 § 5 p. 16 : puissance, hélice marine
     - 233,0 W
     - 233 W
     - < 0,1 %
   * - Même exemple, temps de mélange
     - 9,0 s
     - 9 s
     - < 0,1 %
   * - Roustan, tableau 10 p. 21 : P/V conservé, échelle 4
     - 39,2 kW
     - 39,2 kW
     - < 0,3 %
   * - Perry 2008, ex. 1 p. 18-29 : ruban hélicoïdal
     - 26,2 hp
     - 26,2 hp
     - < 0,4 %

Deux écarts viennent des sources :

- **Échangeur 1-2** : Kern imprime S = 0,266. Sa propre équation 18.24, avec ses
  valeurs, donne 0,2577 ; la bibliothèque donne 0,2576.
- **Film du serpentin** : Kern imprime l'exposant 2/3, incompatible avec sa figure.
  La bibliothèque retient 0,62 (Towler et Sinnott 2022, éq. 19.70f p. 937), plus
  prudent de 14 %.

L'enveloppe et le serpentin (éq. 18.5 et 18.9) n'ont pas d'exemple chiffré dans
Kern : ils sont vérifiés par intégration numérique du bilan.

Dans PyqtSimulator
------------------

Deux nœuds sont préremplis avec les cas publiés : « Cuve discontinue (chauffe ou
refroidissement) » et « Agitateur de cuve ». Les modules de dimensionnement s'utilisent en
Python.

Voir aussi
----------

- :doc:`ballon_stratifie` — ballon de stockage à strates ;
- :doc:`echangeurs` — l'échangeur externe pris seul ;
- :doc:`pompe` — la pompe de recirculation.
