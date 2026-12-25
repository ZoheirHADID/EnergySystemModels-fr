.. _scene_cycle_combine_a_une_pression_gicquel_2021_fig_10_5:

Cycle combine a une pression (Gicquel 2021 fig. 10.5)
=====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cycle_combine_a_une_pression_gicquel_2021_fig_10_5.svg
   :alt: Scène Cycle combine a une pression (Gicquel 2021 fig. 10.5)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 10.5, p. 269 (modèle Thermoptim) : cycle combiné à un niveau de pression, 550 kg/s d'air, 16 bar, 1 120 °C, vapeur à 120 bar (74 kg/s), condenseur à 0,03 bar. Publié : 226 475 kW utiles pour 466 080 kW, rendement 0,4859, vapeur à 520 °C, fumées à 164,77 °C. Un seul échangeur remplace les trois du schéma ; son pincement (334,48 - 324,65 = 9,83 K, à l'entrée de l'évaporateur) fixe la température de la vapeur et celle des fumées. Rendements : 0,85 polytropique (p. 217) ; 0,85 isentropique pour la vapeur, déduit. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (23 nœuds, 26 liaisons) : Capteur ×8, Source ×2, Sortie ×2, Turbine ×2, Afficheur multi-signaux ×2, Compresseur, Combusteur, Évapocondenseur, Bouclage (recyclage), Pompe, Condenseur, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Cycle combine a une pression (Gicquel 2021 fig. 10.5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Débit de fonctionnement (m³/h) = 267.161 ; Puissance à l'arbre (kW) = 887.870 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Compresseur
     - Capteur
     - 443.2 °C ; 16.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1166.8 °C ; 16.00 bar
   * - Sortie : Chaudière de récupération
     - Capteur
     - 164.5 °C ; 1.00 bar
   * - Sortie : Chaudière de récupération
     - Capteur
     - 523.5 °C ; 120.00 bar
   * - Sortie : Turbine à gaz
     - Capteur
     - 560.9 °C ; 1.30 bar
   * - Sortie : Pompe alimentaire
     - Capteur
     - 24.3 °C ; 120.00 bar
   * - Sortie : Turbine à vapeur
     - Capteur
     - 24.1 °C ; 0.03 bar
   * - Sortie : Condenseur
     - Capteur
     - 24.1 °C ; 0.03 bar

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
   * - Compresseur
     - Température (°C)
     - 442,6
     - 443,2
   * - Turbine à gaz
     - Température (°C)
     - 559,4
     - 560,9
   * - Chaudière de récupération, sortie 2
     - Température (°C)
     - 520,0
     - 523,5
   * - Chaudière de récupération, sortie 2
     - Enthalpie (kJ/kg)
     - 3 402
     - 3 413
   * - Chaudière de récupération, sortie 1
     - Température (°C)
     - 164,8
     - 164,5
   * - Chaudière de récupération, sortie 1
     - Puissance (kW)
     - 243 401
     - 244 175
   * - Turbine à vapeur
     - Titre
     - 0,8437
     - 0,8459
   * - Pompe alimentaire
     - Enthalpie (kJ/kg)
     - 113,0
     - 113,0
   * - Puissance utile
     - Bilan de la scène
     - 226 475
     - 226 846
   * - Puissance reçue
     - Bilan de la scène
     - 466 080
     - 466 375
   * - Rendement
     - Bilan de la scène
     - 0,4859
     - 0,4864

**11 grandeurs sur 11** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
