.. _scene_oxycombustion_matiant_gicquel_2021_fig_15_43:

Oxycombustion Matiant (Gicquel 2021 fig. 15.43)
===============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_oxycombustion_matiant_gicquel_2021_fig_15_43.svg
   :alt: Scène Oxycombustion Matiant (Gicquel 2021 fig. 15.43)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 15.43, p. PDF 473 (modèle Thermoptim) : cycle Matiant, CO2 comprimé en quatre étages refroidis à 30 °C jusqu'à 110 bar, deux combustions (110 et 40 bar) à 1 300 °C, régénération. Publié : 47 800 kW utiles pour 84 363 kW, rendement 0,5666, 7,5 kg/s d'oxygène. Composition des gaz (14 % d'oxygène en excès dans le CO2 recyclé) déduite des bilans. Le livre traite le CO2 à 110 bar en gaz parfait ; le gaz réel demande 10 % de chaleur en plus au régénérateur (21,3 au lieu de 19,3 MW) : les gaz en sortent plus froids, et cette température n'est pas comparée ; le quatrième compresseur demande aussi 76 kJ/kg au lieu de 98,5, d'où une puissance utile supérieure de 4 %. Les gaz brûlés repartent d'une source (mélange Peng- Robinson CO2/H2O) à la température publiée ; le nœud « Oxycombustion » donne la puissance reçue. Rendements isentropiques déduits du schéma.

**Nœuds employés** (38 nœuds, 38 liaisons) : Capteur ×13, Heater_Cooler ×5, Compresseur ×4, Sortie ×4, Source ×3, Turbine ×2, Oxy-combustion ×2, Afficheur multi-signaux ×2, Diviseur, Évapocondenseur, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Oxycombustion Matiant (Gicquel 2021 fig. 15.43)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur 1
     - Capteur
     - 125.9 °C ; 3.30 bar
   * - Sortie : Refroidisseur 1
     - Capteur
     - 30.0 °C ; 3.30 bar
   * - Sortie : Compresseur 2
     - Capteur
     - 136.5 °C ; 11.00 bar
   * - Sortie : Refroidisseur 2
     - Capteur
     - 30.0 °C ; 11.00 bar
   * - Sortie : Compresseur 3
     - Capteur
     - 131.4 °C ; 33.00 bar
   * - Sortie : Refroidisseur 3
     - Capteur
     - 30.0 °C ; 33.00 bar
   * - Sortie : Compresseur 4
     - Capteur
     - 138.5 °C ; 110.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - 317.8 °C ; 1.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - 502.4 °C ; 110.00 bar
   * - Sortie : Gaz brûlés HP
     - Capteur
     - 1300.0 °C ; 110.00 bar
   * - Sortie : Turbine HP
     - Capteur
     - 1085.9 °C ; 40.00 bar
   * - Sortie : Gaz brûlés BP
     - Capteur
     - 1300.0 °C ; 40.00 bar
   * - Sortie : Turbine BP
     - Capteur
     - 625.8 °C ; 1.00 bar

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
   * - Compresseur 1
     - Température (°C)
     - 125,9
     - 125,9
   * - Compresseur 2
     - Température (°C)
     - 136,5
     - 136,5
   * - Compresseur 3
     - Température (°C)
     - 131,4
     - 131,4
   * - Compresseur 4
     - Température (°C)
     - 138,5
     - 138,5
   * - Turbine HP
     - Q_turb(kW)
     - 15 773
     - 15 928
   * - Turbine BP
     - Q_turb(kW)
     - 52 308
     - 52 244
   * - Turbine HP
     - Température (°C)
     - 1 086
     - 1 086
   * - Turbine BP
     - Température (°C)
     - 625,8
     - 625,8
   * - Purge de CO2, sortie 2
     - Débit (kg/s)
     - 50,00
     - 50,00
   * - Régénérateur, sortie 2
     - Température (°C)
     - 502,4
     - 502,4
   * - Puissance utile
     - Bilan de la scène
     - 47 800
     - 49 743
   * - Puissance reçue
     - Bilan de la scène
     - 84 363
     - 84 116
   * - Rendement
     - Bilan de la scène
     - 0,5666
     - 0,5914

**13 grandeurs sur 13** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
