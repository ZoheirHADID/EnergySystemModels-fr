.. _scene_pile_sofc_gicquel_2021_fig_18_9:

Pile SOFC (Gicquel 2021 fig. 18.9)
==================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pile_sofc_gicquel_2021_fig_18_9.svg
   :alt: Scène Pile SOFC (Gicquel 2021 fig. 18.9)
   :align: center
   :width: 622px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 18.9, p. PDF 539-541 (modèle Thermoptim) : pile SOFC, 4 g/s d'hydrogène et 120 g/s d'air à 500 °C, taux d'utilisation 0,48, rendement 0,44. Publié : 101,2 kW électriques, gaz à 1 185,55 °C. Les gaz sortants partent de 500 °C (température d'entrée) et reçoivent la chaleur que la pile ne convertit pas : la somme des deux puissances est comparée au bilan sur PCI. La « chaleur fatale » affichée par la pile est sur PCS (eau condensée) et n'est pas comparable. Remarque : 360 A dans 400 cellules demandent 1,50 g/s d'hydrogène (loi de Faraday) et non les 1,92 g/s du taux d'utilisation publié.

**Nœuds employés** (12 nœuds, 9 liaisons) : Source ×2, Heater_Cooler ×2, Sortie ×2, Capteur ×2, Afficheur multi-signaux ×2, Pile à combustible, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Pile SOFC (Gicquel 2021 fig. 18.9)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - Qth(kW) = 49.599 ; Temp. sortie (°C) = 1185.55 ; Débit (kg/h) = 69.264
   * - Combustible sortant, rejet
     - Sortie
     - Température (°C) = 1185.6 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 69.264 kg/h
   * - Air appauvri, 500 °C
     - Source
     - Temp. effective (°C) = 500.000 ; Pression effective (bar) = 1.000
   * - Air appauvri
     - Heater_Cooler
     - Qth(kW) = 84.415 ; Temp. sortie (°C) = 1185.55 ; Débit (kg/h) = 377.136
   * - Air appauvri, rejet
     - Sortie
     - Température (°C) = 1185.5 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 377.136 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 18.9, p. PDF 539-541 (modèle Thermoptim) : ; pile SOFC, 4 g/s d'hydrogène et 120 g/s ; d'air à 500 °C, taux d'utilisation 0,48, ; rendement 0,44. Publié : 101,2 kW ; électriques, gaz à 1 185,55 °C. Les gaz ; sortants partent de 500 °C (température ; d'entrée) et reçoivent la chaleur que la ; pile ne convertit pas : la somme des deux ; puissances est comparée au bilan sur PCI. ; La « chaleur fatale » affichée par la pile ; est sur PCS (eau condensée) et n'est pas ; comparable. Remarque : 360 A dans 400 ; cellules demandent 1,50 g/s d'hydrogène ; (loi de Faraday) et non les 1,92 g/s du ; taux d'utilisation publié.
   * - Sortie : Combustible sortant
     - Capteur
     - 1185.6 °C ; 1.00 bar
   * - Sortie : Air appauvri
     - Capteur
     - 1185.5 °C ; 1.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement HHV effectif : 37.2 % ; Chaleur fatale : 170.9 kW ; Puissance électrique : 101.3 kW ; Débit eau produite : 61.8 kg/h ; Valeurs = 37.2 ; 170.9 ; 101.3 ; 61.8 ; Source = Pile à combustible
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Air appauvri : 84.4 kW ; Combustible sortant : 49.6 kW ; Valeurs = 84.4 ; 49.6 ; Source = Heater_Cooler, Heater_Cooler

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
     - 129,2
     - 134,0

**2 grandeurs sur 2** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
