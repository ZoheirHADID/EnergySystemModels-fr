.. _scene_geothermie:

Geothermie
==========

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_geothermie.svg
   :alt: Scène Geothermie
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une centrale géothermique à **double flash** : 760 kg/s d'eau de puits à 230 °C et 28 bar sont détendus dans un premier ballon à 6 bar ; la vapeur alimente une turbine HP, le liquide est de nouveau vaporisé à 0,931 bar ; les deux vapeurs sont mélangées et détendues dans une turbine BP jusqu'au condenseur à 0,123 bar.

**Nœuds employés** (15 nœuds, 19 liaisons) : Capteur ×7, Ballon de flash / séparateur ×2, Turbine ×2, Source, Mélangeur fluides, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Geothermie**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le premier flash à 6 bar vaporise 15,3 % de l'eau du puits (158,8 °C) ; le second, à 0,931 bar, en reprend 11,6 %. Les deux turbines produisent 31,3 MW (HP) et 47,1 MW (BP), soit **78,3 MW** pour 760 kg/s d'eau géothermale.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Eau puits 230C
     - Source
     - Temp. effective (°C) = 230.000 ; Pression effective (bar) = 28.000
   * - Flash 1 (6 bar)
     - Ballon de flash / séparateur
     - T° saturation (°C) = 158.83 ; Fraction vapeur (-) = 0.1533 ; T° flash (°C) = 158.83
   * - Turbine HP
     - Turbine
     - Q_turb(kW) = 31257.588 ; Temp. isentrop. (°C) = 97.62
   * - Flash 2 (0.931 bar)
     - Ballon de flash / séparateur
     - T° saturation (°C) = 97.62 ; Fraction vapeur (-) = 0.1155 ; T° flash (°C) = 97.62
   * - Mélangeur - vapeurs
     - Mélangeur fluides
     - T° sortie (°C) = 97.62 ; Débit mélangé (kg/s) = 190.8269 ; Enthalpie sortie (kJ/kg) = 2559.504
   * - Turbine BP
     - Turbine
     - Q_turb(kW) = 47076.773 ; Temp. isentrop. (°C) = 49.92
   * - Condenseur
     - Sortie
     - Température (°C) = 49.9 °C ; Pression (bar) = 0.123 bar ; Débit (kg/h) = 686976.989 kg/h
   * - Sortie : Flash 1 (6 bar)
     - Capteur
     - 158.8 °C ; 6.00 bar
   * - Sortie : Flash 1 (6 bar)
     - Capteur
     - 158.8 °C ; 6.00 bar
   * - Sortie : Turbine HP
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Flash 2 (0.931 bar)
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Flash 2 (0.931 bar)
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Mélangeur
     - Capteur
     - 97.6 °C ; 0.93 bar
   * - Sortie : Turbine BP
     - Capteur
     - 49.9 °C ; 0.12 bar
   * - …
     - 
     - 1 autres nœuds non reproduits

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
