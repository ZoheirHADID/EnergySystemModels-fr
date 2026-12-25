.. _scene_geothermie_a_double_flash_gicquel_2021_fig_16_24:

Geothermie a double flash (Gicquel 2021 fig. 16.24)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_geothermie_a_double_flash_gicquel_2021_fig_16_24.svg
   :alt: Scène Geothermie a double flash (Gicquel 2021 fig. 16.24)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 16.24, p. 456 (modèle Thermoptim) : centrale géothermique à double flash (6 et 0,931 bar), 760 kg/s d'eau saturée à 28 bar, condensation à 0,123 bar. Publié : 77 172 kW utiles, titres 0,1535 et 0,1154 après les flashs, 4 500 kg/s d'eau froide. Rendement des turbines (0,85) déduit ; débit d'eau froide calculé par le condenseur.

**Nœuds employés** (24 nœuds, 28 liaisons) : Capteur ×10, Sortie ×3, Ballon de flash / séparateur ×2, Turbine ×2, Mélangeur fluides, Source_P_h, Échangeur DTLM, Source, Pompe, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Geothermie a double flash (Gicquel 2021 fig. 16.24)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe de réinjection
     - Pompe
     - Débit de fonctionnement (m³/h) = 2133.978 ; Puissance à l'arbre (kW) = 1189.114 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Flash à 6 bar
     - Capteur
     - 158.8 °C ; 6.00 bar
   * - Sortie : Flash à 6 bar
     - Capteur
     - 158.8 °C ; 6.00 bar
   * - Sortie : Flash à 0,931 bar
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Flash à 0,931 bar
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Mélangeur
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Turbine HP
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Condenseur
     - Capteur
     - 49.8 °C ; 0.12 bar
   * - Sortie : Condenseur
     - Capteur
     - 36.4 °C ; 1.00 bar
   * - Sortie : Pompe de réinjection
     - Capteur
     - 97.8 °C ; 21.00 bar
   * - Sortie : Turbine BP
     - Capteur
     - 49.9 °C ; 0.12 bar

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
   * - Flash à 6 bar, sortie 1
     - Débit (kg/s)
     - 116,7
     - 116,6
   * - Flash à 0,931 bar, sortie 1
     - Débit (kg/s)
     - 74,27
     - 74,28
   * - Flash à 0,931 bar, sortie 1
     - Enthalpie (kJ/kg)
     - 2 672
     - 2 672
   * - Turbine HP
     - Enthalpie (kJ/kg)
     - 2 487
     - 2 488
   * - Turbine HP
     - Titre
     - 0,9183
     - 0,9187
   * - Mélangeur de vapeurs
     - Enthalpie (kJ/kg)
     - 2 559
     - 2 559
   * - Mélangeur de vapeurs
     - Titre
     - 0,9501
     - 0,9504
   * - Turbine BP
     - Enthalpie (kJ/kg)
     - 2 313
     - 2 313
   * - Turbine BP
     - Titre
     - 0,8828
     - 0,8831
   * - Pompe de réinjection
     - Enthalpie (kJ/kg)
     - 411,2
     - 411,2
   * - Condenseur, sortie 1
     - Puissance (kW)
     - 401 736
     - 401 698
   * - Condenseur, sortie 2
     - Débit (kg/s)
     - 4 500
     - 4 497
   * - Puissance utile
     - Bilan de la scène
     - 77 172
     - 77 192

**13 grandeurs sur 13** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
