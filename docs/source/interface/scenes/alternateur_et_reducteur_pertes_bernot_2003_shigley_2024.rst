.. _scene_alternateur_et_reducteur_pertes_bernot_2003_shigley_2024:

Alternateur et reducteur - pertes (Bernot 2003, Shigley 2024)
=============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_alternateur_et_reducteur_pertes_bernot_2003_shigley_2024.svg
   :alt: Scène Alternateur et reducteur - pertes (Bernot 2003, Shigley 2024)
   :align: center
   :width: 627px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Les pertes d'un alternateur de 900 MW à pleine charge, puis à mi-charge et cos φ 1 (Techniques de l'Ingénieur D 3 552). À côté, une roue et vis de 3,4 kW en sortie, à 1 800 tr/min (Shigley, exemple 15-3).

**Nœuds employés** (7 nœuds, 4 liaisons) : Alternateur : rendement et réfrigérants ×2, Afficheur multi-signaux ×2, Source_P_h, Réducteur ou multiplicateur, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Alternateur et reducteur - pertes (Bernot 2003, Shigley 2024)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** À pleine charge, l'alternateur a un rendement de **98,79 %** (publié : 98,79 %) et cède 10,06 MW aux réfrigérants (publié : 9,97 MW). À mi-charge et cos φ 1 : 99,05 % (99,02 % lu sur la courbe). La roue et vis a un rendement de **81,8 %** (publié : 81,8 %) ; son bain d'huile monte à 74 °C (publié : 74 °C). Voir :doc:`../../012-electrical/alternateur` et :doc:`../../002-thermodynamic_cycles/reducteur_paliers`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Alternateur 900 MW, cos phi 0,9
     - Alternateur : rendement et réfrigérants
     - Rendement = 0.98788 ; Puissance à l'arbre (kW) = 9.1104e+05 ; Pertes totales (kW) = 11044
   * - Même machine, 450 MW, cos phi 1
     - Alternateur : rendement et réfrigérants
     - Rendement = 0.99049 ; Puissance à l'arbre (kW) = 4.5432e+05 ; Pertes totales (kW) = 4321.2
   * - Roue et vis, 1 800 tr/min
     - Réducteur ou multiplicateur
     - Rendement global = 0.81827 ; Rendement des dentures = 0.81827 ; Puissance d'entrée (kW) = 4.1738
   * - Référence
     - Libelle
     - Texte = Bernot et Heuillard, Alternateurs synchrones de grande puissance, D 3 552 (2003), tableau 1 p. 2 et figure 4 p. 8 : ; rendement 98,79 % à pleine charge, 99,02 % (lu sur la courbe) à 50 % et cos phi 1 ; 9 969 kW aux réfrigérants, ; 1 431 t/h d'eau pour 6 K. Budynas et Nisbett, Shigley (2024), exemple 15-3 p. 837 : rendement 0,818, ; pertes 1,02 hp (0,761 kW), bain d'huile à 166 °F (74,4 °C).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement : 98.8 % ; Puissance à l'arbre : 911.0 MW ; Puissance du rendement maximal à ce cos phi : 553.1 MW ; Pertes totales : 11.0 MW ; Chaleur aux réfrigérants : 10.1 MW ; Pertes d'excitation (rotor et excitatrice) : 3548 kW ; Valeurs = 98.8 ; 911.0 ; 553.1 ; 11.0 ; 10.1 ; 3548 ; Source = Alternateur : rendement et réfrigérants
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Même machine, 450 MW, cos phi 1, rendement : 99.0 % ; Roue et vis, 1 800 tr/min, rendement global : 81.8 % ; Même machine, 450 MW, cos phi 1, taux de charge S/Sn : 0.450 ; Même machine, 450 MW, cos phi 1, puissance du rendement maximal à ce cos phi : 614.6 MW ; Même machine, 450 MW, cos phi 1, puissance à l'arbre : 454.3 MW ; Roue et vis, 1 800 tr/min, pertes totales : 0.759 kW ; Valeurs = 99.0 ; 81.8 ; 0.450 ; 614.6 ; 454.3 ; 0.759 ; Source = Alternateur : rendement et réfrigérants, Réducteur ou multiplicateur

Validation
----------

**Exemples publiés rejoués : D 3 552 (2003), tableau 1 et figure 4 ; Shigley 2024, exemple 15-3.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../012-electrical/alternateur`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_recuperation_entrainement.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
