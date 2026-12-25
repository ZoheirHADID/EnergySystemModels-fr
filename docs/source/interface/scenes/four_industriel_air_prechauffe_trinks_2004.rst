.. _scene_four_industriel_air_prechauffe_trinks_2004:

Four industriel - air prechauffe (Trinks 2004)
==============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_four_industriel_air_prechauffe_trinks_2004.svg
   :alt: Scène Four industriel - air prechauffe (Trinks 2004)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Deux fours au gaz naturel. Le premier brûle avec de l'air préchauffé à 204 °C (400 °F), le second avec de l'air ambiant. Le nœud part de la chaleur utile et des pertes, et trouve la puissance des brûleurs.

**Nœuds employés** (5 nœuds, 2 liaisons) : Four industriel (puissance des brûleurs) ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Four industriel - air prechauffe (Trinks 2004)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le four à air préchauffé demande **25,09 MW** aux brûleurs (publié : 25,29), avec un rendement de 46,7 %. Le four à air ambiant en demande 3,02 (publié : 3,107), à 32,0 %. Les fumées sortent très chaudes dans les deux cas : sans préchauffage, les deux tiers du combustible partent à la cheminée ou dans les pertes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Four de craquage, air à 400 °F
     - Four industriel (puissance des brûleurs)
     - Débit de combustible (kg/s) = 0.45208 ; Puissance des brûleurs (PCS) (W) = 2.509e+07 ; Rendement (PCS) = 0.46723
   * - Four à sole mobile, air ambiant
     - Four industriel (puissance des brûleurs)
     - Débit de combustible (kg/s) = 0.054451 ; Puissance des brûleurs (PCS) (W) = 3.0221e+06 ; Rendement (PCS) = 0.32003
   * - Référence
     - Libelle
     - Texte = Trinks et al., Industrial Furnaces (6e éd., 2004), exemples 5.1 p. 201 et 7.1 p. 316, gaz naturel pris comme du méthane. ; Fumées 2 060 °F, air 400 °F, 5 % d'excès : 86,3 MBtu/h bruts (25,29 MW). ; Fumées 2 200 °F, air ambiant, 10 % d'excès : 10,6 MBtu/h (3,107 MW). ; La charge est saisie par sa chaleur utile (1 kg/s de 0 à 100 °C), la source ne donne que la puissance.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement (PCS) : 46.7 % ; Puissance des brûleurs (PCS) : 25.1 MW ; Chaleur reçue par la charge : 11.7 MW ; Débit de combustible : 0.452 kg/s ; Valeurs = 46.7 ; 25.1 ; 11.7 ; 0.452 ; Source = Four industriel (puissance des brûleurs)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement (PCS) : 32.0 % ; Puissance des brûleurs (PCS) : 3022 kW ; Chaleur reçue par la charge : 967.1 kW ; Débit de combustible : 0.054 kg/s ; Valeurs = 32.0 ; 3022 ; 967.1 ; 0.054 ; Source = Four industriel (puissance des brûleurs)

Validation
----------

**Exemples publiés rejoués : Trinks et al. 2004, exemples 5.1 p. 201 et 7.1 p. 316.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../002-thermodynamic_cycles/cheminee_four_economiseur`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_foyers.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
