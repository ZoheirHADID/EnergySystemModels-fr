.. _scene_climatisation_automobile_a_brayton_inverse_ouvert_gicquel_2021_fig_11_28:

Climatisation automobile a Brayton inverse ouvert (Gicquel 2021 fig. 11.28)
===========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_climatisation_automobile_a_brayton_inverse_ouvert_gicquel_2021_fig_11_28.svg
   :alt: Scène Climatisation automobile a Brayton inverse ouvert (Gicquel 2021 fig. 11.28)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.28, p. 306-307 (modèle Thermoptim) : cycle de Brayton inverse ouvert pour l'habitacle d'une automobile, air à 40 °C, 2,5 bar, rendements polytropiques 0,875, 15 kg/s d'air extérieur. Publié : 148,7 °C au refoulement, 56,3 °C et 2,2 bar avant la turbine, -2,76 °C soufflés, 43 kW de froid pour 50 kW, COP 0,849. Écart du refroidisseur (16,3 K) déduit du schéma.

**Nœuds employés** (15 nœuds, 16 liaisons) : Capteur ×5, Source_P_h ×2, Sortie ×2, Compresseur, Évapocondenseur, Turbine, Heater_Cooler, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Climatisation automobile a Brayton inverse ouvert (Gicquel 2021 fig. 11.28)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 109.671 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 148.61
   * - Refroidisseur d'air
     - Évapocondenseur
     - Puissance (kW) = 93.529 ; T° sortie chaud (°C) = 56.25 ; T° sortie froid (°C) = 46.19
   * - Air de refroidissement rejeté
     - Sortie
     - Température (°C) = 46.2 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 54000.000 kg/h
   * - Turbine
     - Turbine
     - Q_turb(kW) = 59.165 ; Temp. isentrop. (°C) = -10.26
   * - Habitacle
     - Heater_Cooler
     - Qth(kW) = 43.022 ; Temp. sortie (°C) = 40.00 ; Débit (kg/h) = 3600.000
   * - Air rejeté
     - Sortie
     - Température (°C) = 40.0 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 11.28, p. 306-307 (modèle Thermoptim) : ; cycle de Brayton inverse ouvert pour ; l'habitacle d'une automobile, air à 40 °C, ; 2,5 bar, rendements polytropiques 0,875, ; 15 kg/s d'air extérieur. Publié : 148,7 °C ; au refoulement, 56,3 °C et 2,2 bar avant ; la turbine, -2,76 °C soufflés, 43 kW de ; froid pour 50 kW, COP 0,849. Écart du ; refroidisseur (16,3 K) déduit du schéma.
   * - Sortie : Compresseur
     - Capteur
     - 148.6 °C ; 2.50 bar
   * - Sortie : Refroidisseur d'air
     - Capteur
     - 56.2 °C ; 2.20 bar
   * - Sortie : Refroidisseur d'air
     - Capteur
     - 46.2 °C ; 1.00 bar
   * - Sortie : Turbine
     - Capteur
     - -2.8 °C ; 1.00 bar
   * - Sortie : Habitacle
     - Capteur
     - 40.0 °C ; 1.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP : 0.85 ; Compresseur : 109.7 kW ; Turbine : 59.2 kW ; Refroidisseur d'air, puissance : 93.5 kW ; Habitacle : 43.0 kW ; Refroidisseur d'air, surface équivalente : 9.97 m² ; Valeurs = 0.85 ; 109.7 ; 59.2 ; 93.5 ; 43.0 ; 9.97 ; Source = Compresseur, Turbine, Évapocondenseur, Heater_Cooler

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_froid.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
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
     - 148,7
     - 148,6
   * - Refroidisseur d'air
     - Température (°C)
     - 56,30
     - 56,25
   * - Refroidisseur d'air
     - Température (°C)
     - 46,20
     - 46,19
   * - Turbine
     - Température (°C)
     - −2,760
     - −2,760
   * - Refroidisseur d'air
     - Puissance (kW)
     - 93,35
     - 93,53
   * - Habitacle
     - Qth(kW)
     - 42,85
     - 43,02

**6 grandeurs sur 6** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
