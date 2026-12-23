.. _colonne_nrtl:

Distiller un mélange non idéal : colonne NRTL
=============================================

.. figure:: ../images/scene_colonne_ipa_eau_dmso_recuperation_du_solvant_aspen_radfrac_nrtl_luyben_2010.svg
   :alt: Scène PyqtSimulator : colonne isopropanol, eau et DMSO
   :align: center
   :width: 385px

   La scène livrée : récupération du solvant DMSO après une distillation extractive.

À quoi ça sert
--------------

L'eau et les alcools forment souvent un **azéotrope** : un mélange qui bout sans changer de composition. Une colonne simple
ne peut pas le dépasser. Une loi de mélange idéal ne le voit pas, et promet une pureté impossible.

``ActivityCoefficientColumn`` calcule une colonne étage par étage avec le modèle **NRTL**, qui décrit ces mélanges. C'est
l'équivalent du bloc RadFrac d'Aspen Plus, avec un condenseur total.

Pour des hydrocarbures sous pression, prenez plutôt :doc:`distillation`.

Voir l'azéotrope
----------------

Isopropanol et eau à la pression atmosphérique :

.. code-block:: python

   import numpy as np
   from Distillation.ActivityColumn import ActivityCoefficientColumn

   I, W = "isopropanol", "water"
   nrtl = {(I, W): (0.0, 0.0, 185.40, 777.30, 0.5)}               # a_ij, a_ji, b_ij, b_ji, alpha
   antoine = {I: (64.904, -7607.0, 0, 0, -7.4086, 4.3986e-18, 6),   # pression de vapeur, T en K, atm
              W: (62.123, -7258.2, 0, 0, -7.3037, 4.1653e-6, 2)}

   colonne = ActivityCoefficientColumn([I, W], 8, nrtl, antoine, pressure=101325.0)
   print("liquide   vapeur   ébullition")
   for x in (0.10, 0.30, 0.50, 0.68, 0.80, 0.90):
       T = colonne.bubble_T([x, 1 - x], 101325.0)
       y = colonne.K(T, np.array([x, 1 - x]), 101325.0)[0] * x
       print(f"{100*x:5.0f} % {100*y:7.1f} % {T - 273.15:8.1f} °C")

Sortie réelle :

.. code-block:: text

   liquide   vapeur   ébullition
      10 %    49.8 %     83.2 °C
      30 %    55.1 %     81.3 °C
      50 %    60.4 %     80.4 °C
      68 %    68.3 %     80.0 °C
      80 %    76.3 %     80.2 °C
      90 %    85.7 %     80.9 °C

Sous 68 % d'isopropanol, la vapeur est plus riche que le liquide : la distillation enrichit. Au-dessus, c'est l'inverse.
L'azéotrope est là où les deux premières colonnes du tableau sont égales.

Exemple : une colonne de 8 étages
---------------------------------

10 mol/s à 30 % d'isopropanol, dont on tire 3 mol/s en tête :

.. code-block:: python

   def distiller(etages=8, plateau=5, distillat=3.0, reflux=6.0):
       c = ActivityCoefficientColumn([I, W], etages, nrtl, antoine, pressure=101325.0)
       c.add_feed(plateau, 10.0, [0.30, 0.70])              # étage, mol/s, fractions molaires
       c.set_specs(distillat, reflux)                       # mol/s
       c.solve()
       return c

   c = distiller()
   print(f"tête : {100*c.x_D[0]:.1f} % d'isopropanol à {c.T[0] - 273.15:.1f} °C")
   print(f"pied : {100*c.x_B[0]:.1f} % d'isopropanol à {c.T[-1] - 273.15:.1f} °C")
   print(f"rebouilleur {c.QR/1e3:.0f} kW, condenseur {c.QC/1e3:.0f} kW ({c.status})")

Sortie réelle :

.. code-block:: text

   tête : 65.8 % d'isopropanol à 80.0 °C
   pied : 14.7 % d'isopropanol à 82.3 °C
   rebouilleur 362 kW, condenseur -363 kW (converged)

