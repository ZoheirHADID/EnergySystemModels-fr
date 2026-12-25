.. _scene_dessalement_flash_a_trois_etages_gicquel_2021_fig_17_14:

Dessalement flash a trois etages (Gicquel 2021 fig. 17.14)
==========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_dessalement_flash_a_trois_etages_gicquel_2021_fig_17_14.svg
   :alt: Scène Dessalement flash a trois etages (Gicquel 2021 fig. 17.14)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 17.14, p. PDF 525 (modèle Thermoptim) : dessalement par détentes successives à trois étages (0,6, 0,2 et 0,05 bar), 8,95 kg/s d'eau de mer à 30 °C, 0,55 kg/s de vapeur à 12 bar. Publié : 0,223, 0,401 et 0,39 kg/s de vapeur, eau de mer à 31,44, 56,65, 70,96 puis 100 °C, saumure 7,94 kg/s. Circuit à l'eau pure, eau de mer mise à 2 bar pour rester liquide ; écarts des réchauffeurs (1,44, 3,41 et 3,05 K) déduits du schéma.

**Nœuds employés** (41 nœuds, 46 liaisons) : Capteur ×17, Sortie ×5, Heater_Cooler ×4, Bouclage (recyclage) ×3, Évapocondenseur ×3, Ballon de flash / séparateur ×3, Source ×2, Afficheur multi-signaux ×2, Condenseur, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Dessalement flash a trois etages (Gicquel 2021 fig. 17.14)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Réchauffeur 3
     - Capteur
     - 32.9 °C ; 0.05 bar
   * - Sortie : Réchauffeur 3
     - Capteur
     - 31.4 °C ; 2.00 bar
   * - Sortie : Condenseur 3
     - Capteur
     - 30.0 °C ; 0.05 bar
   * - Sortie : Réchauffeur 2
     - Capteur
     - 60.1 °C ; 0.20 bar
   * - Sortie : Réchauffeur 2
     - Capteur
     - 56.6 °C ; 2.00 bar
   * - Sortie : Condenseur 2
     - Capteur
     - 30.0 °C ; 0.20 bar
   * - Sortie : Réchauffeur 1
     - Capteur
     - 59.7 °C ; 0.60 bar
   * - Sortie : Réchauffeur 1
     - Capteur
     - 71.5 °C ; 2.00 bar
   * - Sortie : Condenseur 1
     - Capteur
     - 30.0 °C ; 0.60 bar
   * - Sortie : Vapeur de chauffe condensée
     - Capteur
     - 187.9 °C ; 12.00 bar
   * - Sortie : Réchauffeur final
     - Capteur
     - 100.0 °C ; 2.00 bar
   * - Sortie : Chambre 1
     - Capteur
     - 85.9 °C ; 0.60 bar
   * - Sortie : Chambre 1
     - Capteur
     - 85.9 °C ; 0.60 bar
   * - Sortie : Chambre 2
     - Capteur
     - 60.1 °C ; 0.20 bar
   * - …
     - 
     - 3 autres nœuds non reproduits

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
   * - Chambre 1, sortie 1
     - Débit (kg/s)
     - 0,2230
     - 0,2316
   * - Chambre 2, sortie 1
     - Débit (kg/s)
     - 0,4010
     - 0,4012
   * - Chambre 3, sortie 1
     - Débit (kg/s)
     - 0,3900
     - 0,3902
   * - Chambre 3, sortie 2
     - Débit (kg/s)
     - 7,940
     - 7,927
   * - Chambre 1, sortie 1
     - Enthalpie (kJ/kg)
     - 2 655
     - 2 653
   * - Chambre 2, sortie 1
     - Enthalpie (kJ/kg)
     - 2 611
     - 2 609
   * - Chambre 3, sortie 1
     - Enthalpie (kJ/kg)
     - 2 564
     - 2 561
   * - Réchauffeur 3, sortie 2
     - Température (°C)
     - 31,44
     - 31,43
   * - Réchauffeur 2, sortie 2
     - Température (°C)
     - 56,65
     - 56,65
   * - Réchauffeur 1, sortie 2
     - Température (°C)
     - 70,96
     - 71,50
   * - Réchauffeur final
     - Qth(kW)
     - 1 092
     - 1 072
   * - Réchauffeur 1, sortie 1
     - Température (°C)
     - 59,70
     - 59,70
   * - Réchauffeur 1, sortie 1
     - Puissance (kW)
     - 536,0
     - 556,5
   * - Réchauffeur 2, sortie 1
     - Puissance (kW)
     - 947,0
     - 943,3
   * - Vapeur de chauffe condensée
     - Q_cond (kW)
     - 1 092
     - 1 092

**15 grandeurs sur 15** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
