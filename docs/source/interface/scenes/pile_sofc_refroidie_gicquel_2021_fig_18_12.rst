.. _scene_pile_sofc_refroidie_gicquel_2021_fig_18_12:

Pile SOFC refroidie (Gicquel 2021 fig. 18.12)
=============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pile_sofc_refroidie_gicquel_2021_fig_18_12.svg
   :alt: Scène Pile SOFC refroidie (Gicquel 2021 fig. 18.12)
   :align: center
   :width: 655px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 18.12, p. PDF 542 (modèle Thermoptim) : pile SOFC refroidie, 4 g/s d'hydrogène et 120 g/s d'air à 500 °C, taux d'utilisation 0,48, rendement 0,44. Publié : 101,16 kW électriques, 86,11 kW aux gaz (973,41 °C), 43,06 kW au refroidissement, 17,38 g/s de vapeur à 40 bar et 450 °C. Les gaz sortants partent de 500 °C (température d'entrée) et reçoivent la chaleur que la pile ne convertit pas : la somme des deux puissances est comparée au bilan sur PCI. La « chaleur fatale » affichée par la pile est sur PCS (eau condensée) et n'est pas comparable. Remarque : 360 A dans 400 cellules demandent 1,50 g/s d'hydrogène (loi de Faraday) et non les 1,92 g/s du taux d'utilisation publié.

**Nœuds employés** (16 nœuds, 13 liaisons) : Source ×3, Heater_Cooler ×3, Sortie ×3, Capteur ×3, Afficheur multi-signaux ×2, Pile à combustible, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Pile SOFC refroidie (Gicquel 2021 fig. 18.12)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pile à oxyde solide
     - Pile à combustible
     - Puissance électrique (kW) = 101.342 ; Débit H2 consommé (kg/h) = 6.9120 ; Rendement HHV effectif (-) = 0.372
   * - Combustible sortant, 500 °C
     - Source
     - Temp. effective (°C) = 500.000 ; Pression effective (bar) = 1.000
   * - Combustible sortant
     - Heater_Cooler
     - Qth(kW) = 33.471 ; Temp. sortie (°C) = 973.41 ; Débit (kg/h) = 69.264
   * - Combustible sortant, rejet
     - Sortie
     - Température (°C) = 973.4 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 69.264 kg/h
   * - Air appauvri, 500 °C
     - Source
     - Temp. effective (°C) = 500.000 ; Pression effective (bar) = 1.000
   * - Air appauvri
     - Heater_Cooler
     - Qth(kW) = 57.427 ; Temp. sortie (°C) = 973.41 ; Débit (kg/h) = 377.136
   * - Air appauvri, rejet
     - Sortie
     - Température (°C) = 973.4 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 377.136 kg/h
   * - Eau sous pression
     - Source
     - Temp. effective (°C) = 200.000 ; Pression effective (bar) = 40.000
   * - Refroidissement de la pile
     - Heater_Cooler
     - Qth(kW) = 43.056 ; Temp. sortie (°C) = 450.00 ; Débit (kg/h) = 62.553
   * - Vapeur produite
     - Sortie
     - Température (°C) = 450.0 °C ; Pression (bar) = 40.000 bar ; Débit (kg/h) = 62.553 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 18.12, p. PDF 542 (modèle Thermoptim) : ; pile SOFC refroidie, 4 g/s d'hydrogène et ; 120 g/s d'air à 500 °C, taux d'utilisation ; 0,48, rendement 0,44. Publié : 101,16 kW ; électriques, 86,11 kW aux gaz (973,41 °C), ; 43,06 kW au refroidissement, 17,38 g/s de ; vapeur à 40 bar et 450 °C. Les gaz ; sortants partent de 500 °C (température ; d'entrée) et reçoivent la chaleur que la ; pile ne convertit pas : la somme des deux ; puissances est comparée au bilan sur PCI. ; La « chaleur fatale » affichée par la pile ; est sur PCS (eau condensée) et n'est pas ; comparable. Remarque : 360 A dans 400 ; cellules demandent 1,50 g/s d'hydrogène ; (loi de Faraday) et non les 1,92 g/s du ; taux d'utilisation publié.
   * - Sortie : Combustible sortant
     - Capteur
     - 973.4 °C ; 1.00 bar
   * - Sortie : Air appauvri
     - Capteur
     - 973.4 °C ; 1.00 bar
   * - Sortie : Refroidissement de la pile
     - Capteur
     - 450.0 °C ; 40.00 bar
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
   * - Pile à oxyde solide
     - Puissance électrique (kW)
     - 101,2
     - 101,3
   * - Chaleur reçue par les gaz
     - Bilan de la scène
     - 86,11
     - 90,90
   * - Refroidissement de la pile
     - Débit (kg/s)
     - 0,0174
     - 0,0174
   * - Refroidissement de la pile
     - Enthalpie (kJ/kg)
     - 3 331
     - 3 331

**4 grandeurs sur 4** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
