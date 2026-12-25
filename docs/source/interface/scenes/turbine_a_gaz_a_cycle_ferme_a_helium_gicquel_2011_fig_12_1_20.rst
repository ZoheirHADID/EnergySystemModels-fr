.. _scene_turbine_a_gaz_a_cycle_ferme_a_helium_gicquel_2011_fig_12_1_20:

Turbine a gaz a cycle ferme a helium (Gicquel 2011 fig. 12.1.20)
================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_a_gaz_a_cycle_ferme_a_helium_gicquel_2011_fig_12_1_20.svg
   :alt: Scène Turbine a gaz a cycle ferme a helium (Gicquel 2011 fig. 12.1.20)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (1re éd., 2011), fig. 12.1.20, p. 396 (modèle Thermoptim) : turbine à gaz à cycle fermé, hélium, 1 kg/s, 2 et 18 bar, 25 et 950 °C. Publié : 907 kW utiles pour 2 238 kW, rendement 0,4051. Rendements isentropiques déduits : 0,85 et 0,935.

**Nœuds employés** (11 nœuds, 13 liaisons) : Capteur ×4, Heater_Cooler ×2, Bouclage (recyclage), Compresseur, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turbine a gaz a cycle ferme a helium (Gicquel 2011 fig. 12.1.20)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Hélium refroidi
     - Bouclage (recyclage)
     - Résidu relatif (-) = 1.40e-09 ; Itérations = 1 ; Statut = convergé
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 2570.037 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 518.96
   * - Source chaude
     - Heater_Cooler
     - Qth(kW) = 2238.087 ; Temp. sortie (°C) = 950.00 ; Débit (kg/h) = 3600.000
   * - Turbine
     - Turbine
     - Q_turb(kW) = 3476.815 ; Temp. isentrop. (°C) = 234.82
   * - Refroidisseur
     - Heater_Cooler
     - Qth(kW) = -1331.309 ; Temp. sortie (°C) = 25.00 ; Débit (kg/h) = 3600.000
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (1re éd., ; 2011), fig. 12.1.20, p. 396 (modèle ; Thermoptim) : turbine à gaz à cycle fermé, ; hélium, 1 kg/s, 2 et 18 bar, 25 et 950 °C. ; Publié : 907 kW utiles pour 2 238 kW, ; rendement 0,4051. Rendements isentropiques ; déduits : 0,85 et 0,935.
   * - Sortie : Compresseur
     - Capteur
     - 519.0 °C ; 18.00 bar
   * - Sortie : Source chaude
     - Capteur
     - 950.0 °C ; 18.00 bar
   * - Sortie : Turbine
     - Capteur
     - 281.4 °C ; 2.00 bar
   * - Sortie : Refroidisseur
     - Capteur
     - 25.0 °C ; 2.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement : 40.5 % ; Compresseur : 2570 kW ; Turbine : 3477 kW ; Source chaude : 2238 kW ; Refroidisseur : -1331 kW ; Valeurs = 40.5 ; 2570 ; 3477 ; 2238 ; -1331 ; Source = Compresseur, Turbine, Heater_Cooler, Heater_Cooler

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
     - 519,0
     - 519,0
   * - Turbine
     - Température (°C)
     - 281,4
     - 281,4
   * - Puissance utile
     - Bilan de la scène
     - 907,0
     - 906,8
   * - Puissance reçue
     - Bilan de la scène
     - 2 238
     - 2 238
   * - Rendement
     - Bilan de la scène
     - 0,4051
     - 0,4052

**5 grandeurs sur 5** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
