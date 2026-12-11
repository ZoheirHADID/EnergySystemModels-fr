.. _pompe_reseau:

Choisir la courbe d'une pompe dans un réseau
============================================

À quoi ça sert
--------------

Le solveur de réseau (:doc:`resolution_circuit`) trouve le point de fonctionnement d'une pompe : débit, hauteur et
puissance. Il lui faut une courbe hauteur-débit. Quatre modèles existent, selon ce que vous savez de la pompe.

.. list-table::
   :header-rows: 1
   :widths: 46 54

   * - Vous avez
     - Employez
   * - une courbe constructeur, 4 points ou plus
     - ``PiecewisePumpElement`` : segments de droite entre les points
   * - trois points, dont la hauteur à débit nul
     - ``PowerCurvePumpElement`` : courbe lisse H = a − b·Qᶜ
   * - un seul point, le point nominal
     - ``PowerCurvePumpElement`` avec un point : forme de courbe supposée
   * - seulement une puissance
     - ``ConstantPowerPumpElement`` : avant-projet uniquement

``PumpElement`` fait passer un polynôme par tous les points. Réservez-le à trois ou quatre points (voir les pièges).

Exemple : la même pompe, décrite de cinq façons
-----------------------------------------------

.. code-block:: python

   from ThermodynamicCycles.Hydraulic.network import (
       ConstantPowerPumpElement, HydraulicNetwork, KvElement, PiecewisePumpElement,
       PowerCurvePumpElement, PumpElement)

   # courbe constructeur
   debits = [0, 10, 20, 30, 40]               # m³/h
   hauteurs = [12.0, 11.6, 10.4, 8.2, 5.0]    # m

   def circuit(*pompes, kv=35.0):
       net = HydraulicNetwork(fluid="water", T_K=333.15)        # eau à 60 °C
       net.add_node("retour", fixed_pressure=2.0e5)
       net.add_node("depart")
       for i, pompe in enumerate(pompes):                       # pompes en parallèle
           net.add_branch(f"pompe {i + 1}", "retour", "depart", [pompe])
       net.add_branch("reseau", "depart", "retour", [KvElement(kv)])
       r = net.solve()
       return r, r.flows["reseau"] / net.rho * 3600

   def ligne(nom, *pompes, **options):
       r, total = circuit(*pompes, **options)
       print(f"{nom:26s} réseau {total:5.2f} m³/h   hauteur {pompes[0].head_m:5.2f} m   "
             f"puissance hydraulique {pompes[0].hydraulic_power_W:4.0f} W")
       return r

   ligne("par morceaux, 5 points", PiecewisePumpElement(debits, hauteurs))
   ligne("puissance, 3 points", PowerCurvePumpElement([0, 20, 40], [12.0, 10.4, 5.0]))
   ligne("puissance, 1 point", PowerCurvePumpElement([30], [8.2]))
   ligne("puissance constante", ConstantPowerPumpElement(650.0))
   ligne("polynôme, 5 points", PumpElement(debits, hauteurs))

Sortie réelle :

.. code-block:: text

   par morceaux, 5 points     réseau 30.70 m³/h   hauteur  7.98 m   puissance hydraulique  656 W
   puissance, 3 points        réseau 30.75 m³/h   hauteur  8.00 m   puissance hydraulique  659 W
   puissance, 1 point         réseau 30.83 m³/h   hauteur  8.05 m   puissance hydraulique  664 W
   puissance constante        réseau 30.60 m³/h   hauteur  7.93 m   puissance hydraulique  650 W
   polynôme, 5 points         réseau 30.74 m³/h   hauteur  8.00 m   puissance hydraulique  658 W

Les cinq descriptions donnent le même débit à 1 % près, car le réseau fonctionne près du point nominal. L'écart grandit
quand on s'en éloigne.

