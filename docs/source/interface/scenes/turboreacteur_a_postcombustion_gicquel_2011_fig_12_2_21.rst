.. _scene_turboreacteur_a_postcombustion_gicquel_2011_fig_12_2_21:

Turboreacteur a postcombustion (Gicquel 2011 fig. 12.2.21)
==========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turboreacteur_a_postcombustion_gicquel_2011_fig_12_2_21.svg
   :alt: Scène Turboreacteur a postcombustion (Gicquel 2011 fig. 12.2.21)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (1re éd., 2011), fig. 12.2.21, p. 428 (modèle Thermoptim) : turboréacteur à postcombustion, 65 kg/s, 224 m/s, 0,265 bar, -51 °C, 1 200 puis 1 700 °C, tuyère de rendement 0,95. Publié : 388,29 °C au refoulement, 864,57 °C après la turbine. Rendements isentropiques (0,79 et 0,9145) et PCI du kérosène (42,15 MJ/kg) déduits. La sortie de tuyère imprimée (985,42 °C, 1 084,43 kJ/kg) porte la composition des gaz d'avant la postcombustion : elle n'est pas comparée ; section de tuyère : celle que le nœud demande. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (21 nœuds, 20 liaisons) : Capteur ×6, Source ×3, Sortie ×3, Combusteur ×2, Afficheur multi-signaux ×2, Diffuseur, Compresseur, Turbine, Tuyère, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turboreacteur a postcombustion (Gicquel 2011 fig. 12.2.21)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - -26.0 °C ; 0.37 bar
   * - Sortie : Compresseur
     - Capteur
     - 388.2 °C ; 7.43 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1246.2 °C ; 7.43 bar
   * - Sortie : Turbine
     - Capteur
     - 864.6 °C ; 2.16 bar
   * - Sortie : Postcombustion
     - Capteur
     - 1784.5 °C ; 2.16 bar
   * - Sortie : Tuyère
     - Capteur
     - 1021.6 °C ; 0.27 bar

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
     - −25,95
     - −25,97
   * - Diffuseur
     - Pression sortie (bar)
     - 0,3710
     - 0,3713
   * - Compresseur
     - Température (°C)
     - 388,3
     - 388,2
   * - Turbine
     - Température (°C)
     - 864,6
     - 864,6
   * - Postcombustion
     - Débit (kg/s)
     - 68,46
     - 68,46
   * - Compresseur
     - Q_comp(kW)
     - 27 649
     - 27 628
   * - Turbine
     - Q_turb(kW)
     - 27 636
     - 27 682

**7 grandeurs sur 7** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
