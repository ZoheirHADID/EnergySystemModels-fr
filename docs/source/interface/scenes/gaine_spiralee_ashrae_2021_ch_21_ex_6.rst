.. _scene_gaine_spiralee_ashrae_2021_ch_21_ex_6:

Gaine spiralee (ASHRAE 2021 ch. 21 ex. 6)
=========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_gaine_spiralee_ashrae_2021_ch_21_ex_6.svg
   :alt: Scène Gaine spiralee (ASHRAE 2021 ch. 21 ex. 6)
   :align: center
   :width: 528px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** acier galvanisé spiralé 0,12 mm, 470 L/s, D 250 mm, 1,8 m

**Nœuds employés** (4 nœuds, 2 liaisons) : Source, Conduit aeraulique, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Gaine spiralee (ASHRAE 2021 ch. 21 ex. 6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** vitesse, publiée au dixième : **9,570** (publié : 9,600) ; résistance de la gaine (Pa) : 7,610 (publié : 7,700).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air standard 20 °C, 470 L/s
     - Source
     - Temp. effective (°C) = 20.000 ; Pression effective (bar) = 1.013
   * - Gaine spiralée galvanisée D 250, 1,8 m
     - Conduit aeraulique
     - Vitesse (m/s) = 9.5702 ; Reynolds (-) = 158302 ; Lambda (-) = 0.01915
   * - Référence
     - Libelle
     - Texte = ASHRAE Handbook Fundamentals 2021 (SI), ch. 21, Example 6 p. 21.6, Table 2 ; Acier galvanisé spiralé, rugosité 0,12 mm, 470 L/s, D = 250 mm, 1,8 m. ; Publié : V = 9,6 m/s ; résistance 7,7 Pa.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Reynolds : 158302 ; Vitesse : 9.57 m/s ; Lambda : 0.019 ; Perte de charge : 7.61 Pa ; Valeurs = 158302 ; 9.57 ; 0.019 ; 7.61 ; Source = Conduit aeraulique

Validation : ch. 21, Example 6 p. 21.6, Table 2
-----------------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-Fundamentals*, 2021 SI, 2021 — ch. 21, Example 6 p. 21.6, Table 2 (clé de registre ``ashrae_fundamentals_2021``).

**L'exemple publié.** acier galvanisé spiralé 0,12 mm, 470 L/s, D 250 mm, 1,8 m

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - vitesse, publiée au dixième
     - 9,600
     - **9,570**
     - **−0,31 %**
     - ± 0,0500
   * - résistance de la gaine (Pa)
     - 7,700
     - **7,610**
     - **−1,17 %**
     - ± 2 %

**Écart connu du modèle, déclaré.** Résistance 1,2 % sous la valeur publiée : le livre arrondit la vitesse à 9,6 m/s et n'énonce pas la viscosité (test/Reference/test_ashrae2021_duct_examples.py).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
