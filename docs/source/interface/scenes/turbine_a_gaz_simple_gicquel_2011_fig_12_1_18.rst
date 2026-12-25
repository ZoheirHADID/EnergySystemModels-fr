.. _scene_turbine_a_gaz_simple_gicquel_2011_fig_12_1_18:

Turbine a gaz simple (Gicquel 2011 fig. 12.1.18)
================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_a_gaz_simple_gicquel_2011_fig_12_1_18.svg
   :alt: Scène Turbine a gaz simple (Gicquel 2011 fig. 12.1.18)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (1re éd., 2011), fig. 12.1.18, p. 396 (modèle Thermoptim) : turbine à gaz simple, 1 t/s d'air à 15 °C, 16 bar, 1 150 °C, rendements polytropiques 0,85, gaz naturel de Montoir. Publié : 318 MW utiles pour 890 MW, rendement 0,3577, échappement à 533,08 °C. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (13 nœuds, 11 liaisons) : Capteur ×3, Source ×2, Sortie ×2, Afficheur multi-signaux ×2, Compresseur, Combusteur, Turbine, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turbine a gaz simple (Gicquel 2011 fig. 12.1.18)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air aspiré
     - Source
     - Temp. effective (°C) = 15.000 ; Pression effective (bar) = 1.000
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 443252.622 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 443.23
   * - Chambre de combustion
     - Combusteur
     - Puissance combustible (kW) = 891813.900 ; Température entrée (°C) = 443.23 ; Température sortie (°C) = 1201.86
   * - Sortie de la chambre
     - Sortie
     - Température (°C) = 1201.9 °C ; Pression (bar) = 16.000 bar ; Débit (kg/h) = 3665880.000 kg/h
   * - Fumées de la chambre
     - Source
     - Temp. effective (°C) = 1150.000 ; Pression effective (bar) = 16.000
   * - Turbine
     - Turbine
     - Q_turb(kW) = 761302.861 ; Temp. isentrop. (°C) = 452.30
   * - Échappement
     - Sortie
     - Température (°C) = 534.6 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 3665880.000 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (1re éd., ; 2011), fig. 12.1.18, p. 396 (modèle ; Thermoptim) : turbine à gaz simple, 1 t/s ; d'air à 15 °C, 16 bar, 1 150 °C, ; rendements polytropiques 0,85, gaz naturel ; de Montoir. Publié : 318 MW utiles pour ; 890 MW, rendement 0,3577, échappement à ; 533,08 °C. Le nœud Combusteur calcule la ; composition des fumées mais garde les ; propriétés de l'air (sa température de ; sortie n'est pas comparée) : les fumées ; repartent d'une source qui a cette ; composition et la température publiée.
   * - Sortie : Compresseur
     - Capteur
     - 443.2 °C ; 16.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1201.9 °C ; 16.00 bar
   * - Sortie : Turbine
     - Capteur
     - 534.6 °C ; 1.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement : 35.7 % ; Compresseur : 443.3 MW ; Chambre de combustion, puissance combustible : 891.8 MW ; Chambre de combustion, air stœchiométrique : 16.7 kg/kg ; Chambre de combustion, O2 fumées, sur sec : 15.0 % ; Chambre de combustion, CO2 fumées, sur sec : 3.46 % ; Valeurs = 35.7 ; 443.3 ; 891.8 ; 16.7 ; 15.0 ; 3.46 ; Source = Compresseur, Combusteur
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance : 761.3 MW ; Valeurs = 761.3 ; Source = Turbine

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_moteurs.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Compresseur
     - Température (°C)
     - 442,6
     - 443,2
   * - Turbine
     - Température (°C)
     - 533,1
     - 534,6
   * - Puissance utile
     - Bilan de la scène
     - 318 000
     - 318 050
   * - Puissance reçue
     - Bilan de la scène
     - 890 000
     - 891 814
   * - Rendement
     - Bilan de la scène
     - 0,3577
     - 0,3566

**5 grandeurs sur 5** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
