.. _scene_turbine_a_gaz_a_air_refroidi_gicquel_2021_fig_9_8:

Turbine a gaz a air refroidi (Gicquel 2021 fig. 9.8)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_a_gaz_a_air_refroidi_gicquel_2021_fig_9_8.svg
   :alt: Scène Turbine a gaz a air refroidi (Gicquel 2021 fig. 9.8)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 9.8, p. 223 (modèle Thermoptim) : air aspiré refroidi de 30 à 1 °C par un cycle frigorifique au R134a (2,01 et 10 bar), 16 bar, 1 150 °C, rendements polytropiques 0,85 (p. 217). Publié : 331 kW utiles pour 928 kW, rendement 0,3573, 0,195 kg/s de R134a. Rendement du compresseur frigorifique (0,761) déduit ; le débit de R134a est calculé par l'évaporateur. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (23 nœuds, 25 liaisons) : Capteur ×8, Source ×2, Compresseur ×2, Sortie ×2, Afficheur multi-signaux ×2, Bouclage (recyclage), Échangeur DTLM, Combusteur, Condenseur, Détendeur, Turbine, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turbine a gaz a air refroidi (Gicquel 2021 fig. 9.8)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Refroidisseur d'air (évaporateur)
     - Capteur
     - 1.0 °C ; 1.00 bar
   * - Sortie : Refroidisseur d'air (évaporateur)
     - Capteur
     - -5.0 °C ; 2.01 bar
   * - Sortie : Compresseur de la turbine
     - Capteur
     - 410.7 °C ; 16.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1203.9 °C ; 16.00 bar
   * - Sortie : Compresseur frigorifique
     - Capteur
     - 60.4 °C ; 10.00 bar
   * - Sortie : Condenseur frigorifique
     - Capteur
     - 34.4 °C ; 10.00 bar
   * - Sortie : Détendeur
     - Capteur
     - -9.9 °C ; 2.01 bar
   * - Sortie : Turbine
     - Capteur
     - 535.3 °C ; 1.00 bar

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
   * - Refroidisseur d'air (évaporateur), sortie 2
     - Débit (kg/s)
     - 0,1950
     - 0,1960
   * - Refroidisseur d'air (évaporateur), sortie 1
     - Puissance (kW)
     - 29,00
     - 29,18
   * - Compresseur frigorifique
     - Température (°C)
     - 60,44
     - 60,44
   * - Condenseur frigorifique
     - Température (°C)
     - 34,41
     - 34,39
   * - Détendeur
     - Titre
     - 0,2984
     - 0,2978
   * - Compresseur de la turbine
     - Température (°C)
     - 410,2
     - 410,7
   * - Turbine
     - Température (°C)
     - 533,7
     - 535,3
   * - Puissance utile
     - Bilan de la scène
     - 331,0
     - 331,5
   * - Puissance reçue
     - Bilan de la scène
     - 928,0
     - 930,8
   * - Rendement
     - Bilan de la scène
     - 0,3573
     - 0,3561

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
