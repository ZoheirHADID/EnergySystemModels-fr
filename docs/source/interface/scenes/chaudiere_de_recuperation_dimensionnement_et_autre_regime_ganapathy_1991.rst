.. _scene_chaudiere_de_recuperation_dimensionnement_et_autre_regime_ganapathy_1991:

Chaudiere de recuperation - dimensionnement et autre regime (Ganapathy 1991)
============================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_chaudiere_de_recuperation_dimensionnement_et_autre_regime_ganapathy_1991.svg
   :alt: Scène Chaudiere de recuperation - dimensionnement et autre regime (Ganapathy 1991)
   :align: center
   :width: 694px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une chaudière de récupération est dimensionnée sur 68 t/h de gaz à 482 °C (pincement 11,1 K, approche 5,6 K, vapeur à 32 bar et 343 °C). La même chaudière reçoit ensuite 75 t/h de gaz à 449 °C. C'est l'exemple 1 de Ganapathy (1991, p. 215 et 219).

**Nœuds employés** (15 nœuds, 12 liaisons) : Capteur ×6, Source_P_h ×4, Afficheur multi-signaux ×2, Chaudière de récupération (dimensionnement), Chaudière de récupération (existante), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Chaudiere de recuperation - dimensionnement et autre regime (Ganapathy 1991)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Au dimensionnement : **2,321 kg/s** de vapeur (publié : 2,345) et une cheminée à 189 °C (publié : 189 °C). Avec 10 % de gaz en plus mais 33 K de moins, la même chaudière produit **2,228 kg/s** (publié : 2,246) à 334 °C (publié : 334 °C). L'approche tombe à 1,4 K : l'économiseur est près de vaporiser. Voir :doc:`../../002-thermodynamic_cycles/chaudiere_recuperation`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Dimensionnement (150 000 lb/h, 900 °F)
     - Chaudière de récupération (dimensionnement)
     - Vapeur produite (kg/s) = 2.3215 ; Conductance du surchauffeur (W/K) = 3926.9 ; Conductance du vaporiseur (W/K) = 61321
   * - Même chaudière (165 000 lb/h, 840 °F)
     - Chaudière de récupération (existante)
     - Vapeur produite (kg/s) = 2.2283 ; Température de la vapeur (K) = 607.13 ; Eau alimentaire (kg/s) = 2.2728
   * - Référence
     - Libelle
     - Texte = V. Ganapathy, Waste Heat Boiler Deskbook (1991), exemple 1, figures 4-2 (p. 215) et 4-3 (p. 219). ; Vapeur 450 psig, 650 °F ; pincement 20 °F, approche 10 °F, purge 2 %, pertes 1 %. ; Publié : 18 610 lb/h (2,345 kg/s) au dimensionnement ; 17 822 lb/h (2,246 kg/s) à 634 °F, cheminée à ; 381 °F, avec plus de gaz moins chaud. Le débit d'eau est un résultat, celui des sources n'est pas lu.
   * - Sortie : Dimensionnement (150 000 lb/h, 900 °F)
     - Capteur
     - 188.9 °C ; 1.01 bar
   * - Sortie : Dimensionnement (150 000 lb/h, 900 °F)
     - Capteur
     - 343.3 °C ; 32.04 bar
   * - Sortie : Dimensionnement (150 000 lb/h, 900 °F)
     - Capteur
     - 238.4 °C ; 32.52 bar
   * - Sortie : Même chaudière (165 000 lb/h, 840 °F)
     - Capteur
     - 194.3 °C ; 1.01 bar
   * - Sortie : Même chaudière (165 000 lb/h, 840 °F)
     - Capteur
     - 334.0 °C ; 32.04 bar
   * - Sortie : Même chaudière (165 000 lb/h, 840 °F)
     - Capteur
     - 238.3 °C ; 32.45 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance récupérée : 6080 kW ; Puissance du vaporiseur : 4179 kW ; Puissance de l’économiseur : 1222 kW ; Puissance du surchauffeur : 679.0 kW ; Pertes : 61.4 kW ; Vapeur produite : 2.32 kg/s ; Valeurs = 6080 ; 4179 ; 1222 ; 679.0 ; 61.4 ; 2.32 ; Source = Chaudière de récupération (dimensionnement)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance récupérée : 5786 kW ; Puissance du vaporiseur : 3968 kW ; Puissance de l’économiseur : 1216 kW ; Puissance du surchauffeur : 601.4 kW ; Pertes : 58.4 kW ; Vapeur produite : 2.23 kg/s ; Valeurs = 5786 ; 3968 ; 1216 ; 601.4 ; 58.4 ; 2.23 ; Source = Chaudière de récupération (existante)

Validation
----------

**Exemples publiés rejoués : Ganapathy 1991, exemple 1, p. 215 et 219.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../002-thermodynamic_cycles/chaudiere_recuperation`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_recuperation_entrainement.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
