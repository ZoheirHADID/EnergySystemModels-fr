.. _scene_tour_de_refroidissement_ashrae_2008_ch_39_ex_1:

Tour de refroidissement (ASHRAE 2008 ch. 39 ex. 1)
==================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_tour_de_refroidissement_ashrae_2008_ch_39_ex_1.svg
   :alt: Scène Tour de refroidissement (ASHRAE 2008 ch. 39 ex. 1)
   :align: center
   :width: 672px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** bulbe humide 24 °C, eau froide 30 °C, L/G = 1,2, ranges 2 / 5 / 8 K

**Nœuds employés** (12 nœuds, 9 liaisons) : Source ×3, Tour de refroidissement ×3, Capteur ×3, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Tour de refroidissement (ASHRAE 2008 ch. 39 ex. 1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** KaV/L, range 2 K (écart mesuré +0,3 à +0,6 %) : **0,3000** (publié : 0,2982) ; KaV/L, range 5 K (écart mesuré +0,3 à +0,6 %) : 0,7190 (publié : 0,7156) ; KaV/L, range 8 K (écart mesuré +0,3 à +0,6 %) : 1,082 (publié : 1,076).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Eau chaude 32 °C, 1,2 kg/s
     - Source
     - Temp. effective (°C) = 32.000 ; Pression effective (bar) = 1.013
   * - Tour, range 2 K
     - Tour de refroidissement
     - KaV/L requis / disponible (-) = 0.300 ; T° eau froide (°C) = 30.00 ; Range (K) = 2.00
   * - Eau chaude 35 °C, 1,2 kg/s
     - Source
     - Temp. effective (°C) = 35.000 ; Pression effective (bar) = 1.013
   * - Tour, range 5 K
     - Tour de refroidissement
     - KaV/L requis / disponible (-) = 0.719 ; T° eau froide (°C) = 30.00 ; Range (K) = 5.00
   * - Eau chaude 38 °C, 1,2 kg/s
     - Source
     - Temp. effective (°C) = 38.000 ; Pression effective (bar) = 1.013
   * - Tour, range 8 K
     - Tour de refroidissement
     - KaV/L requis / disponible (-) = 1.082 ; T° eau froide (°C) = 30.00 ; Range (K) = 8.00
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Systems and Equipment 2008 (SI), ch. 39, p. 39.16, ; Example 1 et Table 2 : bulbe humide 24 °C, eau froide 30 °C, L/G = 1,2. ; Publié : KaV/L = 0,2982 / 0,7156 / 1,0764 pour 2 / 5 / 8 K.
   * - Sortie : Tour, range 2 K
     - Capteur
     - 30.0 °C ; 1.01 bar
   * - Sortie : Tour, range 5 K
     - Capteur
     - 30.0 °C ; 1.01 bar
   * - Sortie : Tour, range 8 K
     - Capteur
     - 30.0 °C ; 1.01 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Tour, range 5 K, puissance rejetée : 25.1 kW ; Tour, range 2 K, puissance rejetée : 10.0 kW ; Tour, range 5 K, évaporation : 0.0076 kg/s ; Tour, range 2 K, évaporation : 0.0030 kg/s ; Tour, range 5 K, KaV/L requis / disponible : 0.719 ; Valeurs = 25.1 ; 10.0 ; 0.0076 ; 0.0030 ; 0.719 ; Source = Tour de refroidissement, Tour de refroidissement
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance rejetée : 40.1 kW ; Évaporation : 0.012 kg/s ; KaV/L requis / disponible : 1.08 ; Range : 8.00 K ; Approche : 6.00 K ; Valeurs = 40.1 ; 0.012 ; 1.08 ; 8.00 ; 6.00 ; Source = Tour de refroidissement

Validation : ch. 39, p. 39.16, Example 1, Table 2
-------------------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-HVAC Systems and Equipment*, 2008 SI, 2008 — ch. 39, p. 39.16, Example 1, Table 2 (clé de registre ``ashrae_hvac_systems_equipment_2008``).

**L'exemple publié.** bulbe humide 24 °C, eau froide 30 °C, L/G = 1,2, ranges 2 / 5 / 8 K

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - KaV/L, range 2 K (écart mesuré +0,3 à +0,6 %)
     - 0,2982
     - **0,3000**
     - **+0,60 %**
     - ± 0,8 %
   * - KaV/L, range 5 K (écart mesuré +0,3 à +0,6 %)
     - 0,7156
     - **0,7190**
     - **+0,48 %**
     - ± 0,8 %
   * - KaV/L, range 8 K (écart mesuré +0,3 à +0,6 %)
     - 1,076
     - **1,082**
     - **+0,52 %**
     - ± 0,8 %

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
