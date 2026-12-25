.. _scene_turbine_a_gaz_a_injection_de_vapeur_gicquel_2011_fig_12_1_32:

Turbine a gaz a injection de vapeur (Gicquel 2011 fig. 12.1.32)
===============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_a_gaz_a_injection_de_vapeur_gicquel_2011_fig_12_1_32.svg
   :alt: Scène Turbine a gaz a injection de vapeur (Gicquel 2011 fig. 12.1.32)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (1re éd., 2011), fig. 12.1.32, p. 405 (modèle Thermoptim) : injection de 0,1 kg/s de vapeur (20 bar, 400 °C) pour 1 kg/s d'air, 16 bar, 1 150 °C. Publié : 450 kW utiles pour 1 080 kW, rendement 0,4169, échappement à 550,18 °C. Rendements polytropiques 0,85 du cycle simple (fig. 12.1.18). Aucun mélangeur ne sait ajouter de la vapeur à un gaz : elle entre dans la composition de la source « Fumées et vapeur », prise à 8 bar puis mise à 16 bar et 1 150 °C. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (17 nœuds, 15 liaisons) : Capteur ×4, Source ×3, Sortie ×3, Afficheur multi-signaux ×2, Compresseur, Combusteur, Heater_Cooler, Turbine, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turbine a gaz a injection de vapeur (Gicquel 2011 fig. 12.1.32)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Q_comp(kW) = 443.253 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 443.23
   * - Chambre de combustion
     - Combusteur
     - Puissance combustible (kW) = 1081.873 ; Température entrée (°C) = 443.23 ; Température sortie (°C) = 1351.98
   * - Sortie de la chambre
     - Sortie
     - Température (°C) = 1352.0 °C ; Pression (bar) = 16.000 bar ; Débit (kg/h) = 3679.920 kg/h
   * - Vapeur injectée
     - Source
     - Temp. effective (°C) = 400.000 ; Pression effective (bar) = 20.000
   * - Vers la chambre
     - Sortie
     - Température (°C) = 400.0 °C ; Pression (bar) = 20.000 bar ; Débit (kg/h) = 360.000 kg/h
   * - Fumées et vapeur
     - Source
     - Temp. effective (°C) = 1150.000 ; Pression effective (bar) = 8.000
   * - Mise à 16 bar et 1 150 °C
     - Heater_Cooler
     - Qth(kW) = 0.712 ; Temp. sortie (°C) = 1150.00 ; Débit (kg/h) = 4039.920
   * - Turbine
     - Turbine
     - Q_turb(kW) = 893.495 ; Temp. isentrop. (°C) = 470.13
   * - Échappement
     - Sortie
     - Température (°C) = 551.6 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 4039.920 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (1re éd., ; 2011), fig. 12.1.32, p. 405 (modèle ; Thermoptim) : injection de 0,1 kg/s de ; vapeur (20 bar, 400 °C) pour 1 kg/s d'air, ; 16 bar, 1 150 °C. Publié : 450 kW utiles ; pour 1 080 kW, rendement 0,4169, ; échappement à 550,18 °C. Rendements ; polytropiques 0,85 du cycle simple (fig. ; 12.1.18). Aucun mélangeur ne sait ajouter ; de la vapeur à un gaz : elle entre dans la ; composition de la source « Fumées et ; vapeur », prise à 8 bar puis mise à 16 bar ; et 1 150 °C. Le nœud Combusteur calcule la ; composition des fumées mais garde les ; propriétés de l'air (sa température de ; sortie n'est pas comparée) : les fumées ; repartent d'une source qui a cette ; composition et la température publiée.
   * - Sortie : Compresseur
     - Capteur
     - 443.2 °C ; 16.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1352.0 °C ; 16.00 bar
   * - Sortie : Mise à 16 bar et 1 150 °C
     - Capteur
     - 1150.0 °C ; 16.00 bar
   * - …
     - 
     - 3 autres nœuds non reproduits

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
   * - Vapeur injectée
     - Enthalpie (kJ/kg)
     - 3 249
     - 3 248
   * - Turbine
     - Température (°C)
     - 550,2
     - 551,6
   * - Puissance utile
     - Bilan de la scène
     - 450,0
     - 450,2
   * - Puissance reçue
     - Bilan de la scène
     - 1 080
     - 1 082
   * - Rendement
     - Bilan de la scène
     - 0,4169
     - 0,4162

**6 grandeurs sur 6** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
