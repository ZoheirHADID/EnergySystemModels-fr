.. _scene_rankine_a_soutirage_et_melange_gicquel_2021_fig_8_10:

Rankine a soutirage et melange (Gicquel 2021 fig. 8.10)
=======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_rankine_a_soutirage_et_melange_gicquel_2021_fig_8_10.svg
   :alt: Scène Rankine a soutirage et melange (Gicquel 2021 fig. 8.10)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 8.10, p. 200 (modèle Thermoptim) : cycle à resurchauffe et soutirage de 15 % du débit à 10 bar vers un réchauffeur à mélange ; 165 bar, 560 °C, 0,023 bar. Publié : 1 550 kW utiles pour 3 586 kW, rendement 0,4322, eau à 118,81 °C après le mélange. Rendements des turbines (0,84 et 0,876) déduits.

**Nœuds employés** (23 nœuds, 29 liaisons) : Capteur ×9, Bouclage (recyclage) ×2, Pompe ×2, Heater_Cooler ×2, Turbine ×2, Diviseur, Mélangeur fluides, Evaporateur, Condenseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Rankine a soutirage et melange (Gicquel 2021 fig. 8.10)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe d'extraction
     - Pompe
     - Débit de fonctionnement (m³/h) = 3.065 ; Puissance à l'arbre (kW) = 0.849 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe alimentaire
     - Pompe
     - Débit de fonctionnement (m³/h) = 3.812 ; Puissance à l'arbre (kW) = 16.354 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Mélangeur
     - Capteur
     - 118.8 °C ; 10.00 bar
   * - Sortie : Pompe d'extraction
     - Capteur
     - 19.7 °C ; 10.00 bar
   * - Sortie : Pompe alimentaire
     - Capteur
     - 120.1 °C ; 165.00 bar
   * - Sortie : Économiseur et évaporateur
     - Capteur
     - 349.9 °C ; 165.00 bar
   * - Sortie : Surchauffeur
     - Capteur
     - 560.0 °C ; 165.00 bar
   * - Sortie : Turbine HP
     - Capteur
     - 210.5 °C ; 10.00 bar
   * - Sortie : Resurchauffeur
     - Capteur
     - 560.0 °C ; 10.00 bar
   * - Sortie : Turbine BP
     - Capteur
     - 19.7 °C ; 0.02 bar
   * - Sortie : Condenseur
     - Capteur
     - 19.7 °C ; 0.02 bar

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
   * - Soutirage, sortie 1
     - Débit (kg/s)
     - 0,1500
     - 0,1500
   * - Pompe d'extraction
     - Enthalpie (kJ/kg)
     - 83,84
     - 83,77
   * - Réchauffeur à mélange
     - Enthalpie (kJ/kg)
     - 499,3
     - 499,2
   * - Réchauffeur à mélange
     - Température (°C)
     - 118,8
     - 118,8
   * - Pompe alimentaire
     - Enthalpie (kJ/kg)
     - 515,6
     - 515,6
   * - Pompe alimentaire
     - Température (°C)
     - 120,1
     - 120,1
   * - Turbine HP
     - Enthalpie (kJ/kg)
     - 2 853
     - 2 853
   * - Turbine BP
     - Titre
     - 0,9759
     - 0,9764
   * - Puissance utile
     - Bilan de la scène
     - 1 550
     - 1 553
   * - Puissance reçue
     - Bilan de la scène
     - 3 586
     - 3 590
   * - Rendement
     - Bilan de la scène
     - 0,4322
     - 0,4326

**11 grandeurs sur 11** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