.. figure:: ../images/004_pompe_reseau_quatre_courbes.svg
   :alt: Courbes hauteur-débit et puissance-débit des pompes par morceaux, loi de puissance à 3 et 1 point et puissance constante, avec la courbe du réseau de Kv 35
   :align: center
   :width: 652px

   Gauche : hauteur des quatre modèles de ``PiecewisePumpElement``, ``PowerCurvePumpElement`` et
   ``ConstantPowerPumpElement`` ; la courbe du réseau (Kv 35) les coupe toutes entre 30,6 et 30,8 m³/h, aux points de la
   sortie ci-dessus (30,70 m³/h et 7,98 m pour la courbe par morceaux). Loin du point nominal, elles divergent : à débit
   nul, 12 m pour les courbes à 5 et 3 points, 10,9 m pour la courbe à 1 point, hauteur sans limite pour la puissance
   constante. Droite : puissance hydraulique le long de chaque courbe ; 650 W partout pour la puissance constante, ce
   qui n'a de sens qu'au voisinage du point de fonctionnement. Zone grisée : au-delà de 40 m³/h, hors de la courbe
   constructeur.

**Dans l'interface** : champ « Mode » du nœud de pompe. Les modes autres que « Courbe (3 points) » et « Débit imposé »
demandent le solveur nodal.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 16 54

   * - Paramètre
     - Défaut
     - Ce qu'il change
   * - ``X_F``, ``Y_hmt``
     - à saisir
     - Débits (m³/h) et hauteurs (m) de la courbe.
   * - ``power_W``
     - à saisir
     - ``ConstantPowerPumpElement`` seulement : puissance **hydraulique** en W, pas celle du moteur.
   * - ``Y_eta``
     - aucun
     - Rendements aux mêmes débits, entre 0 et 1. Sans eux, pas de puissance à l'arbre.
   * - ``eta_basis``
     - ``"shaft"``
     - ``"shaft"`` : rendement de la pompe seule. ``"electrical"`` : rendement du groupe, moteur compris.
   * - ``eta_motor``, ``eta_drive``
     - aucun
     - Rendements du moteur et du variateur. Sans eux, la puissance électrique n'est pas calculée.
   * - ``omega``, ``omega_ref``
     - aucun
     - Vitesse de marche et vitesse de la courbe, dans la même unité.
   * - ``running``
     - ``True``
     - ``False`` : pompe de secours à l'arrêt.

Les rendements et la vitesse ne concernent pas ``ConstantPowerPumpElement``.

Variante : vitesse réduite et pompes en parallèle
-------------------------------------------------

.. code-block:: python

   # variante : puissance électrique, vitesse réduite, deux pompes
   rendements = [0.20, 0.50, 0.65, 0.62, 0.45]

   def pompe(**options):
       return PiecewisePumpElement(debits, hauteurs, Y_eta=rendements, eta_motor=0.85, eta_drive=0.95, **options)

   for nom, pompes in (("pleine vitesse", [pompe(omega=1450, omega_ref=1450)]),
                       ("80 % de la vitesse", [pompe(omega=1160, omega_ref=1450)]),
                       ("deux pompes", [pompe(omega=1450, omega_ref=1450), pompe(omega=1450, omega_ref=1450)])):
       r = ligne(nom, *pompes)
       print(f"    électricité : {sum(p.electrical_power_W for p in pompes):.0f} W")

Sortie réelle :

.. code-block:: text

   pleine vitesse             réseau 30.70 m³/h   hauteur  7.98 m   puissance hydraulique  656 W
       électricité : 1328 W
   80 % de la vitesse         réseau 24.56 m³/h   hauteur  5.11 m   puissance hydraulique  336 W
       électricité : 680 W
   deux pompes                réseau 35.50 m³/h   hauteur 10.67 m   puissance hydraulique  507 W
       électricité : 1988 W

* **Vitesse à 80 %** : 20 % de débit en moins, mais presque deux fois moins d'électricité.
* **Deux pompes en parallèle** : 16 % de débit en plus seulement, pour 50 % d'électricité en plus. Le réseau résiste
  davantage, et chaque pompe recule sur sa courbe. La hauteur et la puissance hydraulique affichées sont celles
  d'une pompe.

Cas limites refusés
-------------------

