.. _ballon_stratifie_temps:

Ballon stratifié dans le temps
==============================

Un ballon d'eau chaude **stratifié** garde l'eau chaude en haut et l'eau froide
en bas, séparées par une zone de transition : la **thermocline**. Tant que la
thermocline n'atteint pas le piquage de puisage, l'eau sort chaude ; quand elle
l'atteint, la température de sortie chute en quelques heures. Savoir **quand**
demande une simulation dans le temps.

Le modèle ``ThermodynamicCycles.Tank.StratifiedStorageTank`` (fiche détaillée :
:doc:`../002-thermodynamic_cycles/ballon_stratifie`) découpe le ballon en ``N``
couches et avance de ``t`` secondes à chaque ``calculate()``. **C'est vous qui
tenez l'horloge** : une boucle Python, ou le nœud de l'IHM.

.. figure:: ../images/sim_ballon_profils.png
   :alt: Profils de température dans le ballon au cours de la journée
   :align: center
   :width: 95%

   Journée type de l'exemple ci-dessous : à gauche, le profil de température
   (hauteur en ordonnée) à différentes heures — la thermocline monte pendant le
   puisage ; à droite, la température en haut du ballon selon le nombre de
   couches ``N``.

----

Exemple : une journée de charge et de puisage
---------------------------------------------

Ballon de 900 L (1,8 m × Ø 0,8 m), 20 couches, isolé (U = 0,5 W/m²/K), local à
15 °C, initialement à 20 °C. Programme horaire :

- **0 h – 6 h, charge** : 0,1 kg/s d'eau à 65 °C entre en haut (``port_hot_a``) ;
  la même quantité ressort en bas vers le générateur (``port_cold_b``) ;
- **8 h – 18 h, puisage** : 0,025 kg/s (90 L/h) d'eau de ville à 12 °C entre en
  bas (``port_cold_a``) et chasse l'eau chaude par le haut (``port_hot_b``) ;
- le reste du temps, repos (seules les pertes et la conduction agissent).

.. code-block:: python

   from ThermodynamicCycles.Tank import StratifiedStorageTank
   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

   P = 3e5                                             # Pa
   h65 = ThermoPropsSI("H", "P", P, "T", 65 + 273.15, "water")
   h12 = ThermoPropsSI("H", "P", P, "T", 12 + 273.15, "water")

   def journee(N=20, afficher=True):
       ballon = StratifiedStorageTank.Object()
       ballon.Hball, ballon.Dball, ballon.N = 1.8, 0.8, N    # m, m, couches
       ballon.U, ballon.Tamb_degC, ballon.Tinit_degC = 0.5, 15.0, 20.0
       ballon.t = 3600                                       # un pas = 1 h
       for port, h in ((ballon.port_hot_a, h65), (ballon.port_cold_a, h12)):
           port.fluid, port.P, port.h = "water", P, h
       T_haut = []
       for heure in range(24):
           ballon.port_hot_a.F = 0.1 if heure < 6 else 0.0          # charge
           ballon.port_cold_a.F = 0.025 if 8 <= heure < 18 else 0.0  # puisage
           ballon.Timestamp = heure * 3600.0
           ballon.calculate()
           T_haut.append(ballon.T_degC[0])
           if afficher and (heure + 1) % 2 == 0:
               print(f"{heure + 1:2d} h  haut {ballon.T_degC[0]:5.1f} °C  "
                     f"bas {ballon.T_degC[-1]:5.1f} °C  "
                     f"stock {ballon.cumul_Qstr_kWh:6.2f} kWh")
       return ballon, T_haut

   ballon, T_haut = journee()
   print(f"Volume {ballon.V * 1000:.0f} L, sous-pas d'intégration {ballon.effective_substeps}")
   print("Heures de puisage à plus de 45 °C :",
         sum(1 for h in range(8, 18) if T_haut[h] >= 45.0))

Sortie réelle :

