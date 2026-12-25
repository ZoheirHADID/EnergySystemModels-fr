.. _scene_circuit_secondaire_d_un_rep_gicquel_2021_fig_8_25:

Circuit secondaire d'un REP (Gicquel 2021 fig. 8.25)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_circuit_secondaire_d_un_rep_gicquel_2021_fig_8_25.svg
   :alt: Scène Circuit secondaire d'un REP (Gicquel 2021 fig. 8.25)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 8.24 et 8.25, p. 210-211 (modèle Thermoptim ; même modèle : 1re éd. 2011, fig. 16.3.5) : circuit secondaire d'un réacteur à eau pressurisée, vapeur saturée à 56 bar, 1 kg/s, séparateur et surchauffeur à 11 bar, condenseur à 0,07 bar. Publié : 771 kW utiles pour 2 467 kW, rendement 0,3125, titres 0,8803 et 0,8682 en fin de détente. Rendements des turbines (0,896 et 0,857) et des pompes (0,90), écart de 12,69 K au bout chaud du surchauffeur : déduits. Les états du schéma donnent 777 kW, comme la scène ; le bilan imprimé s'en écarte de 0,8 %.

**Nœuds employés** (34 nœuds, 42 liaisons) : Capteur ×16, Détendeur ×4, Turbine ×2, Pompe ×2, Bouclage (recyclage), Diviseur, Séparateur liq/vap, Évapocondenseur, Mélangeur fluides, Condenseur, Heater_Cooler, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Circuit secondaire d'un REP (Gicquel 2021 fig. 8.25)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Débit de fonctionnement (m³/h) = 2.926 ; Puissance à l'arbre (kW) = 1.348 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe alimentaire
     - Pompe
     - Débit de fonctionnement (m³/h) = 3.692 ; Puissance à l'arbre (kW) = 6.715 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Vanne du surchauffeur
     - Capteur
     - 265.8 °C ; 51.50 bar
   * - Sortie : Vanne HP
     - Capteur
     - 263.9 °C ; 50.00 bar
   * - Sortie : Séparateur-sécheur
     - Capteur
     - 184.1 °C ; 11.00 bar
   * - Sortie : Séparateur-sécheur
     - Capteur
     - 184.1 °C ; 11.00 bar
   * - Sortie : Surchauffeur
     - Capteur
     - 265.8 °C ; 51.50 bar
   * - Sortie : Surchauffeur
     - Capteur
     - 253.1 °C ; 11.00 bar
   * - Sortie : Turbine BP
     - Capteur
     - 39.0 °C ; 0.07 bar
   * - Sortie : Laminage des condensats HP
     - Capteur
     - 184.1 °C ; 11.00 bar
   * - Sortie : Laminage basse pression
     - Capteur
     - 39.2 °C ; 11.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - 75.5 °C ; 11.00 bar
   * - Sortie : Turbine HP
     - Capteur
     - 184.1 °C ; 11.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 39.0 °C ; 0.07 bar
   * - …
     - 
     - 4 autres nœuds non reproduits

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
   * - Vanne du surchauffeur
     - Titre
     - 0,9976
     - 0,9974
   * - Vanne HP
     - Titre
     - 0,9968
     - 0,9967
   * - Turbine HP
     - Titre
     - 0,8803
     - 0,8799
   * - Séparateur-sécheur, sortie 2
     - Débit (kg/s)
     - 0,8070
     - 0,8068
   * - Séparateur-sécheur, sortie 1
     - Débit (kg/s)
     - 0,1100
     - 0,1102
   * - Surchauffeur, sortie 2
     - Température (°C)
     - 253,1
     - 253,1
   * - Surchauffeur, sortie 2
     - Enthalpie (kJ/kg)
     - 2 946
     - 2 946
   * - Surchauffeur, sortie 1
     - Enthalpie (kJ/kg)
     - 1 163
     - 1 178
   * - Turbine BP
     - Titre
     - 0,8682
     - 0,8685
   * - Pompe d'extraction
     - Enthalpie (kJ/kg)
     - 165,1
     - 165,0
   * - Bâche alimentaire
     - Enthalpie (kJ/kg)
     - 315,6
     - 317,0
   * - Bâche alimentaire
     - Température (°C)
     - 75,18
     - 75,50
   * - Pompe alimentaire
     - Enthalpie (kJ/kg)
     - 322,3
     - 323,7
   * - Économiseur
     - Enthalpie (kJ/kg)
     - 1 241
     - 1 241
   * - Puissance utile
     - Bilan de la scène
     - 771,0
     - 777,5
   * - Puissance reçue
     - Bilan de la scène
     - 2 467
     - 2 465
   * - Rendement
     - Bilan de la scène
     - 0,3125
     - 0,3154

**17 grandeurs sur 17** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
