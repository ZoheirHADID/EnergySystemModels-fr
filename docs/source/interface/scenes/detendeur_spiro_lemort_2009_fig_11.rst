.. _scene_detendeur_spiro_lemort_2009_fig_11:

Detendeur spiro (Lemort 2009 fig. 11)
=====================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_detendeur_spiro_lemort_2009_fig_11.svg
   :alt: Scène Detendeur spiro (Lemort 2009 fig. 11)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-123 10,03 bar / 142 °C, 2 296 tr/min, rapports de pression 3 à 10

**Nœuds employés** (18 nœuds, 15 liaisons) : Source ×5, Détendeur spiro ORC (Lemort) ×5, Capteur ×5, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Detendeur spiro (Lemort 2009 fig. 11)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** rendement isentropique au rapport 3 (lu sur la figure) : **0,5620** (publié : 0,5700) ; rendement isentropique au rapport 4 (lu sur la figure) : 0,6540 (publié : 0,6600) ; rendement isentropique au rapport 5 (lu sur la figure) : 0,6720 (publié : 0,6700). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de 1,4 % (rendement isentropique au rapport 3 (lu sur la figure)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - R-123 10,03 bar, 142 °C (1)
     - Source
     - Temp. effective (°C) = 142.000 ; Pression effective (bar) = 10.030
   * - Détendeur, rapport de pression 3
     - Détendeur spiro ORC (Lemort)
     - Débit (kg/s) = 0.0839 ; Puissance à l'arbre (kW) = 1.003 ; Rendement isentropique (-) = 0.562
   * - R-123 10,03 bar, 142 °C (2)
     - Source
     - Temp. effective (°C) = 142.000 ; Pression effective (bar) = 10.030
   * - Détendeur, rapport de pression 4
     - Détendeur spiro ORC (Lemort)
     - Débit (kg/s) = 0.0841 ; Puissance à l'arbre (kW) = 1.475 ; Rendement isentropique (-) = 0.654
   * - R-123 10,03 bar, 142 °C (3)
     - Source
     - Temp. effective (°C) = 142.000 ; Pression effective (bar) = 10.030
   * - Détendeur, rapport de pression 5
     - Détendeur spiro ORC (Lemort)
     - Débit (kg/s) = 0.0843 ; Puissance à l'arbre (kW) = 1.758 ; Rendement isentropique (-) = 0.672
   * - R-123 10,03 bar, 142 °C (4)
     - Source
     - Temp. effective (°C) = 142.000 ; Pression effective (bar) = 10.030
   * - Détendeur, rapport de pression 7
     - Détendeur spiro ORC (Lemort)
     - Débit (kg/s) = 0.0844 ; Puissance à l'arbre (kW) = 2.081 ; Rendement isentropique (-) = 0.660
   * - R-123 10,03 bar, 142 °C (5)
     - Source
     - Temp. effective (°C) = 142.000 ; Pression effective (bar) = 10.030
   * - Détendeur, rapport de pression 10
     - Détendeur spiro ORC (Lemort)
     - Débit (kg/s) = 0.0845 ; Puissance à l'arbre (kW) = 2.324 ; Rendement isentropique (-) = 0.626
   * - Référence
     - Libelle
     - Texte = Lemort, Quoilin, Cuevas & Lebrun, Appl. Therm. Eng. 29 (2009) 3094, Fig. 11 p. 3101 ; Paramètres Table 3 p. 3100 ; 2 296 tr/min ; R-123 à 10,03 bar / 142 °C. ; Rendement isentropique LU sur la courbe « + leakage » (+-0,01) : 0,57 / 0,66 / 0,67 / 0,66 / 0,625.
   * - Sortie : Détendeur, rapport de pression 3
     - Capteur
     - 108.5 °C ; 3.34 bar
   * - Sortie : Détendeur, rapport de pression 4
     - Capteur
     - 100.4 °C ; 2.51 bar
   * - Sortie : Détendeur, rapport de pression 5
     - Capteur
     - 95.5 °C ; 2.01 bar
   * - …
     - 
     - 4 autres nœuds non reproduits

Validation : Fig. 11 p. 3101, Table 3 p. 3100
---------------------------------------------

**Source.** V. Lemort, S. Quoilin, C. Cuevas, J. Lebrun, *Testing and modeling a scroll expander integrated into an Organic Rankine Cycle*, Applied Thermal Engineering 29(14-15) 3094-3102, 2009 — Fig. 11 p. 3101, Table 3 p. 3100 (clé de registre ``lemort_2009``).

**L'exemple publié.** R-123 10,03 bar / 142 °C, 2 296 tr/min, rapports de pression 3 à 10

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - rendement isentropique au rapport 3 (lu sur la figure)
     - 0,5700
     - **0,5620**
     - **−1,40 %**
     - ± 0,0100
   * - rendement isentropique au rapport 4 (lu sur la figure)
     - 0,6600
     - **0,6540**
     - **−0,91 %**
     - ± 0,0100
   * - rendement isentropique au rapport 5 (lu sur la figure)
     - 0,6700
     - **0,6720**
     - **+0,30 %**
     - ± 0,0100
   * - rendement isentropique au rapport 7 (lu sur la figure)
     - 0,6600
     - **0,6600**
     - **+0,00 %**
     - ± 0,0100
   * - rendement isentropique au rapport 10 (lu sur la figure)
     - 0,6250
     - **0,6260**
     - **+0,16 %**
     - ± 0,0100

**Écart connu du modèle, déclaré.** Valeurs publiées en figure seulement : tolérance de lecture 0,01, pas une validation fine ; les 39 points d'essai (Fig. 8-10) ne sont pas rejoués.

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
