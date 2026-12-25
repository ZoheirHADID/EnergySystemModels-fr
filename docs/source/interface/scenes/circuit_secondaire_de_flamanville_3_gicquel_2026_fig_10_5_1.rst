.. _scene_circuit_secondaire_de_flamanville_3_gicquel_2026_fig_10_5_1:

Circuit secondaire de Flamanville 3 (Gicquel 2026 fig. 10.5.1)
==============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_circuit_secondaire_de_flamanville_3_gicquel_2026_fig_10_5_1.svg
   :alt: Scène Circuit secondaire de Flamanville 3 (Gicquel 2026 fig. 10.5.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Advanced Modeling of Thermodynamic Energy Components and Systems (2026), fig. 10.5.1, p. PDF 372 : circuit secondaire de l'EPR de Flamanville 3 à pleine charge, 2 429 kg/s de vapeur à 78 bar, neuf groupes d'étages, séparateur et deux resurchauffeurs. Publié : 1 695 MW utiles pour 4 332 MW, rendement 0,3914. Le poste d'eau BP et la bâche ne sont pas représentés ; les soutirages sont ceux du schéma, les rendements des groupes en sont déduits. La charge partielle (p. PDF 373-377) n'est donnée qu'en graphes.

**Nœuds employés** (93 nœuds, 100 liaisons) : Capteur ×31, Sortie ×16, Diviseur ×14, Turbine ×9, Heater_Cooler ×4, Séparateur liq/vap ×4, Mélangeur fluides ×4, Source ×2, Pompe ×2, Détendeur ×2, Condenseur ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Circuit secondaire de Flamanville 3 (Gicquel 2026 fig. 10.5.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe alimentaire
     - Pompe
     - Débit de fonctionnement (m³/h) = 9866.054 ; Puissance à l'arbre (kW) = 26705.016 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe d'extraction
     - Pompe
     - Débit de fonctionnement (m³/h) = 4759.381 ; Puissance à l'arbre (kW) = 2636.851 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Générateur de vapeur
     - Capteur
     - 293.2 °C ; 78.00 bar
   * - Sortie : Pompe alimentaire
     - Capteur
     - 182.3 °C ; 86.50 bar
   * - Sortie : Réchauffeurs HP
     - Capteur
     - 226.6 °C ; 84.50 bar
   * - Sortie : Vanne d'admission
     - Capteur
     - 286.3 °C ; 70.50 bar
   * - Sortie : Turbine HP 1
     - Capteur
     - 231.3 °C ; 28.63 bar
   * - Sortie : Turbine HP 2
     - Capteur
     - 211.6 °C ; 19.71 bar
   * - Sortie : Turbine HP 3
     - Capteur
     - 184.3 °C ; 11.05 bar
   * - Sortie : Séparateur 0
     - Capteur
     - 184.3 °C ; 11.05 bar
   * - Sortie : Séparateur 0
     - Capteur
     - 184.3 °C ; 11.05 bar
   * - Sortie : Mélangeur
     - Capteur
     - 184.3 °C ; 11.05 bar
   * - Sortie : Condensation, resurchauffe 1
     - Capteur
     - 226.3 °C ; 28.63 bar
   * - Sortie : Condensation, resurchauffe 2
     - Capteur
     - 286.5 °C ; 71.72 bar
   * - …
     - 
     - 19 autres nœuds non reproduits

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
   * - Pompe alimentaire
     - Enthalpie (kJ/kg)
     - 777,0
     - 777,2
   * - Générateur de vapeur
     - Enthalpie (kJ/kg)
     - 2 759
     - 2 759
   * - Générateur de vapeur
     - Titre
     - 0,9976
     - 0,9983
   * - Turbine HP 1
     - Titre
     - 0,8958
     - 0,8954
   * - Turbine HP 2
     - Titre
     - 0,8735
     - 0,8733
   * - Turbine HP 3
     - Titre
     - 0,8481
     - 0,8475
   * - Vapeur asséchée 0
     - Débit (kg/s)
     - 1 604
     - 1 604
   * - Vapeur asséchée 0
     - Titre
     - 0,9936
     - 0,9929
   * - Séparateur 0, sortie 1
     - Débit (kg/s)
     - 275,2
     - 275,2
   * - Condensation, resurchauffe 1
     - Q_cond (kW)
     - 159 166
     - 159 204
   * - Condensation, resurchauffe 2
     - Q_cond (kW)
     - 208 770
     - 208 772
   * - Resurchauffe 1
     - Température (°C)
     - 218,6
     - 218,0
   * - Resurchauffe 2
     - Température (°C)
     - 275,1
     - 275,1
   * - Turbine MP 1
     - Température (°C)
     - 215,3
     - 214,6
   * - Turbine MP 2
     - Température (°C)
     - 151,4
     - 150,6
   * - Turbine BP 1
     - Titre
     - 0,9599
     - 0,9598
   * - Turbine BP 2
     - Titre
     - 0,9409
     - 0,9410
   * - Turbine BP 3
     - Titre
     - 0,9190
     - 0,9192
   * - Turbine BP 4
     - Titre
     - 0,8989
     - 0,8990
   * - Vapeur asséchée 1
     - Titre
     - 0,9683
     - 0,9682
   * - Vapeur asséchée 2
     - Titre
     - 0,9587
     - 0,9588
   * - Vapeur asséchée 3
     - Titre
     - 0,9434
     - 0,9436
   * - Puissance utile
     - Bilan de la scène
     - 1 695 000
     - 1 695 768
   * - Puissance reçue
     - Bilan de la scène
     - 4 332 000
     - 4 332 000
   * - Rendement
     - Bilan de la scène
     - 0,3914
     - 0,3915

**25 grandeurs sur 25** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
