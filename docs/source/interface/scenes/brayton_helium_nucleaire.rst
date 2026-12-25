.. _scene_brayton_helium_nucleaire:

Brayton helium - nucleaire
==========================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_brayton_helium_nucleaire.svg
   :alt: Scène Brayton helium - nucleaire
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le même cycle de Brayton, fermé, avec de l'hélium comme dans les réacteurs à haute température : 140 kg/s comprimés de 25 à 70 bar (rendement 0,7), réchauffés dans un régénérateur puis portés à 900 °C dans le cœur, détendus à 25 bar (rendement 0,7) puis refroidis à 28 °C (pré-refroidisseur) ; un nœud *Bouclage* ferme le cycle.

**Nœuds employés** (15 nœuds, 19 liaisons) : Capteur ×6, Heater_Cooler ×2, Source, Compresseur, Échangeur ε-NUT, Turbine, Bouclage (recyclage), Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Brayton helium - nucleaire**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le compresseur absorbe 129 002,8 kW, la source chaude apporte 280 512,3 kW, la turbine rend 257 389,4 kW et le refroidisseur rejette 152 125,7 kW. Le travail net vaut 128 386,5 kW, soit un **rendement de cycle de 45,8 %** (travail net / chaleur apportée) ; le bilan se ferme : chaleur apportée − chaleur rejetée = 128 386,5 kW. Le compresseur consomme 50,1 % du travail de la turbine : c'est le talon d'Achille des cycles à gaz, que les réacteurs à hélium compensent par un récupérateur, absent de cette scène.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Helium 28C 25bar
     - Source
     - Temp. effective (°C) = 28.000 ; Pression effective (bar) = 25.000
   * - Compresseur 70 bar
     - Compresseur
     - Q_comp(kW) = 129002.816 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 202.67
   * - Regenerateur
     - Échangeur ε-NUT
     - Puissance (kW) = 226016.804 ; Efficacité ε (-) = 0.900 ; Efficacité sur les enthalpies (-) = 0.900
   * - Reacteur 900C
     - Heater_Cooler
     - Qth(kW) = 280512.276 ; Temp. sortie (°C) = 900.00 ; Débit (kg/h) = 504000.000
   * - Turbine
     - Turbine
     - Q_turb(kW) = 257389.355 ; Temp. isentrop. (°C) = 516.06
   * - Bouclage
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Precooler -> 28C
     - Heater_Cooler
     - Qth(kW) = -152125.737 ; Temp. sortie (°C) = 28.00 ; Débit (kg/h) = 504000.000
   * - Retour etat initial
     - Sortie
     - Température (°C) = 28.0 °C ; Pression (bar) = 25.000 bar ; Débit (kg/h) = 504000.000 kg/h
   * - Sortie : Compresseur 70 bar
     - Capteur
     - 202.7 °C ; 70.00 bar
   * - Sortie : Regenerateur
     - Capteur
     - 237.3 °C ; 25.00 bar
   * - Sortie : Regenerateur
     - Capteur
     - 513.8 °C ; 70.00 bar
   * - Sortie : Reacteur 900C
     - Capteur
     - 900.0 °C ; 67.40 bar
   * - Sortie : Turbine
     - Capteur
     - 548.2 °C ; 25.00 bar
   * - Sortie : Precooler -> 28C
     - Capteur
     - 28.0 °C ; 25.00 bar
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
