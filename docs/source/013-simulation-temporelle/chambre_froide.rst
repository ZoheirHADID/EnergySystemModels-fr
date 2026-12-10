.. _chambre_froide_bang_bang:

Chambre froide tout-ou-rien
===========================

La régulation la plus répandue en froid n'est pas un PID : c'est le
**tout-ou-rien** (*bang-bang*). Le groupe démarre quand la température remonte
au seuil haut, s'arrête quand elle descend au seuil bas ; entre les deux, il
garde son état (**hystérésis**). Le nœud **Chambre froide bang-bang** de
PyqtSimulator simule cette boucle sur une durée donnée, à partir de deux
modèles :

- ``ThermodynamicCycles.Refrigeration.ColdStorageTank`` — la masse refroidie,
  en un seul bloc : :math:`m\,c_p\,\dfrac{dT}{dt} = Q_\text{air} - Q_f` ;
- ``ThermodynamicCycles.Refrigeration.RefrigerationBangBang`` — le groupe et son
  thermostat.

Le nœud n'a ni entrée ni sortie : il n'utilise pas le bouton « Simulation
temporelle », il calcule toute la durée demandée à chaque évaluation.

----

Exemple : six heures avec les valeurs du nœud
---------------------------------------------

La fonction ci-dessous refait, ligne pour ligne, la boucle du nœud
(``nodes/cold_storage_bang_bang.py``) ; ses arguments portent les champs du
nœud et leurs valeurs par défaut.

.. code-block:: python

   from ThermodynamicCycles.Refrigeration.ColdStorageTank import Object as ColdStorageTank
   from ThermodynamicCycles.Refrigeration.RefrigerationBangBang import Object as RefrigerationBangBang

   def chambre_froide(volume=0.06, rho=1060.0, cp=3060.0, q_air=2000.0, p_cold=3000.0,
                      demarrage=-39.0, arret=-40.0, initiale=-25.0, pas=30.0, duree_h=6.0):
       tank = ColdStorageTank()
       tank.V, tank.rho, tank.Cp = volume, rho, cp        # masse thermique équivalente
       tank.Q_air = q_air                                 # apports, W
       tank.t = pas                                       # s
       tank.T = 273.15 + initiale                         # K
       groupe = RefrigerationBangBang()
       groupe.T_opening = 273.15 + demarrage              # K
       groupe.T_closing = 273.15 + arret
       groupe.P_f_opening = p_cold                        # W froid quand il tourne
       groupe.is_on = tank.T >= groupe.T_opening
       temperatures, energie, bascules, avant = [], 0.0, 0, groupe.is_on
       for k in range(int(duree_h * 3600 / pas) + 1):
           groupe.Timestamp = tank.Timestamp = k * pas
           groupe.T_measured = tank.T
           groupe.calculate()
           bascules += int(groupe.is_on != avant)
           avant = groupe.is_on
           tank.Q_f_in = groupe.P_f_out
           tank.calculate()
           energie += groupe.P_f_out * pas / 3.6e6       # kWh de froid
           temperatures.append(tank.T - 273.15)
       return temperatures, energie, bascules, groupe.is_on

   T, E, n, marche = chambre_froide()
   print(f"Température finale {T[-1]:.2f} °C  (min {min(T):.2f}, max {max(T):.2f})")
   print(f"Froid produit {E:.3f} kWh, bascules marche/arrêt {n}, "
         f"groupe {'ON' if marche else 'OFF'}")
   t_cible = (next(k for k, x in enumerate(T) if x <= -40.0) + 1) * 30 / 60
   print(f"-40 °C atteint après {t_cible:.1f} min")

Sortie réelle :

.. code-block:: text

   Température finale -39.95 °C  (min -40.11, max -25.15)
   Froid produit 12.825 kWh, bascules marche/arrêt 104, groupe ON
   -40 °C atteint après 49.0 min

