.. _scene_combustion_en_boucle_chimique_clc_gicquel_2021_fig_15_45:

Combustion en boucle chimique CLC (Gicquel 2021 fig. 15.45)
===========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_combustion_en_boucle_chimique_clc_gicquel_2021_fig_15_45.svg
   :alt: Scène Combustion en boucle chimique CLC (Gicquel 2021 fig. 15.45)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 15.45, p. PDF 474 (modèle Thermoptim, titre du schéma : « CLC cycle ») : combustion en boucle chimique, 14,2 kg/s de méthane, 630 kg/s d'air comprimé à 20 bar, vapeur à 70 bar et 400 °C (70 et 30 kg/s) resurchauffée à 8 bar. Publié : 378 466 kW utiles pour 710 381 kW, rendement 0,5328. Aucun nœud ne représente le réacteur : les deux courants qui en sortent repartent de sources à l'état publié. La puissance reçue est le débit de méthane par son PCI (nœud « Oxycombustion »). Rendements isentropiques déduits. Les légendes des figures 15.45 et 15.46 sont interverties : on suit le titre du schéma.

**Nœuds employés** (40 nœuds, 44 liaisons) : Capteur ×15, Turbine ×4, Source ×3, Sortie ×3, Échangeur DTLM ×3, Bouclage (recyclage) ×2, Afficheur multi-signaux ×2, Compresseur, Oxy-combustion, Heater_Cooler, Pompe, Diviseur, Mélangeur fluides, Condenseur, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Combustion en boucle chimique CLC (Gicquel 2021 fig. 15.45)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Débit de fonctionnement (m³/h) = 357.313 ; Puissance à l'arbre (kW) = 692.754 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Compresseur d'air
     - Capteur
     - 494.1 °C ; 20.00 bar
   * - Sortie : Chaudière sur l'air appauvri
     - Capteur
     - 164.8 °C ; 1.00 bar
   * - Sortie : Chaudière sur l'air appauvri
     - Capteur
     - 400.0 °C ; 70.00 bar
   * - Sortie : Turbine à air appauvri
     - Capteur
     - 505.5 °C ; 1.00 bar
   * - Sortie : Chaudière sur les fumées
     - Capteur
     - 164.4 °C ; 1.00 bar
   * - Sortie : Chaudière sur les fumées
     - Capteur
     - 400.0 °C ; 70.00 bar
   * - Sortie : Resurchauffeur
     - Capteur
     - 940.3 °C ; 1.00 bar
   * - Sortie : Resurchauffeur
     - Capteur
     - 400.0 °C ; 8.00 bar
   * - Sortie : Fumées du réacteur
     - Capteur
     - 2108.2 °C ; 20.00 bar
   * - Sortie : Turbine à fumées
     - Capteur
     - 1335.4 °C ; 1.00 bar
   * - Sortie : Turbine à vapeur HP
     - Capteur
     - 170.4 °C ; 8.00 bar
   * - Sortie : Turbine à vapeur BP
     - Capteur
     - 45.8 °C ; 0.10 bar
   * - Sortie : Pompe alimentaire
     - Capteur
     - 46.0 °C ; 70.00 bar
   * - …
     - 
     - 2 autres nœuds non reproduits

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
     - 494,1
     - 494,1
   * - Turbine à air appauvri
     - Température (°C)
     - 505,5
     - 505,5
   * - Turbine à fumées
     - Température (°C)
     - 1 335
     - 1 335
   * - Chaudière sur l'air appauvri, sortie 2
     - Débit (kg/s)
     - 70,00
     - 70,43
   * - Chaudière sur les fumées, sortie 2
     - Débit (kg/s)
     - 30,00
     - 29,63
   * - Resurchauffeur, sortie 2
     - Débit (kg/s)
     - 100,0
     - 98,24
   * - Turbine à vapeur HP
     - Titre
     - 0,9879
     - 0,9868
   * - Turbine à vapeur BP
     - Titre
     - 0,9634
     - 0,9638
   * - Méthane consommé
     - O2 consommé (kg/s)
     - 56,66
     - 56,64
   * - Puissance utile
     - Bilan de la scène
     - 378 466
     - 380 359
   * - Puissance reçue
     - Bilan de la scène
     - 710 381
     - 710 133
   * - Rendement
     - Bilan de la scène
     - 0,5328
     - 0,5356

**12 grandeurs sur 12** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
