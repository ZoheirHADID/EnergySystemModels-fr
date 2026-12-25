.. _scene_oxycombustion_water_cycle_gicquel_2021_fig_15_42:

Oxycombustion Water Cycle (Gicquel 2021 fig. 15.42)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_oxycombustion_water_cycle_gicquel_2021_fig_15_42.svg
   :alt: Scène Oxycombustion Water Cycle (Gicquel 2021 fig. 15.42)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 15.42, p. PDF 473 (modèle Thermoptim) : « Water Cycle », oxycombustion dans 125 kg/s d'eau recyclée, 83 puis 8,3 bar, détente à 0,1 bar. Publié : 437 311 kW utiles ; 734 449 kW reçus (tableau 15.3, rendement 0,5954). Le schéma imprime 923 906 kW et 0,4733 : l'écart, 189 457 kW, est la chaleur de vaporisation de l'eau, prise à la chambre et comptée deux fois ; c'est le tableau qui est juste. Les gaz brûlés repartent d'une source (mélange Peng- Robinson CO2/H2O) à la température publiée ; le nœud « Oxycombustion » donne la puissance reçue. Rendements isentropiques déduits du schéma.

**Nœuds employés** (36 nœuds, 34 liaisons) : Capteur ×11, Source ×5, Sortie ×5, Heater_Cooler ×3, Oxy-combustion ×2, Compresseur ×2, Turbine ×2, Afficheur multi-signaux ×2, Échangeur DTLM, Pompe, Evaporateur, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Oxycombustion Water Cycle (Gicquel 2021 fig. 15.42)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe
     - Pompe
     - Débit de fonctionnement (m³/h) = 451.985 ; Puissance à l'arbre (kW) = 1038.934 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Compresseur de méthane
     - Capteur
     - 218.1 °C ; 83.00 bar
   * - Sortie : Gaz brûlés HP
     - Capteur
     - 936.6 °C ; 83.00 bar
   * - Sortie : Turbine HP
     - Capteur
     - 548.8 °C ; 8.30 bar
   * - Sortie : Économiseur
     - Capteur
     - 67.4 °C ; 0.10 bar
   * - Sortie : Économiseur
     - Capteur
     - 297.5 °C ; 83.00 bar
   * - Sortie : Gaz de la chambre BP
     - Capteur
     - 1224.3 °C ; 8.30 bar
   * - Sortie : Turbine BP
     - Capteur
     - 488.8 °C ; 0.10 bar
   * - Sortie : Pompe
     - Capteur
     - 30.2 °C ; 83.00 bar
   * - Sortie : Vaporisation dans la chambre
     - Capteur
     - 315.7 °C ; 83.00 bar
   * - Sortie : CO2 séparé à 0,1 bar
     - Capteur
     - 30.0 °C ; 0.10 bar
   * - Sortie : Compresseur de CO2
     - Capteur
     - 237.1 °C ; 1.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_procedes.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Turbine HP
     - Température (°C)
     - 548,8
     - 548,8
   * - Turbine BP
     - Température (°C)
     - 488,8
     - 488,8
   * - Économiseur, sortie 2
     - Débit (kg/s)
     - 125,0
     - 125,1
   * - Économiseur, sortie 1
     - Puissance (kW)
     - 149 670
     - 149 744
   * - Vaporisation dans la chambre
     - Q_evap (kW)
     - 189 457
     - 189 544
   * - Compresseur de CO2
     - Température (°C)
     - 237,1
     - 237,1
   * - Compresseur de méthane
     - Température (°C)
     - 218,1
     - 218,1
   * - Puissance utile
     - Bilan de la scène
     - 437 311
     - 433 757
   * - Puissance reçue
     - Bilan de la scène
     - 734 449
     - 727 136
   * - Rendement
     - Bilan de la scène
     - 0,5954
     - 0,5965

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
