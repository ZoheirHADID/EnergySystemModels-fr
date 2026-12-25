.. _scene_cycle_combine_a_air_gicquel_2021_fig_14_17:

Cycle combine a air (Gicquel 2021 fig. 14.17)
=============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cycle_combine_a_air_gicquel_2021_fig_14_17.svg
   :alt: Scène Cycle combine a air (Gicquel 2021 fig. 14.17)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 14.17, p. 385 (modèle Thermoptim) : cycle combiné à air, turbine à gaz de 0,78 kg/s (5 bar, 950 °C, rendements isentropiques 0,875 et 0,885) dont les fumées chauffent 0,84 kg/s d'air à 4 bar (rendements polytropiques 0,9). Le débit d'air est calculé par l'échangeur, dont les températures de sortie sont celles du schéma. Publié : 266 kW utiles pour 690 kW, rendement 0,385. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (22 nœuds, 23 liaisons) : Capteur ×7, Source ×3, Sortie ×3, Compresseur ×2, Turbine ×2, Afficheur multi-signaux ×2, Combusteur, Échangeur DTLM, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Cycle combine a air (Gicquel 2021 fig. 14.17)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Chambre de combustion
     - Capteur
     - 989.9 °C ; 5.00 bar
   * - Sortie : Compresseur
     - Capteur
     - 205.8 °C ; 5.00 bar
   * - Sortie : Échangeur fumées-air
     - Capteur
     - 194.8 °C ; 1.00 bar
   * - Sortie : Échangeur fumées-air
     - Capteur
     - 573.8 °C ; 4.00 bar
   * - Sortie : Turbine
     - Capteur
     - 600.6 °C ; 1.00 bar
   * - Sortie : Compresseur d'air secondaire
     - Capteur
     - 173.3 °C ; 4.00 bar
   * - Sortie : Turbine à air
     - Capteur
     - 334.8 °C ; 1.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_avances.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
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
     - 205,8
     - 205,8
   * - Turbine
     - Température (°C)
     - 600,0
     - 600,6
   * - Compresseur d'air secondaire
     - Température (°C)
     - 173,5
     - 173,3
   * - Échangeur fumées-air, sortie 2
     - Débit (kg/s)
     - 0,8400
     - 0,8405
   * - Échangeur fumées-air, sortie 1
     - Puissance (kW)
     - 358,0
     - 358,1
   * - Turbine à air
     - Température (°C)
     - 334,9
     - 334,8
   * - Puissance utile
     - Bilan de la scène
     - 266,0
     - 266,1
   * - Puissance reçue
     - Bilan de la scène
     - 690,0
     - 692,0
   * - Rendement
     - Bilan de la scène
     - 0,3850
     - 0,3846

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