.. code-block:: text

    2 h  haut  64.9 °C  bas  28.5 °C  stock  36.78 kWh
    4 h  haut  64.9 °C  bas  64.1 °C  stock  47.15 kWh
    6 h  haut  64.9 °C  bas  64.7 °C  stock  47.23 kWh
    8 h  haut  64.5 °C  bas  64.2 °C  stock  46.95 kWh
   10 h  haut  64.3 °C  bas  19.2 °C  stock  35.73 kWh
   12 h  haut  64.1 °C  bas  13.0 °C  stock  24.61 kWh
   14 h  haut  62.5 °C  bas  12.2 °C  stock  13.66 kWh
   16 h  haut  53.2 °C  bas  12.0 °C  stock   3.78 kWh
   18 h  haut  36.1 °C  bas  12.0 °C  stock  -3.15 kWh
   20 h  haut  35.6 °C  bas  12.0 °C  stock  -3.17 kWh
   22 h  haut  35.1 °C  bas  12.1 °C  stock  -3.19 kWh
   24 h  haut  34.6 °C  bas  12.1 °C  stock  -3.20 kWh
   Volume 905 L, sous-pas d'intégration 100
   Heures de puisage à plus de 45 °C : 8

Comment lire la journée :

- **la charge est faite en 4 h** : 47 kWh stockés, soit 905 kg portés de 20 à
  65 °C ; les deux dernières heures de charge n'apportent plus rien (l'eau
  ressort en bas à 64,7 °C, elle retourne au générateur sans avoir cédé sa
  chaleur) ;
- **pendant le puisage**, le bas se refroidit tout de suite (12 °C à 12 h) mais
  le haut reste au-dessus de 62 °C jusqu'à 14 h : c'est la stratification ;
- **la thermocline atteint le haut vers 15 h** : la température de sortie tombe
  de 62,5 à 36,1 °C en 4 h. Sur 10 h de puisage, 8 h se terminent avec une
  eau de sortie à plus de 45 °C (9 h avec 100 couches, voir la variante) ;
- le stock passe **sous zéro** (−3,2 kWh) : il est compté par rapport à l'état
  initial à 20 °C, et le bas du ballon est maintenant à 12 °C.

Ce que fait le nœud « Ballon stratifie » de l'IHM
-------------------------------------------------

.. figure:: ../images/scene_ballon_stratifie.svg
   :alt: Scène PyqtSimulator « Ballon stratifie »
   :align: center
   :width: 90%

   L'exemple livré **4 - Composants et utilites › Ballon stratifie** : deux
   sources (70 °C en haut à gauche, 12 °C en bas à droite), le ballon, et des
   capteurs de débit et de température sur chaque piquage.

