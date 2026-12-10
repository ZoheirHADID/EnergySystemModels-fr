.. _bache_niveau:

Bâche et niveau
===============

Une **bâche** (réservoir à surface libre) a une mémoire : son niveau monte
quand il entre plus d'eau qu'il n'en sort, et baisse dans le cas contraire. Le
nœud **Bâche (niveau variable)** de PyqtSimulator et le bouton
:doc:`Simulation temporelle <simulation_temporelle>` suivent ce niveau dans le
temps, avec une pompe qui démarre et s'arrête sur des seuils de niveau.

Le modèle appliqué à chaque pas :

.. math::

   A\,\frac{dh}{dt} = Q_\text{entrant} - Q_\text{sortant},
   \qquad p_\text{fond} = P_\text{ciel} + \rho\,g\,h

La pression au fond, qui dépend du niveau, est imposée au réseau ; les débits
qui en résultent font évoluer le niveau au pas suivant.

.. figure:: ../images/scene_bache_niveau.svg
   :alt: Scène PyqtSimulator « Remplissage regule par niveau »
   :align: center
   :width: 100%

   L'exemple livré **3 - Hydraulique › Baches › Remplissage regule par
   niveau** : réserve → pompe de remplissage → clapet → refoulement DN32 →
   bâche de 3 m² → départ DN50 → vanne d'usage (Kv 4) → rejet. Deux capteurs
   mesurent le débit de remplissage et le débit d'usage.

----

Les champs à connaître
----------------------

Sur le nœud **Bâche (niveau variable)** :

.. list-table::
   :header-rows: 1
   :widths: 34 14 52

   * - Champ
     - Exemple
     - Rôle
   * - Section de la bâche (m²)
     - 3,0
     - Surface libre : 1 m³ entré fait monter le niveau de 1/3 m.
   * - Niveau initial (m)
     - 2,5
     - État de départ ; jamais modifié par la simulation.
   * - Niveau bas d'alarme (m)
     - 0,2
     - Franchi : la simulation **s'arrête** (« bâche vide »).
   * - Niveau haut d'alarme (m)
     - 4,0
     - Franchi : la simulation **s'arrête** (« déborde »).
   * - Pression du ciel (bar abs)
     - 1,01325
     - Bâche à l'atmosphère, ou sous pression.

Sur le nœud **Pompe**, trois champs régulent sur le niveau :

