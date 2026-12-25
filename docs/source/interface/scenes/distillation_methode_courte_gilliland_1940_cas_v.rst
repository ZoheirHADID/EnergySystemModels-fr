.. _scene_distillation_methode_courte_gilliland_1940_cas_v:

Distillation - methode courte (Gilliland 1940 cas V)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_distillation_methode_courte_gilliland_1940_cas_v.svg
   :alt: Scène Distillation - methode courte (Gilliland 1940 cas V)
   :align: center
   :width: 360px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** benzène / toluène 0,55 -> 0,95 / 0,05, liquide saturé

**Nœuds employés** (3 nœuds, 1 liaisons) : Colonne de distillation (méthode courte), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Distillation - methode courte (Gilliland 1940 cas V)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** R_min (Underwood + alpha CoolProp PR : 1,0175) : **1,018** (publié : 1,000).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Benzène / toluène, cas V
     - Colonne de distillation (méthode courte)
     - N_min (étages) = 6.63 ; R_min (-) = 1.018 ; N (étages) = 16.42
   * - Référence
     - Libelle
     - Texte = Gilliland, Ind. Eng. Chem. 32 (1940) 1220, Tableau I, cas V ; Benzène 0,55 -> distillat 0,95 / résidu 0,05, liquide saturé. ; Publié : R_min = 1,0.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rebouilleur : 455.2 kW ; Condenseur : 448.4 kW ; Étage d'alimentation (Kirkbride) : 7.85 ; N_min (étages) : 6.63 ; R_min : 1.02 ; Valeurs = 455.2 ; 448.4 ; 7.85 ; 6.63 ; 1.02 ; Source = Colonne de distillation (méthode courte)

Validation : Tableau I, cas V
-----------------------------

**Source.** E. Gilliland, *Multicomponent Rectification Estimation of the Number of Theoretical Plates as a Function of the Reflux Ratio*, Industrial & Engineering Chemistry 32(9), 1220-1223, 1940 — Tableau I, cas V (clé de registre ``gilliland_1940``).

**L'exemple publié.** benzène / toluène 0,55 -> 0,95 / 0,05, liquide saturé

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - R_min (Underwood + alpha CoolProp PR : 1,0175)
     - 1,000
     - **1,018**
     - **+1,80 %**
     - ± 2,5 %

**Écart connu du modèle, déclaré.** R_min 1,0175 contre 1,0 publié : volatilité relative CoolProp PR, documentée dans Distillation.ShortcutColumn.

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
