.. _scene_turbine_a_gaz_a_combustion_sequentielle_gicquel_2021_fig_9_7:

Turbine a gaz a combustion sequentielle (Gicquel 2021 fig. 9.7)
===============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_a_gaz_a_combustion_sequentielle_gicquel_2021_fig_9_7.svg
   :alt: Scène Turbine a gaz a combustion sequentielle (Gicquel 2021 fig. 9.7)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 9.7, p. 222 (modèle Thermoptim) : combustion séquentielle, 549 kg/s d'air à 15 °C, 30 bar, 1 255 °C, seconde combustion à 15 bar. Publié : 238 284 kW utiles pour 622 489 kW, rendement 0,3828. Rendements isentropiques déduits : 0,79 (compresseur), 0,833 et 0,865 (turbines). Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (19 nœuds, 18 liaisons) : Capteur ×5, Source ×3, Sortie ×3, Combusteur ×2, Turbine ×2, Afficheur multi-signaux ×2, Compresseur, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turbine a gaz a combustion sequentielle (Gicquel 2021 fig. 9.7)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air aspiré
     - Source
     - Temp. effective (°C) = 15.000 ; Pression effective (bar) = 1.000
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 329280.086 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 585.23
   * - Chambre de combustion
     - Combusteur
     - Puissance combustible (kW) = 476608.740 ; Température entrée (°C) = 585.23 ; Température sortie (°C) = 1310.93
   * - Sortie de la chambre
     - Sortie
     - Température (°C) = 1310.9 °C ; Pression (bar) = 30.000 bar ; Débit (kg/h) = 2011608.000 kg/h
   * - Fumées de la chambre
     - Source
     - Temp. effective (°C) = 1255.000 ; Pression effective (bar) = 30.000
   * - Turbine HP
     - Turbine
     - Q_turb(kW) = 133030.728 ; Temp. isentrop. (°C) = 1029.73
   * - Seconde combustion
     - Combusteur
     - Puissance combustible (kW) = 146686.330 ; Température entrée (°C) = 1067.91 ; Température sortie (°C) = 1274.01
   * - Sortie de la seconde chambre
     - Sortie
     - Température (°C) = 1274.0 °C ; Pression (bar) = 15.000 bar ; Débit (kg/h) = 2022444.000 kg/h
   * - Fumées de la seconde chambre
     - Source
     - Temp. effective (°C) = 1255.000 ; Pression effective (bar) = 15.000
   * - Turbine BP
     - Turbine
     - Q_turb(kW) = 435937.019 ; Temp. isentrop. (°C) = 530.33
   * - Échappement
     - Sortie
     - Température (°C) = 633.4 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 2022444.000 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 9.7, p. 222 (modèle Thermoptim) : ; combustion séquentielle, 549 kg/s d'air à ; 15 °C, 30 bar, 1 255 °C, seconde ; combustion à 15 bar. Publié : 238 284 kW ; utiles pour 622 489 kW, rendement 0,3828. ; Rendements isentropiques déduits : 0,79 ; (compresseur), 0,833 et 0,865 (turbines). ; Le nœud Combusteur calcule la composition ; des fumées mais garde les propriétés de ; l'air (sa température de sortie n'est pas ; comparée) : les fumées repartent d'une ; source qui a cette composition et la ; température publiée.
   * - Sortie : Compresseur
     - Capteur
     - 585.2 °C ; 30.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1310.9 °C ; 30.00 bar
   * - …
     - 
     - 5 autres nœuds non reproduits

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
   * - Compresseur
     - Température (°C)
     - 585,2
     - 585,2
   * - Turbine HP
     - Température (°C)
     - 1 068
     - 1 068
   * - Turbine BP
     - Température (°C)
     - 633,4
     - 633,4
   * - Puissance utile
     - Bilan de la scène
     - 238 284
     - 239 688
   * - Puissance reçue
     - Bilan de la scène
     - 622 489
     - 623 295
   * - Rendement
     - Bilan de la scène
     - 0,3828
     - 0,3845

**6 grandeurs sur 6** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
