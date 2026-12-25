.. _scene_turbine_a_gaz_a_air_humide_gicquel_2021_fig_14_7:

Turbine a gaz a air humide (Gicquel 2021 fig. 14.7)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_a_gaz_a_air_humide_gicquel_2021_fig_14_7.svg
   :alt: Scène Turbine a gaz a air humide (Gicquel 2021 fig. 14.7)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 14.7, p. 378 (modèle Thermoptim) : turbine à gaz à air humide simplifiée, 100 kg/s d'air, 25 bar, 1 250 °C, 15 kg/s d'eau chauffée par les refroidisseurs et l'économiseur. Publié : 64 390 kW utiles pour 120 652 kW, rendement 0,5337. Compresseurs : 0,9 polytropique ; turbine : 0,894 ; écarts des refroidisseurs : 19,06 et 38,59 K ; tous déduits. Le régénérateur et l'économiseur, aux températures du schéma, calculent les débits d'air humide et d'eau ; l'air humide réel (Peng-Robinson) prend 1,5 % de chaleur de plus que le gaz parfait du livre entre 145,29 et 501,8 °C, d'où 110,8 kg/s au lieu de 112,4. Aucun nœud ne sature un gaz sous pression : l'air saturé (112,37 kg/s à 145,29 °C) part d'une source. Les fumées partent de 26 bar et sont détendues à 25 : à 25 bar, CoolProp échoue sur le point de bulle de ce mélange et la source est refusée. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (36 nœuds, 41 liaisons) : Capteur ×14, Source ×6, Sortie ×4, Échangeur DTLM ×2, Évapocondenseur ×2, Compresseur ×2, Mélangeur fluides, Combusteur, Détendeur, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turbine a gaz a air humide (Gicquel 2021 fig. 14.7)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Économiseur
     - Capteur
     - 200.1 °C ; 1.00 bar
   * - Sortie : Économiseur
     - Capteur
     - 189.2 °C ; 25.00 bar
   * - Sortie : Refroidisseur intermédiaire
     - Capteur
     - 138.8 °C ; 5.00 bar
   * - Sortie : Refroidisseur intermédiaire
     - Capteur
     - 186.4 °C ; 25.00 bar
   * - Sortie : Refroidisseur final
     - Capteur
     - 293.8 °C ; 25.00 bar
   * - Sortie : Refroidisseur final
     - Capteur
     - 364.3 °C ; 25.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - 210.4 °C ; 1.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - 501.8 °C ; 25.00 bar
   * - Sortie : Compresseur BP
     - Capteur
     - 205.4 °C ; 5.00 bar
   * - Sortie : Compresseur HP
     - Capteur
     - 402.9 °C ; 25.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - 224.0 °C ; 25.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1317.9 °C ; 25.00 bar
   * - Sortie : Retour à 25 bar
     - Capteur
     - 1250.1 °C ; 25.00 bar
   * - Sortie : Turbine
     - Capteur
     - 541.8 °C ; 1.00 bar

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
   * - Compresseur BP
     - Température (°C)
     - 205,6
     - 205,4
   * - Refroidisseur intermédiaire, sortie 1
     - Température (°C)
     - 138,9
     - 138,8
   * - Refroidisseur intermédiaire, sortie 2
     - Température (°C)
     - 186,6
     - 186,4
   * - Compresseur HP
     - Température (°C)
     - 401,9
     - 402,9
   * - Refroidisseur final, sortie 1
     - Température (°C)
     - 292,4
     - 293,8
   * - Refroidisseur final, sortie 2
     - Température (°C)
     - 363,3
     - 364,3
   * - Eau du saturateur
     - Titre
     - 0,2304
     - 0,2301
   * - Eau du saturateur
     - Enthalpie (kJ/kg)
     - 1 386
     - 1 385
   * - Turbine
     - Température (°C)
     - 541,4
     - 541,8
   * - Régénérateur, sortie 1
     - Puissance (kW)
     - 46 461
     - 46 486
   * - Régénérateur, sortie 2
     - Débit (kg/s)
     - 112,4
     - 110,8
   * - Économiseur, sortie 1
     - Puissance (kW)
     - 1 386
     - 1 385
   * - Économiseur, sortie 2
     - Débit (kg/s)
     - 1,880
     - 1,874
   * - Puissance utile
     - Bilan de la scène
     - 64 390
     - 64 548
   * - Puissance reçue
     - Bilan de la scène
     - 120 652
     - 120 858
   * - Rendement
     - Bilan de la scène
     - 0,5337
     - 0,5341

**16 grandeurs sur 16** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
