.. _scene_groupe_frigorifique_assemble_moran_2003_ex_8_5_a_8_7:

Groupe frigorifique assemble (Moran 2003 ex. 8.5 a 8.7)
=======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_groupe_frigorifique_assemble_moran_2003_ex_8_5_a_8_7.svg
   :alt: Scène Groupe frigorifique assemble (Moran 2003 ex. 8.5 a 8.7)
   :align: center
   :width: 539px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-134a 0,08 kg/s : 0 / 26 °C idéal ; -10 °C / 9 bar idéal ; -10 °C / 9 bar, 80 %, liquide 30 °C

**Nœuds employés** (6 nœuds, 3 liaisons) : Groupe froid (cycle) ×3, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Groupe frigorifique assemble (Moran 2003 ex. 8.5 a 8.7)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance du compresseur (kW) : **1,409** (publié : 1,400) ; puissance frigorifique (kW, 3.67 tonnes publiées) : 13,01 (publié : 12,91) ; COP frigorifique : 9,236 (publié : 9,240). Sur les 9 grandeurs comparées ci-dessous, le plus grand écart est de 0,8 % (puissance frigorifique (kW, 3.67 tonnes publiées)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Groupe 8.5 : 0 / 26 °C, idéal
     - Groupe froid (cycle)
     - COP chauffage (-) = 10.236 ; EER froid (-) = 9.236 ; Q évaporateur (kW) = 13.010
   * - Groupe 8.6 : -10 °C / 9 bar, idéal
     - Groupe froid (cycle)
     - COP chauffage (-) = 5.575 ; EER froid (-) = 4.575 ; Q évaporateur (kW) = 11.431
   * - Groupe 8.7 : -10 °C / 9 bar, 80 %, liquide 30 °C
     - Groupe froid (cycle)
     - COP chauffage (-) = 4.867 ; EER froid (-) = 3.867 ; Q évaporateur (kW) = 12.076
   * - Référence
     - Libelle
     - Texte = Moran & Shapiro 2003, Examples 8.5 à 8.7 p. 212-216 : R-134a, 0,08 kg/s, groupe assemblé ; (évaporateur, compresseur, désurchauffeur, condenseur, détendeur de Chiller.Object). ; Publié : W = 1,4 / 2,48 / 3,1 kW ; Q = 3,67 / 3,23 / 3,41 tonnes ; COP = 9,24 / 4,57 / 3,86.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP chauffage : 10.2 ; EER froid : 9.24 ; Q condenseur : 14.4 kW ; Q évaporateur : 13.0 kW ; W compresseur : 1.41 kW ; Valeurs = 10.2 ; 9.24 ; 14.4 ; 13.0 ; 1.41 ; Source = Groupe froid (cycle)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Groupe 8.6 : -10 °C / 9 bar, idéal, EER froid : 4.58 ; Groupe 8.7 : -10 °C / 9 bar, 80 %…, EER froid : 3.87 ; Groupe 8.7 : -10 °C / 9 bar, 80 %…, Q évaporateur : 12.1 kW ; Groupe 8.6 : -10 °C / 9 bar, idéal, Q évaporateur : 11.4 kW ; Groupe 8.7 : -10 °C / 9 bar, 80 %…, W compresseur : 3.12 kW ; Groupe 8.6 : -10 °C / 9 bar, idéal, W compresseur : 2.50 kW ; Valeurs = 4.58 ; 3.87 ; 12.1 ; 11.4 ; 3.12 ; 2.50 ; Source = Groupe froid (cycle), Groupe froid (cycle)

Validation : ch. 8, Examples 8.5, 8.6, 8.7 p. 212-216
-----------------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — ch. 8, Examples 8.5, 8.6, 8.7 p. 212-216 (clé de registre ``moran_2003``).

**L'exemple publié.** R-134a 0,08 kg/s : 0 / 26 °C idéal ; -10 °C / 9 bar idéal ; -10 °C / 9 bar, 80 %, liquide 30 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance du compresseur (kW)
     - 1,400
     - **1,409**
     - **+0,64 %**
     - ± 1 %
   * - puissance frigorifique (kW, 3.67 tonnes publiées)
     - 12,91
     - **13,01**
     - **+0,80 %**
     - ± 1 %
   * - COP frigorifique
     - 9,240
     - **9,236**
     - **−0,04 %**
     - ± 0,3 %
   * - puissance du compresseur (kW)
     - 2,480
     - **2,498**
     - **+0,73 %**
     - ± 1 %
   * - puissance frigorifique (kW, 3.23 tonnes publiées)
     - 11,36
     - **11,43**
     - **+0,64 %**
     - ± 1 %
   * - COP frigorifique
     - 4,570
     - **4,575**
     - **+0,11 %**
     - ± 0,3 %
   * - puissance du compresseur (kW)
     - 3,100
     - **3,123**
     - **+0,74 %**
     - ± 1 %
   * - puissance frigorifique (kW, 3.41 tonnes publiées)
     - 11,99
     - **12,08**
     - **+0,70 %**
     - ± 1 %
   * - COP frigorifique
     - 3,860
     - **3,867**
     - **+0,18 %**
     - ± 0,3 %

**Écart connu du modèle, déclaré.** Tables R-134a du livre contre CoolProp ; W et Q publiés à 2 ou 3 chiffres. Ex. 8.5 : Q +0,8 %.

**Conclusion.** Relevé du 2026-12-25 : les **9 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