.. code-block:: python

   for nom, calcul in (
           ("3 points sans débit nul", lambda: PowerCurvePumpElement([5, 20, 40], [12, 10, 5])),
           ("palier de hauteur", lambda: PiecewisePumpElement([0, 10, 20], [12, 12, 10])),
           ("rendement en %", lambda: PiecewisePumpElement([0, 20, 40], [12, 10, 5], Y_eta=[20, 65, 45])),
           ("puissance nulle", lambda: ConstantPowerPumpElement(0.0))):
       try:
           calcul()
           print(nom, ": accepté")
       except ValueError as exc:
           print(f"{nom} : {exc}")

   # accepté, avec un avertissement : réseau trop peu résistant pour la pompe
   r = ligne("réseau de Kv 100", PiecewisePumpElement(debits, hauteurs), kv=100.0)
   print("   ", r.warnings[0])

Sortie réelle :

.. code-block:: text

   3 points sans débit nul : loi de puissance : 1 point, ou 3 points dont le premier a debit nul (0, h0) ; recu Q = [5, 20, 40]
   palier de hauteur : courbe multipoint : hauteurs strictement decroissantes (erreur 227 d'EPANET), recu [12.0, 12.0, 10.0]
   rendement en % : Y_eta : rendements dans ]0 ; 1], recu [20.0, 65.0, 45.0]
   puissance nulle : puissance > 0 requise, recu 0.0
   réseau de Kv 100           réseau 48.12 m³/h   hauteur  2.40 m   puissance hydraulique  310 W
       pompe pompe (branche pompe 1) hors de sa courbe : Q = 48.12 m3/h hors [0 ; 40] -- HMT extrapolee

Pièges
------

**Un polynôme par neuf points ondule, puis s'envole.**

.. code-block:: python

   # 9 points lus sur un catalogue, à 0,1 ou 0,2 m près
   q9 = [0, 5, 10, 15, 20, 25, 30, 35, 40]
   h9 = [12.0, 11.9, 11.6, 11.0, 10.5, 9.2, 8.2, 6.8, 5.0]
   poly, morceaux = PumpElement(q9, h9), PiecewisePumpElement(q9, h9)
   for q in (2.5, 37.5, 45):
       print(f"{q:4.1f} m³/h : polynôme {poly.head(q):5.1f} m, par morceaux {morceaux.head(q):4.1f} m")

Sortie réelle :

.. code-block:: text

    2.5 m³/h : polynôme  11.3 m, par morceaux 11.9 m
   37.5 m³/h : polynôme   5.2 m, par morceaux  5.9 m
   45.0 m³/h : polynôme  51.3 m, par morceaux  3.2 m

À 45 m³/h, ``PumpElement`` annonce plus de hauteur qu'à débit nul. Avec ``PiecewisePumpElement``, le prolongement reste
plausible, mais il n'est pas mesuré.

* **Lisez** ``r.warnings`` : le solveur y signale un point hors de la courbe, sans s'arrêter.
* **Un seul point suppose la forme de la courbe** : hauteur à débit nul égale à 1,33 fois la hauteur nominale, hauteur
  nulle au double du débit. C'est la convention du logiciel EPANET, pas une donnée de votre pompe.
* **Puissance constante : hauteur sans limite.** Vanne presque fermée, le modèle donne une hauteur qu'aucune pompe
  n'atteint, et aucun avertissement. N'étudiez pas une régulation avec ce modèle.
* **Rendements du moteur et du variateur constants** : l'économie à vitesse réduite est surestimée.
* **Les lois de vitesse supposent un circuit fermé** pour conclure « 80 % de vitesse, 80 % du débit ». Avec une hauteur
  à vaincre, le débit baisse plus vite ; le solveur en tient compte.

Contrôle : EPANET 2.2
---------------------

