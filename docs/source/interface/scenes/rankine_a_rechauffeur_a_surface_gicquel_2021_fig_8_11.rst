.. _scene_rankine_a_rechauffeur_a_surface_gicquel_2021_fig_8_11:

Rankine a rechauffeur a surface (Gicquel 2021 fig. 8.11)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_rankine_a_rechauffeur_a_surface_gicquel_2021_fig_8_11.svg
   :alt: Scène Rankine a rechauffeur a surface (Gicquel 2021 fig. 8.11)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 8.11, p. 201 (modèle Thermoptim) : comme la fig. 8.10, mais le soutirage de 15 % se condense dans un réchauffeur à surface puis revient au condenseur par une vanne. Publié : 1 551 kW utiles pour 3 592 kW, rendement 0,4317, eau à 118,67 °C, purge à 28 °C et 1 bar (perte de 9 bar côté vapeur). Écart de 8 K au bout froid et rendements des turbines (0,84 et 0,876) déduits.

**Nœuds employés** (26 nœuds, 33 liaisons) : Capteur ×11, Bouclage (recyclage) ×2, Heater_Cooler ×2, Turbine ×2, Évapocondenseur, Diviseur, Mélangeur fluides, Détendeur, Pompe, Evaporateur, Condenseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Rankine a rechauffeur a surface (Gicquel 2021 fig. 8.11)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe alimentaire
     - Pompe
     - Débit de fonctionnement (m³/h) = 3.606 ; Puissance à l'arbre (kW) = 16.466 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Réchauffeur à surface
     - Capteur
     - 28.2 °C ; 1.00 bar
   * - Sortie : Réchauffeur à surface
     - Capteur
     - 118.6 °C ; 165.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - 19.7 °C ; 0.02 bar
   * - Sortie : Vanne de laminage
     - Capteur
     - 19.7 °C ; 0.02 bar
   * - Sortie : Pompe alimentaire
     - Capteur
     - 20.0 °C ; 165.00 bar
   * - Sortie : Économiseur et évaporateur
     - Capteur
     - 349.9 °C ; 165.00 bar
   * - Sortie : Surchauffeur
     - Capteur
     - 560.0 °C ; 165.00 bar
   * - Sortie : Turbine HP
     - Capteur
     - 210.5 °C ; 10.00 bar
   * - Sortie : Resurchauffeur
     - Capteur
     - 560.0 °C ; 10.00 bar
   * - Sortie : Turbine BP
     - Capteur
     - 19.7 °C ; 0.02 bar
   * - Sortie : Condenseur
     - Capteur
     - 19.7 °C ; 0.02 bar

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
   * - Réchauffeur à surface, sortie 1
     - Température (°C)
     - 28,00
     - 28,18
   * - Réchauffeur à surface, sortie 1
     - Enthalpie (kJ/kg)
     - 117,4
     - 118,2
   * - Réchauffeur à surface, sortie 2
     - Température (°C)
     - 118,7
     - 118,6
   * - Réchauffeur à surface, sortie 2
     - Enthalpie (kJ/kg)
     - 509,7
     - 509,5
   * - Vanne de laminage
     - Titre
     - 0,0141
     - 0,0144
   * - Mélangeur au condenseur
     - Enthalpie (kJ/kg)
     - 2 124
     - 2 125
   * - Mélangeur au condenseur
     - Titre
     - 0,8316
     - 0,8321
   * - Puissance utile
     - Bilan de la scène
     - 1 551
     - 1 554
   * - Puissance reçue
     - Bilan de la scène
     - 3 592
     - 3 596
   * - Rendement
     - Bilan de la scène
     - 0,4317
     - 0,4321

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