L'étage 1 est le condenseur, le dernier le rebouilleur.

Plus d'étages ou plus de reflux ?
---------------------------------

.. code-block:: python

   for reflux in (3.0, 6.0, 12.0, 24.0):
       c = distiller(reflux=reflux)
       print(f"reflux {reflux:4.0f} mol/s : tête {100*c.x_D[0]:.1f} %, rebouilleur {c.QR/1e3:4.0f} kW")
   for etages, plateau in ((6, 4), (8, 5), (12, 8)):
       c = distiller(etages, plateau)
       print(f"{etages:2d} étages        : tête {100*c.x_D[0]:.1f} %, rebouilleur {c.QR/1e3:4.0f} kW")

Sortie réelle :

.. code-block:: text

   reflux    3 mol/s : tête 64.3 %, rebouilleur  241 kW
   reflux    6 mol/s : tête 65.8 %, rebouilleur  362 kW
   reflux   12 mol/s : tête 66.7 %, rebouilleur  604 kW
   reflux   24 mol/s : tête 67.3 %, rebouilleur 1088 kW
    6 étages        : tête 64.4 %, rebouilleur  363 kW
    8 étages        : tête 65.8 %, rebouilleur  362 kW
   12 étages        : tête 67.6 %, rebouilleur  362 kW

