.. _pinch_transbordement:

3. Méthode de Papoulias & Grossmann (1983) — transbordement
===========================================================

À quoi ça sert
--------------

Le modèle de transbordement (*transshipment*) calcule **exactement** trois
choses que la méthode graphique ne fait qu'approcher :

- les utilités minimales, y compris avec **plusieurs utilités** à des niveaux
  de température différents et des **appariements interdits** ;
- le **nombre minimal d'unités** (échangeurs, chauffeurs, refroidisseurs) ;
- les **appariements** et leurs charges, par sous-réseau (de part et d'autre de
  chaque pincement).

Ce sont des programmes linéaires : la solution est un optimum **global**, sans
point de départ ni graine.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Appel
     - ``etude.hen_design(method="transshipment", model=...)`` ou
       ``HEN.transshipment(flux, dt_min)``
   * - Optimise
     - (P1) coût des utilités, puis (P2) nombre d'unités
   * - Résultat
     - ``HEN.TransshipmentResult`` (``etude.hen_transshipment``)
   * - Solveur
     - scipy / HiGHS (``scipy >= 1.9``)
   * - Source
     - Papoulias & Grossmann (1983), partie II

Principe
--------

La chaleur est vue comme une marchandise qui descend une cascade
d'intervalles de température (les « entrepôts ») : les flux chauds et les
utilités chaudes y déposent leur chaleur, les flux froids et les utilités
froides la prélèvent, le surplus d'un intervalle descend au suivant.

1. **(P1) LP** : utilités de coût minimal. Les pincements sont les intervalles
   où le résidu transmis est nul.
2. **(RP1)** : le même LP avec des appariements interdits
   (``forbidden=[("H2", "C1")]``) ; la cible d'utilités augmente en
   conséquence.
3. **(P2) MILP**, par sous-réseau : une variable binaire par appariement
   possible, minimiser leur nombre sous les bilans de la cascade. On obtient la
   liste des appariements et leurs charges.


.. figure:: ../images/006_hen_schema_cascade.svg
   :alt: Cascade d'intervalles du transbordement
   :align: center
   :width: 100%

   Le modèle de transbordement sur l'exemple de formation : chaque intervalle est un entrepôt, le résidu R descend d'un intervalle au suivant ; R = 0 marque le pincement. Schéma de principe tracé par ``docs/figures_pinch_hen.py`` à partir des résultats de la librairie.

Le séquentiel avec implantation (chapitre 6) réutilise (P2) en remplaçant le
nombre d'unités par le coût de ligne de chaque appariement (``weights=``).

Exemple 1 : depuis une étude de pincement
-----------------------------------------

Les utilités sont prises dans le modèle de coût (``HU``, ``CU``) ; le
``ΔTmin`` aussi.

.. code-block:: python

   import pandas as pd
   from PinchAnalysis import PinchAnalysis
   from PinchAnalysis.functions.calculation_optimal_HEN import HenCostModel

   flux = pd.DataFrame([
       {"id": 1, "name": "C1", "mCp": 2.0, "Ti": 20.0,  "To": 135.0, "dTmin2": 5.0},
       {"id": 2, "name": "H1", "mCp": 3.0, "Ti": 170.0, "To": 60.0,  "dTmin2": 5.0},
       {"id": 3, "name": "C2", "mCp": 4.0, "Ti": 80.0,  "To": 140.0, "dTmin2": 5.0},
       {"id": 4, "name": "H2", "mCp": 1.5, "Ti": 150.0, "To": 30.0,  "dTmin2": 5.0},
   ])
   etude = PinchAnalysis.Object(flux)
   modele = HenCostModel.yee_grossmann_1990_table1(dTmin=10.0)

   t = etude.hen_design(method="transshipment", model=modele)
   print(t.status, "| utilités :", t.utilities, "| unités :", t.n_units,
         "| pincement :", t.pinches)
   print(t.df_matches)

Sortie réelle :

.. code-block:: text

   P2 optimal | utilités : {'HU': 20.0, 'CU': 60.0} | unités : 6 | pincement : [85.0]
     hot cold  subnetwork      Q
   0  H1   C2           0  240.0
   1  H2   C1           0   90.0
   2  HU   C1           0   20.0
   3  H1   C1           1   90.0
   4  H2   C1           1   30.0
   5  H2   CU           1   60.0

Les utilités sont celles de la cascade (chapitre 1). Le problème se découpe au
pincement (85 °C décalé) en deux sous-réseaux : 3 unités au-dessus, 3 en
dessous, soit **6 unités** au minimum, utilités comprises.

Exemple 2 : le problème 4SP1 de l'article, avec et sans appariement interdit
----------------------------------------------------------------------------

