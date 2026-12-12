.. _pinch_analysis:

Analyse de pincement — PinchAnalysis
====================================

À quoi ça sert
--------------

Sur un site, des flux chauds qu'il faut refroidir et des flux froids qu'il faut
chauffer coexistent : la chaleur évacuée par les uns peut servir à chauffer les
autres, à condition de le décider **avant** de dessiner les échangeurs. Le
module ``PinchAnalysis`` le fait en deux temps :

1. **les cibles** : utilités minimales, récupération de chaleur maximale (MER)
   et température de pincement, à partir des courbes composites ;
2. **le réseau d'échangeurs** (HEN) qui atteint ou approche ces cibles, par la
   méthode que l'on choisit selon la question posée : énergie minimale, nombre
   d'unités minimal, coût minimal, coût minimal tuyauterie comprise.

Chaque méthode est validée contre un cas publié, avec la référence et l'écart
mesuré.

Plan
----

.. toctree::
   :maxdepth: 1

   methode
   graphique
   transbordement
   superstructure
   yang2025
   implantation
   validations
   limites

Choisir la méthode
------------------

Toutes les méthodes de réseau partent de la même étude et s'appellent par
``etude.hen_design(method=...)``.

.. list-table::
   :header-rows: 1
   :widths: 5 22 16 29 28

   * - §
     - Méthode
     - ``method=``
     - Question
     - Validation (cas publié retrouvé)
   * - 1
     - Courbes composites, pincement, MER
     - — (``Object``)
     - Combien d'utilités au minimum, combien de chaleur récupérable ?
     - Linnhoff & Hindmarsh 1983, TC3 : 107,5 / 40 kW exacts
   * - 2
     - Méthode graphique
     - ``"graphical"``
     - Quel réseau consomme le moins d'utilités ?
     - Linnhoff & Hindmarsh 1983 ; Kemp 2007
   * - 3
     - Transbordement, Papoulias & Grossmann
     - ``"transshipment"``
     - Combien d'unités au minimum, quels appariements ?
     - Papoulias & Grossmann 1983, Tables 1-3 : 4 problèmes, unités exactes
   * - 4
     - Superstructure étagée, Yee & Grossmann
     - ``"stagewise"``
     - Quel réseau coûte le moins cher ?
     - Yee & Grossmann 1990, Ex. 1 : −42,5 % sur le graphique
   * - 5
     - Génétique + IPOPT, Yang et al.
     - ``"yang2025"``
     - Et avec plusieurs utilités placées au mieux ?
     - Yang 2025 Table 5 : 1 116 853 / 1 116 852 $/an ; Huang 2012, Toffolo
       2009 < 0,05 %
   * - 6
     - Implantation, Hadid & Bouyahiaoui
     - ``"layout"``
     - Et en comptant tuyauterie, pompage, déperditions ?
     - Rathjens & Fieg 2019 −0,10 % ; Souza 2016 +0,09 %

La annexe A réunit toutes les validations et les références ; la annexe B, les cas
limites et les refus.

.. warning::

   Les méthodes ne répondent pas à la même question et leurs réseaux diffèrent
   légitimement. Pour la cible énergétique, lire ``Heating_duty`` (chapitre 1) :
   une méthode de coût peut placer un échangeur à travers le pincement si
   l'économie de surface le justifie (Yee & Grossmann 1990, p. 1183).

Démarrage rapide
----------------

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

   # Les cibles sont calculées à la construction de l'objet (chapitre 1).
   pinch = PinchAnalysis.Object(df)
   print(f"Température de pincement (décalée) : {pinch.Pinch_Temperature} °C")
   print(f"Utilité chaude minimale  Qh,min    : {pinch.Heating_duty} kW")
   print(f"Utilité froide minimale  Qc,min    : {pinch.Cooling_duty} kW")
   print(f"Chaleur récupérable                : {pinch.heat_recovery} kW")

   # Un réseau : ici la méthode graphique (chapitre 2).
   reseau = pinch.hen_design(method="graphical")
   print(f"{len(reseau)} échangeurs, {pinch.percent_recovered:.1f} % de la cible récupérés")

Sortie réelle :

.. code-block:: text

   Température de pincement (décalée) : 55 °C
   Utilité chaude minimale  Qh,min    : 397.5 kW
   Utilité froide minimale  Qc,min    : 47.5 kW
   Chaleur récupérable                : 602.5 kW
   4 échangeurs, 94.3 % de la cible récupérés

Sans intégration, il faudrait 1 000 kW de vapeur et 650 kW d'eau de
refroidissement ; la cible est **397,5 kW** (−60 %) et **47,5 kW** (−93 %).

Installation des méthodes 5 et 6 (algorithme génétique) :

.. code-block:: bash

   pip install energysystemmodels[hen]

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1
   :widths: 28 52 20

   * - Paramètre
     - Effet
     - Valeur / plage
   * - ``dTmin2`` (colonne, par flux)
     - Moitié de l'écart minimal d'approche ; fixe les cibles (chapitre 1)
     - K ; ``ΔTmin = 2 × dTmin2``
   * - ``integration`` (colonne)
     - ``False`` exclut le flux de l'étude
     - ``True`` par défaut
   * - ``U`` (argument de ``Object``)
     - Coefficient d'échange des aires de la méthode graphique (chapitre 2)
     - W/m²·K, défaut ``1000.0``
   * - ``method=`` (``hen_design``)
     - Méthode de réseau, chapitres 2 à 6
     - ``"graphical"`` par défaut

Variante : ``ΔTmin`` porté de 10 à 20 °C.

.. code-block:: python

   # variante : ΔTmin = 20 °C (dTmin2 = 10 K sur chaque flux)
   df2 = df.copy()
   df2['dTmin2'] = 10
   variante = PinchAnalysis.Object(df2)
   print(f"pincement : {variante.Pinch_Temperature} °C   Qh,min : {variante.Heating_duty} kW"
         f"   Qc,min : {variante.Cooling_duty} kW")

Sortie réelle :

.. code-block:: text

   pincement : 60 °C   Qh,min : 452.5 kW   Qc,min : 102.5 kW

Doubler le ``ΔTmin`` coûte 55 kW sur chaque utilité : c'est le prix, en
énergie, d'échangeurs plus petits. L'arbitrage se chiffre avec les méthodes de
coût (chapitres 4 à 6).

.. figure:: ../images/006_pinch_plot_composites.svg
   :alt: Courbes composites chaude et froide (sortie réelle)
   :align: center

   Courbes composites de l'exemple (``pinch.plot_composites_curves()``) : le
   recouvrement horizontal est la chaleur récupérable (602,5 kW), les
   dépassements à gauche et à droite les deux utilités minimales.

.. note::

   Le module n'est **pas** un optimiseur de procédé : il ne modifie pas les
   débits ni les températures cibles, il mesure ce qui est possible avec les
   flux donnés. Changer le procédé reste une décision d'ingénieur, que ces
   chiffres servent à éclairer.

Les logiciels
-------------

- L'IHM ``PyqtSimulator`` porte le calcul en deux nœuds : « Étude de
  pincement » (op 960, autonome : il relève les flux de la scène et les fait
  cocher) et l'échangeur de pincement (op 410).
- ``PinchAnalysis.stream_inventory`` relève les flux directement sur les
  modèles calculés d'une scène, sans passer par l'IHM ; voir :doc:`limites`.