- **Bâche pilote** : le **titre** exact du nœud bâche (« Bâche de stockage ») ;
- **Niveau de marche (m)** et **Niveau d'arrêt (m)** : si marche < arrêt, c'est
  une pompe de **remplissage** (elle démarre quand le niveau descend sous 2,0 m
  et s'arrête à 3,0 m) ; dans l'autre sens, une pompe de **vidange**.

----

Exemple : trois heures de fonctionnement
----------------------------------------

Le bouton lance ``simulate_scene`` ; la même chose en Python, avec les valeurs
proposées par l'IHM pour une scène sans PID (pas de 60 s) :

.. code-block:: python

   import json
   from pathlib import Path

   import PyqtSimulator
   from energysystemmodels import adapters      # passerelle scène IHM -> calcul

   legacy_scene_to_model = adapters.legacy_scene_to_model
   simulate_scene = adapters.nodal_network.simulate_scene

   EXEMPLES = Path(PyqtSimulator.__file__).parent / "json"
   fichier = EXEMPLES / "3 - Hydraulique" / "Baches" / "Remplissage regule par niveau.json"
   scene = json.loads(fichier.read_text(encoding="utf-8"))

   def simuler(scene, duree_h=3.0, pas_s=60.0):
       sim, tr = simulate_scene(legacy_scene_to_model(scene).model, duree_h * 3600.0, pas_s)
       (niveaux,) = sim.levels.values()                 # une seule bâche
       (puissance,) = sim.pump_power_W.values()         # une seule pompe
       (energie,) = sim.pump_energy_kWh.values()
       demarrages = sum(1 for a, b in zip(puissance, puissance[1:]) if a == 0 and b > 0)
       print(f"{sim.steps} pas, terminée : {sim.completed}")
       print(f"Énergie de la pompe : {energie:.3f} kWh, démarrages : {demarrages}")
       for t, texte in sim.events:
           print(f"Événement à {t / 60:.0f} min : {texte}")
       return sim, niveaux, puissance

   sim, niveaux, puissance = simuler(scene)
   for k in range(0, len(sim.times), 15):
       etat = "marche" if puissance[k] > 0 else "arrêt"
       print(f"{sim.times[k] / 60:4.0f} min  niveau {niveaux[k]:.3f} m  pompe {etat}")

Sortie réelle :

.. code-block:: text

   180 pas, terminée : True
   Énergie de la pompe : 0.376 kWh, démarrages : 1
      0 min  niveau 2.500 m  pompe marche
     15 min  niveau 3.005 m  pompe arrêt
     30 min  niveau 2.827 m  pompe arrêt
     45 min  niveau 2.655 m  pompe arrêt
     60 min  niveau 2.489 m  pompe arrêt
     75 min  niveau 2.328 m  pompe arrêt
     90 min  niveau 2.172 m  pompe arrêt
    105 min  niveau 2.022 m  pompe arrêt
    120 min  niveau 2.420 m  pompe marche
    135 min  niveau 2.929 m  pompe marche
    150 min  niveau 2.885 m  pompe arrêt
    165 min  niveau 2.711 m  pompe arrêt
    180 min  niveau 2.543 m  pompe arrêt

.. figure:: ../images/sim_bache_niveau.png
   :alt: Niveau de la bâche et marche de la pompe sur trois heures
   :align: center
   :width: 90%

   Niveau de la bâche (en haut) et puissance de la pompe (en bas), tels que
   les trace la fenêtre « Simulation temporelle ».

Lecture :

- la pompe (≈ 8,2 m³/h) remplit plus vite que l'usage (≈ 2,0 m³/h) ne vide :
  le niveau monte de 2,5 à 3,0 m en moins d'un quart d'heure, et la pompe
  s'arrête ;
- à l'arrêt, l'usage vide la bâche à ≈ 0,67 m/h (2 m³/h sur 3 m²) : il faut
  1 h 30 pour redescendre à 2,0 m, où la pompe redémarre ;
- sur 3 h, la pompe a tourné environ 45 min (≈ 0,5 kW) pour **0,376 kWh**. La bande
  d'hystérésis (1 m ici) fixe le nombre de démarrages par heure : c'est le
  réglage qui ménage le moteur.

----

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Paramètre
     - Où
     - Effet
   * - Section de la bâche
     - nœud Bâche (``area``)
     - Double la section : le niveau varie deux fois moins vite, la pompe
       démarre deux fois moins souvent.
   * - Niveau de marche / d'arrêt
     - nœud Pompe (``ctrl_on`` / ``ctrl_off``)
     - Bande d'hystérésis : plus large, moins de démarrages. Deux valeurs égales
       sont refusées.
   * - Bâche pilote
     - nœud Pompe (``ctrl_tank``)
     - Titre de la bâche ; vide = pompe non régulée (voir la variante).
   * - Kv de la vanne d'usage
     - nœud Vanne (``kvs``)
     - Débit d'usage, donc vitesse de vidange.
   * - Durée, pas
     - boîtes de dialogue
     - 360 min et 60 s proposés ; en Python, ``simulate_scene(model, durée_s,
       pas_s)``.

Variante : la même installation sans régulation de niveau
---------------------------------------------------------

On vide le champ « Bâche pilote » de la pompe : elle tourne en permanence.

.. code-block:: python

   # variante : pompe sans régulation de niveau (champ « Bâche pilote » vide)
   import copy

   scene_sans_regulation = copy.deepcopy(scene)
   for noeud in scene_sans_regulation["nodes"]:
       if noeud["title"] == "Pompe de remplissage":
           noeud["content"]["ctrl_tank"] = ""

   sim2, niveaux2, _ = simuler(scene_sans_regulation)
   print(f"Dernier niveau calculé : {niveaux2[-1]:.3f} m à {sim2.times[-1] / 60:.0f} min")

Sortie réelle :

.. code-block:: text

   47 pas, terminée : False
   Énergie de la pompe : 0.393 kWh, démarrages : 0
   Événement à 48 min : bache tank:2183062111968 DEBORDE : niveau 4.0255 m > maximum 4.0000 m
   Dernier niveau calculé : 3.996 m à 47 min

Sans régulation, la bâche **déborde au bout de 48 min** : la simulation s'arrête
sur l'alarme haute (« INTERROMPUE » dans la fenêtre de l'IHM) au lieu d'écrêter
le niveau. C'est voulu : un débordement est un défaut de conception, pas un
régime.

