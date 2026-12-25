.. _scene_rankine_a_soutirage_a_30_bar_gicquel_2011_fig_16_1_11:

Rankine a soutirage a 30 bar (Gicquel 2011 fig. 16.1.11)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_rankine_a_soutirage_a_30_bar_gicquel_2011_fig_16_1_11.svg
   :alt: Scène Rankine a soutirage a 30 bar (Gicquel 2011 fig. 16.1.11)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (1re éd., 2011), fig. 16.1.11, p. 550 (modèle Thermoptim) : cycle à resurchauffe et soutirage de 15 % du débit à 30 bar vers un réchauffeur à mélange ; 165 bar, 560 °C, 0,023 bar. Publié : 1 431 kW utiles pour 3 382 kW, rendement 0,423, eau à 125,51 °C après le mélange. Rendements des turbines (0,853 et 0,85) déduits.

**Nœuds employés** (23 nœuds, 29 liaisons) : Capteur ×9, Bouclage (recyclage) ×2, Pompe ×2, Heater_Cooler ×2, Turbine ×2, Diviseur, Mélangeur fluides, Evaporateur, Condenseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Rankine a soutirage a 30 bar (Gicquel 2011 fig. 16.1.11)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Débit de fonctionnement (m³/h) = 3.065 ; Puissance à l'arbre (kW) = 2.551 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe alimentaire
     - Pompe
     - Débit de fonctionnement (m³/h) = 3.830 ; Puissance à l'arbre (kW) = 14.318 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Mélangeur
     - Capteur
     - 125.5 °C ; 30.00 bar
   * - Sortie : Pompe d'extraction
     - Capteur
     - 19.8 °C ; 30.00 bar
   * - Sortie : Pompe alimentaire
     - Capteur
     - 126.7 °C ; 165.00 bar
   * - Sortie : Économiseur et évaporateur
     - Capteur
     - 349.9 °C ; 165.00 bar
   * - Sortie : Surchauffeur
     - Capteur
     - 560.0 °C ; 165.00 bar
   * - Sortie : Turbine HP
     - Capteur
     - 319.0 °C ; 30.00 bar
   * - Sortie : Resurchauffeur
     - Capteur
     - 560.0 °C ; 30.00 bar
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
   * - Pompe d'extraction
     - Enthalpie (kJ/kg)
     - 85,59
     - 85,77
   * - Réchauffeur à mélange
     - Enthalpie (kJ/kg)
     - 529,1
     - 529,2
   * - Réchauffeur à mélange
     - Température (°C)
     - 125,5
     - 125,5
   * - Pompe alimentaire
     - Enthalpie (kJ/kg)
     - 543,7
     - 543,5
   * - Turbine HP
     - Enthalpie (kJ/kg)
     - 3 042
     - 3 042
   * - Turbine HP
     - Température (°C)
     - 318,5
     - 319,0
   * - Resurchauffeur
     - Enthalpie (kJ/kg)
     - 3 591
     - 3 592
   * - Turbine BP
     - Enthalpie (kJ/kg)
     - 2 379
     - 2 380
   * - Turbine BP
     - Titre
     - 0,9353
     - 0,9359
   * - Puissance utile
     - Bilan de la scène
     - 1 431
     - 1 434
   * - Puissance reçue
     - Bilan de la scène
     - 3 382
     - 3 386
   * - Rendement
     - Bilan de la scène
     - 0,4230
     - 0,4235

**12 grandeurs sur 12** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
