.. _scene_cycle_de_brayton_ideal_moran_2003_ex_9_3:

Cycle de Brayton ideal (Moran 2003 ex. 9.3)
===========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cycle_de_brayton_ideal_moran_2003_ex_9_3.svg
   :alt: Scène Cycle de Brayton ideal (Moran 2003 ex. 9.3)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** air 100 kPa / 300 K, 5 m3/s, rapport 10, 1 400 K

**Nœuds employés** (9 nœuds, 9 liaisons) : Capteur ×3, Source, Compresseur, Heater_Cooler, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Cycle de Brayton ideal (Moran 2003 ex. 9.3)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** rendement thermique : **0,4567** (publié : 0,4570) ; rapport des travaux (bwr) : 0,3959 (publié : 0,3960) ; puissance nette (kW) : 2 482 (publié : 2 481).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Source
     - Source
     - Temp. effective (°C) = 26.850 ; Pression effective (bar) = 1.000
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 1626.835 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 301.30
   * - Chambre
     - Heater_Cooler
     - Qth(kW) = 5435.845 ; Temp. sortie (°C) = 1126.85 ; Débit (kg/h) = 20905.200
   * - Turbine
     - Turbine
     - Q_turb(kW) = 4109.147 ; Temp. isentrop. (°C) = 514.56
   * - Référence
     - Libelle
     - Texte = Moran & Shapiro 2003, Example 9.3 p. 238-240 : air-standard idéal, ; 100 kPa, 300 K, 5 m3/s, rapport de pression 10, entrée turbine 1 400 K. ; Publié : rendement 45,7 % ; bwr 0,396 ; W net 2 481 kW.
   * - Sortie : Compresseur
     - Capteur
     - 301.3 °C ; 10.00 bar
   * - Sortie : Chambre
     - Capteur
     - 1126.8 °C ; 10.00 bar
   * - Sortie : Turbine
     - Capteur
     - 514.6 °C ; 1.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement du cycle : 45.7 % ; Compresseur : 1627 kW ; Turbine : 4109 kW ; Chambre : 5436 kW ; Valeurs = 45.7 ; 1627 ; 4109 ; 5436 ; Source = Compresseur, Turbine, Heater_Cooler

Validation : ch. 9, Example 9.3 p. 238-240
------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — ch. 9, Example 9.3 p. 238-240 (clé de registre ``moran_2003``).

**L'exemple publié.** air 100 kPa / 300 K, 5 m3/s, rapport 10, 1 400 K

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - rendement thermique
     - 0,4570
     - **0,4567**
     - **−0,08 %**
     - ± 0,0010
   * - rapport des travaux (bwr)
     - 0,3960
     - **0,3959**
     - **−0,02 %**
     - ± 0,0010
   * - puissance nette (kW)
     - 2 481
     - **2 482**
     - **+0,05 %**
     - ± 0,2 %

**Écart connu du modèle, déclaré.** Table A-22 du livre (air, cp variable) contre CoolProp.

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