.. code-block:: python

   # variante : problème 4SP1 publié, puis appariement H2-C1 interdit
   from PinchAnalysis import HEN
   from PinchAnalysis.HEN.transshipment import cold_utility, hot_utility, process_stream as P

   # nom, T entrée, T sortie [°C], FCp [kW/K] ; vapeur S à 270 °C, eau W 38 -> 82 °C
   flux = [P("C1", 60, 160, 7.62), P("H2", 160, 93, 8.79), P("C3", 116, 260, 6.08),
           P("H4", 249, 138, 10.55), hot_utility("S", 270), cold_utility("W", 38, 82)]

   r = HEN.transshipment(flux, 10.0)
   print(r.status, r.utilities, r.n_units, r.pinches)
   print(r.df_matches.round(1))

   r2 = HEN.transshipment(flux, 10.0, forbidden=[("H2", "C1")])
   print(r2.status, {k: round(v, 1) for k, v in r2.utilities.items()}, r2.n_units)

Sortie réelle :

.. code-block:: text

   P2 optimal {'S': 127.68, 'W': 250.14} 5 [244.0]
     hot cold  subnetwork      Q
   0   S   C3           0  127.7
   1  H2   C1           1  338.8
   2  H2    W           1  250.1
   3  H4   C1           1  423.2
   4  H4   C3           1  747.8
   P2 optimal {'S': 259.8, 'W': 382.2} 5


.. figure:: ../images/006_hen_schema_transbordement.svg
   :alt: Appariements du MILP par sous-réseau
   :align: center
   :width: 100%

   Appariements et charges du MILP (P2) sur le problème 4SP1, par sous-réseau : 1 unité au-dessus du pincement, 4 en dessous. Schéma de principe tracé par ``docs/figures_pinch_hen.py`` à partir des résultats de la librairie.

Publié (Papoulias & Grossmann 1983, Tables 1-2 p. 715-716) : **128 / 250 kW,
5 unités** ; avec H2-C1 interdit, **260 / 382 kW, 5 unités**. Les écarts
(< 0,5 kW) viennent des charges arrondies au kW dans les tables de l'article,
les FCp étant exacts. Interdire H2-C1 coûte 132 kW de vapeur **et** 132 kW
d'eau : c'est la règle du pincement du chapitre 1, chiffrée.

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1
   :widths: 30 50 20

   * - Paramètre
     - Effet
     - Défaut
   * - ``dt_min``
     - Écart minimal d'approche
     - ``model.dTmin`` via ``hen_design``
   * - ``hot_utilities=[{"name", "t_in", "t_out", "cost"}, …]``,
       ``cold_utilities=…``
     - Plusieurs utilités (vapeur HP/MP/BP, eau, eau glacée) ; le LP choisit
       les moins chères compatibles
     - celles du ``model``
   * - ``forbidden=[(chaud, froid), …]``
     - Appariements interdits (sécurité, distance, corrosion)
     - aucun
   * - ``weights={(chaud, froid): poids}``
     - Pondère chaque appariement dans (P2) au lieu de compter 1 par unité
     - ``None``
   * - ``min_units=False``
     - S'arrête à (P1) : cibles seules, sans MILP
     - ``True``

Pièges
------

- **Le transbordement ne dimensionne pas les échangeurs** : il donne les
  appariements et les charges, pas les aires ni le coût d'investissement. Pour
  le coût, utiliser les méthodes 4 à 6.
- **Plusieurs solutions à nombre d'unités égal** : le MILP en rend une ; une
  autre répartition des charges peut être tout aussi minimale.
- **Une utilité sans coût** fausse (P1) : chaque utilité doit porter un
  ``cost`` cohérent avec les autres.

.. admonition:: Validation : les exemples publiés
   :class: validation

   **Papoulias & Grossmann (1983)** : les quatre problèmes de l'article,
   Tables 1-3 p. 715-717, rejoués avec scipy/HiGHS (l'article : LINDO) :

   - 4SP1, ``ΔTmin = 10 °C`` : 128 / 250 kW, pincement 249/239 °C, 5 unités ;
   - 4SP1, H2-C1 interdit : 260 / 382 kW, 5 unités ;
   - 7SP4, ``ΔTmin = 20 °F`` : combustible 8 390, eau 6 618, pincement
     430/410 °F, 10 unités ;
   - 10SP1 : eau seule 1 877 kW, aucun pincement, 10 unités.

   Utilités à moins de 1 kW, nombres d'unités exacts. Cohérence avec la cascade
   de ``PinchAnalysis.Object`` vérifiée sur le même jeu.
   Test : ``test/PinchAnalysis/test_papoulias_grossmann_1983.py``.

   Source : **S. A. Papoulias & I. E. Grossmann, *A structural optimization
   approach in process synthesis — II. Heat recovery networks*, Comput. Chem.
   Eng. 7(6) (1983) 707-721**.
