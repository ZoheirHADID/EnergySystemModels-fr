.. _scene_oxycombustion_en_cycle_combine_gicquel_2021_fig_15_41:

Oxycombustion en cycle combine (Gicquel 2021 fig. 15.41)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_oxycombustion_en_cycle_combine_gicquel_2021_fig_15_41.svg
   :alt: Scène Oxycombustion en cycle combine (Gicquel 2021 fig. 15.41)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 15.41, p. PDF 472 (modèle Thermoptim) : cycle combiné à oxycombustion, 1,1 kg/s de méthane, 4,4 kg/s d'oxygène, 35 kg/s de CO2 recyclé, 40 bar. Publié : 1 358,53 °C, 33 469 kW utiles pour 55 143 kW, rendement 0,607, 10 kg/s de vapeur à 150 bar et 530 °C (débit calculé ici par la chaudière). L'énergie de séparation de l'air (5 874 kW) n'est pas dans ce bilan. Les gaz brûlés repartent d'une source (mélange Peng-Robinson CO2/H2O) à la température publiée ; le nœud « Oxycombustion » donne la puissance reçue. Rendements isentropiques déduits du schéma.

**Nœuds employés** (24 nœuds, 24 liaisons) : Capteur ×8, Source ×2, Sortie ×2, Turbine ×2, Afficheur multi-signaux ×2, Compresseur, Oxy-combustion, Échangeur DTLM, Heater_Cooler, Bouclage (recyclage), Pompe, Condenseur, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Oxycombustion en cycle combine (Gicquel 2021 fig. 15.41)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Débit de fonctionnement (m³/h) = 36.096 ; Puissance à l'arbre (kW) = 149.870 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Compresseur de CO2
     - Capteur
     - 382.5 °C ; 40.00 bar
   * - Sortie : Chaudière de récupération
     - Capteur
     - 83.5 °C ; 1.00 bar
   * - Sortie : Chaudière de récupération
     - Capteur
     - 530.0 °C ; 150.00 bar
   * - Sortie : Fin de combustion
     - Capteur
     - 1358.5 °C ; 40.00 bar
   * - Sortie : Turbine à gaz
     - Capteur
     - 774.9 °C ; 1.00 bar
   * - Sortie : Turbine à vapeur
     - Capteur
     - 24.1 °C ; 0.03 bar
   * - Sortie : Pompe alimentaire
     - Capteur
     - 24.4 °C ; 150.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 24.1 °C ; 0.03 bar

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
   * - Compresseur de CO2
     - Température (°C)
     - 382,5
     - 382,5
   * - Turbine à gaz
     - Température (°C)
     - 774,9
     - 774,9
   * - Chaudière de récupération, sortie 2
     - Débit (kg/s)
     - 10,00
     - 9,999
   * - Turbine à vapeur
     - Titre
     - 0,8023
     - 0,8029
   * - Turbine à vapeur
     - Enthalpie (kJ/kg)
     - 2 062
     - 2 063
   * - Oxycombustion
     - O2 consommé (kg/s)
     - 4,400
     - 4,388
   * - Oxycombustion
     - T° de flamme (°C)
     - 1 359
     - 1 368
   * - Puissance utile
     - Bilan de la scène
     - 33 469
     - 33 717
   * - Puissance reçue
     - Bilan de la scène
     - 55 143
     - 55 010
   * - Rendement
     - Bilan de la scène
     - 0,6070
     - 0,6129

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
