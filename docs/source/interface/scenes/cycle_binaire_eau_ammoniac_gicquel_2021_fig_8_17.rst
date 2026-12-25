.. _scene_cycle_binaire_eau_ammoniac_gicquel_2021_fig_8_17:

Cycle binaire eau-ammoniac (Gicquel 2021 fig. 8.17)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cycle_binaire_eau_ammoniac_gicquel_2021_fig_8_17.svg
   :alt: Scène Cycle binaire eau-ammoniac (Gicquel 2021 fig. 8.17)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 8.17, p. 204 (modèle Thermoptim) : cycle binaire, eau à 18 bar et 400 °C détendue à 0,5 bar, ammoniac vaporisé à 35 bar et condensé à 15,13 bar par l'air. Publié : 20 414 kW utiles pour 78 276 kW, rendement 0,2608, 56,8 kg/s d'ammoniac et 3 000 kg/s d'air. Les débits d'ammoniac et d'air sont calculés par les échangeurs, dont les températures de sortie sont celles du schéma. Rendements déduits : 0,815 et 0,784 (turbines), 0,35 (pompe à ammoniac : 9,72 kJ/kg publiés pour 3,4 isentropiques).

**Nœuds employés** (24 nœuds, 30 liaisons) : Capteur ×10, Bouclage (recyclage) ×2, Échangeur DTLM ×2, Pompe ×2, Turbine ×2, Evaporateur, Heater_Cooler, Source, Sortie, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Cycle binaire eau-ammoniac (Gicquel 2021 fig. 8.17)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe à eau
     - Pompe
     - Débit de fonctionnement (m³/h) = 99.734 ; Puissance à l'arbre (kW) = 48.464 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe à ammoniac
     - Pompe
     - Débit de fonctionnement (m³/h) = 351.912 ; Puissance à l'arbre (kW) = 554.340 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Condenseur-évaporateur
     - Capteur
     - 81.3 °C ; 0.50 bar
   * - Sortie : Condenseur-évaporateur
     - Capteur
     - 72.5 °C ; 35.00 bar
   * - Sortie : Pompe à eau
     - Capteur
     - 81.3 °C ; 18.00 bar
   * - Sortie : Économiseur et évaporateur
     - Capteur
     - 207.1 °C ; 18.00 bar
   * - Sortie : Surchauffeur
     - Capteur
     - 400.0 °C ; 18.00 bar
   * - Sortie : Turbine à vapeur
     - Capteur
     - 81.3 °C ; 0.50 bar
   * - Sortie : Turbine à ammoniac
     - Capteur
     - 39.0 °C ; 15.13 bar
   * - Sortie : Aérocondenseur
     - Capteur
     - 38.9 °C ; 15.13 bar
   * - Sortie : Aérocondenseur
     - Capteur
     - 30.1 °C ; 1.00 bar
   * - Sortie : Pompe à ammoniac
     - Capteur
     - 40.8 °C ; 35.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_moteurs.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Turbine à vapeur
     - Titre
     - 0,9969
     - 0,9971
   * - Turbine à vapeur
     - Enthalpie (kJ/kg)
     - 2 639
     - 2 638
   * - Condenseur-évaporateur, sortie 2
     - Débit (kg/s)
     - 56,80
     - 56,83
   * - Condenseur-évaporateur, sortie 1
     - Puissance (kW)
     - 61 832
     - 61 823
   * - Turbine à ammoniac
     - Titre
     - 0,9213
     - 0,9216
   * - Aérocondenseur, sortie 1
     - Puissance (kW)
     - 57 862
     - 57 854
   * - Aérocondenseur, sortie 2
     - Débit (kg/s)
     - 3 000
     - 3 007
   * - Puissance utile
     - Bilan de la scène
     - 20 414
     - 20 413
   * - Puissance reçue
     - Bilan de la scène
     - 78 276
     - 78 267
   * - Rendement
     - Bilan de la scène
     - 0,2608
     - 0,2608

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
