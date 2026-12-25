.. _scene_distillation_methode_courte_c3_c6_haydary_2019_ex_6_3:

Distillation - methode courte C3-C6 (Haydary 2019 ex. 6.3)
==========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_distillation_methode_courte_c3_c6_haydary_2019_ex_6_3.svg
   :alt: Scène Distillation - methode courte C3-C6 (Haydary 2019 ex. 6.3)
   :align: center
   :width: 361px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** C3/nC4/nC5/nC6 0,1/0,2/0,3/0,4 à 700 kPa, q = 0,8, R = 1,5 R_min, condenseur partiel

**Nœuds employés** (3 nœuds, 1 liaisons) : Colonne de distillation (méthode courte), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Distillation - methode courte C3-C6 (Haydary 2019 ex. 6.3)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** N_min (mesuré 5,554, -1,7 %) : **5,550** (publié : 5,651) ; R_min (mesuré 1,496, -2,6 %) : 1,496 (publié : 1,536) ; N (mesuré 10,60, -1,3 %) : 10,60 (publié : 10,74). Sur les 6 grandeurs comparées ci-dessous, le plus grand écart est de 2,6 % (R_min (mesuré 1,496, -2,6 %)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - C3-C6, 700 kPa, R = 1,5 R_min
     - Colonne de distillation (méthode courte)
     - N_min (étages) = 5.55 ; R_min (-) = 1.496 ; N (étages) = 10.60
   * - Référence
     - Libelle
     - Texte = Haydary 2019, Example 6.3 p. 129-131, Fig. 6.8 (HYSYS Short-Cut, PR) ; Clés nC4 0,05 au résidu / nC5 0,05 au distillat, q = 0,8, condenseur partiel. ; Publié : N_min 5,651 ; R_min 1,536 ; N 10,738 ; alimentation 6,116 ; ; condenseur 56,34 °C ; rebouilleur 122,4 °C.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rebouilleur : 442.7 kW ; Condenseur : 340.9 kW ; Étage d'alimentation (Kirkbride) : 6.04 ; N_min (étages) : 5.55 ; R_min : 1.50 ; Valeurs = 442.7 ; 340.9 ; 6.04 ; 5.55 ; 1.50 ; Source = Colonne de distillation (méthode courte)

Validation : ch. 6, éq. 6.13 et Example 6.3 p. 129-131, Fig. 6.8
----------------------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — ch. 6, éq. 6.13 et Example 6.3 p. 129-131, Fig. 6.8 (clé de registre ``haydary_2019``).

**L'exemple publié.** C3/nC4/nC5/nC6 0,1/0,2/0,3/0,4 à 700 kPa, q = 0,8, R = 1,5 R_min, condenseur partiel

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - N_min (mesuré 5,554, -1,7 %)
     - 5,651
     - **5,550**
     - **−1,79 %**
     - ± 2 %
   * - R_min (mesuré 1,496, -2,6 %)
     - 1,536
     - **1,496**
     - **−2,60 %**
     - ± 3 %
   * - N (mesuré 10,60, -1,3 %)
     - 10,74
     - **10,60**
     - **−1,29 %**
     - ± 1,5 %
   * - Étage d'alimentation Kirkbride (mesuré 6,04)
     - 6,116
     - **6,040**
     - **−1,24 %**
     - ± 0,1000
   * - T condenseur partiel (mesuré 56,36 °C)
     - 56,34
     - **56,36**
     - **+0,04 %**
     - ± 0,0500
   * - T rebouilleur (mesuré 122,38 °C)
     - 122,4
     - **122,4**
     - **−0,02 %**
     - ± 0,2000

**Écart connu du modèle, déclaré.** alpha au point de bulle de l'alimentation (N_min -1,7 %, R_min -2,6 %, étage d'alimentation -0,08) ; Q_c partiel -7,1 %, Q_r -3,8 % (CoolProp PR contre HYSYS PR).

**Conclusion.** Relevé du 2026-12-25 : les **6 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