----

Pièges
------

- Les niveaux d'alarme **arrêtent** la simulation ; ce ne sont pas des butées.
  Un niveau initial hors de [bas ; haut] est refusé dès le départ.
- La **Bâche pilote** se désigne par son **titre** : renommer la bâche sans
  mettre à jour la pompe fait échouer la simulation (« bache pilote …
  introuvable ou ambigue »). Deux bâches du même titre aussi.
- Le message d'alarme désigne la bâche par son identifiant interne
  (« bache tank:2183062111968 ») et non par son titre.
- Le calcul permanent (**Simuler**) ne fait pas bouger le niveau : il impose la
  pression du fond au niveau initial.
- Le réseau est **isotherme** : la température de l'eau de la bâche ne varie
  pas. Pour un stockage chaud, voir :doc:`ballon_stratifie_temps`.
- Trois heures au pas de 60 s demandent environ une minute de calcul :
  commencez par une durée courte.

Voir aussi
----------

- :doc:`simulation_temporelle` — le bouton, les résultats, l'historique ;
- :doc:`../004-hydraulic/resolution_circuit` — le calcul du réseau à chaque
  pas ;
- :doc:`../002-thermodynamic_cycles/pompe` — la pompe et sa courbe.

La scène livrée : une bâche, une pompe et deux seuils
-----------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 3 - Hydraulique > Baches >
Remplissage regule par niveau**. Dix nœuds, et c'est la plus petite scène du
guide qui contienne une **régulation par hystérésis**.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 24 24 52

   * - Nœud
     - Paramètre
     - Valeur et sens
   * - Réserve (10)
     - ``choice_boundary``
     - *Pression imposée* à 1,013 bar, 20 °C
   * - Pompe (260)
     - ``choice_mode``
     - *Courbe (3 points)* : (2 ; 18), (8 ; 15), (14 ; 9) m³/h-m
   * - Pompe (260)
     - ``yeta``
     - 0,40 ; 0,65 ; 0,55 : rendement aux trois points de la courbe
   * - Pompe (260)
     - ``ctrl_tank``
     - **« Bâche de stockage »** — la pompe est pilotée par ce réservoir
   * - Pompe (260)
     - ``ctrl_on`` / ``ctrl_off``
     - **2,0 m** / **3,0 m** — voir ci-dessous, le sens compte
   * - Clapet (934)
     - ``dp_crack``
     - 500 Pa — pression d'ouverture
   * - Refoulement (530)
     - DN 32, 40 m
     - acier, rugosité 0,046 mm
   * - Bâche (963)
     - ``area`` / ``level``
     - **3,0 m²** / **2,5 m** ; plage 0,2 à 4,0 m
   * - Usage (933)
     - ``kvs`` / ``ouverture``
     - **Kv 4** / 100 %, courbe logarithmique

**Paramètres et valeurs de la scène livrée** (relevé du 10/12/2026) :

