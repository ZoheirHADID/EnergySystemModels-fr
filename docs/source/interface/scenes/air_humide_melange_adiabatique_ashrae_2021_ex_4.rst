.. _scene_air_humide_melange_adiabatique_ashrae_2021_ex_4:

Air humide - melange adiabatique (ASHRAE 2021 ex. 4)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_air_humide_melange_adiabatique_ashrae_2021_ex_4.svg
   :alt: Scène Air humide - melange adiabatique (ASHRAE 2021 ex. 4)
   :align: center
   :width: 475px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 2 m³/s d'air à 4 °C sec / 2 °C humide + 6,25 m³/s à 25 °C / 50 % HR

**Nœuds employés** (5 nœuds, 3 liaisons) : Air Supply ×2, Mélangeur d'air, Capteur air humide, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Air humide - melange adiabatique (ASHRAE 2021 ex. 4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs publiées et celles que la scène affiche sont comparées dans la section *Validation* ci-dessous.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air extérieur 4 °C sec / 2 °C humide, 2 m³/s
     - Air Supply
     - Teneur en eau (g/kg as) = 3.5530 ; Enthalpie (kJ/kg as) = 12.9360 ; Débit d'air sec (kg/s) = 2.53287
   * - Air recyclé 25 °C, 50 % HR, 6,25 m³/s
     - Air Supply
     - Teneur en eau (g/kg as) = 9.8820 ; Enthalpie (kJ/kg as) = 50.3240 ; Débit d'air sec (kg/s) = 7.28401
   * - t3 (publié 19,5 °C)
     - Capteur air humide
     - 19.63 °C
   * - Référence
     - Libelle
     - Texte = ASHRAE Handbook Fundamentals 2021 (SI), ch. 1, Example 4 p. 1.14 ; Publié : t3 = 19,5 °C sec, t3\* = 14,6 °C humide (lus à la règle ; sur l'abaque, d'où la tolérance de 0,3 °C).

Validation : ch. 1, Example 4 p. 1.14
-------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-Fundamentals*, 2021 SI, 2021 — ch. 1, Example 4 p. 1.14 (clé de registre ``ashrae_fundamentals_2021``).

**L'exemple publié.** 2 m³/s d'air à 4 °C sec / 2 °C humide + 6,25 m³/s à 25 °C / 50 % HR

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - t3 lu à la règle sur l'abaque (l'exemple le dit)
     - 19,50
     - **19,63**
     - **+0,67 %**
     - ± 0,3000

**Conclusion.** Relevé du 2026-12-10 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
