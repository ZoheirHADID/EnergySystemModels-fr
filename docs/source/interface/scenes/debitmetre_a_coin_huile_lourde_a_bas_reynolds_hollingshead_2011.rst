.. _scene_debitmetre_a_coin_huile_lourde_a_bas_reynolds_hollingshead_2011:

Debitmetre a coin - huile lourde a bas Reynolds (Hollingshead 2011)
===================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_debitmetre_a_coin_huile_lourde_a_bas_reynolds_hollingshead_2011.svg
   :alt: Scène Debitmetre a coin - huile lourde a bas Reynolds (Hollingshead 2011)
   :align: center
   :width: 581px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un débitmètre à coin (hauteur libre de 0,4 diamètre) sur une conduite de 15,41 cm qui transporte une huile lourde. La cellule lit 1,27 cm d'eau. La viscosité et la masse volumique de l'huile sont saisies dans le débitmètre : la source ne donne que la pression.

**Nœuds employés** (5 nœuds, 3 liaisons) : Source_P_h, Débitmètre à dP, bas Reynolds, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Debitmetre a coin - huile lourde a bas Reynolds (Hollingshead 2011)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** 124,5 Pa lus sur la cellule donnent **2,479 L/s** (publié : 2,475 L/s). Le Reynolds vaut 78 et le coefficient de décharge 0,66 (publié : 0,66). Voir :doc:`../../002-thermodynamic_cycles/comptage_mesure`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Débitmètre à coin, huile lourde
     - Débitmètre à dP, bas Reynolds
     - Débit-masse (kg/s) = 2.4793 ; Débit-volume (m3/s) = 0.0024793 ; Pression différentielle (Pa) = 124.54
   * - Référence
     - Libelle
     - Texte = Hollingshead et al., J. Petroleum Science and Engineering 78 (2011), p. 565 : coin H/D = 0,4, ; huile à 2,64e-4 m²/s, 1,27 cm d'eau : 2,475 L/s publié. La viscosité et la masse volumique (1 000 kg/m³) ; sont saisies dans le débitmètre ; la source ne porte que la pression. Perte permanente non publiée : ; la dP mesurée est saisie, c'est son maximum.
   * - Sortie : Débitmètre à coin, huile lourde
     - Capteur
     - 20.0 °C ; 3.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit-masse : 2.48 kg/s ; Débit-volume : 0.0025 m³/s ; Reynolds de conduite : 77.6 ; Coefficient de décharge : 0.661 ; Rapport des diamètres : 0.611 ; Valeurs = 2.48 ; 0.0025 ; 77.6 ; 0.661 ; 0.611 ; Source = Débitmètre à dP, bas Reynolds

Validation
----------

**Exemples publiés rejoués : Hollingshead et al. 2011, p. 565.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../002-thermodynamic_cycles/comptage_mesure`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_filtre_debitmetre_zno.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
