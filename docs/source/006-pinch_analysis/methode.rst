.. _pinch_methode:

1. Calcul des courbes composites, du pincement et de l'EMR — récupération de chaleur optimale
=============================================================================================

À quoi ça sert
--------------

Avant de dessiner un seul échangeur, on calcule les **cibles** :

- l'**utilité chaude minimale** ``Heating_duty`` (vapeur, four, résistances) ;
- l'**utilité froide minimale** ``Cooling_duty`` (eau, aéroréfrigérant) ;
- la **récupération de chaleur maximale** ``heat_recovery`` entre les flux
  (cible EMR, énergie maximale récupérable ; *MER* en anglais) ;
- la **température de pincement** ``Pinch_Temperature``.

Ces quatre chiffres sont calculés à la construction de
``PinchAnalysis.Object`` (cascade de Linnhoff & Hindmarsh 1983, présentation de
Kemp 2007). Aucun réseau n'est encore choisi : les méthodes 2 à 6 partent de
ces cibles. Chaque sortie est reprise de l'exécution réelle.

.. figure:: ../images/schema_pinch_base.svg
   :alt: Schéma d'une analyse Pinch de base
   :align: center
   :width: 100%

   Deux flux chauds à refroidir et deux flux froids à chauffer. L'analyse
   détermine combien de chaleur ils peuvent s'échanger, donc les utilités
   réellement nécessaires.

Exemple de formation : quatre flux, ``ΔTmin = 10 °C`` (soit ``dTmin2 = 5 K``).

.. list-table::
   :widths: 12 12 12 12 12 40
   :header-rows: 1

   * - Flux
     - Type
     - Ti [°C]
     - To [°C]
     - mCp [kW/K]
     - Rôle
   * - H1
     - chaud
     - 200
     - 50
     - 3,0
     - flux chaud à refroidir
   * - H2
     - chaud
     - 125
     - 45
     - 2,5
     - flux chaud à refroidir
   * - C1
     - froid
     - 50
     - 250
     - 2,0
     - flux froid à chauffer
   * - C2
     - froid
     - 45
     - 195
     - 4,0
     - flux froid à chauffer

Étape 1 — classer les flux et décaler leurs températures
--------------------------------------------------------

Le type est **déduit**, jamais saisi : ``Ti > To`` → flux chaud ``HS``,
sinon flux froid ``CS``. Puis chaque température est décalée de ``±dTmin2``
(−5 K pour un chaud, +5 K pour un froid). Ce décalage est l'astuce qui garantit
un écart réel de ``ΔTmin`` entre **tout** flux chaud et **tout** flux froid,
sans jamais écrire une contrainte par paire de flux.

.. code-block:: python

   import pandas as pd
   from PinchAnalysis import PinchAnalysis

   df = pd.DataFrame({
       'id': [1, 2, 3, 4],
       'name': ['H1', 'H2', 'C1', 'C2'],
       'Ti': [200, 125, 50, 45],
       'To': [50, 45, 250, 195],
       'mCp': [3.0, 2.5, 2.0, 4.0],
       'dTmin2': [5, 5, 5, 5],
       'integration': [True, True, True, True],
   })
   pinch = PinchAnalysis.Object(df)

   print(pinch.stream_list[['name', 'StreamType', 'STi', 'STo', 'delta_H']])

Sortie réelle :

.. code-block:: text

      name StreamType  STi  STo  delta_H
   0   H1         HS  195   45   -450.0
   1   H2         HS  120   40   -200.0
   2   C1         CS   55  255    400.0
   3   C2         CS   50  200    600.0

``delta_H = mCp × (To − Ti)`` : négatif pour un chaud (il cède de la chaleur),
positif pour un froid.

Étape 2 — découper en intervalles de température
------------------------------------------------

Les températures décalées forment des **frontières** ; le procédé est découpé
en intervalles entre deux frontières consécutives. ``df_T_shifted`` les liste,
et la colonne ``IntervalName`` du tableau des intervalles les nomme
(« 195-120 »).

