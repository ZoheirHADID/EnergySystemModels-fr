.. _scene_four_a_methane_haydary_2019_ex_11_1:

Four a methane (Haydary 2019 ex. 11.1)
======================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_four_a_methane_haydary_2019_ex_11_1.svg
   :alt: Scène Four a methane (Haydary 2019 ex. 11.1)
   :align: center
   :width: 385px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** four à méthane sans récupération

**Nœuds employés** (3 nœuds, 1 liaisons) : Réacteur d'équilibre (Gibbs), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Four a methane (Haydary 2019 ex. 11.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance rendue (kW) : **−15 020** (publié : −15 008).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Four à méthane, fumées à 550 °C
     - Réacteur d'équilibre (Gibbs)
     - T d'équilibre (K) = 823.15 ; Puissance échangée (kW) = -15020.259 ; Espèce majoritaire = N2 (0.7182)
   * - Référence
     - Libelle
     - Texte = Haydary (2019), ch. 11, Example 11.1 p. 239-242, Table 11.2 ; Procédé 14 007,86 kW + pertes 1 MW ; air = 10 x CH4 ; « around 88 kmol/h (1 410 kg/h) ». ; Publié : puissance rendue 15 007,86 kW.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance échangée : -15.0 MW ; Valeurs = -15.0 ; Source = Réacteur d'équilibre (Gibbs)

Validation : ch. 11, Example 11.1 p. 241-242, Table 11.2
--------------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — ch. 11, Example 11.1 p. 241-242, Table 11.2 (clé de registre ``haydary_2019``).

**L'exemple publié.** four à méthane sans récupération

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance rendue (kW)
     - −15 008
     - **−15 020**
     - **+0,08 %**
     - ± 0,2 %

**Écart connu du modèle, déclaré.** 88 kmol/h est arrondi dans le livre : le bilan exact donne 87,93 kmol/h (+0,08 %).

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
