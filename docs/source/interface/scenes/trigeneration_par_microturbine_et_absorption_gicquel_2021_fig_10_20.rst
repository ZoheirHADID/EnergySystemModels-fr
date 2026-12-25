.. _scene_trigeneration_par_microturbine_et_absorption_gicquel_2021_fig_10_20:

Trigeneration par microturbine et absorption (Gicquel 2021 fig. 10.20)
======================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_trigeneration_par_microturbine_et_absorption_gicquel_2021_fig_10_20.svg
   :alt: Scène Trigeneration par microturbine et absorption (Gicquel 2021 fig. 10.20)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 10.20, p. PDF 326 (modèle Thermoptim) : trigénération, microturbine à régénération (0,78 kg/s d'air, 5 bar, 950 °C) dont les fumées chauffent le désorbeur d'une machine à absorption (171 kW) puis de l'eau chaude sanitaire (41 kW). Publié : 127 kW de froid (COP 0,743), 7 kg/s d'eau glacée de 12 à 7,67 °C. Le circuit de solution n'est pas décrit par le schéma : le désorbeur est un échangeur qui mène les fumées à la température publiée, l'absorbeur un échangeur de 172 kW. Le régénérateur et l'échangeur d'eau chaude calculent les débits d'air et d'eau à partir des températures publiées. Rendements (0,90, 1 et 0,874) déduits. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (43 nœuds, 46 liaisons) : Capteur ×15, Source ×6, Sortie ×6, Échangeur DTLM ×3, Heater_Cooler ×3, Compresseur ×2, Afficheur multi-signaux ×2, Combusteur, Turbine, Condenseur, Source_P_h, Détendeur, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Trigeneration par microturbine et absorption (Gicquel 2021 fig. 10.20)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Régénérateur
     - Capteur
     - 316.0 °C ; 1.10 bar
   * - Sortie : Régénérateur
     - Capteur
     - 556.0 °C ; 4.50 bar
   * - Sortie : Compresseur d'air
     - Capteur
     - 200.6 °C ; 5.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 963.2 °C ; 4.50 bar
   * - Sortie : Compresseur de gaz naturel
     - Capteur
     - 171.4 °C ; 9.00 bar
   * - Sortie : Turbine
     - Capteur
     - 655.8 °C ; 1.20 bar
   * - Sortie : Désorbeur
     - Capteur
     - 107.0 °C ; 1.10 bar
   * - Sortie : Eau chaude sanitaire
     - Capteur
     - 55.7 °C ; 1.10 bar
   * - Sortie : Eau chaude sanitaire
     - Capteur
     - 83.0 °C ; 5.00 bar
   * - Sortie : Condenseur de l'absorption
     - Capteur
     - 46.2 °C ; 0.10 bar
   * - Sortie : Évaporateur de l'absorption
     - Capteur
     - 7.7 °C ; 3.00 bar
   * - Sortie : Évaporateur de l'absorption
     - Capteur
     - 1.9 °C ; 0.01 bar
   * - Sortie : Détendeur
     - Capteur
     - 1.8 °C ; 0.01 bar
   * - Sortie : Eau de refroidissement du condenseur
     - Capteur
     - 34.3 °C ; 3.00 bar
   * - …
     - 
     - 1 autres nœuds non reproduits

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
   * - Compresseur d'air
     - Température (°C)
     - 200,5
     - 200,6
   * - Compresseur de gaz naturel
     - Température (°C)
     - 170,6
     - 171,4
   * - Turbine
     - Température (°C)
     - 655,8
     - 655,8
   * - Régénérateur, sortie 2
     - Débit (kg/s)
     - 0,7800
     - 0,7925
   * - Régénérateur, sortie 1
     - Puissance (kW)
     - 295,0
     - 300,0
   * - Désorbeur
     - Qth(kW)
     - 171,0
     - 173,8
   * - Eau chaude sanitaire, sortie 1
     - Puissance (kW)
     - 41,00
     - 41,82
   * - Eau chaude sanitaire, sortie 2
     - Débit (kg/s)
     - 0,3000
     - 0,3029
   * - Condenseur de l'absorption
     - Enthalpie (kJ/kg)
     - 193,5
     - 193,4
   * - Condenseur de l'absorption
     - Q_cond (kW)
     - 132,0
     - 131,6
   * - Détendeur
     - Titre
     - 0,0744
     - 0,0744
   * - Évaporateur de l'absorption, sortie 1
     - Puissance (kW)
     - 127,0
     - 127,1
   * - Évaporateur de l'absorption, sortie 2
     - Débit (kg/s)
     - 0,0550
     - 0,0550
   * - Absorbeur
     - Température (°C)
     - 31,11
     - 31,12
   * - Eau de refroidissement du condenseur
     - Température (°C)
     - 34,26
     - 34,26

**15 grandeurs sur 15** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