.. code-block:: python

   print(pinch.df_T_shifted['T_shifted'].tolist())

Sortie réelle :

.. code-block:: text

   [255, 200, 195, 120, 55, 50, 45, 40]

.. code-block:: python

   pinch.plot_streams_and_temperature_intervals()   # flux et intervalles

.. figure:: ../images/006_hen_plot_intervalles.svg
   :alt: Flux et intervalles de température
   :align: center
   :width: 100%

   Sortie réelle de ``plot_streams_and_temperature_intervals()`` : chaque flux en températures décalées, les frontières découpent les intervalles de la cascade.

Étape 3 — cascader la chaleur, intervalle par intervalle
--------------------------------------------------------

Dans chaque intervalle, le ``mCp`` est la **somme signée** des flux qui le
traversent (chauds négatifs, froids positifs), et ``delta_H`` vaut
``mCp × (T_inf − T_sup)``. La cascade (``df_surplus_deficit``) cumule ces
surplus et déficits de haut en bas.

.. code-block:: python

   print(pinch.df_surplus_deficit[['IntervalName', 'mCp', 'delta_H',
                                   'cumulative_delta_H']].to_string(index=True))

.. code-block:: text

   Sortie réelle :
     IntervalName  mCp  delta_H  cumulative_delta_H
          255-200 -2.0   -110.0             -110.0
          200-195 -6.0    -30.0             -140.0
          195-120 -3.0   -225.0             -365.0
           120-55 -0.5    -32.5             -397.5
            55-50  1.5      7.5             -390.0
            50-45  5.5     27.5             -362.5
            45-40  2.5     12.5             -350.0

**Lecture.** La cascade descend jusqu'à **−397,5 kW** : c'est le déficit
maximal rencontré, donc la chaleur qu'il faut **nécessairement** apporter en
haut — sinon la cascade demanderait de transférer une chaleur qui n'existe pas.
Cette valeur est ``Heating_duty``. Le minimum est atteint à la frontière
**55 °C** : c'est la température de pincement (décalée). La valeur en bas de la
cascade, relevée à la température la plus froide, est la chaleur qui reste à
évacuer — ``Cooling_duty``.

.. code-block:: python

   print(f"Qh,min : {pinch.Heating_duty} kW   Qc,min : {pinch.Cooling_duty} kW"
         f"   récupération : {pinch.heat_recovery} kW")

Sortie réelle :

.. code-block:: text

   Qh,min : 397.5 kW   Qc,min : 47.5 kW   récupération : 602.5 kW

Récupération de chaleur optimale (EMR)
--------------------------------------

La récupération se déduit par bilan : besoin total des flux froids
(``400 + 600 = 1000 kW``) moins l'utilité chaude (``1000 − 397,5 = 602,5 kW``)
— ou, ce qui revient au même, offre totale des chauds (``650 kW``) moins
l'utilité froide (``650 − 47,5 = 602,5 kW``).

.. list-table::
   :header-rows: 1
   :widths: 40 20 20 20

   * - Grandeur
     - Sans intégration
     - Cible EMR
     - Gain
   * - Utilité chaude
     - 1 000 kW
     - 397,5 kW
     - −60 %
   * - Utilité froide
     - 650 kW
     - 47,5 kW
     - −93 %
   * - Chaleur échangée entre flux
     - 0
     - 602,5 kW
     - —

La cible EMR est une **borne** : aucun réseau ne fait mieux au même ``ΔTmin``.
Un réseau réel l'approche (méthode graphique, :doc:`graphique`) ou s'en écarte
volontairement pour économiser de la surface (méthodes de coût,
:doc:`superstructure`).


.. figure:: ../images/006_hen_schema_cascade.svg
   :alt: Cascade d'intervalles
   :align: center
   :width: 100%

   Cascade de l'exemple : en injectant 397,5 kW en haut, le résidu R reste positif partout et s'annule au pincement (55 °C décalée) ; il reste 47,5 kW à évacuer en bas. Schéma de principe tracé par ``docs/figures_pinch_hen.py`` à partir des résultats de la librairie.

