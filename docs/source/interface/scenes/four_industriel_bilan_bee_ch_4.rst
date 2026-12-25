.. _scene_four_industriel_bilan_bee_ch_4:

Four industriel - bilan (BEE ch. 4)
===================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_four_industriel_bilan_bee_ch_4.svg
   :alt: Scène Four industriel - bilan (BEE ch. 4)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** four à fioul, 6 t/h d'acier de 40 à 1340 °C

**Nœuds employés** (5 nœuds, 2 liaisons) : Afficheur multi-signaux ×2, Four industriel (bilan), Four industriel (puissance des brûleurs), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Four industriel - bilan (BEE ch. 4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** rendement direct : **0,2544** (publié : 0,2543) ; rendement indirect : 0,2442 (publié : 0,2402) ; fioul (kg/s) : 0,1055 (publié : 0,1022).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Four de réchauffage 6 t/h
     - Four industriel (bilan)
     - Rendement direct (PCS) = 0.25435 ; Rendement indirect (PCS) = 0.24415 ; Direct moins indirect = 0.010196
   * - Fioul nécessaire
     - Four industriel (puissance des brûleurs)
     - Débit de combustible (kg/s) = 0.10546 ; Puissance des brûleurs (PCS) (W) = 4.4156e+06 ; Rendement (PCS) = 0.24653
   * - Référence
     - Libelle
     - Texte = BEE, Energy Efficiency in Thermal Utilities, ch. 4 p. 99-104 : acier 40 -> 1340 °C, ; 368 kg/h de fioul. Publié : rendement direct 25,43 %, indirect 24,02 %.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement direct (PCS) : 25.4 % ; Rendement indirect (PCS) : 24.4 % ; Chaleur reçue par la charge : 1089 kW ; Direct moins indirect : 0.010 ; Valeurs = 25.4 ; 24.4 ; 1089 ; 0.010 ; Source = Four industriel (bilan)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement (PCS) : 24.7 % ; Puissance des brûleurs (PCS) : 4416 kW ; Chaleur reçue par la charge : 1089 kW ; Débit de combustible : 0.105 kg/s ; Valeurs = 24.7 ; 4416 ; 1089 ; 0.105 ; Source = Four industriel (puissance des brûleurs)

Validation : ch. 4 p. 99-104
----------------------------

**Source.** Bureau of Energy Efficiency, *Energy Efficiency in Thermal Utilities*, BEE, Inde, 2016 — ch. 4 p. 99-104 (clé de registre ``bee_thermal_utilities_2016``).

**L'exemple publié.** four à fioul, 6 t/h d'acier de 40 à 1340 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - rendement direct
     - 0,2543
     - **0,2544**
     - **+0,02 %**
     - ± 0,0001
   * - rendement indirect
     - 0,2402
     - **0,2442**
     - **+1,64 %**
     - ± 0,0060
   * - fioul (kg/s)
     - 0,1022
     - **0,1055**
     - **+3,17 %**
     - ± 5 %

**Écart connu du modèle, déclaré.** Pertes par les ouvertures 5,09 % contre 5,56 : la source lit 36 kcal/(cm²·h) sur une figure, Stefan-Boltzmann donne 33,0 à 1340 °C.

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
