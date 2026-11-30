Nœud « Paroi composite » (op. 981)
===================================

.. figure:: ../images/param_compositewall.svg
   :alt: Paramétrage d'un mur composite — trois couches d'épaisseur e et de
         conductivité λ, convections he et hi, températures Te et Ti, et profil
         de température résultant dans l'épaisseur
   :width: 100%
   :align: center

   Ce que décrit le nœud : trois couches (épaisseur, conductivité), les deux
   températures d'air et les deux coefficients de convection. Le profil rouge
   est la température dans l'épaisseur ; la chute est brutale dans la couche
   isolante, où se prend l'essentiel de la résistance.

Le nœud **Paroi composite** calcule le flux traversant un mur multicouche, et
la température à chaque interface. C'est le frontend de la classe
:doc:`../001-heat_transfer/composite_wall_heat_transfer` ; cette page décrit le
**nœud** — ses champs, sa saisie de couches et ce qu'il publie.

Il est **autonome** : aucun port fluide, un seul résultat publié comme signal,
que l'on branche sur un afficheur ou une étude de pincement.

Les champs
----------

.. list-table::
   :header-rows: 1
   :widths: 30 50 20

   * - Champ
     - Rôle
     - Unité
   * - ``layers``
     - Les couches, de l'**extérieur vers l'intérieur**
     - mm | λ ou matériau
   * - ``ti`` / ``te``
     - Températures d'air intérieur et extérieur
     - °C
   * - ``area``
     - Surface de la paroi
     - m²
   * - ``hi`` / ``he``
     - Coefficients de convection côté intérieur / extérieur
     - W/m²·K
   * - ``hours``
     - Heures de fonctionnement par an ; **0** = pas d'énergie annuelle
     - h/an

La saisie des couches
---------------------

Le champ ``layers`` accepte une écriture compacte : les couches séparées par
``;``, chaque couche en ``épaisseur|λ`` (ou ``épaisseur|nom du matériau``) :

.. code-block:: text

   1|50 ; 20|0.04 ; 5|50

L'épaisseur est en **millimètres**, la conductivité en **W/m·K** — ou un nom de
matériau de la base. La valeur analysée ci-dessus donne bien, en mètres :
``[(0.001, 50.0), (0.02, 0.04), (0.005, 50.0)]``.

L'ordre compte : la première couche touche l'air **extérieur**, la dernière l'air
intérieur.

Exemple — le contrôle de la librairie
-------------------------------------

Tôle 1 mm + laine 20 mm (λ 0,04) + acier 5 mm, Ti 180 °C, Te 25 °C, A 50 m²,
he 15, hi 20, 6 000 h/an :

.. code-block:: text

   layers = 1|50 ; 20|0.04 ; 5|50
   ti = 180      te = 25      area = 50
   hi = 20       he = 15      hours = 6000

Le nœud publie ::

   Q          : 12565.1 W
   Q en kW    : 12.57
   energie/an : 75.4 MWh

soit **12,57 kW** et **75,4 MWh/an** — le contrôle publié de la librairie.

Ce que le nœud publie
---------------------

Sept signaux, lisibles par l'afficheur multi-signaux :

.. list-table::
   :header-rows: 1
   :widths: 34 40 26

   * - Signal
     - Libellé
     - Unité
   * - ``heat_loss_kW``
     - Déperdition
     - kW
   * - ``U_W_m2K``
     - Coefficient U
     - W/m²·K
   * - ``R_total``
     - Résistance totale
     - m²·K/W
   * - ``T_surface_ext_C``
     - Température de peau
     - °C
   * - ``T_surface_int_C``
     - Température face intérieure
     - °C
   * - ``heat_loss_MWh_per_year``
     - Énergie perdue
     - MWh/an

D'où son intérêt dans une scène : la déperdition peut alimenter une étude de
pincement, une facture ou un afficheur. Le coefficient U et les températures de
surface sont ceux que l'on cite dans un audit — les publier évite de recalculer
à la main.

.. note::

   **La conductivité est une donnée, pas une invention.** Le nœud reprend la
   table de matériaux de la classe — qui ne contient que des conductivités,
   chaque valeur étant sourcée. Aucun ρ·c_p n'y figure : l'inertie est
   optionnelle et demande la capacité volumique à l'appelant.

   En saisie compacte, préférez la **conductivité numérique** au nom de
   matériau : elle rend le calcul reproductible même si la base évolue.
