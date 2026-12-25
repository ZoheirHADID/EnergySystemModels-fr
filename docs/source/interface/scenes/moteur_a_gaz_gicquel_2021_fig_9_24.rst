.. _scene_moteur_a_gaz_gicquel_2021_fig_9_24:

Moteur a gaz (Gicquel 2021 fig. 9.24)
=====================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_moteur_a_gaz_gicquel_2021_fig_9_24.svg
   :alt: Scène Moteur a gaz (Gicquel 2021 fig. 9.24)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 9.24, p. PDF 276 (modèle Thermoptim) : moteur à gaz, 0,61 kg/s d'air à 10 °C, 0,0229 kg/s de gaz naturel, rapport volumétrique 12, rendements 0,95. Le cycle est celui d'un système fermé : les nœuds donnent les états ; le travail est la variation d'énergie interne (publié à la compression : 219,72 kW), pas la puissance affichée, qui est celle d'un écoulement. La puissance reçue publiée (1 138 kW) compte la compression du gaz à 100 bar (24 kW). Les gaz brûlés repartent d'une source à la température et à la pression publiées (1 834,19 °C, 91,57 bar) : aucun nœud ne fait de combustion à volume constant. Publié : 427 kW utiles, rendement 0,3756, échappement à 516,41 °C.

**Nœuds employés** (19 nœuds, 18 liaisons) : Capteur ×5, Source ×3, Sortie ×3, Compresseur ×2, Turbine ×2, Afficheur multi-signaux ×2, Heater_Cooler, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Moteur a gaz (Gicquel 2021 fig. 9.24)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Temp. effective (°C) = 10.000 ; Pression effective (bar) = 1.000
   * - Compression
     - Compresseur
     - Q_comp(kW) = 303.791 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 488.55
   * - Fin de compression
     - Sortie
     - Température (°C) = 488.5 °C ; Pression (bar) = 32.280 bar ; Débit (kg/h) = 2196.000 kg/h
   * - Gaz naturel
     - Source
     - Temp. effective (°C) = 10.000 ; Pression effective (bar) = 1.000
   * - Compresseur de gaz naturel
     - Compresseur
     - Q_comp(kW) = 23.553 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 394.24
   * - Injection
     - Sortie
     - Température (°C) = 394.2 °C ; Pression (bar) = 100.000 bar ; Débit (kg/h) = 82.440 kg/h
   * - Détente
     - Turbine
     - Q_turb(kW) = 869.768 ; Temp. isentrop. (°C) = 785.33
   * - Échappement
     - Turbine
     - Q_turb(kW) = 242.556 ; Temp. isentrop. (°C) = 517.57
   * - Fin de combustion (composition)
     - Source
     - Temp. effective (°C) = 1834.190 ; Pression effective (bar) = 1.000
   * - Fin de combustion
     - Heater_Cooler
     - Qth(kW) = 5.070 ; Temp. sortie (°C) = 1834.19 ; Débit (kg/h) = 2278.800
   * - Gaz d'échappement
     - Sortie
     - Température (°C) = 517.6 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 2278.800 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 9.24, p. PDF 276 (modèle Thermoptim) : ; moteur à gaz, 0,61 kg/s d'air à 10 °C, ; 0,0229 kg/s de gaz naturel, rapport ; volumétrique 12, rendements 0,95. Le cycle ; est celui d'un système fermé : les nœuds ; donnent les états ; le travail est la ; variation d'énergie interne (publié à la ; compression : 219,72 kW), pas la puissance ; affichée, qui est celle d'un écoulement. ; La puissance reçue publiée (1 138 kW) ; compte la compression du gaz à 100 bar (24 ; kW). Les gaz brûlés repartent d'une source ; à la température et à la pression publiées ; (1 834,19 °C, 91,57 bar) : aucun nœud ne ; fait de combustion à volume constant. ; Publié : 427 kW utiles, rendement 0,3756, ; échappement à 516,41 °C.
   * - Sortie : Compression
     - Capteur
     - 488.5 °C ; 32.28 bar
   * - Sortie : Compresseur de gaz naturel
     - Capteur
     - 394.2 °C ; 100.00 bar
   * - …
     - 
     - 5 autres nœuds non reproduits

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
   * - Travail de compression
     - Bilan de la scène
     - 219,7
     - 218,4
   * - Travail net
     - Bilan de la scène
     - 427,0
     - 435,0
   * - Compression
     - Température (°C)
     - 488,6
     - 488,5
   * - Compresseur de gaz naturel
     - Température (°C)
     - 394,1
     - 394,2
   * - Détente
     - Température (°C)
     - 826,9
     - 826,8
   * - Échappement
     - Température (°C)
     - 516,4
     - 517,6

**6 grandeurs sur 6** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