Ce sont les six résultats du nœud : « Temperature finale », « minimale »,
« maximale », « Energie frigorifique (kWh) », « Transitions ON/OFF » et « Etat
final groupe ».

.. figure:: ../images/sim_chambre_froide.png
   :alt: Température de la chambre froide et marche du groupe sur six heures
   :align: center
   :width: 90%

   Température (en haut) et puissance froid du groupe (en bas) : descente
   initiale, puis cycles entre −40 et −39 °C.

Lecture :

- partant de −25 °C, la masse (64 kg de saumure, soit 195 kJ/K) descend à
  −40 °C en 49 min : le groupe fournit 3 kW contre 2 kW d'apports, il ne
  reste que 1 kW pour la mise en froid ;
- ensuite, la simulation fait un cycle toutes les 6 min, soit **104 bascules** (52
  démarrages) en 6 h. Le vrai cycle dure 4,9 min : 3 min 15 de marche pour reprendre 1 K
  (1 kW net), puis 1 min 37 d'arrêt pendant que les apports le rendent. L'écart vient du pas
  de 30 s, trop grand pour compter les démarrages (voir le contrôle en fin de page) ;
- le froid produit, 12,8 kWh, correspond aux apports (2 kW × 6 h = 12 kWh)
  plus la mise en froid (15 K × 195 kJ/K = 0,8 kWh).

----

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 28 22 14 36

   * - Champ du nœud
     - Attribut du modèle
     - Défaut
     - Effet
   * - Volume thermique (m3)
     - ``ColdStorageTank.V``
     - 0,06
     - Avec la masse volumique et la capacité : l'**inertie**. Plus grande,
       cycles plus longs et moins nombreux.
   * - Masse volumique, Capacite thermique
     - ``rho``, ``Cp``
     - 1060, 3060
     - Saumure par défaut ; 1000 et 4186 pour de l'eau.
   * - Apport thermique (W)
     - ``Q_air``
     - 2000
     - Apports (parois, ouvertures, produits). Au-delà de la puissance du
       groupe, la consigne n'est jamais tenue.
   * - Puissance frigorifique ON (W)
     - ``P_f_opening``
     - 3000
     - Froid produit quand le groupe tourne.
   * - Temperature demarrage / arret (degC)
     - ``T_opening`` / ``T_closing``
     - −39 / −40
     - Bande d'hystérésis ; le démarrage doit être au-dessus de l'arrêt.
   * - Temperature initiale (degC)
     - ``ColdStorageTank.T``
     - −25
     - État de départ (mise en froid).
   * - Pas de temps (s), Duree simulee (h)
     - ``ColdStorageTank.t``
     - 30, 6
     - Finesse et durée de la simulation.

Variante : élargir l'hystérésis à 3 K
-------------------------------------

.. code-block:: python

   # variante : démarrage -38 °C, arrêt -41 °C (bande de 3 K au lieu de 1 K)
   T3, E3, n3, _ = chambre_froide(demarrage=-38.0, arret=-41.0)
   print(f"Bande 1 K : {n} bascules, min {min(T):.2f} °C, max après 1 h {max(T[120:]):.2f} °C")
   print(f"Bande 3 K : {n3} bascules, min {min(T3):.2f} °C, max après 1 h {max(T3[120:]):.2f} °C")
   print(f"Froid produit : {E:.3f} -> {E3:.3f} kWh")

Sortie réelle :

.. code-block:: text

   Bande 1 K : 104 bascules, min -40.11 °C, max après 1 h -38.87 °C
   Bande 3 K : 42 bascules, min -41.03 °C, max après 1 h -37.95 °C
   Froid produit : 12.825 -> 12.775 kWh

Une bande trois fois plus large divise par 2,5 le nombre de démarrages calculé (21 au
lieu de 52 en 6 h), et par 3 en réalité. L'énergie et le temps de marche ne changent pas :
le groupe tourne toujours Q_air / P_froid = 67 % du temps.
En contrepartie, la chambre oscille entre −41 et −38 °C au lieu de −40 et
−39 °C : à régler selon la tolérance des produits stockés.

