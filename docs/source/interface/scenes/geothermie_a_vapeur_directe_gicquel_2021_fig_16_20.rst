.. _scene_geothermie_a_vapeur_directe_gicquel_2021_fig_16_20:

Geothermie a vapeur directe (Gicquel 2021 fig. 16.20)
=====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_geothermie_a_vapeur_directe_gicquel_2021_fig_16_20.svg
   :alt: Scène Geothermie a vapeur directe (Gicquel 2021 fig. 16.20)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 16.20, p. 453 (modèle Thermoptim) : centrale géothermique à vapeur directe, 111 kg/s à 5,5 bar et 204 °C, condensation à 0,123 bar. Publié : 57 348 kW utiles, 2 785 kg/s d'eau froide. Rendement de la turbine (0,85) déduit ; le débit d'eau froide est calculé par le condenseur, dont les températures de sortie sont celles du schéma.

**Nœuds employés** (13 nœuds, 13 liaisons) : Capteur ×4, Source ×2, Sortie ×2, Échangeur DTLM, Turbine, Pompe, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Geothermie a vapeur directe (Gicquel 2021 fig. 16.20)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Condenseur
     - Échangeur DTLM
     - Puissance (kW) = -237099.133 ; Conductance UA (W/K) = 10201972.93 ; DTLM (K) = 23.24
   * - Eau de refroidissement
     - Source
     - Temp. effective (°C) = 15.000 ; Pression effective (bar) = 1.000
   * - Eau réchauffée
     - Sortie
     - Température (°C) = 35.4 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 10024432.965 kg/h
   * - Vapeur du puits
     - Source
     - Temp. effective (°C) = 204.000 ; Pression effective (bar) = 5.500
   * - Turbine
     - Turbine
     - Q_turb(kW) = 57407.997 ; Temp. isentrop. (°C) = 49.92
   * - Pompe de réinjection
     - Pompe
     - Débit de fonctionnement (m³/h) = 404.425 ; Puissance à l'arbre (kW) = 60.399 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Réinjection
     - Sortie
     - Température (°C) = 49.9 °C ; Pression (bar) = 5.500 bar ; Débit (kg/h) = 399600.000 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 16.20, p. 453 (modèle Thermoptim) : ; centrale géothermique à vapeur directe, ; 111 kg/s à 5,5 bar et 204 °C, condensation ; à 0,123 bar. Publié : 57 348 kW utiles, 2 ; 785 kg/s d'eau froide. Rendement de la ; turbine (0,85) déduit ; le débit d'eau ; froide est calculé par le condenseur, dont ; les températures de sortie sont celles du ; schéma.
   * - Sortie : Condenseur
     - Capteur
     - 49.8 °C ; 0.12 bar
   * - Sortie : Condenseur
     - Capteur
     - 35.4 °C ; 1.00 bar
   * - Sortie : Turbine
     - Capteur
     - 49.9 °C ; 0.12 bar
   * - Sortie : Pompe de réinjection
     - Capteur
     - 49.9 °C ; 5.50 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance utile : 57.3 MW ; Turbine : 57.4 MW ; Condenseur, puissance : -237.1 MW ; Pompe de réinjection, puissance à l'arbre : 60.4 kW ; Pompe de réinjection, débit de fonctionnement : 404.4 m³/h ; Condenseur, conductance UA : 10201973 W/K ; Valeurs = 57.3 ; 57.4 ; -237.1 ; 60.4 ; 404.4 ; 10201973 ; Source = Turbine, Échangeur DTLM, Pompe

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
   * - Vapeur du puits
     - Enthalpie (kJ/kg)
     - 2 861
     - 2 862
   * - Turbine
     - Enthalpie (kJ/kg)
     - 2 344
     - 2 345
   * - Turbine
     - Titre
     - 0,8960
     - 0,8965
   * - Turbine
     - Température (°C)
     - 49,94
     - 49,92
   * - Condenseur, sortie 1
     - Puissance (kW)
     - 237 056
     - 237 099
   * - Condenseur, sortie 2
     - Débit (kg/s)
     - 2 785
     - 2 785
   * - Pompe de réinjection
     - Enthalpie (kJ/kg)
     - 208,9
     - 209,2
   * - Puissance utile
     - Bilan de la scène
     - 57 348
     - 57 348

**8 grandeurs sur 8** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
