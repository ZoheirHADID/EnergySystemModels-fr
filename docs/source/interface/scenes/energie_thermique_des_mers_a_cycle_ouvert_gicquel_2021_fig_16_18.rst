.. _scene_energie_thermique_des_mers_a_cycle_ouvert_gicquel_2021_fig_16_18:

Energie thermique des mers a cycle ouvert (Gicquel 2021 fig. 16.18)
===================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_energie_thermique_des_mers_a_cycle_ouvert_gicquel_2021_fig_16_18.svg
   :alt: Scène Energie thermique des mers a cycle ouvert (Gicquel 2021 fig. 16.18)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 16.18, p. 451 (modèle Thermoptim) : énergie thermique des mers, cycle ouvert, 6 156 kg/s d'eau de surface à 26 °C détendue à 0,0288 bar, condensation à 0,0129 bar. Publié : 27,66 kg/s d'eau douce, 2 702 kg/s d'eau profonde, 1 892 kW sur le schéma et 1 300 kW dans le texte. La différence est la pompe d'extraction (597 kW ici), que le schéma ne compte pas. Rendement de la turbine (0,65) déduit ; débit d'eau profonde calculé par le condenseur.

**Nœuds employés** (20 nœuds, 24 liaisons) : Capteur ×8, Pompe ×2, Source ×2, Sortie ×2, Ballon de flash / séparateur, Échangeur DTLM, Mélangeur fluides, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Energie thermique des mers a cycle ouvert (Gicquel 2021 fig. 16.18)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Évaporateur flash
     - Ballon de flash / séparateur
     - T° saturation (°C) = 23.40 ; Fraction vapeur (-) = 0.0045 ; T° flash (°C) = 23.40
   * - Condenseur
     - Échangeur DTLM
     - Puissance (kW) = -67175.003 ; Conductance UA (W/K) = 27617254.73 ; DTLM (K) = 2.43
   * - Mélangeur de rejet
     - Mélangeur fluides
     - T° sortie (°C) = 19.29 ; Débit mélangé (kg/s) = 8820.4200 ; Enthalpie sortie (kJ/kg) = 81.034
   * - Turbine
     - Turbine
     - Q_turb(kW) = 1893.532 ; Temp. isentrop. (°C) = 10.73
   * - Pompe d'extraction
     - Pompe
     - Débit de fonctionnement (m³/h) = 22119.778 ; Puissance à l'arbre (kW) = 596.729 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe à eau douce
     - Pompe
     - Débit de fonctionnement (m³/h) = 99.342 ; Puissance à l'arbre (kW) = 2.724 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Eau de surface
     - Source
     - Temp. effective (°C) = 26.000 ; Pression effective (bar) = 1.000
   * - Eau profonde
     - Source
     - Temp. effective (°C) = 4.000 ; Pression effective (bar) = 1.000
   * - Rejet en mer
     - Sortie
     - Température (°C) = 19.3 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 31753512.105 kg/h
   * - Eau douce
     - Sortie
     - Température (°C) = 9.5 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 99312.354 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 16.18, p. 451 (modèle Thermoptim) : ; énergie thermique des mers, cycle ouvert, ; 6 156 kg/s d'eau de surface à 26 °C ; détendue à 0,0288 bar, condensation à ; 0,0129 bar. Publié : 27,66 kg/s d'eau ; douce, 2 702 kg/s d'eau profonde, 1 892 kW ; sur le schéma et 1 300 kW dans le texte. ; La différence est la pompe d'extraction ; (597 kW ici), que le schéma ne compte pas. ; Rendement de la turbine (0,65) déduit ; ; débit d'eau profonde calculé par le ; condenseur.
   * - Sortie : Évaporateur flash
     - Capteur
     - 23.4 °C ; 0.03 bar
   * - Sortie : Évaporateur flash
     - Capteur
     - 23.4 °C ; 0.03 bar
   * - Sortie : Condenseur
     - Capteur
     - 9.5 °C ; 0.01 bar
   * - …
     - 
     - 6 autres nœuds non reproduits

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
   * - Évaporateur flash, sortie 1
     - Débit (kg/s)
     - 27,66
     - 27,59
   * - Évaporateur flash, sortie 1
     - Enthalpie (kJ/kg)
     - 2 544
     - 2 544
   * - Évaporateur flash, sortie 1
     - Température (°C)
     - 23,39
     - 23,40
   * - Turbine
     - Température (°C)
     - 10,75
     - 10,73
   * - Turbine
     - Titre
     - 0,9817
     - 0,9816
   * - Turbine
     - Enthalpie (kJ/kg)
     - 2 476
     - 2 475
   * - Turbine
     - Q_turb(kW)
     - 1 895
     - 1 894
   * - Condenseur, sortie 1
     - Puissance (kW)
     - 67 367
     - 67 175
   * - Condenseur, sortie 2
     - Débit (kg/s)
     - 2 702
     - 2 692
   * - Mélangeur de rejet
     - Température (°C)
     - 19,24
     - 19,29
   * - Mélangeur de rejet
     - Débit (kg/s)
     - 8 830
     - 8 820
   * - Puissance utile
     - Bilan de la scène
     - 1 300
     - 1 294

**12 grandeurs sur 12** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
