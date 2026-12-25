.. _scene_turbine_a_gaz_air_standard_moran_2003_ex_9_3_et_9_4:

Turbine a gaz air-standard (Moran 2003 ex. 9.3 et 9.4)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_a_gaz_air_standard_moran_2003_ex_9_3_et_9_4.svg
   :alt: Scène Turbine a gaz air-standard (Moran 2003 ex. 9.3 et 9.4)
   :align: center
   :width: 559px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Brayton air-standard, rapport 10, 1400 K, 5,807 kg/s

**Nœuds employés** (9 nœuds, 6 liaisons) : Source_P_h ×2, Turbine à gaz ×2, Capteur ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turbine a gaz air-standard (Moran 2003 ex. 9.3 et 9.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** rendement thermique, idéal : **0,4570** (publié : 0,4570) ; puissance nette, idéal (kW) : 2 483 (publié : 2 481) ; rendement thermique, 80 % : 0,2490 (publié : 0,2490). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de 0,07 % (puissance nette, idéal (kW)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Turbine à gaz idéale (ex. 9.3)
     - Turbine à gaz
     - Puissance nette (kW) = 2482.740 ; Rendement thermique (-) = 0.457 ; T° sortie combustion (°C) = 1126.8
   * - Turbine à gaz 80 % (ex. 9.4)
     - Turbine à gaz
     - Puissance nette (kW) = 1253.991 ; Rendement thermique (-) = 0.249 ; T° sortie combustion (°C) = 1126.8
   * - Référence
     - Libelle
     - Texte = Moran et al., Introduction to Thermal Systems Engineering (2003), Ex. 9.3 p. 238-240 et 9.4 p. 242-243 ; Brayton air-standard : 100 kPa, 300 K, rapport 10, 1400 K, 5 m3/s (V_s 0,1 m3 à 50 Hz). ; Apport de chaleur air-standard : combustible négligeable (1e-6 kg/s), PCI = m (h3 - h2). ; Publié : rendement 0,457 et 2 481 kW (idéal) ; 0,249 et 1 254 kW (80 %).
   * - Sortie : Turbine à gaz idéale (ex. 9.3)
     - Capteur
     - 514.6 °C ; 1.00 bar
   * - Sortie : Turbine à gaz 80 % (ex. 9.4)
     - Capteur
     - 642.0 °C ; 1.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement thermique : 45.7 % ; Puissance nette : 2483 kW ; Valeurs = 45.7 ; 2483 ; Source = Turbine à gaz
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement thermique : 24.9 % ; Puissance nette : 1254 kW ; Valeurs = 24.9 ; 1254 ; Source = Turbine à gaz

Validation : ch. 9, Ex. 9.3 p. 238-240 et 9.4 p. 242-243
--------------------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — ch. 9, Ex. 9.3 p. 238-240 et 9.4 p. 242-243 (clé de registre ``moran_2003``).

**L'exemple publié.** Brayton air-standard, rapport 10, 1400 K, 5,807 kg/s

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - rendement thermique, idéal
     - 0,4570
     - **0,4570**
     - **+0,00 %**
     - ± 0,0010
   * - puissance nette, idéal (kW)
     - 2 481
     - **2 483**
     - **+0,07 %**
     - ± 0,2 %
   * - rendement thermique, 80 %
     - 0,2490
     - **0,2490**
     - **+0,00 %**
     - ± 0,0010
   * - puissance nette, 80 % (kW)
     - 1 254
     - **1 254**
     - **−0,00 %**
     - ± 0,2 %
   * - entrée turbine (°C)
     - 1 127
     - **1 127**
     - **−0,00 %**
     - ± 0,1000

**Écart connu du modèle, déclaré.** W_net +0,07 % (idéal) : air réel CoolProp contre table A-22 de l'ouvrage.

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
