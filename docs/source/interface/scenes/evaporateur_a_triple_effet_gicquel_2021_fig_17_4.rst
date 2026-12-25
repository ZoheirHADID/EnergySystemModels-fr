.. _scene_evaporateur_a_triple_effet_gicquel_2021_fig_17_4:

Evaporateur a triple effet (Gicquel 2021 fig. 17.4)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_evaporateur_a_triple_effet_gicquel_2021_fig_17_4.svg
   :alt: Scène Evaporateur a triple effet (Gicquel 2021 fig. 17.4)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 17.4, p. PDF 513-514 (modèle Thermoptim) : évaporateur à triple effet, 1,22 kg/s de jus d'orange à 11,7 % concentré à 60 %, 0,71, 0,471 et 0,246 bar, 0,467 kg/s de vapeur vive. Publié : 0,328, 0,332 et 0,322 kg/s évaporés, OSC 0,48, ESC 264 kWh/t. Le bilan des états du schéma laisse environ 3 % de pertes par effet (30, 23 et 20 kW) : elles sont retirées à la vapeur de chauffe. Le circuit est à l'eau pure, dont la chaleur massique dépasse celle du jus : écart de 3 % sur le premier effet. Sous-refroidissements des condensats (3,5 et 4,1 K) déduits. Chaque calandre est représentée par ses deux faces : la vapeur qui se condense, et le liquide qui reçoit cette chaleur par une liaison de signal.

**Nœuds employés** (42 nœuds, 47 liaisons) : Capteur ×17, Heater_Cooler ×6, Sortie ×5, Condenseur ×3, Séparateur liq/vap ×3, Source ×2, Détendeur ×2, Afficheur multi-signaux ×2, Libelle, Évaporateur multi-effet.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Evaporateur a triple effet (Gicquel 2021 fig. 17.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Condensation, effet 1
     - Capteur
     - 98.3 °C ; 1.08 bar
   * - Sortie : Évaporation, effet 1
     - Capteur
     - 90.3 °C ; 0.71 bar
   * - Sortie : Séparateur 1
     - Capteur
     - 90.3 °C ; 0.71 bar
   * - Sortie : Séparateur 1
     - Capteur
     - 90.3 °C ; 0.71 bar
   * - Sortie : Pertes, effet 1
     - Capteur
     - 101.8 °C ; 1.08 bar
   * - Sortie : Condensation, effet 2
     - Capteur
     - 86.2 °C ; 0.71 bar
   * - Sortie : Évaporation, effet 2
     - Capteur
     - 79.8 °C ; 0.47 bar
   * - Sortie : Séparateur 2
     - Capteur
     - 79.8 °C ; 0.47 bar
   * - Sortie : Séparateur 2
     - Capteur
     - 79.8 °C ; 0.47 bar
   * - Sortie : Pertes, effet 2
     - Capteur
     - 90.3 °C ; 0.71 bar
   * - Sortie : Vanne 2
     - Capteur
     - 79.8 °C ; 0.47 bar
   * - Sortie : Condensation, effet 3
     - Capteur
     - 79.7 °C ; 0.47 bar
   * - Sortie : Évaporation, effet 3
     - Capteur
     - 64.6 °C ; 0.25 bar
   * - Sortie : Séparateur 3
     - Capteur
     - 64.6 °C ; 0.25 bar
   * - …
     - 
     - 3 autres nœuds non reproduits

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
   * - Condensation, effet 1
     - Enthalpie (kJ/kg)
     - 411,3
     - 411,9
   * - Condensation, effet 2
     - Enthalpie (kJ/kg)
     - 361,5
     - 361,1
   * - Séparateur 1, sortie 2
     - Enthalpie (kJ/kg)
     - 2 662
     - 2 660
   * - Séparateur 2, sortie 2
     - Enthalpie (kJ/kg)
     - 2 645
     - 2 643
   * - Séparateur 1, sortie 2
     - Débit (kg/s)
     - 0,3280
     - 0,3199
   * - Séparateur 2, sortie 2
     - Débit (kg/s)
     - 0,3320
     - 0,3258
   * - Séparateur 3, sortie 2
     - Débit (kg/s)
     - 0,3220
     - 0,3277
   * - Séparateur 3, sortie 1
     - Débit (kg/s)
     - 0,2380
     - 0,2467
   * - Bilan de l'évaporateur
     - Vapeur vive (kg/s)
     - 0,4670
     - 0,4664
   * - Bilan de l'évaporateur
     - OSC (kg/kg)
     - 0,4800
     - 0,4750
   * - Bilan de l'évaporateur
     - ESC (kWh/t)
     - 264,0
     - 262,5
   * - Bilan de l'évaporateur
     - Débit concentrat (kg/s)
     - 0,2380
     - 0,2379

**12 grandeurs sur 12** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
