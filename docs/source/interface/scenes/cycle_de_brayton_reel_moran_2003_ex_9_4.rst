.. _scene_cycle_de_brayton_reel_moran_2003_ex_9_4:

Cycle de Brayton reel (Moran 2003 ex. 9.4)
==========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cycle_de_brayton_reel_moran_2003_ex_9_4.svg
   :alt: Scène Cycle de Brayton reel (Moran 2003 ex. 9.4)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** idem 9.3, compresseur et turbine à 80 %

**Nœuds employés** (9 nœuds, 9 liaisons) : Capteur ×3, Source, Compresseur, Heater_Cooler, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Cycle de Brayton reel (Moran 2003 ex. 9.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** rendement thermique : **0,2493** (publié : 0,2490) ; rapport des travaux (bwr) : 0,6186 (publié : 0,6180) ; puissance nette (kW) : 1 254 (publié : 1 254).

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
     - Q_comp(kW) = 2033.544 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 367.64
   * - Chambre
     - Heater_Cooler
     - Qth(kW) = 5029.136 ; Temp. sortie (°C) = 1126.85 ; Débit (kg/h) = 20905.200
   * - Turbine
     - Turbine
     - Q_turb(kW) = 3287.318 ; Temp. isentrop. (°C) = 514.56
   * - Référence
     - Libelle
     - Texte = Moran & Shapiro 2003, Example 9.4 p. 242-243 : idem 9.3, ; rendements isentropiques du compresseur et de la turbine 80 %. ; Publié : rendement 24,9 % ; bwr 0,618 ; W net 1 254 kW.
   * - Sortie : Compresseur
     - Capteur
     - 367.6 °C ; 10.00 bar
   * - Sortie : Chambre
     - Capteur
     - 1126.8 °C ; 10.00 bar
   * - Sortie : Turbine
     - Capteur
     - 642.0 °C ; 1.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement du cycle : 24.9 % ; Compresseur : 2034 kW ; Turbine : 3287 kW ; Chambre : 5029 kW ; Valeurs = 24.9 ; 2034 ; 3287 ; 5029 ; Source = Compresseur, Turbine, Heater_Cooler

Validation : ch. 9, Example 9.4 p. 242-243
------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — ch. 9, Example 9.4 p. 242-243 (clé de registre ``moran_2003``).

**L'exemple publié.** idem 9.3, compresseur et turbine à 80 %

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - rendement thermique
     - 0,2490
     - **0,2493**
     - **+0,12 %**
     - ± 0,0010
   * - rapport des travaux (bwr)
     - 0,6180
     - **0,6186**
     - **+0,10 %**
     - ± 0,0010
   * - puissance nette (kW)
     - 1 254
     - **1 254**
     - **−0,02 %**
     - ± 0,2 %

**Écart connu du modèle, déclaré.** Table A-22 du livre (air, cp variable) contre CoolProp.

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
