.. _scene_roue_thermique_efficacite_et_ntu_shah_et_sekulic_2003:

Roue thermique - efficacite et NTU (Shah et Sekulic 2003)
=========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_roue_thermique_efficacite_et_ntu_shah_et_sekulic_2003.svg
   :alt: Scène Roue thermique - efficacite et NTU (Shah et Sekulic 2003)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. K. Shah et D. P. Sekulic, Fundamentals of Heat Exchanger Design (2003), exemple 5.1, p. 327 : roue de 2 m à 4 tr/min, efficacité 0,7844, 1 598 kW ; exemple 5.3, p. 334 : régénérateur de turbine de véhicule, deux disques à 15 tr/min, efficacité 0,8893.

**Nœuds employés** (17 nœuds, 14 liaisons) : Source ×4, Sortie ×4, Capteur ×4, Roue thermique (efficacité-NTU) ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Roue thermique - efficacite et NTU (Shah et Sekulic 2003)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Gaz chaud, 320 °C
     - Source
     - Temp. effective (°C) = 320.000 ; Pression effective (bar) = 1.013
   * - Air froid, 26 °C
     - Source
     - Temp. effective (°C) = 26.000 ; Pression effective (bar) = 1.013
   * - Roue de 2 m
     - Roue thermique (efficacité-NTU)
     - Efficacité = 0.78416 ; Puissance récupérée (W) = 1.5987e+06 ; Température de sortie du gaz chaud (°C) = 133.11
   * - Gaz refroidi (Roue de 2 m)
     - Sortie
     - Température (°C) = 133.1 °C ; Pression (bar) = 1.013 bar ; Débit (kg/h) = 29880.000 kg/h
   * - Air réchauffé (Roue de 2 m)
     - Sortie
     - Température (°C) = 253.7 °C ; Pression (bar) = 1.013 bar ; Débit (kg/h) = 24840.000 kg/h
   * - Gaz chaud, 960 °C
     - Source
     - Temp. effective (°C) = 960.000 ; Pression effective (bar) = 1.013
   * - Air froid, 480 °C
     - Source
     - Temp. effective (°C) = 480.000 ; Pression effective (bar) = 1.013
   * - Deux disques de turbine
     - Roue thermique (efficacité-NTU)
     - Efficacité = 0.88927 ; Puissance récupérée (W) = 9.0938e+05 ; Température de sortie du gaz chaud (°C) = 581.64
   * - Gaz refroidi (Deux disques de turbine)
     - Sortie
     - Température (°C) = 581.6 °C ; Pression (bar) = 1.013 bar ; Débit (kg/h) = 7538.400 kg/h
   * - Air réchauffé (Deux disques de turbine)
     - Sortie
     - Température (°C) = 876.6 °C ; Pression (bar) = 1.013 bar ; Débit (kg/h) = 7304.400 kg/h
   * - Référence
     - Libelle
     - Texte = R. K. Shah et D. P. Sekulic, Fundamentals of Heat Exchanger Design (2003), exemple 5.1, p. 327 : roue de 2 m à ; 4 tr/min, efficacité 0,7844, 1 598 kW ; exemple 5.3, p. 334 : régénérateur de turbine de véhicule, deux ; disques à 15 tr/min, efficacité 0,8893.
   * - Sortie : Roue de 2 m
     - Capteur
     - 133.1 °C ; 1.01 bar
   * - Sortie : Roue de 2 m
     - Capteur
     - 253.7 °C ; 1.01 bar
   * - Sortie : Deux disques de turbine
     - Capteur
     - 581.6 °C ; 1.01 bar
   * - …
     - 
     - 3 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_froid_sechage_adsorption.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Roue de 2 m
     - Efficacité
     - 0,7844
     - 0,7842
   * - Roue de 2 m
     - Puissance récupérée (W)
     - 1 598 000
     - 1 598 692
   * - Deux disques de turbine
     - Efficacité
     - 0,8893
     - 0,8893

**3 grandeurs sur 3** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
