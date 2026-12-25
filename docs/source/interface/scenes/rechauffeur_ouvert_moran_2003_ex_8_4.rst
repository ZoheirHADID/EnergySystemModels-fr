.. _scene_rechauffeur_ouvert_moran_2003_ex_8_4:

Rechauffeur ouvert (Moran 2003 ex. 8.4)
=======================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_rechauffeur_ouvert_moran_2003_ex_8_4.svg
   :alt: Scène Rechauffeur ouvert (Moran 2003 ex. 8.4)
   :align: center
   :width: 589px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** réchauffeur ouvert 0,7 MPa, soutirage y = 0,1966

**Nœuds employés** (6 nœuds, 4 liaisons) : Source_P_h ×2, Mélangeur fluides, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Rechauffeur ouvert (Moran 2003 ex. 8.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** enthalpie de sortie h6 (kJ/kg) : **697,2** (publié : 697,2) ; débit mélangé (kg/s) : 1,000 (publié : 1,000).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Mélangeur - réchauffeur ouvert 0,7 MPa
     - Mélangeur fluides
     - T° sortie (°C) = 164.95 ; Débit mélangé (kg/s) = 1.0000 ; Enthalpie sortie (kJ/kg) = 697.202
   * - Référence
     - Libelle
     - Texte = Moran et al., Introduction to Thermal Systems Engineering (2003), Example 8.4 p. 204-206 ; Réchauffeur ouvert à 0,7 MPa : y = 0,1966 à 2832,8 kJ/kg + 0,8034 à 174,6 kJ/kg. ; Publié : liquide saturé en sortie, h6 = 697,22 kJ/kg.
   * - Sortie : Mélangeur
     - Capteur
     - 164.9 °C ; 7.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit mélangé : 1.00 kg/s ; Valeurs = 1.00 ; Source = Mélangeur fluides

Validation : ch. 8, Example 8.4 p. 204-206
------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — ch. 8, Example 8.4 p. 204-206 (clé de registre ``moran_2003``).

**L'exemple publié.** réchauffeur ouvert 0,7 MPa, soutirage y = 0,1966

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - enthalpie de sortie h6 (kJ/kg)
     - 697,2
     - **697,2**
     - **−0,00 %**
     - ± 0,01 %
   * - débit mélangé (kg/s)
     - 1,000
     - **1,000**
     - **+0,00 %**
     - ± 1e-07 %

**Écart connu du modèle, déclaré.** -2,6e-5 sur h6 : y publié arrondi à 4 chiffres.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
