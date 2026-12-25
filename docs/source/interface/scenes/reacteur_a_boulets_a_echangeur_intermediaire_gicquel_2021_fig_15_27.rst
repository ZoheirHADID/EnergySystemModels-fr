.. _scene_reacteur_a_boulets_a_echangeur_intermediaire_gicquel_2021_fig_15_27:

Reacteur a boulets a echangeur intermediaire (Gicquel 2021 fig. 15.27)
======================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reacteur_a_boulets_a_echangeur_intermediaire_gicquel_2021_fig_15_27.svg
   :alt: Scène Reacteur a boulets a echangeur intermediaire (Gicquel 2021 fig. 15.27)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 15.27, p. 420 (modèle Thermoptim) : réacteur à boulets refroidi par 180 kg/s d'hélium (70 bar, 900 °C) qui chauffe, par un échangeur intermédiaire, 700 kg/s de mélange azote-hélium (79 et 21 % en volume, p. 419) détendu de 67,4 à 26 bar. Publié : 102 871 kW utiles pour 245 803 kW, rendement 0,4185. Écarts des échangeurs (50 et 52,92 K) déduits, rendements 0,9 (p. 415). Le bouclage ne porte pas de mélange : le circuit de gaz est coupé en deux points par des sources à l'état publié (613,42 °C et 27,9 °C) ; il se referme si la turbine de puissance rend 613,42 °C. Le livre traite les gaz comme parfaits (ses états donnent alors 102 867 kW) ; ici le mélange est réel (Peng- Robinson) : sa capacité thermique plus forte à 70 bar déplace le pincement du régénérateur au bout froid, soit 3 à 5 K et 2,2 % sur les puissances, le rendement restant le même.

**Nœuds employés** (33 nœuds, 38 liaisons) : Capteur ×14, Compresseur ×3, Heater_Cooler ×3, Turbine ×3, Évapocondenseur ×2, Source ×2, Sortie ×2, Bouclage (recyclage), Détendeur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Reacteur a boulets a echangeur intermediaire (Gicquel 2021 fig. 15.27)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Échangeur intermédiaire
     - Capteur
     - 611.5 °C ; 66.50 bar
   * - Sortie : Échangeur intermédiaire
     - Capteur
     - 849.9 °C ; 70.70 bar
   * - Sortie : Régénérateur
     - Capteur
     - 137.4 °C ; 25.74 bar
   * - Sortie : Régénérateur
     - Capteur
     - 557.4 °C ; 70.70 bar
   * - Sortie : Compresseur du cœur
     - Capteur
     - 631.9 °C ; 70.00 bar
   * - Sortie : Cœur du réacteur
     - Capteur
     - 900.0 °C ; 67.40 bar
   * - Sortie : Compresseur BP
     - Capteur
     - 86.1 °C ; 42.90 bar
   * - Sortie : Refroidisseur intermédiaire
     - Capteur
     - 27.6 °C ; 42.47 bar
   * - Sortie : Compresseur HP
     - Capteur
     - 84.5 °C ; 70.70 bar
   * - Sortie : Pertes de charge du gaz
     - Capteur
     - 850.1 °C ; 67.40 bar
   * - Sortie : Turbine HP
     - Capteur
     - 799.7 °C ; 55.84 bar
   * - Sortie : Turbine BP
     - Capteur
     - 747.6 °C ; 45.61 bar
   * - Sortie : Turbine de puissance
     - Capteur
     - 614.0 °C ; 26.00 bar
   * - Sortie : Prérefroidisseur
     - Capteur
     - 27.9 °C ; 25.48 bar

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
   * - Compresseur du cœur
     - Température (°C)
     - 637,0
     - 631,9
   * - Échangeur intermédiaire, sortie 1
     - Température (°C)
     - 616,5
     - 611,5
   * - Échangeur intermédiaire, sortie 1
     - Puissance (kW)
     - 264 939
     - 269 510
   * - Échangeur intermédiaire, sortie 2
     - Température (°C)
     - 850,0
     - 849,9
   * - Régénérateur, sortie 2
     - Température (°C)
     - 560,5
     - 557,4
   * - Régénérateur, sortie 1
     - Température (°C)
     - 141,1
     - 137,4
   * - Régénérateur, sortie 1
     - Puissance (kW)
     - 410 276
     - 415 443
   * - Compresseur BP
     - Température (°C)
     - 85,88
     - 86,12
   * - Compresseur HP
     - Température (°C)
     - 84,16
     - 84,50
   * - Turbine HP
     - Température (°C)
     - 799,4
     - 799,7
   * - Turbine BP
     - Température (°C)
     - 747,2
     - 747,6
   * - Turbine de puissance
     - Température (°C)
     - 613,4
     - 614,0
   * - Puissance utile
     - Bilan de la scène
     - 102 871
     - 105 141
   * - Puissance reçue
     - Bilan de la scène
     - 245 803
     - 250 291
   * - Rendement
     - Bilan de la scène
     - 0,4185
     - 0,4201

**15 grandeurs sur 15** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