.. code-block:: python

   from ThermodynamicCycles.Hydraulic.network import HazenWilliamsPipeElement

   RHO, G = 998.2, 9.80665
   pression = lambda charge_m: 101325 + RHO * G * charge_m

   def refoulement(pompe):
       """Réservoir à 10 m, pompe, 300 m de conduite de 150 mm (C = 120), réservoir à 40 m."""
       net = HydraulicNetwork(fluid="water", T_K=293.15, rho=RHO, mu=1.002e-3)
       net.add_node("bas", fixed_pressure=pression(10))
       net.add_node("haut", fixed_pressure=pression(40))
       net.add_node("J")
       net.add_branch("pompe", "bas", "J", [pompe])
       net.add_branch("conduite", "J", "haut", [HazenWilliamsPipeElement(300, 0.15, C=120)])
       r = net.solve(initial_flow=10.0)
       return r.flows["pompe"] / RHO * 3600, (r.pressures["J"] - 101325) / (RHO * G)

   # (pompe, débit m³/h et charge en J calculés par EPANET 2.2)
   for nom, pompe_essai, q_ref, h_ref in (
           ("1 point", PowerCurvePumpElement([108], [40]), 115.79, 48.01),
           ("3 points", PowerCurvePumpElement([0, 72, 180], [55, 45, 20]), 109.62, 47.23),
           ("par morceaux", PiecewisePumpElement([0, 54, 108, 162, 216], [58, 54, 46, 33, 15]), 132.05, 50.21),
           ("puissance constante", ConstantPowerPumpElement(15000.0), 135.38, 50.69)):
       q, h = refoulement(pompe_essai)
       print(f"{nom:20s} EPANET {q_ref:.2f} m³/h, {h_ref:.2f} m   modèle {q:.2f} m³/h, {h:.2f} m   {100 * (q / q_ref - 1):+.2f} %")

Sortie réelle :

.. code-block:: text

   1 point              EPANET 115.79 m³/h, 48.01 m   modèle 115.79 m³/h, 48.01 m   +0.00 %
   3 points             EPANET 109.62 m³/h, 47.23 m   modèle 109.62 m³/h, 47.23 m   +0.00 %
   par morceaux         EPANET 132.05 m³/h, 50.21 m   modèle 132.05 m³/h, 50.21 m   -0.00 %
   puissance constante  EPANET 135.38 m³/h, 50.69 m   modèle 135.50 m³/h, 50.71 m   +0.09 %

.. admonition:: Validation : EPANET 2.2
   :class: validation

   **Source** : EPANET 2.2, logiciel de calcul de réseaux d'eau de l'agence américaine de l'environnement, exécuté par
   le module Python ``wntr`` 1.5.0 le 10/12/2026.
   **Montage** : refoulement entre deux réservoirs, code ci-dessus ; même réseau décrit dans EPANET. Les résultats
   d'EPANET sont recopiés dans le code, pour qu'il s'exécute sans ``wntr``.

   .. list-table::
      :header-rows: 1
      :widths: 28 27 27 18

      * - Pompe
        - EPANET (débit ; charge)
        - Modèle
        - Écart de débit
      * - Loi de puissance, 1 point
        - 115,79 m³/h ; 48,01 m
        - 115,79 m³/h ; 48,01 m
        - 0,00 %
      * - Loi de puissance, 3 points
        - 109,62 m³/h ; 47,23 m
        - 109,62 m³/h ; 47,23 m
        - 0,00 %
      * - Par morceaux, 5 points
        - 132,05 m³/h ; 50,21 m
        - 132,05 m³/h ; 50,21 m
        - 0,00 %
      * - Puissance constante, 15 kW
        - 135,38 m³/h ; 50,69 m
        - 135,50 m³/h ; 50,71 m
        - +0,09 %

   **Ce que disent les chiffres.** Les trois courbes donnent le même point de fonctionnement. L'écart de la puissance
   constante reste inférieur à 0,1 % ; sa cause n'a pas été cherchée.

   **Conclusion.** Les courbes et le solveur sont validés contre un logiciel de référence, pas contre des mesures. Les
   rendements, la puissance électrique et la variation de vitesse ne sont pas contrôlés ici.

Voir aussi
----------

- :doc:`resolution_circuit` — construire et résoudre un réseau ;
- :doc:`../002-thermodynamic_cycles/pompe` — la pompe seule, hors réseau.
