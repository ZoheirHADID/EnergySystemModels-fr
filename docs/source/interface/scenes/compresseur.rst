.. _scene_compresseur:

Compresseur
===========

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_compresseur.svg
   :alt: Scène Compresseur
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un compresseur d'air refroidi, dont la chaleur dissipée est transmise par une liaison de signal à un circuit d'eau : la récupération de chaleur sur compresseur.

**Nœuds employés** (12 nœuds, 12 liaisons) : Capteur ×6, Source ×2, Compresseur, Sortie, Heater_Cooler, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Compresseur**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** 1000 kg/h d'air comprimés de 1 à 15 bar (rendement 0,7) demandent 135,3 kW ; le compresseur est refroidi pour sortir à 80 °C et dissipe 119,1 kW, soit **88 % de sa puissance récupérable** en chaleur. Une liaison de signal transmet cette puissance au réchauffeur d'un circuit d'eau de 4 m³/h (1,11 kg/s), qui passe de 15,0 à 40,7 °C. Scène corrigée le 28/09/2026 : le débit d'eau était saisi en « Nm³/h » avec exposant, pris pour 4 kg/s ; il est désormais en m³/h, l'unité d'un débit de liquide.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Source
     - Source
     - Temp. effective (°C) = 20.000 ; Pression effective (bar) = 1.013
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 135.299 ; Energie dissipée (kW) = 119.106 ; Temp. sortie sans refroid. (°C) = 488.19
   * - Sortie
     - Sortie
     - Température (°C) = 80.0 °C ; Pression (bar) = 15.000 bar ; Débit (kg/h) = 1000.000 kg/h
   * - Source
     - Source
     - Temp. effective (°C) = 15.000 ; Pression effective (bar) = 1.013
   * - Heater_Cooler
     - Heater_Cooler
     - Qth(kW) = 119.106 ; Temp. sortie (°C) = 40.66 ; Débit (kg/h) = 3996.410
   * - Capteur
     - Capteur
     - 80.0 °C
   * - Capteur
     - Capteur
     - 773.4 Nm³/h
   * - Capteur
     - Capteur
     - 40.7 °C
   * - Capteur
     - Capteur
     - 15.0 °C
   * - Capteur
     - Capteur
     - 4.0 Nm³/h
   * - Capteur
     - Capteur
     - 20.0 °C
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Compresseur, puissance : 135.3 kW ; Compresseur, energie dissipée : 119.1 kW ; Heater_Cooler, débit : 3996 kg/h ; Valeurs = 135.3 ; 119.1 ; 3996 ; Source = Compresseur, Heater_Cooler

Validation
----------

**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le
fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à
aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent
l'être séparément : voir l'encadré *Validation* de leur page. Une scène de
validation par un cas publié reste **à construire** pour cette configuration
(demande du 08/12/2026, suivie dans la feuille de route du guide).

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