.. code-block:: text

   Pompe de remplissage   pref = 2,4674 bar   HMT = 14,85 m   eta = 0,652
                          q = 0,507 kW        flowop = 8,192 m3/h
   Clapet                 dp = 1 340,55 Pa    pout = 2,4540 bar
   Refoulement DN 32      v = 2,8293 m/s      re = 90 230
                          dp = 119 601,77 Pa  pout = 1,2580 bar
   Bâche de stockage      qnet = 6,2213 m3/h  p = 1,25798 bar
   Départ usage DN 50     v = 0,2787 m/s      re = 13 889
                          dp = 233,91 Pa      pout = 1,2556 bar
   Vanne d'usage (Kv 4)   dp = 24 238,76 Pa   pout = 1,0132 bar
   Capteur Q remplissage  8,2 m3/h            (2,271341 kg/s)
   Capteur Q usage        2,0 m3/h            (0,546296 kg/s)

**Le sens de l'hystérésis est le piège de cette scène.** Les deux seuils
**2,0** et **3,0 m** ne veulent pas dire la même chose selon leur ordre :

* ``ctrl_on < ctrl_off`` → pompe de **remplissage** : elle démarre quand le
  niveau **descend sous 2,0 m** et s'arrête quand il **atteint 3,0 m** ;
* ``ctrl_on > ctrl_off`` → pompe de **vidange**, exactement l'inverse.

Ici 2,0 < 3,0 : c'est une pompe de remplissage. Si vous inversez les deux champs, la pompe
tourne encore à 3,0 m et la bâche **déborde**. Le calcul permanent ne signale rien ; la
simulation temporelle s'arrête sur l'alarme haute (à 50 min, au pas de 5 min).

**Ce que montrent les valeurs :**

* **La pompe tourne à 2,5 m**, entre les deux seuils. Dans cette bande, elle garde son état
  précédent ; au départ, c'est celui du champ « État » (ici « Marche »).
* **Le débit net de la bâche est la différence des deux débits** : 8,19 − 1,97 = 6,22 m³/h
  (``qnet``).
* **Le refoulement DN 32 prend presque toute la perte de charge** : 119,6 kPa à 2,83 m/s,
  contre 1,3 kPa pour le clapet. Pour réduire la consommation de la pompe, agrandissez
  d'abord ce diamètre.
* **Le départ DN 50 est peu chargé** (0,28 m/s) : il ne voit que le débit d'usage, quatre
  fois plus faible. Dimensionnez-le sur ce débit, pas sur celui du remplissage.

Contrôle : solution exacte et EPANET
------------------------------------

Ce bloc rejoue deux cas de référence. Il n'est utile que pour vérifier la bibliothèque ou
pour modéliser en Python un réseau avec château d'eau. Comptez environ 20 s de calcul.

