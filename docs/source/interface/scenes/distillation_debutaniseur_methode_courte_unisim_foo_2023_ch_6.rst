.. _scene_distillation_debutaniseur_methode_courte_unisim_foo_2023_ch_6:

Distillation - debutaniseur methode courte (UniSim, Foo 2023 ch. 6)
===================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_distillation_debutaniseur_methode_courte_unisim_foo_2023_ch_6.svg
   :alt: Scène Distillation - debutaniseur methode courte (UniSim, Foo 2023 ch. 6)
   :align: center
   :width: 360px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 100 kmol/h iC4/nC4/iC5/nC5/nC6/nC7 10/30/10/15/20/15 %, bulle, 525 kPa, 90 % nC4 au distillat, 90 % iC5 au résidu, R = 1,5 R_min

**Nœuds employés** (3 nœuds, 1 liaisons) : Colonne de distillation (méthode courte), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Distillation - debutaniseur methode courte (UniSim, Foo 2023 ch. 6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** N_min (6,477 mesuré) : **6,480** (publié : 6,454) ; N (12,66 mesuré) : 12,66 (publié : 12,50) ; R = 1,5 R_min (1,682 mesuré) : 1,682 (publié : 1,690). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 1,3 % (N (12,66 mesuré)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Débutaniseur 525 kPa (PR), R = 1,5 R_min
     - Colonne de distillation (méthode courte)
     - N_min (étages) = 6.48 ; R_min (-) = 1.121 ; N (étages) = 12.66
   * - Référence
     - Libelle
     - Texte = Foo (éd.), Chemical Engineering Process Simulation, 2e éd., Elsevier 2023, ; ch. 6, Table 6.1 p. 128 et Fig. 6.6 p. 133 (UniSim Design, Peng-Robinson). ; Publié : N_min 6,454 ; N 12,5 ; R 1,69 ; condenseur 50 °C (Table 6.2).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rebouilleur : 630.5 kW ; Condenseur : 555.8 kW ; Étage d'alimentation (Kirkbride) : 6.74 ; N_min (étages) : 6.48 ; R_min : 1.12 ; Valeurs = 630.5 ; 555.8 ; 6.74 ; 6.48 ; 1.12 ; Source = Colonne de distillation (méthode courte)

Validation : ch. 6, Table 6.1 p. 128, Fig. 6.6 p. 133, Table 6.2 p. 135
-----------------------------------------------------------------------

**Source.** D. C. Y. Foo (ed.), *Chemical Engineering Process Simulation*, 2e (Elsevier), ISBN 978-0-323-90168-0, 2023 — ch. 6, Table 6.1 p. 128, Fig. 6.6 p. 133, Table 6.2 p. 135 (clé de registre ``foo_2023_ceps``).

**L'exemple publié.** 100 kmol/h iC4/nC4/iC5/nC5/nC6/nC7 10/30/10/15/20/15 %, bulle, 525 kPa, 90 % nC4 au distillat, 90 % iC5 au résidu, R = 1,5 R_min

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - N_min (6,477 mesuré)
     - 6,454
     - **6,480**
     - **+0,40 %**
     - ± 0,5 %
   * - N (12,66 mesuré)
     - 12,50
     - **12,66**
     - **+1,28 %**
     - ± 1,5 %
   * - R = 1,5 R_min (1,682 mesuré)
     - 1,690
     - **1,682**
     - **−0,46 %**
     - ± 0,6 %
   * - T condenseur estimée (49,65 °C mesuré)
     - 50,00
     - **49,65**
     - **−0,70 %**
     - ± 0,5000

**Écart connu du modèle, déclaré.** N_min +0,36 %, R -0,47 %, N +1,3 % : alpha constants pris au point de bulle de l'alimentation (CoolProp PR, kij = 0) ; UniSim ne publie pas les siens. Étage d'alimentation (6,6) non calculé : Kirkbride non détenu.

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
