.. _scene_moteur_a_essence_gicquel_2021_fig_9_36:

Moteur a essence (Gicquel 2021 fig. 9.36)
=========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_moteur_a_essence_gicquel_2021_fig_9_36.svg
   :alt: Scène Moteur a essence (Gicquel 2021 fig. 9.36)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 9.36, p. PDF 287 (modèle Thermoptim) : moteur à essence à cycle mixte, 1,067 kg/s de mélange (air, 0,067 kg/s de C7,2H13,42, 0,033 kg/s de gaz recyclés) à 46,2 °C et 0,9 bar. Publié : 391,8 °C et 14,99 bar après compression, combustion à volume, puis pression, puis température constants (1 977,06 °C, 31,74 bar), 1 296,17 °C et 4,73 bar après détente, échappement à 863,69 °C, 878 kW, rendement 0,3325. La scène porte la compression et la détente ; les gaz brûlés repartent de la fin de combustion. Le carburant est représenté par le n-heptane, les fumées sont celles d'un mélange stœchiométrique. Rendements (0,925 et 0,94) déduits ; composition des gaz brûlés non donnée, d'où 12 K d'écart à l'échappement. Système fermé : le travail est la variation d'énergie interne, pas la puissance affichée.

**Nœuds employés** (15 nœuds, 14 liaisons) : Capteur ×4, Source ×2, Sortie ×2, Turbine ×2, Afficheur multi-signaux ×2, Compresseur, Heater_Cooler, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Moteur a essence (Gicquel 2021 fig. 9.36)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Mélange admis
     - Source
     - Temp. effective (°C) = 46.200 ; Pression effective (bar) = 0.900
   * - Compression
     - Compresseur
     - Q_comp(kW) = 415.248 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 390.88
   * - Fin de compression
     - Sortie
     - Température (°C) = 390.9 °C ; Pression (bar) = 14.990 bar ; Débit (kg/h) = 3841.200 kg/h
   * - Fin de combustion (composition)
     - Source
     - Temp. effective (°C) = 1977.060 ; Pression effective (bar) = 1.000
   * - Fin de combustion
     - Heater_Cooler
     - Qth(kW) = 2.898 ; Temp. sortie (°C) = 1977.06 ; Débit (kg/h) = 3841.200
   * - Détente
     - Turbine
     - Q_turb(kW) = 1027.478 ; Temp. isentrop. (°C) = 1252.30
   * - Échappement
     - Turbine
     - Q_turb(kW) = 604.649 ; Temp. isentrop. (°C) = 875.38
   * - Gaz d'échappement
     - Sortie
     - Température (°C) = 875.4 °C ; Pression (bar) = 1.100 bar ; Débit (kg/h) = 3841.200 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Energy Systems (2021), fig. ; 9.36, p. PDF 287 (modèle Thermoptim) : ; moteur à essence à cycle mixte, 1,067 kg/s ; de mélange (air, 0,067 kg/s de C7,2H13,42, ; 0,033 kg/s de gaz recyclés) à 46,2 °C et ; 0,9 bar. Publié : 391,8 °C et 14,99 bar ; après compression, combustion à volume, ; puis pression, puis température constants ; (1 977,06 °C, 31,74 bar), 1 296,17 °C et ; 4,73 bar après détente, échappement à ; 863,69 °C, 878 kW, rendement 0,3325. La ; scène porte la compression et la détente ; ; les gaz brûlés repartent de la fin de ; combustion. Le carburant est représenté ; par le n-heptane, les fumées sont celles ; d'un mélange stœchiométrique. Rendements ; (0,925 et 0,94) déduits ; composition des ; gaz brûlés non donnée, d'où 12 K d'écart à ; l'échappement. Système fermé : le travail ; est la variation d'énergie interne, pas la ; puissance affichée.
   * - Sortie : Compression
     - Capteur
     - 390.9 °C ; 14.99 bar
   * - Sortie : Fin de combustion
     - Capteur
     - 1977.1 °C ; 31.74 bar
   * - Sortie : Détente
     - Capteur
     - 1297.0 °C ; 4.73 bar
   * - Sortie : Échappement
     - Capteur
     - 875.4 °C ; 1.10 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance : 415.2 kW ; Valeurs = 415.2 ; Source = Compresseur
   * - …
     - 
     - 1 autres nœuds non reproduits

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
   * - Travail net
     - Bilan de la scène
     - 878,0
     - 852,0
   * - Compression
     - Température (°C)
     - 391,8
     - 390,9
   * - Détente
     - Température (°C)
     - 1 296
     - 1 297
   * - Échappement
     - Température (°C)
     - 863,7
     - 875,4

**4 grandeurs sur 4** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
