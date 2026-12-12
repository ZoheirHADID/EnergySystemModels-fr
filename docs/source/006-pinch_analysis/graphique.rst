.. _pinch_graphique:

2. Méthode graphique
====================

À quoi ça sert
--------------

La méthode graphique (*pinch design method*) construit un réseau qui approche la
cible EMR du chapitre 1 en respectant les trois règles du pincement : aucun
échange à travers le pincement, aucune utilité froide au-dessus, aucune utilité
chaude en dessous. Elle répond à la question « quel réseau consomme le moins
d'utilités, et où est le goulot ? ». Elle ne regarde ni la surface ni le coût.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Appel
     - ``etude.graphical_hen_design()`` ou ``etude.hen_design(method="graphical")``
   * - Optimise
     - l'énergie (utilités), règle par règle
   * - Résultat
     - ``DataFrame`` des échangeurs, conservé dans ``etude.df_exchangers``
   * - Sources
     - Linnhoff & Hindmarsh (1983) ; Kemp (2007), chap. 4

Principe
--------

1. Couper le procédé au pincement en deux sous-problèmes indépendants.
2. Partir du pincement et s'en éloigner. Au pincement, un appariement n'est
   permis que si le ``mCp`` du flux qui *sort* de la zone est au moins égal à
   celui du flux qui y entre : au-dessus, ``mCp(chaud) ≤ mCp(froid)`` ; en
   dessous, ``mCp(chaud) ≥ mCp(froid)``. C'est ce qui garantit
   ``ΔT ≥ ΔTmin`` aux deux bouts de l'échangeur.
3. Donner à chaque échangeur la plus grande charge possible (règle du
   « tick-off ») : un des deux flux est satisfait, ce qui réduit le nombre
   d'unités.
4. Compléter avec les utilités : chaude au-dessus, froide en dessous.

.. figure:: ../images/006_hen_schema_regles_pincement.svg
   :alt: Les deux zones du pincement
   :align: center
   :width: 100%

   Les deux sous-problèmes de la méthode graphique : au-dessus du pincement (utilité chaude seule), en dessous (utilité froide seule). Schéma de principe tracé par ``docs/figures_pinch_hen.py`` à partir des résultats de la librairie.

Exemple : les quatre flux du chapitre 1
---------------------------------------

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
   pinch = PinchAnalysis.Object(df)          # U = 1000 W/m²·K par défaut

   reseau = pinch.graphical_hen_design()     # plot=True pour dessiner
   print(reseau[['HS_name', 'CS_name', 'HeatExchanged', 'delta_tlm', 'ExchangeArea']].round(2))
   print(f"récupéré : {pinch.total_heat_recovered} kW "
         f"({pinch.percent_recovered:.1f} % de la cible)")

Sortie réelle :

.. code-block:: text

     HS_name CS_name  HeatExchanged  delta_tlm  ExchangeArea
   0      H1      C2         420.00      23.27         18.05
   1      H2      C1         130.00      15.61          8.33
   2      H1      C2          15.00      10.61          1.41
   3      H2      C2           3.12      10.23          0.31
   récupéré : 568.125 kW (94.3 % de la cible)

L'échangeur principal **H1 → C2** récupère 420 kW au-dessus du pincement,
**H2 → C1** en récupère 130 kW, et deux petits appariements complètent la
récupération en dessous. Chaque ligne fournit le ``ΔT`` logarithmique, l'aire
``ExchangeArea`` et le produit ``UA`` (``U`` = 1000 W/m²·K par défaut,
modifiable par l'argument ``U`` de ``Object`` ou de ``graphical_hen_design``).

Le réseau récupère **94,3 %** de la cible : les 5,7 % restants (34,4 kW) sont
l'écart assumé de la construction, qui n'apparie que les combinaisons permises
par les règles du pincement.

.. figure:: ../images/006_pinch_plot_hen.svg
   :alt: Réseau d'échangeurs de chaleur (sortie réelle)
   :align: center

   Sortie réelle de ``graphical_hen_design(plot=True)``. Chaque flux chaud (H1,
   H2) chemine à travers ses échangeurs vers les flux froids (C1, C2), avec les
   températures d'entrée/sortie à chaque nœud et la puissance échangée.

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1
   :widths: 30 50 20

   * - Paramètre
     - Effet
     - Valeur / plage
   * - ``U`` (``Object``, ``graphical_hen_design``)
     - Coefficient d'échange procédé-procédé, pour l'aire de chaque échangeur
     - W/m²·K, défaut ``1000.0``
   * - ``plot=True``
     - Dessine le réseau (``plt.show()``)
     - ``False`` par défaut
   * - ``dTmin2`` (colonne)
     - Fixe la cible et donc le réseau (voir chapitre 1)
     - K

Variante : un coefficient d'échange de 500 W/m²·K
-------------------------------------------------

.. code-block:: python

   # variante : U = 500 W/m²·K (fluides plus visqueux, encrassement)
   pinch_u = PinchAnalysis.Object(df, U=500.0)
   reseau_u = pinch_u.graphical_hen_design()
   print(reseau_u[['HS_name', 'CS_name', 'HeatExchanged', 'ExchangeArea']].round(2))
   print(f"aire totale : {reseau_u['ExchangeArea'].sum():.2f} m²")

Sortie réelle :

.. code-block:: text

     HS_name CS_name  HeatExchanged  ExchangeArea
   0      H1      C2         420.00         36.10
   1      H2      C1         130.00         16.66
   2      H1      C2          15.00          2.83
   3      H2      C2           3.12          0.61
   aire totale : 56.19 m²

Les appariements et les charges ne changent pas : la méthode graphique ne
dépend que des températures et des ``mCp``. Seule l'aire double (28,1 →
56,2 m²). Pour que ``U`` change le réseau lui-même, il faut une méthode de
coût (chapitres 4 à 6).

Pièges
------

- **Le réseau n'atteint pas toujours 100 % de la cible** : lire
  ``percent_recovered`` avant de citer une économie.
- **Utilité minimale n'est pas coût minimal** : le réseau graphique peut coûter
  beaucoup plus qu'un réseau qui consomme un peu plus de vapeur avec moins de
  surface. Sur le cas publié de Yee & Grossmann, il coûte 174 146 $/an contre
  100 213 $/an pour la superstructure (chapitre 4).
- **Ne pas « corriger » une méthode par une autre** : elles répondent à des
  questions différentes.

Pour aller plus loin
--------------------

- Le nombre minimal d'unités, calculé exactement : :doc:`transbordement`.
- Le réseau de coût minimal : :doc:`superstructure`.

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Linnhoff & Hindmarsh (1983)** : cibles du problème TC3 retrouvées
   (utilités 107,5 / 40 kW, pincement 90/70 °C, Tables 1-2 p. 746-747) par
   ``test/PinchAnalysis/test_linnhoff_hindmarsh_1983.py``. Le réseau graphique
   de l'exemple de formation est rejoué inchangé par
   ``test_calculation_optimal_HEN.py`` et ``test_intégration_thermique.py``.

   Source : **B. Linnhoff & E. Hindmarsh, *The pinch design method for heat
   exchanger networks*, Chem. Eng. Sci. 38 (1983) 745-763** ; **I. C. Kemp,
   *Pinch Analysis and Process Integration*, 2ᵉ éd., Butterworth-Heinemann,
   2007**.
