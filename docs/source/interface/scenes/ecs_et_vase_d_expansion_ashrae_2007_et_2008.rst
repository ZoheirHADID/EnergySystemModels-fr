.. _scene_ecs_et_vase_d_expansion_ashrae_2007_et_2008:

ECS et vase d'expansion (ASHRAE 2007 et 2008)
=============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_ecs_et_vase_d_expansion_ashrae_2007_et_2008.svg
   :alt: Scène ECS et vase d'expansion (ASHRAE 2007 et 2008)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 198 personnes, pointe de 60 min ; réseau de 10 m³ de 4 à 104 °C

**Nœuds employés** (5 nœuds, 2 liaisons) : Afficheur multi-signaux ×2, Ballon ECS (dimensionnement), Vase d'expansion (dimensionnement), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > ECS et vase d'expansion (ASHRAE 2007 et 2008)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** volume puisé (L) : **3 604** (publié : 3 604) ; ballon (L) : 5 148 (publié : 5 149) ; puissance (W) : 240 980 (publié : 240 000). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 0,41 % (puissance (W)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Ballon ECS, 198 personnes
     - Ballon ECS (dimensionnement)
     - Volume puisé pendant la pointe (L) = 3603.6 ; Puissance absorbée par le producteur (W) = 2.4098e+05 ; Volume du ballon (L) = 5148
   * - Vase à membrane, 10 m³
     - Vase d'expansion (dimensionnement)
     - Volume du vase (m3) = 1.1742 ; Volume d'expansion net (m3) = 0.4349 ; Dilatation nette = 0.04349
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Applications 2007 (SI), ch. 49, ex. 1 p. 49.15, table 9, pointe de 60 min : ; 3604 L puisés, 240 kW, ballon 5149 L. ; ASHRAE HVAC Systems and Equipment 2008 (SI), ch. 12, ex. 1 p. 12.6 : vase 1,17 m³.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance absorbée par le producteur : 241.0 kW ; Volume du ballon : 5148 L ; Volume puisé pendant la pointe : 3604 L ; Valeurs = 241.0 ; 5148 ; 3604 ; Source = Ballon ECS (dimensionnement)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Volume du vase : 1.17 m³ ; Volume d'expansion net : 0.435 m³ ; Dilatation nette : 0.043 ; Valeurs = 1.17 ; 0.435 ; 0.043 ; Source = Vase d'expansion (dimensionnement)

Validation : S&E 2008 ch. 12 ex. 1 p. 12.6 ; Applications 2007 ch. 49 ex. 1 p. 49.15
------------------------------------------------------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-HVAC Systems and Equipment*, 2008 SI, 2008 — S&E 2008 ch. 12 ex. 1 p. 12.6 ; Applications 2007 ch. 49 ex. 1 p. 49.15 (clé de registre ``ashrae_hvac_systems_equipment_2008``).

**L'exemple publié.** 198 personnes, pointe de 60 min ; réseau de 10 m³ de 4 à 104 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - volume puisé (L)
     - 3 604
     - **3 604**
     - **−0,01 %**
     - ± 0,6000
   * - ballon (L)
     - 5 149
     - **5 148**
     - **−0,02 %**
     - ± 1,000
   * - puissance (W)
     - 240 000
     - **240 980**
     - **+0,41 %**
     - ± 1,2 %
   * - vase (m³)
     - 1,170
     - **1,174**
     - **+0,36 %**
     - ± 0,0050

**Écart connu du modèle, déclaré.** Puissance ECS : la source arrondit le débit avant de calculer (jusqu'à 1,2 %).

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
