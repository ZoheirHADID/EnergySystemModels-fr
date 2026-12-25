.. _scene_evaporateur_a_simple_effet_gicquel_2021_fig_17_2:

Evaporateur a simple effet (Gicquel 2021 fig. 17.2)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_evaporateur_a_simple_effet_gicquel_2021_fig_17_2.svg
   :alt: Scène Evaporateur a simple effet (Gicquel 2021 fig. 17.2)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 17.2, p. PDF 512 (modèle Thermoptim) : évaporateur à simple effet, 2 kg/s d'eau de mer à 70 °C et 3,5 % de sel, 1,01 bar, concentrée à 7 %. Publié : 1,27 kg/s de vapeur à 12 bar, 2 515 kW, 1 kg/s de vapeur produite, 2 552 kW au condenseur, ébullition à 101,1 °C. Le circuit est à l'eau pure : l'élévation ébullioscopique (1,1 K) n'y est pas ; le nœud « Bilan de l'évaporateur » tient compte du sel dans le bilan de matière (chaleur massique 3,9 kJ/(kg.K) déduite). Chaque calandre est représentée par ses deux faces : la vapeur qui se condense, et le liquide qui reçoit cette chaleur par une liaison de signal.

**Nœuds employés** (18 nœuds, 16 liaisons) : Capteur ×5, Sortie ×3, Heater_Cooler ×2, Source ×2, Afficheur multi-signaux ×2, Condenseur, Séparateur liq/vap, Évaporateur multi-effet, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Evaporateur a simple effet (Gicquel 2021 fig. 17.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Vapeur de chauffe condensée
     - Condenseur
     - Q_cond (kW) = 2522.050 ; Tcond(°C) = 187.96
   * - Eau de mer chauffée
     - Heater_Cooler
     - Qth(kW) = 2522.050 ; Temp. sortie (°C) = 99.88 ; Débit (kg/h) = 7200.000
   * - Séparateur
     - Séparateur liq/vap
     - Titre vapeur entrée (-) = 0.5032 ; T° saturation (°C) = 99.88
   * - Vapeur de chauffe
     - Source
     - Temp. effective (°C) = 187.960 ; Pression effective (bar) = 12.000
   * - Condensat
     - Sortie
     - Température (°C) = 187.9 °C ; Pression (bar) = 12.000 bar ; Débit (kg/h) = 4572.000 kg/h
   * - Eau de mer
     - Source
     - Temp. effective (°C) = 70.000 ; Pression effective (bar) = 1.010
   * - Saumure
     - Sortie
     - Température (°C) = 99.9 °C ; Pression (bar) = 1.010 bar ; Débit (kg/h) = 3577.302 kg/h
   * - Condenseur d'eau douce
     - Heater_Cooler
     - Qth(kW) = -2565.640 ; Temp. sortie (°C) = 30.00 ; Débit (kg/h) = 3622.698
   * - Eau douce
     - Sortie
     - Température (°C) = 30.0 °C ; Pression (bar) = 1.010 bar ; Débit (kg/h) = 3622.698 kg/h
   * - Bilan de l'évaporateur
     - Évaporateur multi-effet
     - Débit concentrat (kg/s) = 1.0000 ; Eau évaporée (kg/s) = 1.0000 ; Vapeur vive (kg/s) = 1.2540
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 17.2, p. PDF 512 (modèle Thermoptim) : ; évaporateur à simple effet, 2 kg/s d'eau ; de mer à 70 °C et 3,5 % de sel, 1,01 bar, ; concentrée à 7 %. Publié : 1,27 kg/s de ; vapeur à 12 bar, 2 515 kW, 1 kg/s de ; vapeur produite, 2 552 kW au condenseur, ; ébullition à 101,1 °C. Le circuit est à ; l'eau pure : l'élévation ébullioscopique ; (1,1 K) n'y est pas ; le nœud « Bilan de ; l'évaporateur » tient compte du sel dans ; le bilan de matière (chaleur massique 3,9 ; kJ/(kg.K) déduite). Chaque calandre est ; représentée par ses deux faces : la vapeur ; qui se condense, et le liquide qui reçoit ; cette chaleur par une liaison de signal.
   * - Sortie : Vapeur de chauffe condensée
     - Capteur
     - 187.9 °C ; 12.00 bar
   * - Sortie : Eau de mer chauffée
     - Capteur
     - 99.9 °C ; 1.01 bar
   * - Sortie : Séparateur
     - Capteur
     - 99.9 °C ; 1.01 bar
   * - …
     - 
     - 4 autres nœuds non reproduits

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
   * - Vapeur de chauffe condensée
     - Enthalpie (kJ/kg)
     - 798,0
     - 797,9
   * - Vapeur de chauffe condensée
     - Q_cond (kW)
     - 2 515
     - 2 522
   * - Séparateur, sortie 2
     - Débit (kg/s)
     - 1,000
     - 1,006
   * - Séparateur, sortie 1
     - Débit (kg/s)
     - 1,000
     - 0,9937
   * - Séparateur, sortie 1
     - Enthalpie (kJ/kg)
     - 419,1
     - 418,7
   * - Séparateur, sortie 2
     - Enthalpie (kJ/kg)
     - 2 678
     - 2 675
   * - Séparateur, sortie 1
     - Température (°C)
     - 101,1
     - 99,88
   * - Condenseur d'eau douce
     - Enthalpie (kJ/kg)
     - 125,8
     - 125,8
   * - Condenseur d'eau douce
     - Qth(kW)
     - 2 552
     - 2 566
   * - Bilan de l'évaporateur
     - Eau évaporée (kg/s)
     - 1,000
     - 1,000

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