Le nœud n'utilise **pas** le bouton « Simulation temporelle » : il a sa propre
horloge. À l'ouverture de la scène, il calcule un **premier pas** de la durée
saisie dans « Pas initial du modele (s) » (3600 s dans l'exemple), puis, si
« Evolution automatique » vaut « Oui », il avance de **1 s de temps simulé par
seconde réelle**. Les résultats « Pas physiques calcules » et « Temps simule
(s) » comptent ces pas ; les courbes « Profil de température » et « Énergie
stockée/déstockée » se mettent à jour en direct. Modifier la géométrie, le
nombre de couches ou la température initiale **repart de zéro** ; modifier le pas
initial relance seulement un grand pas.

La même séquence, en Python, avec les valeurs de la scène livrée :

.. code-block:: python

   # suite : le nœud de l'IHM, champ par champ
   scene = StratifiedStorageTank.Object()
   scene.Hball, scene.Dball, scene.N = 1.0, 1.78412396043743, 30   # Hauteur, Diametre, couches
   scene.U, scene.Tamb_degC, scene.Tinit_degC = 1.0, 20.0, 50.0     # Pertes U, ambiante, initiale
   scene.n_substeps = 20                                           # Sous-pas integration
   rho70 = ThermoPropsSI("D", "P", 101325, "T", 70 + 273.15, "water")
   rho12 = ThermoPropsSI("D", "P", 101325, "T", 12 + 273.15, "water")
   for port, T, debit_m3h, rho in ((scene.port_hot_a, 70.0, 10.0, rho70),
                                   (scene.port_cold_a, 12.0, 8.0, rho12)):
       port.fluid, port.P = "water", 101325.0
       port.h = ThermoPropsSI("H", "P", 101325.0, "T", T + 273.15, "water")
       port.F = debit_m3h * rho / 3600.0                            # m³/h -> kg/s

   scene.t = 3600.0                  # « Pas initial du modele (s) »
   scene.calculate()
   print(f"Après le pas initial : haut {scene.T_degC[0]:.2f} °C, bas {scene.T_degC[-1]:.2f} °C, "
         f"énergie cumulée {scene.cumul_Qstr_kWh:.2f} kWh, sous-pas {scene.effective_substeps}")

   scene.t = 1.0                     # puis 1 s par seconde réelle
   for _ in range(60):
       scene.calculate()
   print(f"Une minute plus tard : haut {scene.T_degC[0]:.2f} °C, bas {scene.T_degC[-1]:.2f} °C")
   print(f"Sorties : haut {scene.port_hot_b.F:.3f} kg/s, bas {scene.port_cold_b.F:.3f} kg/s")

Sortie réelle :

.. code-block:: text

   Après le pas initial : haut 69.99 °C, bas 19.41 °C, énergie cumulée 37.93 kWh, sous-pas 613
   Une minute plus tard : haut 69.99 °C, bas 19.48 °C
   Sorties : haut 2.221 kg/s, bas 2.716 kg/s

Dans la scène, les deux entrées débitent **en même temps** : 10 m³/h à 70 °C par
le haut, 8 m³/h à 12 °C par le bas. Ce qui entre à gauche ressort à gauche
(haut → bas, 2,72 kg/s), ce qui entre à droite ressort à droite (bas → haut,
2,22 kg/s) : c'est la convention du nœud, celle d'un ballon traversé en
contre-courant. Le ballon de 2,5 m³ voit passer 18 m³/h : dès le pas initial,
il a atteint son régime — 70 °C en haut, 19,4 °C en bas — et une minute de plus
ne change presque rien. Le nombre de sous-pas est monté seul de 20 à 613 : le
débit est grand devant le volume d'une couche (critère de stabilité).

----

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 20 24 18 38

   * - Attribut
     - Champ du nœud
     - Plage usuelle
     - Effet
   * - ``Hball``, ``Dball``
     - Hauteur, Diametre ballon (m)
     - 1–3 m ; H/D ≥ 2
     - Volume, et surtout élancement : un ballon haut et mince stratifie mieux.
   * - ``N``
     - Nombre de couches
     - 20 à 100, **5 au minimum**
     - Finesse de la thermocline : trop peu de couches mélangent le ballon (variante).
       En dessous de 5, la géométrie est refusée (voir les pièges).
   * - ``U``
     - Pertes U (W/m²/K)
     - 0,3 (bien isolé) à 2
     - Pertes vers le local, surtout sensibles au repos.
   * - ``Tamb_degC``, ``Tinit_degC``
     - Temperature ambiante, initiale
     - —
     - Local, et état de départ uniforme ; l'énergie stockée est comptée
       depuis ``Tinit_degC``.
   * - ``t``
     - Pas initial du modele (s)
     - 60 à 3600 s
     - Durée d'un ``calculate()``. Le nombre de sous-pas se relève tout seul
       si le débit l'exige (``effective_substeps``).
   * - ``n_substeps``
     - Sous-pas integration
     - 20 à 100
     - Minimum de sous-pas d'Euler par pas.
   * - ``port_*.F``, ``port_*.h``
     - débit et température des sources
     - —
     - Programme de charge et de puisage : c'est votre boucle qui le fixe à
       chaque pas.

Variante : le même ballon découpé en 5 ou 100 couches
-----------------------------------------------------

.. code-block:: python

   # variante : 5 et 100 couches au lieu de 20, même journée
   essais = {5: journee(N=5, afficher=False)[1], 20: T_haut,
             100: journee(N=100, afficher=False)[1]}
   for h in (10, 12, 14, 16):
       print(f"{h} h  haut : " + "   ".join(f"N={N} {T[h - 1]:5.1f} °C" for N, T in essais.items()))
   for N, T in essais.items():
       print(f"N={N} : {sum(1 for h in range(8, 18) if T[h] >= 45.0)} h de puisage à plus de 45 °C")

Sortie réelle :

.. code-block:: text

   10 h  haut : N=5  63.5 °C   N=20  64.3 °C   N=100  64.4 °C
   12 h  haut : N=5  58.2 °C   N=20  64.1 °C   N=100  64.1 °C
   14 h  haut : N=5  49.6 °C   N=20  62.5 °C   N=100  63.8 °C
   16 h  haut : N=5  40.6 °C   N=20  53.2 °C   N=100  62.3 °C
   N=5 : 7 h de puisage à plus de 45 °C
   N=20 : 8 h de puisage à plus de 45 °C
   N=100 : 9 h de puisage à plus de 45 °C

Chaque couche est parfaitement mélangée : moins il y en a, plus le modèle mélange le
ballon. Avec 5 couches, la température de sortie baisse dès 10 h. **Pour dimensionner une
autonomie, prenez 100 couches** ; le calcul reste rapide. Avec 20 couches, le volume d'eau
chaude disponible est sous-estimé d'environ 8 % (voir le contrôle en fin de page).

----

Pièges
------

.. warning::
   **Pas moins de 5 couches.** Les couches du haut et du bas ont une épaisseur
   ``2·Hball/N`` : avec ``N = 4`` elles occupent tout le ballon, avec ``N = 3``
   elles dépassent sa hauteur. Jusqu'au 28/09/2026, le premier cas s'arrêtait
   sur ``ZeroDivisionError`` et le second rendait, sans message, une couche de
   **volume négatif** (puis des températures sous 0 °C en cycle de puisage).
   Le modèle lève désormais une ``ValueError`` qui le dit. Trois ou quatre
   couches restent possibles si vous amincissez les couches d'extrémité
   (``Hstr_1``, ``Hstr_N``). Le nœud de l'IHM accepte encore ``N = 3`` ou ``4``
   dans son champ : le calcul est alors refusé avec ce message.

- Le bilan de masse est automatique : ``port_hot_b.F = port_cold_a.F`` et
  ``port_cold_b.F = port_hot_a.F``. On ne règle que les **entrées**.
- Les températures d'entrée se donnent par l'**enthalpie** du port
  (``ThermoPropsSI("H", "P", P, "T", T, "water")``), en J/kg.
- ``cumul_Qstr_kWh`` part de ``Tinit_degC`` : il devient négatif si le ballon
  finit plus froid qu'au départ.
- Le nœud de l'IHM ne rejoue pas l'histoire : un pas initial de 3600 s suivi de
  1 s par seconde n'équivaut pas à un programme horaire. Pour un programme,
  écrivez la boucle Python ci-dessus.

Voir aussi
----------

- :doc:`../002-thermodynamic_cycles/ballon_stratifie` — équations, ports et
  sorties du modèle ;
- :doc:`simulation_temporelle` — le bouton de simulation des réseaux
  hydrauliques (isothermes) ;
- :doc:`regulation_pid` — piloter la charge par un régulateur.

Contrôle : deux solutions exactes
---------------------------------

Un ballon à 65 °C, sans pertes, est vidé par de l'eau à 12 °C (90 L/h). Ce bloc n'est utile
que pour vérifier la bibliothèque ou choisir le nombre de couches.

.. code-block:: python

   # suite de la page : P, h12 et StratifiedStorageTank sont déjà définis
   import math
   from scipy.special import erfc, erfcx, gammaincc

   H, D, DEBIT = 1.8, 0.8, 0.025             # m, m, kg/s ; ballon à 65 °C, eau froide à 12 °C

   def puisage(N, lamda=0.62, couches_egales=False, sous_pas=1):
       b = StratifiedStorageTank.Object()
       b.Hball, b.Dball, b.N, b.lamda = H, D, N, lamda
       b.U, b.Tinit_degC, b.t, b.n_substeps = 0.0, 65.0, 60.0, sous_pas      # sans pertes
       if couches_egales:
           b.Hstr_1 = b.Hstr_N = H / N
       b.port_hot_a.fluid = "water"
       b.port_cold_a.fluid, b.port_cold_a.P, b.port_cold_a.h = "water", P, h12
       b.port_cold_a.F = DEBIT
       T = []
       for _ in range(14 * 60):
           b.calculate()
           T.append(b.T_degC[0])
       return b, T

   temps = [60.0 * (k + 1) for k in range(14 * 60)]

   # 1. N couches égales mélangées en série, sans conduction : solution exacte
   for N in (10, 20, 50):
       b, T = puisage(N, lamda=0.0, couches_egales=True, sous_pas=10)
       exact = [12 + 53 * gammaincc(N, N * DEBIT * t / (b.rho * b.V)) for t in temps]
       print(f"série de {N} couches : écart max {max(abs(x - y) for x, y in zip(T, exact)):.3f} K")

   # 2. piston d'eau froide avec conduction (Ogata et Banks 1961, p. A-4)
   def ogata_banks(t, u, a):
       s = 2 * math.sqrt(a * t)
       y, z = (H - u * t) / s, (H + u * t) / s
       return 65 - 53 * 0.5 * (erfc(y) + math.exp(-y * y) * erfcx(z))

   def litres_45(T):                         # eau soutirée avant de passer sous 45 °C
       k = next(i for i, x in enumerate(T) if x < 45.0)
       return DEBIT * (temps[k - 1] + 60.0 * (T[k - 1] - 45.0) / (T[k - 1] - T[k]))

   u, a = DEBIT / b.rho / (math.pi * D ** 2 / 4), 0.62 / b.rho / b.C
   reference = litres_45([ogata_banks(t, u, a) for t in temps])
   print(f"exact  : {reference:.0f} L à plus de 45 °C")
   for N in (5, 20, 50, 100, 200):
       v = litres_45(puisage(N)[1])
       print(f"N = {N:3d} : {v:.0f} L, écart {100 * (v / reference - 1):+.1f} %")

Sortie réelle :

.. code-block:: text

   série de 10 couches : écart max 0.012 K
   série de 20 couches : écart max 0.023 K
   série de 50 couches : écart max 0.056 K
   exact  : 887 L à plus de 45 °C
   N =   5 : 657 L, écart -26.0 %
   N =  20 : 820 L, écart -7.6 %
   N =  50 : 855 L, écart -3.7 %
   N = 100 : 868 L, écart -2.1 %
   N = 200 : 877 L, écart -1.2 %

.. admonition:: Validation : puisage comparé à deux solutions exactes
   :class: validation

   **Source** : (1) solution exacte de N volumes mélangés en série (fonction gamma
   incomplète) ; (2) A. Ogata et R. B. Banks, *A Solution of the Differential Equation of
   Longitudinal Dispersion in Porous Media*, USGS Professional Paper 411-A, 1961, p. A-4,
   solution non numérotée qui précède l'éq. 13. Elle est écrite pour une concentration ; on
   l'applique ici à la température, l'équation étant la même avec D = λ/(ρc).
   **Montage** : section ci-dessus (code exécuté), 905 L, λ = 0,62 W/m/K, pas de 60 s.

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Grandeur
        - Exact
        - Modèle
        - Écart
      * - Température de sortie, 20 couches égales en série
        - courbe
        - courbe
        - 0,023 K au plus
      * - Eau à plus de 45 °C, 20 couches
        - 887 L
        - 820 L
        - −7,6 %
      * - Eau à plus de 45 °C, 100 couches
        - 887 L
        - 868 L
        - −2,1 %
      * - Eau à plus de 45 °C, 200 couches
        - 887 L
        - 877 L
        - −1,2 %

   **Ce que disent les chiffres.** Le modèle résout correctement ses équations (ligne 1). Le
   découpage en couches ajoute un mélange qui n'existe pas dans la solution continue : il
   diminue quand N augmente, et l'écart tend vers zéro.

   **Conclusion.** Puisage validé ; prenez 100 couches pour une autonomie. Ces solutions
   supposent une arrivée d'eau sans remous : un vrai ballon se mélange aussi au piquage, ce
   que le modèle ne calcule pas. Aucune mesure sur un ballon réel n'est comparée ici. Pertes
   et conservation de l'énergie : :ref:`validation_ballon_stratifie`.
