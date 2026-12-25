.. _scene_co2_supercritique:

CO2 supercritique
=================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_co2_supercritique.svg
   :alt: Scène CO2 supercritique
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un cycle de Brayton au CO₂ supercritique : 3000 kg/s de CO₂ pris à 32,5 °C et 77 bar, juste au-dessus du point critique, comprimés à 200 bar, réchauffés dans un régénérateur puis chauffés à 650 °C, détendus à 77 bar et refroidis ; un nœud *Bouclage* ferme le cycle.

**Nœuds employés** (15 nœuds, 19 liaisons) : Capteur ×6, Heater_Cooler ×2, Source, Compresseur, Echangeur discretise, Turbine, Bouclage (recyclage), Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > CO2 supercritique**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le compresseur absorbe 64 276,8 kW, la source chaude apporte 1 070 514,1 kW, la turbine rend 425 145,7 kW et le refroidisseur rejette 709 645,2 kW. Le travail net vaut 360 868,9 kW, soit un **rendement de cycle de 33,7 %** (travail net / chaleur apportée) ; le bilan se ferme : chaleur apportée − chaleur rejetée = 360 868,9 kW. Le compresseur, qui travaille près du point critique (31 °C, 73,8 bar), ne prend que 15,1 % du travail de turbine — c'est l'intérêt du CO₂ supercritique. Le rendement reste faible parce que la scène n'a **pas de récupérateur** : la chaleur sortant de la turbine (encore à 528 °C environ) part au refroidisseur.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - CO2 32.5C 77bar
     - Source
     - Temp. effective (°C) = 32.500 ; Pression effective (bar) = 77.000
   * - Compresseur 200 bar
     - Compresseur
     - Q_comp(kW) = 64276.842 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 65.35
   * - Regenerateur
     - Echangeur discretise
     - Puissance (kW) = 1395639.997 ; T sortie canal 1 (C) = 361.42 ; T sortie canal 2 (C) = 124.61
   * - Reacteur 650C
     - Heater_Cooler
     - Qth(kW) = 1070514.050 ; Temp. sortie (°C) = 650.00 ; Débit (kg/h) = 10800000.000
   * - Turbine 77 bar
     - Turbine
     - Q_turb(kW) = 425145.695 ; Temp. isentrop. (°C) = 514.69
   * - Bouclage
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Refroidisseur -> 32.5C
     - Heater_Cooler
     - Qth(kW) = -709645.197 ; Temp. sortie (°C) = 32.50 ; Débit (kg/h) = 10800000.000
   * - Retour etat initial
     - Sortie
     - Température (°C) = 32.5 °C ; Pression (bar) = 77.000 bar ; Débit (kg/h) = 10800000.000 kg/h
   * - Sortie : Compresseur 200 bar
     - Capteur
     - 65.3 °C ; 200.00 bar
   * - Sortie : Regenerateur
     - Capteur
     - 361.4 °C ; 200.00 bar
   * - Sortie : Regenerateur
     - Capteur
     - 124.6 °C ; 77.00 bar
   * - Sortie : Reacteur 650C
     - Capteur
     - 650.0 °C ; 200.00 bar
   * - Sortie : Turbine 77 bar
     - Capteur
     - 527.9 °C ; 77.00 bar
   * - Sortie : Refroidisseur -> 32.5C
     - Capteur
     - 32.5 °C ; 77.00 bar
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
