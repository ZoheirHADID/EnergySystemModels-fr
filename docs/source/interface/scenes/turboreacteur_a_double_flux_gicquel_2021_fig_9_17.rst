.. _scene_turboreacteur_a_double_flux_gicquel_2021_fig_9_17:

Turboreacteur a double flux (Gicquel 2021 fig. 9.17)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turboreacteur_a_double_flux_gicquel_2021_fig_9_17.svg
   :alt: Scène Turboreacteur a double flux (Gicquel 2021 fig. 9.17)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 9.17, p. 229 (modèle Thermoptim) : turboréacteur à double flux, 210 kg/s d'air dont 33,56 au flux primaire, 0,307 bar, -41,15 °C, 925,85 °C avant la turbine. La première turbine entraîne le compresseur, la seconde la soufflante. Vitesse de vol (250 m/s), rendements du diffuseur (0,877), des compresseurs (0,8806 et 0,889) et des turbines (0,9095 et 0,9174), PCI (42,15 MJ/kg) déduits ; tuyères 0,95 (2011, p. 426). Le livre imprime l'état isentropique en sortie de tuyère : la vitesse est comparée. Sections de tuyère : celles que le nœud demande. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (25 nœuds, 28 liaisons) : Capteur ×8, Sortie ×3, Source ×2, Compresseur ×2, Tuyère ×2, Turbine ×2, Afficheur multi-signaux ×2, Diviseur, Diffuseur, Combusteur, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turboreacteur a double flux (Gicquel 2021 fig. 9.17)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Diffuseur
     - Capteur
     - -10.0 °C ; 0.45 bar
   * - Sortie : Compresseur
     - Capteur
     - 265.0 °C ; 4.53 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 950.3 °C ; 4.53 bar
   * - Sortie : Soufflante
     - Capteur
     - 49.7 °C ; 0.86 bar
   * - Sortie : Tuyère secondaire
     - Capteur
     - -28.7 °C ; 0.31 bar
   * - Sortie : Turbine du compresseur
     - Capteur
     - 695.2 °C ; 1.69 bar
   * - Sortie : Turbine de la soufflante
     - Capteur
     - 423.5 °C ; 0.40 bar
   * - Sortie : Tuyère primaire
     - Capteur
     - 379.6 °C ; 0.31 bar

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
   * - Diffuseur
     - Température (°C)
     - −9,970
     - −9,975
   * - Diffuseur
     - Pression sortie (bar)
     - 0,4530
     - 0,4531
   * - Partage des flux, sortie 1
     - Débit (kg/s)
     - 33,56
     - 33,56
   * - Compresseur
     - Température (°C)
     - 265,0
     - 265,0
   * - Soufflante
     - Température (°C)
     - 49,68
     - 49,67
   * - Turbine du compresseur
     - Température (°C)
     - 695,1
     - 695,2
   * - Turbine de la soufflante
     - Température (°C)
     - 423,4
     - 423,5
   * - Compresseur
     - Q_comp(kW)
     - 9 377
     - 9 371
   * - Turbine du compresseur
     - Q_turb(kW)
     - 9 377
     - 9 397
   * - Soufflante
     - Q_comp(kW)
     - 10 548
     - 10 565
   * - Turbine de la soufflante
     - Q_turb(kW)
     - 10 550
     - 10 553
   * - Tuyère primaire
     - Vitesse sortie (m/s)
     - 309,6
     - 310,2
   * - Tuyère secondaire
     - Vitesse sortie (m/s)
     - 396,4
     - 396,5

**13 grandeurs sur 13** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