Multiplier le reflux par 8 fait passer la chaleur de 241 à 1 088 kW, pour gagner 3 points : l'azéotrope bloque. Pour aller
plus loin, il faut un solvant, comme le DMSO de la scène livrée.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Donnée
     - Rôle
   * - ``species``, ``n_stages``
     - Constituants et nombre d'étages, condenseur et rebouilleur compris
   * - ``nrtl``
     - Cinq nombres par couple. Tous les couples sont exigés.
   * - ``antoine``
     - Sept coefficients de pression de vapeur par constituant (équation étendue d'Aspen, T en K)
   * - ``psat_unit_Pa``
     - Unité de pression des coefficients : 101325 pour l'atmosphère (défaut), 1e5 pour le bar
   * - ``pressure``
     - Une pression (Pa), un couple (tête, pied) ou une valeur par étage
   * - ``add_feed(étage, F, z, T)``
     - Alimentation liquide (mol/s). Sans ``T``, elle arrive à son ébullition. Plusieurs alimentations sont possibles.
   * - ``set_specs(distillat, reflux)``
     - Débits de tête et de reflux (mol/s)

Résultats : ``x_D``, ``x_B``, ``T`` et ``x`` par étage, ``QC``, ``QR`` (W), ``residual`` et ``status``.

Variante : tirer plus en tête
-----------------------------

.. code-block:: python

   # variante : débit de distillat
   for distillat in (2.0, 3.0, 4.0):
       c = distiller(distillat=distillat)
       recupere = distillat * c.x_D[0] / 3.0
       print(f"{distillat:.0f} mol/s : tête {100*c.x_D[0]:.1f} %, {100*recupere:.0f} % de l'isopropanol récupéré, "
             f"{c.QR/1e3:.0f} kW")

Sortie réelle :

.. code-block:: text

   2 mol/s : tête 66.2 %, 44 % de l'isopropanol récupéré, 322 kW
   3 mol/s : tête 65.8 %, 66 % de l'isopropanol récupéré, 362 kW
   4 mol/s : tête 65.3 %, 87 % de l'isopropanol récupéré, 403 kW

De 2 à 4 mol/s, on récupère presque deux fois plus d'alcool pour 25 % de chaleur en plus.

Pour tout récupérer, il faut plus d'étages, plus de reflux et un distillat plus grand :

.. code-block:: python

   c = distiller(etages=20, plateau=12, distillat=5.0, reflux=20.0)
   print(f"tête {100*c.x_D[0]:.1f} %, pied {100*c.x_B[0]:.4f} %, rebouilleur {c.QR/1e3:.0f} kW ({c.status})")

Sortie réelle :

.. code-block:: text

   tête 60.0 %, pied 0.0000 %, rebouilleur 1013 kW (converged)

Le pied est de l'eau pure. La tête s'appauvrit parce qu'on tire plus que nécessaire : à 4,3 mol/s, elle remonte à 68,7 %, tout
près de l'azéotrope, et le pied garde 0,8 % d'isopropanol.

Cas refusés
-----------

.. code-block:: python

   def alimentation_chaude():
       c = ActivityCoefficientColumn([I, W], 8, nrtl, antoine, pressure=101325.0)
       c.add_feed(5, 10.0, [0.30, 0.70], T=400.0)
       c.set_specs(3.0, 6.0)
       c.solve()

   essais = [
       ("alimentation vapeur", alimentation_chaude),
       ("couple manquant", lambda: ActivityCoefficientColumn(
           [I, W], 8, {}, antoine, pressure=101325.0)),
       ("distillat trop grand", lambda: distiller(distillat=12.0)),
       ("sans reflux", lambda: distiller(reflux=0.0)),
   ]
   for nom, essai in essais:
       try:
           essai()
           print(nom, ": accepté")
       except (ValueError, NotImplementedError) as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   alimentation vapeur : Alimentation a 400.00 K au-dessus de sa bulle (354.47 K) : le partage d'une alimentation diphasique ou vapeur n'est pas code dans cette colonne.
   couple manquant : Parametres NRTL manquants pour [('isopropanol', 'water')] : les fournir ou declarer le couple ideal avec des zeros.
   distillat trop grand : Distillat 12 mol/s hors de ]0, F = 10[
   sans reflux : Reflux nul ou negatif

Pièges
------

* **Lisez toujours** ``status``. Une colonne non convergée rend quand même des nombres. N'utilisez que ``'converged'``.
* **Temps de calcul.** Comptez moins d'une seconde pour 10 étages et une dizaine de secondes pour 20 étages quand un produit
  est presque pur.
* **Avant la version 202612231830**, ces colonnes à produit presque pur ne convergeaient pas. Mettez la bibliothèque à jour.
* **Étages théoriques.** Une vraie colonne demande plus de plateaux : divisez par l'efficacité.
* **Paramètres NRTL et Antoine** : prenez-les dans la même source, qui couvre vos températures.
* **Vapeur idéale** : à réserver aux faibles pressions.

Dans PyqtSimulator
------------------

Le nœud **« Colonne rigoureuse NRTL (RadFrac) »** est autonome. Il est rempli par défaut avec l'exemple validé ci-dessous.

Scène livrée : :doc:`../interface/scenes/colonne_ipa_eau_dmso_recuperation_du_solvant_aspen_radfrac_nrtl_luyben_2010`.

.. admonition:: Validation : Luyben et Chien 2010, chapitre 10, figure 10.14, p. 312
   :class: validation

   Deux colonnes Aspen Plus pour séparer l'isopropanol et l'eau avec du DMSO. Valeurs reprises du test
   ``test/Distillation/test_luyben_extractive_ipa_dmso.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 50 18 18 14

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Récupération du DMSO : eau en tête (mol/mol)
        - 0,999
        - 0,998992
        - 0
      * - Même colonne, condenseur
        - 820,89 kW
        - 817,9 kW
        - −0,4 %
      * - Même colonne, rebouilleur
        - 1 034,71 kW
        - 1 083,5 kW
        - +4,7 %
      * - Colonne extractive, condenseur
        - 893,14 kW
        - 905,5 kW
        - +1,4 %

   **Écart non expliqué par la source** : le rebouilleur de la colonne extractive ressort à 1 233,6 kW pour 1 499,57 publiés
   (−17,7 %). Il dépend de la température d'alimentation et du profil de pression, que le livre ne donne pas.

   **Non reproduit** : la trace de DMSO en tête de la première colonne, pour la même raison.

Voir aussi
----------

* :doc:`distillation` : colonne pour hydrocarbures (Peng-Robinson) ;
* :doc:`distillation_discontinue` : alambic et colonne en discontinu ;
* :doc:`decanteur_nrtl` : séparer deux liquides qui ne se mélangent pas.
