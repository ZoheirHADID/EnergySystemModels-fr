.. _scene_module_frigorifique_r290_de_vehicule_electrique:

Module frigorifique R290 de vehicule electrique
===============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_module_frigorifique_r290_de_vehicule_electrique.svg
   :alt: Scène Module frigorifique R290 de vehicule electrique
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le circuit au propane d'un véhicule électrique, à son point de conception : un compresseur scroll de 18 cm³/tour à 6 000 tr/min, un condenseur à eau à 35 °C et deux évaporateurs en parallèle à 0 °C, l'un pour l'habitacle (60 % du débit), l'autre pour la batterie. Un nœud *Bouclage* referme le cycle.

**Nœuds employés** (18 nœuds, 23 liaisons) : Capteur ×7, Détendeur ×2, Evaporateur ×2, Bouclage (recyclage), Compresseur volumétrique, Condenseur, Diviseur, Mélangeur fluides, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Module frigorifique R290 de vehicule electrique**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Les deux chillers absorbent **5,00 kW** : 3,00 pour l'habitacle, 2,00 pour la batterie. Le compresseur prend 1,08 kW à l'arbre et refoule à 53 °C ; le condenseur rejette 6,08 kW. Le COP froid vaut 4,62 à l'arbre, 4,16 avec un moteur de rendement 0,90 (cahier des charges : 4,16). Le bouclage converge en 4 itérations.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 4 ; Statut = convergé
   * - e-compresseur scroll
     - Compresseur volumétrique
     - Puissance arbre (kW) = 1.081 ; Débit (kg/s) = 0.0167 ; T° refoulement (°C) = 53.03
   * - Condenseur a eau
     - Condenseur
     - Q_cond (kW) = 6.077 ; Tcond(°C) = 35.00
   * - Diviseur
     - Diviseur
     - Débit sortie 1 (kg/s) = 0.0100 ; Débit sortie 2 (kg/s) = 0.0067
   * - Detendeur habitacle
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -0.00
   * - Chiller habitacle
     - Evaporateur
     - Q_evap (kW) = 2.998 ; Tevap(°C) = -0.00
   * - Detendeur batterie
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -0.00
   * - Chiller batterie
     - Evaporateur
     - Q_evap (kW) = 1.999 ; Tevap(°C) = -0.00
   * - Mélangeur - aspiration commune
     - Mélangeur fluides
     - T° sortie (°C) = 5.00 ; Débit mélangé (kg/s) = 0.0167 ; Enthalpie sortie (kJ/kg) = 583.573
   * - Reference
     - Libelle
     - Texte = Module frigorifique R290 de vehicule electrique - point de conception ; (cahier des charges de Zoheir, 10/12/2026). 18 cm3/tour, 6000 tr/min, ; evap. 0 degC, cond. 35 degC, surchauffe 5 K, sous-refr. 3 K, eta_v 0,92, eta_is 0,70. ; Annonce : 16,7 g/s ; 1,20 kW elec. (moteur 0,90) ; COP 4,16 ; 53 degC ; 6,08 kW. ; Non modelise ici : plaques en volumes finis, charge, bouteille, PID, transitoires.
   * - Sortie : e-compresseur scroll
     - Capteur
     - 53.0 °C ; 12.18 bar
   * - Sortie : Condenseur a eau
     - Capteur
     - 32.0 °C ; 12.18 bar
   * - Sortie : Detendeur habitacle
     - Capteur
     - -0.0 °C ; 4.74 bar
   * - Sortie : Chiller habitacle
     - Capteur
     - 5.0 °C ; 4.74 bar
   * - …
     - 
     - 4 autres nœuds non reproduits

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