Étape 4 — lire les courbes composites
-------------------------------------

Les **courbes composites** empilent les flux chauds d'une part, les flux froids
d'autre part, en fonction de la chaleur cumulée. Leur recouvrement horizontal
est la récupération ; les dépassements à gauche et à droite sont les deux
utilités. La **grande courbe composite (GCC)** recentre le tout sur la même
échelle : elle touche l'axe vertical au pincement et s'ouvre de ``Qh,min`` vers
le haut et de ``Qc,min`` vers le bas. C'est l'outil du positionnement des
utilités à plusieurs niveaux (vapeur HP/MP/BP, économiseur).

.. figure:: ../images/006_pinch_plot_composites.svg
   :alt: Courbes composites chaude et froide (sortie réelle)
   :align: center

   Composite chaude (bleu) et composite froide (orange) en températures
   décalées. Le recouvrement horizontal correspond à la chaleur récupérable
   (602,5 kW) ; les écarts résiduels à gauche (47,5 kW) et à droite (397,5 kW)
   donnent les deux utilités minimales.

.. figure:: ../images/006_pinch_plot_gcc.svg
   :alt: Grande courbe composite (sortie réelle)
   :align: center

   La GCC touche l'axe vertical au pincement (55 °C), s'ouvre vers le haut de
   ``Qh,min = 397,5 kW`` et vers le bas de ``Qc,min = 47,5 kW``.

Étape 5 — les trois règles d'or, et ce qu'elles coûtent
-------------------------------------------------------

Le pincement coupe le procédé en deux zones indépendantes — ici 55 °C en
températures décalées, soit **60 °C côté chaud** et **50 °C côté froid**. Il
impose trois règles, respectées par la méthode graphique (:doc:`graphique`) :

1. ne jamais transférer de chaleur **à travers** le pincement ;
2. **au-dessus** du pincement : aucune utilité froide ;
3. **en dessous** du pincement : aucune utilité chaude.

.. figure:: ../images/006_hen_schema_regles_pincement.svg
   :alt: Les trois règles du pincement
   :align: center
   :width: 100%

   Flux de l'exemple sur l'échelle des températures décalées, coupés au pincement : au-dessus un puits de chaleur, en dessous une source. Schéma de principe tracé par ``docs/figures_pinch_hen.py`` à partir des résultats de la librairie.

Violer une seule de ces règles augmente *simultanément* ``Qh`` et ``Qc`` de la
même quantité : chaque kW qui traverse le pincement est un kW de vapeur en plus
**et** un kW d'eau de refroidissement en plus. C'est l'erreur de conception que
l'analyse évite, et elle est invisible sur un simple bilan.

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1
   :widths: 26 54 20

   * - Paramètre
     - Effet
     - Valeur / plage
   * - ``dTmin2`` (colonne, par flux)
     - Moitié de l'écart minimal admis entre flux chaud et flux froid ; décale
       les températures du flux. Plus il est grand, moins on récupère, plus les
       échangeurs sont petits
     - K ; ``ΔTmin = 2 × dTmin2``
   * - ``mCp`` (colonne)
     - Débit de capacité thermique ; fixe la puissance du flux,
       ``mCp × |To − Ti|``
     - kW/K, > 0
   * - ``Ti``, ``To`` (colonnes)
     - Températures initiale et finale ; ``Ti > To`` désigne un flux chaud
     - °C
   * - ``integration`` (colonne)
     - ``False`` exclut le flux de l'analyse sans le retirer du tableau ;
       absente, la colonne vaut ``True``
     - ``True`` / ``False``
   * - ``U`` (argument de ``Object``)
     - Coefficient d'échange utilisé pour les aires du réseau proposé
     - W/m²·K, défaut ``1000.0``

