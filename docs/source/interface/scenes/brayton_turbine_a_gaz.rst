.. _scene_brayton_turbine_a_gaz:

Brayton - turbine a gaz
=======================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_brayton_turbine_a_gaz.svg
   :alt: Scène Brayton - turbine a gaz
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le cycle de Joule-Brayton d'une turbine à gaz, sous sa forme la plus simple : 1 kg/s d'air à 25 °C et 1 bar est comprimé à 16 bar (rendement 0,85), chauffé à 1065 °C (la combustion est représentée par un réchauffeur), détendu à 1 bar dans la turbine, puis ramené à 25 °C pour fermer le cycle.

**Nœuds employés** (11 nœuds, 10 liaisons) : Capteur ×4, Heater_Cooler ×2, Source, Compresseur, Turbine, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Brayton - turbine a gaz**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le compresseur absorbe 424,8 kW, la source chaude apporte 719,8 kW, la turbine rend 655,1 kW et le refroidisseur rejette 489,4 kW. Le travail net vaut 230,4 kW, soit un **rendement de cycle de 32,0 %** (travail net / chaleur apportée) ; le bilan se ferme : chaleur apportée − chaleur rejetée = 230,4 kW. C'est l'ordre de grandeur d'une turbine à gaz simple sans récupération.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air 25C 1bar
     - Source
     - Temp. effective (°C) = 25.000 ; Pression effective (bar) = 1.000
   * - Compresseur 16 bar
     - Compresseur
     - Q_comp(kW) = 424.772 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 435.45
   * - Combustion 1065C
     - Heater_Cooler
     - Qth(kW) = 719.761 ; Temp. sortie (°C) = 1065.00 ; Débit (kg/h) = 3600.000
   * - Turbine 1 bar
     - Turbine
     - Q_turb(kW) = 655.134 ; Temp. isentrop. (°C) = 388.09
   * - Refroidisseur -> 25C
     - Heater_Cooler
     - Qth(kW) = -489.399 ; Temp. sortie (°C) = 25.00 ; Débit (kg/h) = 3600.000
   * - Retour etat initial
     - Sortie
     - Température (°C) = 25.0 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Afficheur multi-signaux
     - Afficheur multi-signaux
     - Puissance de compression (W) : 424772.1 ; Température sortie sans refroidissement (K) : 708.6 ; Valeurs = 424772.1 ; 708.6 ; Source = Compresseur
   * - Capteur
     - Capteur
     - 1065.0 °C
   * - Sortie : Compresseur 16 bar
     - Capteur
     - 435.4 °C ; 16.00 bar
   * - Sortie : Turbine 1 bar
     - Capteur
     - 495.3 °C ; 1.00 bar
   * - Sortie : Refroidisseur -> 25C
     - Capteur
     - 25.0 °C ; 1.00 bar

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
