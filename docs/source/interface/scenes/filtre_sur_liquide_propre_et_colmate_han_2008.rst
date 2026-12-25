.. _scene_filtre_sur_liquide_propre_et_colmate_han_2008:

Filtre sur liquide - propre et colmate (Han 2008)
=================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_filtre_sur_liquide_propre_et_colmate_han_2008.svg
   :alt: Scène Filtre sur liquide - propre et colmate (Han 2008)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une crépine de coefficient K = 20 sur une conduite de 10 cm, avec 14 L/s d'eau à 27 °C (Han 2008, p. 177). La même crépine est ensuite calculée avec 80 % de ses ouvertures bouchées, puis le filtre est dimensionné pour la même perte. La toile de 0,05 m² et la perte admissible de 50 kPa sont ajoutées à l'exemple.

**Nœuds employés** (12 nœuds, 9 liaisons) : Source_P_h ×3, Capteur ×3, Filtre sur liquide (existant) ×2, Afficheur multi-signaux ×2, Filtre sur liquide (dimensionnement), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Filtre sur liquide - propre et colmate (Han 2008)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Propre, la crépine perd **31,7 kPa**, soit 3,24 m d'eau comme le publie Han. Bouchée à 80 %, elle perd 34,8 kPa ; les 50 kPa admis seraient atteints à 91 % d'ouvertures bouchées. Le dimensionnement demande un Kv de **89,4 m³/h** (89,4 par l'équation 22b de Karassik). Réglages et pièges : :doc:`../../004-hydraulic/filtre_liquide`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Crépine K = 20, propre
     - Filtre sur liquide (existant)
     - Perte de charge (Pa) = 31666 ; Perte de charge du filtre propre (Pa) = 31666 ; Part due à l'encrassement (Pa) = 0
   * - Même crépine, toile bouchée à 80 %
     - Filtre sur liquide (existant)
     - Perte de charge (Pa) = 34812 ; Perte de charge du filtre propre (Pa) = 31666 ; Part due à l'encrassement (Pa) = 3145.7
   * - Kv et surface de toile
     - Filtre sur liquide (dimensionnement)
     - Kv nécessaire, filtre propre (m3/h) = 89.437 ; Surface totale de toile nécessaire (m2) = 0.020717 ; Surface ouverte correspondante (m2) = 0.010359
   * - Référence
     - Libelle
     - Texte = D. Han, Concise Hydraulics (2008), p. 177 : crépine K = 20, conduite de 10 cm, 14 L/s : 3,24 m d'eau. ; Idel'chik, Handbook of Hydraulic Resistance (2008), p. 598 : zeta = 82,0 pour une fraction ouverte de 0,10, ; celle d'une toile ouverte à 50 % et bouchée à 80 %. Toile de 0,05 m² et perte admissible de 50 kPa ajoutées.
   * - Sortie : Crépine K = 20, propre
     - Capteur
     - 27.0 °C ; 2.68 bar
   * - Sortie : Même crépine, toile bouchée à 80 %
     - Capteur
     - 27.0 °C ; 2.65 bar
   * - Sortie : Kv et surface de toile
     - Capteur
     - 27.0 °C ; 2.50 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Vitesse dans la conduite : 1.78 m/s ; Perte de charge : 31666 Pa ; Valeurs = 1.78 ; 31666 ; Source = Filtre sur liquide (existant)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Kv et surface de toile, kv nécessaire, filtre propre : 89.4 m³/h ; Même crépine, toile bouchée à 80 %, débit à la perte admissible : 16.7 kg/s ; Même crépine, toile bouchée à 80 %, coefficient de perte de la toile : 82.2 ; Même crépine, toile bouchée à 80 %, vitesse dans la conduite : 1.78 m/s ; Kv et surface de toile, surface ouverte / section de conduite : 1.32 ; Même crépine, toile bouchée à 80 %, colmatage à la perte admissible : 0.912 ; Valeurs = 89.4 ; 16.7 ; 82.2 ; 1.78 ; 1.32 ; 0.912 ; Source = Filtre sur liquide (dimensionnement), Filtre sur liquide (existant)

Validation
----------

**Exemples publiés rejoués : Han 2008, p. 177 ; Idel'chik 2008, p. 598.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../004-hydraulic/filtre_liquide`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_filtre_debitmetre_zno.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