Variante : ``ΔTmin`` porté de 10 à 20 °C
----------------------------------------

Le ``ΔTmin`` est le seul paramètre qui arbitre entre énergie et investissement :
on double ici ``dTmin2``, en réutilisant le tableau ``df`` construit à l'étape 1.

.. code-block:: python

   # variante : ΔTmin porté de 10 à 20 °C (dTmin2 = 10 K sur chaque flux)
   df2 = df.copy()
   df2['dTmin2'] = 10
   variante = PinchAnalysis.Object(df2)
   print(f"pincement : {variante.Pinch_Temperature} °C")
   print(f"Qh,min : {variante.Heating_duty} kW   Qc,min : {variante.Cooling_duty} kW"
         f"   récupération : {variante.heat_recovery} kW")

Sortie réelle :

.. code-block:: text

   pincement : 60 °C
   Qh,min : 452.5 kW   Qc,min : 102.5 kW   récupération : 547.5 kW

Doubler le ``ΔTmin`` coûte **55 kW** de plus sur chaque utilité (452,5 au lieu
de 397,5 kW de vapeur, 102,5 au lieu de 47,5 kW d'eau), et la récupération tombe
de 602,5 à 547,5 kW. C'est le prix, en énergie, d'échangeurs qui exigent moins
de surface.

.. note::

   **Choix du ΔTmin** : 10–20 °C pour un procédé standard, 3–5 °C en cryogénie,
   20–40 °C en haute température (Kemp 2007). L'optimum ne se trouve pas sur la
   seule énergie : il se trouve sur le **coût total annualisé** (utilités +
   surface), que chiffrent les méthodes 4 à 6 (:doc:`superstructure`).

Pièges
------

- **``Pinch_Temperature`` est une température décalée.** Ne la confondez pas avec
  une température de procédé : le côté chaud est à
  ``Pinch_Temperature + dTmin2``, le côté froid à ``Pinch_Temperature − dTmin2``.
  Les agents du site parlent en températures réelles.
- **Le pincement peut ne pas exister** : un procédé « à seuil » n'a qu'une seule
  utilité et aucun pincement interne. ``has_pinch`` et ``pinch_case`` le disent ;
  voir :doc:`limites`.
- **Un flux isotherme** (condensation, vaporisation à température constante) n'a
  pas de ``mCp`` fini : ``Object`` l'accepte avec une puissance nulle, ce qui le
  fait disparaître silencieusement de l'étude. Écartez-le
  (``integration = False``).
- **Une colonne absente** ressort en ``KeyError`` ; aucune valeur par défaut
  n'est inventée.
- **Les figures ouvrent une fenêtre** : ``plot_GCC()``, ``plot_composites_curves()``
  et ``graphical_hen_design(plot=True)`` appellent ``plt.show()``. Sur un serveur
  ou dans un test, remplacez le backend (``matplotlib.use('Agg')``) ou
  n'appelez pas ces méthodes.

Pour aller plus loin
--------------------

- Le premier réseau, à partir de ces cibles : :doc:`graphique`.
- Les validations de toutes les méthodes : :doc:`validations`.
- Les cas limites mesurés : :doc:`limites`.
- La validation contre la littérature : l'exemple TC3 de Linnhoff & Hindmarsh
  (1983, tables 1 et 2, p. 746-747) est vérifié par
  ``test/PinchAnalysis/test_linnhoff_hindmarsh_1983.py`` — utilités
  **107,5 / 40 kW**, pincement **90/70 °C**, cascade retrouvée colonne par
  colonne.

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Linnhoff & Hindmarsh (1983) : méthode du point de pincement**, rejouée par la bibliothèque (courbes composites, cascades, pincement multiple).

   Vérifié par ``test/PinchAnalysis/test_linnhoff_hindmarsh_1983.py``.

   Source : **B. Linnhoff & E. Hindmarsh, *The pinch design method for heat exchanger networks*, Chem. Eng. Sci. 38 (1983) 745-763**.