----

Pièges
------

- **Le pas de 30 s sous-estime les démarrages** de 19 % avec les valeurs par défaut. Le
  thermostat n'agit qu'une fois par pas : la température dépasse les seuils et le cycle
  s'allonge. Pour compter les démarrages, prenez un pas d'environ 1/50 du cycle (5 s ici).
  L'énergie, elle, est juste à tous les pas.
- « Transitions ON/OFF » compte les changements d'état, marche **et** arrêt :
  le nombre de démarrages en est la moitié.

- Le démarrage doit être **supérieur** à l'arrêt, sinon le nœud refuse : « La
  temperature de demarrage doit etre superieure a celle d arret ». En Python, les
  modèles ne font pas ce contrôle.
- Si les apports atteignent la puissance du groupe, la chambre ne descend jamais : le
  calcul rend quand même un résultat, avec 0 bascule et le groupe « ON ».
- Le « Volume thermique » est une **masse équivalente**, pas le volume de la
  chambre : 0,06 m³ de saumure, c'est l'inertie d'une petite cellule ou d'un
  bac, pas celle d'un entrepôt.
- Les deux modèles, leurs équations et leur couplage en Python sont décrits
  dans :doc:`../002-thermodynamic_cycles/refrigeration`.

Voir aussi
----------

- :doc:`../002-thermodynamic_cycles/refrigeration` — les modèles
  ``ColdStorageTank`` et ``RefrigerationBangBang`` ;
- :doc:`regulation_pid` — la régulation continue, pour comparaison ;
- :doc:`simulation_temporelle` — les autres simulations dans le temps.

Contrôle : cycle exact et mise en froid publiée
-----------------------------------------------

Le bloc reprend la fonction ``chambre_froide`` de l'exemple.

.. code-block:: python

   # 1. cycle établi : durée exacte = m Cp ΔT / (P - Q) + m Cp ΔT / Q
   C = 1060.0 * 0.06 * 3060.0                                   # J/K
   for demarrage, arret in ((-39.0, -40.0), (-38.0, -41.0)):
       bande = demarrage - arret
       exact = 3600 / (C * bande / (3000 - 2000) + C * bande / 2000)
       print(f"bande {bande:.0f} K : exact {exact:.2f} démarrages/h, marche 66.7 %")
       for pas in (30.0, 5.0, 1.0):
           _, E, n, _ = chambre_froide(demarrage=demarrage, arret=arret, initiale=-40.0,
                                       pas=pas, duree_h=24.0)
           print(f"   pas {pas:2.0f} s : {n / 48:5.2f} démarrages/h ({100 * (n / 48 / exact - 1):+.0f} %), "
                 f"marche {100 * E / 72:.1f} %")

   # 2. mise en froid d'un circuit de saumure (ASHRAE Refrigeration 2018, p. 13.4-13.5)
   def mise_en_froid(T0, T1, chaleur_GJ, puissance_kW):
       tank = ColdStorageTank()
       tank.V, tank.rho, tank.Cp = 1.0, 1.0, chaleur_GJ * 1e9 / (T0 - T1)      # m Cp, J/K
       tank.Q_air, tank.t, tank.T = 0.0, 60.0, 273.15 + T0      # puissance déjà nette des apports
       n = 0
       while tank.T > 273.15 + T1:
           tank.Q_f_in = 1000.0 * puissance_kW(tank.T - 273.15)
           tank.calculate()
           n += 1
       return n / 60

   h1 = mise_en_froid(37.8, 21.1, 33.27 - 20.76, lambda T: 103.6 + 1.5 * (T - 21.1) / 16.7)
   h2 = mise_en_froid(21.1, -6.7, 20.76, lambda T: 54.868 + 1.713 * T + 0.02880 * T ** 2)
   for nom, h, publie in (("37,8 -> 21,1 °C", h1, 33.3), ("21,1 -> -6,7 °C", h2, 88.2),
                          ("total", h1 + h2, 121.5)):
       print(f"{nom:16s} publié {publie:5.1f} h, modèle {h:5.1f} h ({100 * (h / publie - 1):+.1f} %)")

   # 3. apports supérieurs à la puissance du groupe
   T, _, n, marche = chambre_froide(q_air=3500.0)
   print(f"apports 3,5 kW : {T[-1]:.1f} °C après 6 h, {n} bascule, groupe {'ON' if marche else 'OFF'}")

