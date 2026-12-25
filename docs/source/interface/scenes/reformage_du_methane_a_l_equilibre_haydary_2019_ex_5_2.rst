.. _scene_reformage_du_methane_a_l_equilibre_haydary_2019_ex_5_2:

Reformage du methane a l'equilibre (Haydary 2019 ex. 5.2)
=========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reformage_du_methane_a_l_equilibre_haydary_2019_ex_5_2.svg
   :alt: Scène Reformage du methane a l'equilibre (Haydary 2019 ex. 5.2)
   :align: center
   :width: 384px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 90 kmol/h CH4 + 235 kmol/h H2O à 34 bar, équilibre à 900 °C

**Nœuds employés** (3 nœuds, 1 liaisons) : Réacteur d'équilibre (Gibbs), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Reformage du methane a l'equilibre (Haydary 2019 ex. 5.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** fraction molaire de H2 à 900 °C (lecture Fig. 5.15) : **0,5115** (publié : 0,5020) ; fraction molaire de H2O à 900 °C (lecture Fig. 5.15) : 0,2971 (publié : 0,3030) ; fraction molaire de CO à 900 °C (lecture Fig. 5.15) : 0,1060 (publié : 0,1030). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de 12 % (fraction molaire de CH4 à 900 °C (lecture Fig. 5.15)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Reformage CH4/H2O, 900 °C, 34 bar
     - Réacteur d'équilibre (Gibbs)
     - T d'équilibre (K) = 1173.15 ; Puissance échangée (kW) = 4347.059 ; Espèce majoritaire = H2 (0.5115)
   * - Référence
     - Libelle
     - Texte = Haydary 2019, Example 5.2 p. 108-109, Figure 5.15 p. 111 (HYSYS) ; 90 kmol/h CH4 + 235 kmol/h H2O, équilibre à 900 °C et 34 bar. ; Lu sur la figure : H2 0,50 ; H2O 0,30 ; CO 0,10 ; CO2 0,05 ; CH4 0,04.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance échangée : 4347 kW ; Valeurs = 4347 ; Source = Réacteur d'équilibre (Gibbs)

Validation : ch. 5, Example 5.2 p. 108-109, Fig. 5.15 p. 111
------------------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — ch. 5, Example 5.2 p. 108-109, Fig. 5.15 p. 111 (clé de registre ``haydary_2019``).

**L'exemple publié.** 90 kmol/h CH4 + 235 kmol/h H2O à 34 bar, équilibre à 900 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - fraction molaire de H2 à 900 °C (lecture Fig. 5.15)
     - 0,5020
     - **0,5115**
     - **+1,89 %**
     - ± 0,0120
   * - fraction molaire de H2O à 900 °C (lecture Fig. 5.15)
     - 0,3030
     - **0,2971**
     - **−1,96 %**
     - ± 0,0120
   * - fraction molaire de CO à 900 °C (lecture Fig. 5.15)
     - 0,1030
     - **0,1060**
     - **+2,93 %**
     - ± 0,0120
   * - fraction molaire de CO2 à 900 °C (lecture Fig. 5.15)
     - 0,0490
     - **0,0484**
     - **−1,29 %**
     - ± 0,0120
   * - fraction molaire de CH4 à 900 °C (lecture Fig. 5.15)
     - 0,0420
     - **0,0370**
     - **−11,82 %**
     - ± 0,0120

**Écart connu du modèle, déclaré.** Valeurs publiées lues sur un graphique (± 0,01). Ke du reformage à 900 °C : 1 491 bar² (NASA/Cantera) contre 1 202 (HYSYS, corrélation extrapolée au-delà de 426,85 °C).

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
