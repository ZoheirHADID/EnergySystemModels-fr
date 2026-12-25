.. _scene_pile_sofc_et_turbine_a_gaz_gicquel_2021_fig_18_16:

Pile SOFC et turbine a gaz (Gicquel 2021 fig. 18.16)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pile_sofc_et_turbine_a_gaz_gicquel_2021_fig_18_16.svg
   :alt: Scène Pile SOFC et turbine a gaz (Gicquel 2021 fig. 18.16)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 18.16, p. PDF 545 (modèle Thermoptim) : pile SOFC sous 20 bar suivie d'une turbine à gaz, 4 g/s d'hydrogène et 300 g/s d'air. Publié : gaz de la pile à 779,89 °C, combustion de l'hydrogène restant à 1 320,37 °C, 596,57 °C à l'échappement, 229,6 kW utiles pour 506,3 kW (compression de l'hydrogène comprise), rendement 0,4536. Débits imprimés en kg/s, en réalité des g/s. Les préchauffeurs calculent les débits d'hydrogène et d'air ; rendements 0,85 (compresseurs) et 0,90 (turbine). Les gaz de la pile et de la chambre repartent de sources à l'état publié.

**Nœuds employés** (32 nœuds, 32 liaisons) : Capteur ×9, Source ×6, Sortie ×6, Compresseur ×2, Échangeur DTLM ×2, Heater_Cooler ×2, Afficheur multi-signaux ×2, Pile à combustible, Turbine, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Pile SOFC et turbine a gaz (Gicquel 2021 fig. 18.16)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur d'hydrogène
     - Capteur
     - 470.9 °C ; 20.00 bar
   * - Sortie : Préchauffeur d'hydrogène
     - Capteur
     - 725.2 °C ; 20.00 bar
   * - Sortie : Préchauffeur d'hydrogène
     - Capteur
     - 537.0 °C ; 20.00 bar
   * - Sortie : Compresseur d'air
     - Capteur
     - 457.4 °C ; 20.00 bar
   * - Sortie : Préchauffeur d'air
     - Capteur
     - 686.6 °C ; 20.00 bar
   * - Sortie : Préchauffeur d'air
     - Capteur
     - 550.0 °C ; 20.00 bar
   * - Sortie : Refroidissement de la pile
     - Capteur
     - 450.0 °C ; 40.00 bar
   * - Sortie : Fin de combustion
     - Capteur
     - 1320.4 °C ; 20.00 bar
   * - Sortie : Turbine
     - Capteur
     - 596.5 °C ; 1.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_procedes.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Compresseur d'hydrogène
     - Température (°C)
     - 470,9
     - 470,9
   * - Compresseur d'air
     - Température (°C)
     - 457,4
     - 457,4
   * - Préchauffeur d'air, sortie 2
     - Débit (kg/s)
     - 0,3000
     - 0,3037
   * - Préchauffeur d'hydrogène, sortie 2
     - Débit (kg/s)
     - 0,0040
     - 0,0040
   * - Turbine
     - Température (°C)
     - 596,6
     - 596,5
   * - Refroidissement de la pile
     - Débit (kg/s)
     - 0,0174
     - 0,0174
   * - Puissance utile
     - Bilan de la scène
     - 229,6
     - 232,7
   * - Puissance reçue
     - Bilan de la scène
     - 506,3
     - 506,4
   * - Rendement
     - Bilan de la scène
     - 0,4536
     - 0,4594

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