Sortie réelle :

.. code-block:: text

   bande 1 K : exact 12.33 démarrages/h, marche 66.7 %
      pas 30 s : 10.00 démarrages/h (-19 %), marche 66.7 %
      pas  5 s : 12.00 démarrages/h (-3 %), marche 66.7 %
      pas  1 s : 12.23 démarrages/h (-1 %), marche 66.7 %
   bande 3 K : exact 4.11 démarrages/h, marche 66.7 %
      pas 30 s :  4.00 démarrages/h (-3 %), marche 66.7 %
      pas  5 s :  4.06 démarrages/h (-1 %), marche 66.7 %
      pas  1 s :  4.10 démarrages/h (-0 %), marche 66.5 %
   37,8 -> 21,1 °C  publié  33.3 h, modèle  33.3 h (+0.1 %)
   21,1 -> -6,7 °C  publié  88.2 h, modèle  86.8 h (-1.6 %)
   total            publié 121.5 h, modèle 120.1 h (-1.2 %)
   apports 3,5 kW : 30.6 °C après 6 h, 0 bascule, groupe ON

.. admonition:: Validation : ASHRAE Refrigeration 2018, p. 13.4-13.5, et cycle exact
   :class: validation

   **Source** : (1) *ASHRAE Handbook—Refrigeration* (SI), 2018, ch. 13, « Pulldown Time »,
   p. 13.4-13.5 : circuit de saumure refroidi de 37,8 à −6,7 °C, chaleur à évacuer et
   puissance nette tabulées ; (2) solution exacte du cycle tout-ou-rien à apports constants.
   **Montage** : section ci-dessus (code exécuté) ; masse thermique constante sur chaque
   intervalle, pas de 60 s pour la mise en froid.

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Grandeur
        - Référence
        - Modèle
        - Écart
      * - Mise en froid de 37,8 à 21,1 °C
        - 33,3 h
        - 33,3 h
        - +0,1 %
      * - Mise en froid de 21,1 à −6,7 °C
        - 88,2 h
        - 86,8 h
        - −1,6 %
      * - Mise en froid, total
        - 121,5 h
        - 120,1 h
        - −1,2 %
      * - Démarrages par heure, bande de 1 K, pas de 30 s
        - 12,33
        - 10,00
        - −19 %
      * - Démarrages par heure, bande de 1 K, pas de 5 s
        - 12,33
        - 12,00
        - −3 %
      * - Temps de marche, bande de 1 K, pas de 30 s
        - 66,7 %
        - 66,7 %
        - 0

   **Ce que disent les chiffres.** La mise en froid est bien retrouvée. Sur le second
   intervalle, l'ouvrage fait varier la chaleur à évacuer par degré ; le modèle la garde
   constante. Le nombre de démarrages dépend du pas : le réglage par défaut du nœud (30 s)
   le sous-estime.

   **Conclusion.** Durée de mise en froid, énergie et temps de marche validés. Nombre de
   démarrages valable avec un pas de 5 s ou moins ici. Le modèle ne calcule ni l'humidité, ni
   le givre, ni la variation de puissance du groupe avec la température ; aucun relevé de
   chambre froide réelle n'est comparé.
