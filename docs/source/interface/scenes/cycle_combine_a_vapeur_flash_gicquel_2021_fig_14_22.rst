.. _scene_cycle_combine_a_vapeur_flash_gicquel_2021_fig_14_22:

Cycle combine a vapeur flash (Gicquel 2021 fig. 14.22)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cycle_combine_a_vapeur_flash_gicquel_2021_fig_14_22.svg
   :alt: Scène Cycle combine a vapeur flash (Gicquel 2021 fig. 14.22)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 14.22, p. 388 (modèle Thermoptim) : cycle combiné à vapeur flash, 88,2 kg/s d'eau vaporisée à 70 bar, dont 18 % détendus à 30 bar et mélangés à l'échappement de la turbine HP, condenseur à 0,03 bar. Publié : 225 046 kW utiles pour 466 080 kW, rendement 0,4828, fumées à 120,5 °C. Le débit d'eau est calculé par la chaudière, dont les températures de sortie sont celles du schéma. Écarts des surchauffeurs (219,33 et 205,45 K) et rendements isentropiques des turbines (0,878, 0,842 et 0,85) déduits. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (41 nœuds, 48 liaisons) : Capteur ×18, Turbine ×3, Source ×2, Sortie ×2, Évapocondenseur ×2, Mélangeur fluides ×2, Pompe ×2, Afficheur multi-signaux ×2, Compresseur, Combusteur, Échangeur DTLM, Bouclage (recyclage), Diviseur, Ballon de flash / séparateur, Condenseur, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Cycle combine a vapeur flash (Gicquel 2021 fig. 14.22)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe du flash
     - Pompe
     - Débit de fonctionnement (m³/h) = 1.090 ; Puissance à l'arbre (kW) = 1.209 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe alimentaire
     - Pompe
     - Débit de fonctionnement (m³/h) = 317.947 ; Puissance à l'arbre (kW) = 617.002 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Compresseur
     - Capteur
     - 443.2 °C ; 16.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1166.8 °C ; 16.00 bar
   * - Sortie : Turbine à gaz
     - Capteur
     - 565.7 °C ; 1.30 bar
   * - Sortie : Surchauffeur HP
     - Capteur
     - 539.8 °C ; 1.20 bar
   * - Sortie : Surchauffeur HP
     - Capteur
     - 346.4 °C ; 70.00 bar
   * - Sortie : Surchauffeur BP
     - Capteur
     - 506.7 °C ; 1.10 bar
   * - Sortie : Surchauffeur BP
     - Capteur
     - 334.3 °C ; 30.00 bar
   * - Sortie : Économiseur et évaporateur HP
     - Capteur
     - 120.5 °C ; 1.00 bar
   * - Sortie : Économiseur et évaporateur HP
     - Capteur
     - 286.3 °C ; 70.00 bar
   * - Sortie : Flash à 30 bar
     - Capteur
     - 233.9 °C ; 30.00 bar
   * - Sortie : Flash à 30 bar
     - Capteur
     - 233.9 °C ; 30.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - 244.4 °C ; 30.00 bar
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
   * - Compresseur
     - Température (°C)
     - 442,6
     - 443,2
   * - Turbine à gaz
     - Température (°C)
     - 565,1
     - 565,7
   * - Surchauffeur HP, sortie 2
     - Température (°C)
     - 345,8
     - 346,4
   * - Surchauffeur HP, sortie 1
     - Température (°C)
     - 539,3
     - 539,8
   * - Surchauffeur BP, sortie 2
     - Température (°C)
     - 333,8
     - 334,3
   * - Surchauffeur BP, sortie 1
     - Température (°C)
     - 506,0
     - 506,7
   * - Économiseur et évaporateur HP, sortie 2
     - Débit (kg/s)
     - 88,23
     - 88,32
   * - Économiseur et évaporateur HP, sortie 2
     - Enthalpie (kJ/kg)
     - 2 776
     - 2 775
   * - Économiseur et évaporateur HP, sortie 1
     - Puissance (kW)
     - 235 187
     - 235 342
   * - Flash à 30 bar, sortie 1
     - Débit (kg/s)
     - 15,67
     - 15,67
   * - Turbine HP
     - Enthalpie (kJ/kg)
     - 2 845
     - 2 847
   * - Mélangeur de vapeurs
     - Enthalpie (kJ/kg)
     - 2 837
     - 2 839
   * - Turbine BP
     - Enthalpie (kJ/kg)
     - 2 147
     - 2 147
   * - Turbine BP
     - Titre
     - 0,8370
     - 0,8372
   * - Puissance utile
     - Bilan de la scène
     - 225 046
     - 225 477
   * - Puissance reçue
     - Bilan de la scène
     - 466 080
     - 466 375
   * - Rendement
     - Bilan de la scène
     - 0,4828
     - 0,4835

**17 grandeurs sur 17** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
