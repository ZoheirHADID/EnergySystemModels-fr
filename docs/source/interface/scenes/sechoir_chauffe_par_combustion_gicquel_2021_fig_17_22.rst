.. _scene_sechoir_chauffe_par_combustion_gicquel_2021_fig_17_22:

Sechoir chauffe par combustion (Gicquel 2021 fig. 17.22)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_sechoir_chauffe_par_combustion_gicquel_2021_fig_17_22.svg
   :alt: Scène Sechoir chauffe par combustion (Gicquel 2021 fig. 17.22)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 17.22, p. PDF 531 (modèle Thermoptim) : le même séchoir chauffé par la combustion directe de 6,99 g/s de gaz naturel dans 2 480 g/s d'air à 25 °C. Publié : 160 °C, 340,6 kW, 2 557,89 g/s de gaz humides. Le séchoir reçoit un air humide de même débit ; son humidité (6,07 g/kg) est l'eau de la combustion (déduit). La sortie publiée (77,11 °C) n'est pas comparée : pour la même évaporation, la fig. 17.18 donne 91,08 °C, que le bilan d'énergie confirme ; 77 °C demanderaient 30 kW de pertes.

**Nœuds employés** (10 nœuds, 7 liaisons) : Source ×2, Afficheur multi-signaux ×2, Combusteur, Sortie, Séchage par atomisation, Libelle, Capteur, Capteur air humide.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Sechoir chauffe par combustion (Gicquel 2021 fig. 17.22)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Foyer
     - Combusteur
     - Puissance combustible (kW) = 340.644 ; Température entrée (°C) = 25.00 ; Température sortie (°C) = 160.45
   * - Air de combustion
     - Source
     - Temp. effective (°C) = 25.000 ; Pression effective (bar) = 1.013
   * - Gaz chauds
     - Sortie
     - Température (°C) = 160.5 °C ; Pression (bar) = 1.013 bar ; Débit (kg/h) = 8953.164 kg/h
   * - Gaz naturel
     - Source
     - Temp. effective (°C) = 26.850 ; Pression effective (bar) = 1.013
   * - Séchoir à atomisation
     - Séchage par atomisation
     - Eau évaporée (kg/s) = 0.0709 ; Poudre produite (kg/s) = 0.0509 ; T° air sortie (°C) = 87.8
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 17.22, p. PDF 531 (modèle Thermoptim) : le ; même séchoir chauffé par la combustion ; directe de 6,99 g/s de gaz naturel dans 2 ; 480 g/s d'air à 25 °C. Publié : 160 °C, ; 340,6 kW, 2 557,89 g/s de gaz humides. Le ; séchoir reçoit un air humide de même débit ; ; son humidité (6,07 g/kg) est l'eau de la ; combustion (déduit). La sortie publiée ; (77,11 °C) n'est pas comparée : pour la ; même évaporation, la fig. 17.18 donne ; 91,08 °C, que le bilan d'énergie confirme ; ; 77 °C demanderaient 30 kW de pertes.
   * - Sortie : Foyer
     - Capteur
     - 160.5 °C ; 1.01 bar
   * - Sortie : Séchoir à atomisation
     - Capteur air humide
     - 87.8 °C ; 8 % HR
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance combustible : 340.6 kW ; Débit sortie : 2.49 kg/s ; Facteur d'air λ : 21.2 ; O2 fumées, sur sec : 20.1 % ; Air stœchiométrique : 16.7 kg/kg ; Valeurs = 340.6 ; 2.49 ; 21.2 ; 20.1 ; 16.7 ; Source = Combusteur
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance thermique : 5.95 kW ; Eau évaporée : 0.071 kg/s ; Poudre produite : 0.051 kg/s ; Consommation spécifique : 2664 kJ/kg ; Valeurs = 5.95 ; 0.071 ; 0.051 ; 2664 ; Source = Séchage par atomisation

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
   * - Foyer
     - Débit (kg/s)
     - 2,487
     - 2,487
   * - Foyer
     - Température (°C)
     - 160,0
     - 160,5
   * - Foyer
     - Puissance combustible (kW)
     - 340,6
     - 340,6
   * - Séchoir à atomisation
     - Poudre produite (kg/s)
     - 0,0509
     - 0,0509

**4 grandeurs sur 4** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
