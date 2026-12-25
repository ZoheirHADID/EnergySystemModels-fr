.. _scene_gazeification_rdf_oxygene_vapeur_haydary_2019_ex_14_3:

Gazeification RDF oxygene-vapeur (Haydary 2019 ex. 14.3)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_gazeification_rdf_oxygene_vapeur_haydary_2019_ex_14_3.svg
   :alt: Scène Gazeification RDF oxygene-vapeur (Haydary 2019 ex. 14.3)
   :align: center
   :width: 385px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** RDF 15 t/h, O2/RDF 0,75, vapeur/RDF 0,25, équilibre de Gibbs à 946,52 °C, 1,01 bar

**Nœuds employés** (3 nœuds, 1 liaisons) : Réacteur d'équilibre (Gibbs), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Gazeification RDF oxygene-vapeur (Haydary 2019 ex. 14.3)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** CO du gaz brut (kg/h) : **11 554** (publié : 11 548) ; H2 du gaz brut (kg/h) : 939,6 (publié : 940,1) ; CO2 du gaz brut (kg/h) : 9 430 (publié : 9 441). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 0,11 % (CO2 du gaz brut (kg/h)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Gazéifieur RDF O2/vapeur, RGibbs 946,52 °C
     - Réacteur d'équilibre (Gibbs)
     - T d'équilibre (K) = 1219.67 ; Puissance échangée (kW) = -24512.563 ; Espèce majoritaire = H2 (0.3212)
   * - Référence
     - Libelle
     - Texte = Haydary 2019, Example 14.3, Table 14.10 p. 338-339 : ; RDF 15 000 kg/h, O2/RDF 0,75, vapeur/RDF 0,25, 1,01 bar, RGibbs 946,52 °C. ; Publié (INT-S4) : CO 11 547,61 ; H2 940,12 ; CO2 9 440,62 kg/h.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance échangée : -24.5 MW ; Valeurs = -24.5 ; Source = Réacteur d'équilibre (Gibbs)

Validation : Example 14.3, Table 14.10 p. 338-339
-------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — Example 14.3, Table 14.10 p. 338-339 (clé de registre ``haydary_2019``).

**L'exemple publié.** RDF 15 t/h, O2/RDF 0,75, vapeur/RDF 0,25, équilibre de Gibbs à 946,52 °C, 1,01 bar

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - CO du gaz brut (kg/h)
     - 11 548
     - **11 554**
     - **+0,05 %**
     - ± 0,2 %
   * - H2 du gaz brut (kg/h)
     - 940,1
     - **939,6**
     - **−0,05 %**
     - ± 0,2 %
   * - CO2 du gaz brut (kg/h)
     - 9 441
     - **9 430**
     - **−0,11 %**
     - ± 0,2 %
   * - H2O du gaz brut (kg/h)
     - 6 310
     - **6 314**
     - **+0,07 %**
     - ± 0,2 %

**Écart connu du modèle, déclaré.** Écarts ≤ 0,11 % (données NASA contre Aspen). H lié à H2S publié retiré de l'alimentation (soufre absent de gri30) ; carbone solide non proposé (C = 0 chez Aspen).

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
