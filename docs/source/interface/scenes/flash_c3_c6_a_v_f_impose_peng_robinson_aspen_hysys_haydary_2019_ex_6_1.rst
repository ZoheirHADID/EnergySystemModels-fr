.. _scene_flash_c3_c6_a_v_f_impose_peng_robinson_aspen_hysys_haydary_2019_ex_6_1:

Flash C3-C6 a V-F impose, Peng-Robinson (Aspen HYSYS, Haydary 2019 ex. 6.1)
===========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_flash_c3_c6_a_v_f_impose_peng_robinson_aspen_hysys_haydary_2019_ex_6_1.svg
   :alt: Scène Flash C3-C6 a V-F impose, Peng-Robinson (Aspen HYSYS, Haydary 2019 ex. 6.1)
   :align: center
   :width: 524px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 100 kmol/h propane/n-butane/n-pentane/n-hexane 10/20/30/40 %, 7 bar, V/F = 0,2

**Nœuds employés** (4 nœuds, 2 liaisons) : Source, Flash multi-constituants, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Flash C3-C6 a V-F impose, Peng-Robinson (Aspen HYSYS, Haydary 2019 ex. 6.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** T du flash (°C) : **97,54** (publié : 97,34) ; y n-Propane : 0,2524 (publié : 0,2500) ; y n-Butane : 0,3112 (publié : 0,3100). Sur les 9 grandeurs comparées ci-dessous, le plus grand écart est de 3,2 % (x n-Propane).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Alimentation 100 kmol/h
     - Source
     - Temp. effective (°C) = 25.000 ; Pression effective (bar) = 7.000
   * - Flash C3-C6, V/F 0,2 à 7 bar (PR)
     - Flash multi-constituants
     - Etat du melange = diphasique ; Taux de vaporisation V/F (-) = 0.2000 ; Debit molaire vapeur = 20.0000
   * - Référence
     - Libelle
     - Texte = Haydary, Chemical Process Design and Simulation (Aspen Plus / Aspen HYSYS), Wiley 2019, ; Example 6.1 p. 126-127, Table 6.1 : HYSYS Peng-Robinson, V/F = 0,2 à 7 bar -> 97,34 °C. ; Ici : 97,54 °C (kij = 0) ; compositions identiques à l'arrondi publié.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Debit molaire liquide : 80.0 ; Valeurs = 80.0 ; Source = Flash multi-constituants

Validation : Example 6.1 p. 126-127, Table 6.1
----------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — Example 6.1 p. 126-127, Table 6.1 (clé de registre ``haydary_2019``).

**L'exemple publié.** 100 kmol/h propane/n-butane/n-pentane/n-hexane 10/20/30/40 %, 7 bar, V/F = 0,2

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - T du flash (°C)
     - 97,34
     - **97,54**
     - **+0,21 %**
     - ± 0,2500
   * - y n-Propane
     - 0,2500
     - **0,2524**
     - **+0,94 %**
     - ± 0,0050
   * - y n-Butane
     - 0,3100
     - **0,3112**
     - **+0,37 %**
     - ± 0,0050
   * - y n-Pentane
     - 0,2600
     - **0,2582**
     - **−0,71 %**
     - ± 0,0050
   * - y n-Hexane
     - 0,1800
     - **0,1783**
     - **−0,93 %**
     - ± 0,0050
   * - x n-Propane
     - 0,0600
     - **0,0619**
     - **+3,19 %**
     - ± 0,0050
   * - x n-Butane
     - 0,1700
     - **0,1722**
     - **+1,30 %**
     - ± 0,0050
   * - x n-Pentane
     - 0,3100
     - **0,3105**
     - **+0,15 %**
     - ± 0,0050
   * - x n-Hexane
     - 0,4600
     - **0,4554**
     - **−1,00 %**
     - ± 0,0050

**Écart connu du modèle, déclaré.** T +0,20 K (97,54 contre 97,34 °C) avec le PR de CoolProp, kij = 0 ; avec les kij ChemSep de thermo, -0,62 K : HYSYS est plus proche de kij = 0, le reste vient des constantes critiques de sa banque (non publiées). Réchauffeur (thermo PR) : 465,79 kW contre 465,46.

**Conclusion.** Relevé du 2026-12-25 : les **9 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