.. code-block:: python

   import math
   from ThermodynamicCycles.Hydraulic.network import (CheckValveElement, FunctionElement,
       HazenWilliamsPipeElement, HydraulicNetwork, KvElement)

   # 1. vidange libre : 2 m², 4 m d'eau, vanne de Kv 5, solution exacte connue
   def vidange(pas_s, method):
       net = HydraulicNetwork(fluid="water", T_K=293.15)
       net.add_tank("bâche", area=2.0, level=4.0, level_max=5.0)
       net.add_node("rejet", fixed_pressure=101325.0)
       net.add_branch("vanne", "bâche", "rejet", [KvElement(5.0, "vanne")])
       sim = net.simulate(1800.0, pas_s, method=method)
       k = 5.0 / 3600 * math.sqrt(net.rho * 9.80665 / 1e5)             # Q = k √h
       exact = [(2.0 - k * t / 4.0) ** 2 for t in sim.times]
       h = sim.levels["bâche"]
       return h[-1], exact[-1], max(abs(x - y) for x, y in zip(h, exact))

   for method, pas_s in (("heun", 60.0), ("heun", 300.0), ("euler", 60.0)):
       h, exact, ecart = vidange(pas_s, method)
       print(f"vidange, {method}, pas {pas_s:.0f} s : {h:.4f} m, exact {exact:.4f} m, "
             f"écart max {1000 * ecart:.3f} mm")

   # 2. réseau Net1 d'EPANET sur 24 h
   FT, PO, GPM = 0.3048, 0.0254, 6.30902e-5          # pied, pouce, gallon US/min -> SI
   RHO, G, P_ATM = 998.2, 9.80665, 101325.0

   # Net1 : altitude (ft) et demande de base (gpm) des nœuds
   NOEUDS = {"10": (710, 0), "11": (710, 150), "12": (700, 150), "13": (695, 100), "21": (700, 150),
             "22": (695, 200), "23": (690, 150), "31": (700, 100), "32": (710, 100)}
   # conduites : départ, arrivée, longueur (ft), diamètre (pouces) ; C = 100 partout
   CONDUITES = """10 11 10530 18 | 11 12 5280 14 | 12 13 5280 10 | 21 22 5280 10 | 22 23 5280 12 | 31 32 5280 6
   2 12 200 18 | 11 21 5280 10 | 12 22 5280 12 | 13 23 5280 8 | 21 31 5280 8 | 22 32 5280 6"""
   PROFIL = [1.0, 1.2, 1.4, 1.6, 1.4, 1.2, 1.0, 0.8, 0.6, 0.4, 0.6, 0.8]     # par pas de 2 h

   def net1(pas_s):
       net = HydraulicNetwork(fluid="water", T_K=293.15, rho=RHO, mu=1.002e-3)
       z = {n: a * FT for n, (a, _) in NOEUDS.items()} | {"9": 800 * FT, "2": 850 * FT}
       for n in NOEUDS:
           net.add_node(n)
       net.add_node("9", fixed_pressure=P_ATM)
       net.add_tank("2", area=math.pi * (50.5 * FT) ** 2 / 4, level=120 * FT,
                    level_min=100 * FT, level_max=150 * FT)
       def denivele(a, b):
           return FunctionElement(lambda m, rho, mu: rho * G * (z[b] - z[a]), "dénivelé")
       for k, c in enumerate(CONDUITES.replace("\n", "|").split("|")):
           a, b, L, D = c.split()
           conduite = HazenWilliamsPipeElement(float(L) * FT, float(D) * PO, C=100)
           net.add_branch(f"c{k}", a, b, [conduite, denivele(a, b)])
       marche = [True]
       def pompe(m, rho, mu):                  # courbe EPANET à un point : 1 500 gpm, 250 ft
           if not marche[0]:
               return 1e12 * m                 # à l'arrêt : branche fermée
           return -rho * G * 250 * FT * (4 - (max(m, 0.0) / rho / (1500 * GPM)) ** 2) / 3
       net.add_branch("pompe", "9", "10", [FunctionElement(pompe, "pompe"),
                                           CheckValveElement(1e-3, 0.3), denivele("9", "10")])
       bascules = []
       def consignes(t, reseau):
           for n, (_, q) in NOEUDS.items():
               reseau.nodes[n].demand = q * GPM * RHO * PROFIL[int(t // 7200) % 12]
           h = reseau.tanks["2"].level / FT
           voulu = True if h <= 110 else False if h >= 140 else marche[0]
           if voulu != marche[0]:
               marche[0] = voulu
               bascules.append((t / 3600, "marche" if voulu else "arrêt"))
       sim = net.simulate(24 * 3600.0, pas_s, controls=consignes,
                          initial_flow="sections")
       return sim, bascules

   # niveaux calculés par EPANET (pas de 60 s), toutes les 2 h, en m
   EPANET = [36.576, 38.404, 39.640, 40.309, 40.437, 41.069, 42.181,
             40.814, 38.665, 37.054, 35.980, 34.369, 35.047]
   sim, bascules = net1(60.0)
   for i, ref in enumerate(EPANET):
       h = sim.levels["2"][120 * i]
       print(f"{2 * i:2d} h  EPANET {ref:.3f} m  modèle {h:.3f} m  écart {1000 * (h - ref):+.0f} mm")
   for t, etat in bascules:
       print(f"pompe : {etat} à {int(t)} h {round(t % 1 * 60):02d}")

Sortie réelle :

.. code-block:: text

   vidange, heun, pas 60 s : 3.2560 m, exact 3.2560 m, écart max 0.002 mm
   vidange, heun, pas 300 s : 3.2561 m, exact 3.2560 m, écart max 0.053 mm
   vidange, euler, pas 60 s : 3.2548 m, exact 3.2560 m, écart max 1.212 mm
    0 h  EPANET 36.576 m  modèle 36.576 m  écart +0 mm
    2 h  EPANET 38.404 m  modèle 38.404 m  écart -0 mm
    4 h  EPANET 39.640 m  modèle 39.638 m  écart -2 mm
    6 h  EPANET 40.309 m  modèle 40.307 m  écart -2 mm
    8 h  EPANET 40.437 m  modèle 40.435 m  écart -2 mm
   10 h  EPANET 41.069 m  modèle 41.067 m  écart -2 mm
   12 h  EPANET 42.181 m  modèle 42.178 m  écart -3 mm
   14 h  EPANET 40.814 m  modèle 40.848 m  écart +34 mm
   16 h  EPANET 38.665 m  modèle 38.700 m  écart +35 mm
   18 h  EPANET 37.054 m  modèle 37.088 m  écart +34 mm
   20 h  EPANET 35.980 m  modèle 36.014 m  écart +34 mm
   22 h  EPANET 34.369 m  modèle 34.403 m  écart +34 mm
   24 h  EPANET 35.047 m  modèle 35.003 m  écart -44 mm
   pompe : arrêt à 12 h 38
   pompe : marche à 22 h 49

.. admonition:: Validation : vidange exacte et réseau Net1 d'EPANET
   :class: validation

   **Source** : (1) solution exacte de la vidange d'une bâche par une vanne,
   √h = √h₀ − k t / (2A) avec Q = k √h ; (2) EPANET (US EPA), réseau d'exemple ``Net1.inp``,
   calculé avec le moteur EPANET livré dans ``wntr`` 1.5.0 : 9 nœuds de consommation,
   12 conduites, un château d'eau, une pompe en marche sous 110 ft et à l'arrêt au-dessus de
   140 ft. **Montage** : section ci-dessus (code exécuté), pas de 60 s dans les deux logiciels.

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Grandeur
        - Référence
        - Modèle
        - Écart
      * - Vidange, niveau à 30 min
        - 3,2560 m
        - 3,2560 m
        - 0,002 mm au plus
      * - Net1, niveau à 12 h
        - 42,181 m
        - 42,178 m
        - −3 mm
      * - Net1, niveau à 22 h
        - 34,369 m
        - 34,403 m
        - +34 mm
      * - Net1, niveau à 24 h
        - 35,047 m
        - 35,003 m
        - −44 mm
      * - Net1, arrêt de la pompe
        - 12 h 37
        - 12 h 38
        - +1 min
      * - Net1, redémarrage de la pompe
        - 22 h 47
        - 22 h 49
        - +2 min

   **Ce que disent les chiffres.** Tant que la pompe ne change pas d'état, le niveau suit
   EPANET à 3 mm près. Ensuite, l'écart vient de l'instant de bascule : EPANET place un pas de
   calcul au franchissement du seuil, la bibliothèque attend la fin du pas en cours. Au pas de
   300 s, l'écart monte à 0,21 m.

   **Conclusion.** Niveau et régulation par seuils validés au pas de 60 s. Avec une pompe à
   seuils, gardez un pas court devant la durée de marche. Ce contrôle porte sur le calcul
   Python (``HydraulicNetwork.simulate``), que la scène utilise aussi ; les valeurs de la scène
   et l'énergie de la pompe ne sont comparées à aucune référence publiée.
