.. _scene_turbine_a_gaz_a_compression_refroidie_gicquel_2021_fig_9_6:

Turbine a gaz a compression refroidie (Gicquel 2021 fig. 9.6)
=============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_a_gaz_a_compression_refroidie_gicquel_2021_fig_9_6.svg
   :alt: Scène Turbine a gaz a compression refroidie (Gicquel 2021 fig. 9.6)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 9.6, p. 221 (modèle Thermoptim) : compression en deux étages avec refroidissement à 20 °C sous 4 bar, 1 kg/s d'air à 15 °C, 16 bar, 1 150 °C, rendements polytropiques 0,85 (p. 217). Publié : 424 kW utiles pour 1 177 kW, rendement 0,36. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (17 nœuds, 17 liaisons) : Capteur ×5, Source ×2, Compresseur ×2, Sortie ×2, Afficheur multi-signaux ×2, Heater_Cooler, Combusteur, Turbine, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turbine a gaz a compression refroidie (Gicquel 2021 fig. 9.6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
   * - Compresseur BP
     - Compresseur
     - Q_comp(kW) = 171.695 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 184.84
   * - Refroidisseur intermédiaire
     - Heater_Cooler
     - Qth(kW) = -167.375 ; Temp. sortie (°C) = 20.00 ; Débit (kg/h) = 3600.000
   * - Compresseur HP
     - Compresseur
     - Q_comp(kW) = 174.905 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 192.97
   * - Chambre de combustion
     - Combusteur
     - Puissance combustible (kW) = 1179.339 ; Température entrée (°C) = 192.97 ; Température sortie (°C) = 1211.50
   * - Sortie de la chambre
     - Sortie
     - Température (°C) = 1211.5 °C ; Pression (bar) = 16.000 bar ; Débit (kg/h) = 3687.120 kg/h
   * - Fumées de la chambre
     - Source
     - Temp. effective (°C) = 1150.000 ; Pression effective (bar) = 16.000
   * - Turbine
     - Turbine
     - Q_turb(kW) = 770.804 ; Temp. isentrop. (°C) = 457.38
   * - Échappement
     - Sortie
     - Température (°C) = 539.4 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 3687.120 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 9.6, p. 221 (modèle Thermoptim) : ; compression en deux étages avec ; refroidissement à 20 °C sous 4 bar, 1 kg/s ; d'air à 15 °C, 16 bar, 1 150 °C, ; rendements polytropiques 0,85 (p. 217). ; Publié : 424 kW utiles pour 1 177 kW, ; rendement 0,36. Le nœud Combusteur calcule ; la composition des fumées mais garde les ; propriétés de l'air (sa température de ; sortie n'est pas comparée) : les fumées ; repartent d'une source qui a cette ; composition et la température publiée.
   * - Sortie : Compresseur BP
     - Capteur
     - 184.8 °C ; 4.00 bar
   * - Sortie : Refroidisseur intermédiaire
     - Capteur
     - 20.0 °C ; 4.00 bar
   * - Sortie : Compresseur HP
     - Capteur
     - 193.0 °C ; 16.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1211.5 °C ; 16.00 bar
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
   * - Compresseur BP
     - Température (°C)
     - 185,0
     - 184,8
   * - Compresseur HP
     - Température (°C)
     - 192,8
     - 193,0
   * - Turbine
     - Température (°C)
     - 537,9
     - 539,4
   * - Puissance utile
     - Bilan de la scène
     - 424,0
     - 424,2
   * - Puissance reçue
     - Bilan de la scène
     - 1 177
     - 1 179
   * - Rendement
     - Bilan de la scène
     - 0,3600
     - 0,3597

**6 grandeurs sur 6** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
