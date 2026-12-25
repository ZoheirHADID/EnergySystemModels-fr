.. _scene_oxycombustion_azep_a_membrane_gicquel_2021_fig_15_46:

Oxycombustion AZEP a membrane (Gicquel 2021 fig. 15.46)
=======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_oxycombustion_azep_a_membrane_gicquel_2021_fig_15_46.svg
   :alt: Scène Oxycombustion AZEP a membrane (Gicquel 2021 fig. 15.46)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 15.46, p. PDF 475 (modèle Thermoptim, titre du schéma : « AZEP cycle ») : oxygène séparé de l'air par une membrane, 13,73 kg/s de méthane, 600 kg/s d'air à 15 bar, vapeur à 70 bar et 400 °C (86,09 et 23,91 kg/s). Publié : 403 345 kW utiles pour 686 168 kW, rendement 0,5878. L'air appauvri est représenté par de l'air. Aucun nœud ne représente le réacteur : les deux courants qui en sortent repartent de sources à l'état publié. La puissance reçue est le débit de méthane par son PCI (nœud « Oxycombustion »). Rendements isentropiques déduits. Les légendes des figures 15.45 et 15.46 sont interverties : on suit le titre du schéma.

**Nœuds employés** (37 nœuds, 39 liaisons) : Capteur ×13, Source ×3, Sortie ×3, Turbine ×3, Afficheur multi-signaux ×3, Heater_Cooler ×2, Échangeur DTLM ×2, Compresseur, Oxy-combustion, Bouclage (recyclage), Pompe, Diviseur, Mélangeur fluides, Condenseur, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Oxycombustion AZEP a membrane (Gicquel 2021 fig. 15.46)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Débit de fonctionnement (m³/h) = 396.244 ; Puissance à l'arbre (kW) = 768.753 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Compresseur d'air
     - Capteur
     - 395.9 °C ; 15.00 bar
   * - Sortie : Préchauffeur d'air
     - Capteur
     - 965.2 °C ; 15.00 bar
   * - Sortie : Chaudière sur l'air appauvri
     - Capteur
     - 125.8 °C ; 1.00 bar
   * - Sortie : Chaudière sur l'air appauvri
     - Capteur
     - 400.0 °C ; 70.00 bar
   * - Sortie : Turbine à air appauvri
     - Capteur
     - 573.4 °C ; 1.00 bar
   * - Sortie : Chaudière sur les fumées
     - Capteur
     - 118.2 °C ; 1.00 bar
   * - Sortie : Chaudière sur les fumées
     - Capteur
     - 400.0 °C ; 70.00 bar
   * - Sortie : Fumées extraites
     - Capteur
     - 1342.8 °C ; 15.50 bar
   * - Sortie : Turbine à fumées
     - Capteur
     - 791.1 °C ; 1.00 bar
   * - Sortie : Turbine à vapeur
     - Capteur
     - 32.9 °C ; 0.05 bar
   * - Sortie : Pompe alimentaire
     - Capteur
     - 33.0 °C ; 70.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - 400.0 °C ; 70.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 32.9 °C ; 0.05 bar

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
   * - Compresseur d'air
     - Température (°C)
     - 395,9
     - 395,9
   * - Préchauffeur d'air
     - Qth(kW)
     - 385 478
     - 386 292
   * - Turbine à air appauvri
     - Température (°C)
     - 573,0
     - 573,4
   * - Turbine à fumées
     - Température (°C)
     - 791,1
     - 791,1
   * - Chaudière sur l'air appauvri, sortie 2
     - Débit (kg/s)
     - 86,09
     - 85,65
   * - Chaudière sur les fumées, sortie 2
     - Débit (kg/s)
     - 23,91
     - 23,83
   * - Turbine à vapeur
     - Titre
     - 0,7970
     - 0,7968
   * - Méthane consommé
     - O2 consommé (kg/s)
     - 54,76
     - 54,77
   * - Puissance utile
     - Bilan de la scène
     - 403 345
     - 400 861
   * - Puissance reçue
     - Bilan de la scène
     - 686 168
     - 686 628
   * - Rendement
     - Bilan de la scène
     - 0,5878
     - 0,5838

**11 grandeurs sur 11** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
