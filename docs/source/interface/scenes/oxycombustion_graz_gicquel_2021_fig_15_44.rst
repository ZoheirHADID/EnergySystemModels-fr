.. _scene_oxycombustion_graz_gicquel_2021_fig_15_44:

Oxycombustion Graz (Gicquel 2021 fig. 15.44)
============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_oxycombustion_graz_gicquel_2021_fig_15_44.svg
   :alt: Scène Oxycombustion Graz (Gicquel 2021 fig. 15.44)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 15.44, p. PDF 474 (modèle Thermoptim) : cycle de Graz, 14,04 kg/s de méthane, 56 kg/s d'oxygène, 110 kg/s de vapeur et 200 kg/s de CO2 recyclés, 40 bar. Publié : 1 393,92 °C, 395 819 kW utiles pour 701 815 kW, rendement 0,564. Les enthalpies du schéma montrent que ce bilan ne compte pas la turbine BP (380 x 123 = 46 800 kW) ; elle n'est pas dans la scène, car le livre y détend jusqu'à 23,68 °C une vapeur qui se condenserait. Débit d'eau calculé par les échangeurs. Les gaz brûlés repartent d'une source (mélange Peng-Robinson CO2/H2O) à la température publiée ; le nœud « Oxycombustion » donne la puissance reçue. Rendements isentropiques déduits du schéma.

**Nœuds employés** (35 nœuds, 37 liaisons) : Capteur ×13, Sortie ×4, Échangeur DTLM ×3, Source ×3, Compresseur ×3, Turbine ×2, Afficheur multi-signaux ×2, Heater_Cooler, Diviseur, Pompe, Oxy-combustion, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Oxycombustion Graz (Gicquel 2021 fig. 15.44)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe alimentaire
     - Pompe
     - Débit de fonctionnement (m³/h) = 413.497 ; Puissance à l'arbre (kW) = 1922.689 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Chaudière de récupération
     - Capteur
     - 120.9 °C ; 1.00 bar
   * - Sortie : Chaudière de récupération
     - Capteur
     - 567.0 °C ; 180.00 bar
   * - Sortie : Fin de combustion
     - Capteur
     - 1393.9 °C ; 40.00 bar
   * - Sortie : Turbine haute température
     - Capteur
     - 712.9 °C ; 1.00 bar
   * - Sortie : Turbine à vapeur HP
     - Capteur
     - 337.9 °C ; 40.00 bar
   * - Sortie : Refroidisseur de CO2 1
     - Capteur
     - 87.2 °C ; 1.00 bar
   * - Sortie : Refroidisseur de CO2 1
     - Capteur
     - 53.4 °C ; 12.00 bar
   * - Sortie : Refroidisseur de CO2 2
     - Capteur
     - 162.9 °C ; 7.00 bar
   * - Sortie : Refroidisseur de CO2 2
     - Capteur
     - 101.7 °C ; 12.00 bar
   * - Sortie : Compresseur de CO2 1
     - Capteur
     - 144.4 °C ; 1.00 bar
   * - Sortie : Compresseur de CO2 2
     - Capteur
     - 272.4 °C ; 7.00 bar
   * - Sortie : Compresseur de CO2 3
     - Capteur
     - 347.6 °C ; 40.00 bar
   * - Sortie : Pompe alimentaire
     - Capteur
     - 102.8 °C ; 180.00 bar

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
   * - Turbine haute température
     - Température (°C)
     - 712,9
     - 712,9
   * - Chaudière de récupération, sortie 2
     - Débit (kg/s)
     - 110,0
     - 109,6
   * - Turbine à vapeur HP
     - Température (°C)
     - 337,9
     - 337,9
   * - Compresseur de CO2 1
     - Température (°C)
     - 144,4
     - 144,4
   * - Compresseur de CO2 2
     - Température (°C)
     - 272,4
     - 272,4
   * - Compresseur de CO2 3
     - Température (°C)
     - 347,6
     - 347,6
   * - Refroidisseur de CO2 1, sortie 2
     - Débit (kg/s)
     - 110,2
     - 109,3
   * - Refroidisseur de CO2 1, sortie 1
     - Puissance (kW)
     - 10 748
     - 10 661
   * - Refroidisseur de CO2 2, sortie 1
     - Puissance (kW)
     - 22 291
     - 22 283
   * - Oxycombustion
     - O2 consommé (kg/s)
     - 56,00
     - 56,01
   * - Puissance utile
     - Bilan de la scène
     - 395 819
     - 396 630
   * - Puissance reçue
     - Bilan de la scène
     - 701 815
     - 702 131
   * - Rendement
     - Bilan de la scène
     - 0,5640
     - 0,5649

**13 grandeurs sur 13** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
