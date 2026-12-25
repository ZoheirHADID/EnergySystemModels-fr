.. _scene_geothermie_a_simple_flash_gicquel_2021_fig_16_22:

Geothermie a simple flash (Gicquel 2021 fig. 16.22)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_geothermie_a_simple_flash_gicquel_2021_fig_16_22.svg
   :alt: Scène Geothermie a simple flash (Gicquel 2021 fig. 16.22)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 16.22, p. 454 (modèle Thermoptim) : centrale géothermique à simple flash, 760 kg/s d'eau saturée à 28 bar (230 °C), flash à 6 bar, condensation à 0,123 bar. Publié : 56 966 kW utiles, titre 0,1535 après le flash, 4 234 kg/s d'eau froide. Rendement de la turbine (0,85) déduit ; débit d'eau froide calculé par le condenseur.

**Nœuds employés** (17 nœuds, 18 liaisons) : Capteur ×6, Sortie ×3, Ballon de flash / séparateur, Échangeur DTLM, Source, Turbine, Pompe, Source_P_h, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Geothermie a simple flash (Gicquel 2021 fig. 16.22)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Flash à 6 bar
     - Ballon de flash / séparateur
     - T° saturation (°C) = 158.83 ; Fraction vapeur (-) = 0.1535 ; T° flash (°C) = 158.83
   * - Condenseur
     - Échangeur DTLM
     - Puissance (kW) = -238540.137 ; Conductance UA (W/K) = 20000186.12 ; DTLM (K) = 11.93
   * - Eau de refroidissement
     - Source
     - Temp. effective (°C) = 30.000 ; Pression effective (bar) = 1.000
   * - Eau réchauffée
     - Sortie
     - Température (°C) = 43.5 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 15242479.870 kg/h
   * - Turbine
     - Turbine
     - Q_turb(kW) = 58538.848 ; Temp. isentrop. (°C) = 49.92
   * - Pompe de réinjection
     - Pompe
     - Débit de fonctionnement (m³/h) = 2549.144 ; Puissance à l'arbre (kW) = 1556.911 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Réinjection
     - Sortie
     - Température (°C) = 159.1 °C ; Pression (bar) = 28.000 bar ; Débit (kg/h) = 2316136.525 kg/h
   * - Condensats
     - Sortie
     - Température (°C) = 49.9 °C ; Pression (bar) = 0.123 bar ; Débit (kg/h) = 419863.475 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 16.22, p. 454 (modèle Thermoptim) : ; centrale géothermique à simple flash, 760 ; kg/s d'eau saturée à 28 bar (230 °C), ; flash à 6 bar, condensation à 0,123 bar. ; Publié : 56 966 kW utiles, titre 0,1535 ; après le flash, 4 234 kg/s d'eau froide. ; Rendement de la turbine (0,85) déduit ; ; débit d'eau froide calculé par le ; condenseur.
   * - Sortie : Flash à 6 bar
     - Capteur
     - 158.8 °C ; 6.00 bar
   * - Sortie : Flash à 6 bar
     - Capteur
     - 158.8 °C ; 6.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 49.9 °C ; 0.12 bar
   * - Sortie : Condenseur
     - Capteur
     - 43.5 °C ; 1.00 bar
   * - Sortie : Turbine
     - Capteur
     - 49.9 °C ; 0.12 bar
   * - …
     - 
     - 2 autres nœuds non reproduits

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
   * - Eau du puits
     - Enthalpie (kJ/kg)
     - 990,5
     - 990,5
   * - Flash à 6 bar, sortie 1
     - Débit (kg/s)
     - 116,7
     - 116,6
   * - Flash à 6 bar, sortie 1
     - Enthalpie (kJ/kg)
     - 2 755
     - 2 756
   * - Flash à 6 bar, sortie 1
     - Température (°C)
     - 158,8
     - 158,8
   * - Flash à 6 bar, sortie 2
     - Enthalpie (kJ/kg)
     - 670,4
     - 670,4
   * - Pompe de réinjection
     - Enthalpie (kJ/kg)
     - 672,9
     - 672,8
   * - Turbine
     - Enthalpie (kJ/kg)
     - 2 254
     - 2 254
   * - Turbine
     - Titre
     - 0,8580
     - 0,8586
   * - Condenseur, sortie 1
     - Puissance (kW)
     - 238 541
     - 238 540
   * - Condenseur, sortie 2
     - Débit (kg/s)
     - 4 234
     - 4 234
   * - Puissance utile
     - Bilan de la scène
     - 56 966
     - 56 982

**11 grandeurs sur 11** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
