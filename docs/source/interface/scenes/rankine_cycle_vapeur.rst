.. _scene_rankine_cycle_vapeur:

Rankine - cycle vapeur
======================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_rankine_cycle_vapeur.svg
   :alt: Scène Rankine - cycle vapeur
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le cycle de Rankine d'une centrale à vapeur, repris de Gicquel : 1 kg/s de condensat à 19 °C et 0,023 bar, pompe à 165 bar, chaudière à 560 °C, turbine (rendement 0,85) jusqu'à 0,023 bar, condenseur.

**Nœuds employés** (11 nœuds, 13 liaisons) : Capteur ×4, Source, Pompe, Heater_Cooler, Turbine, Condenseur, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Rankine - cycle vapeur**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Pour 1 kg/s de condensat pris à 19 °C sous 0,023 bar (la saturation est à 19,73 °C : c'est bien du liquide), la pompe demande 19,37 kW à l'arbre pour 1 684 m de hauteur, la chaudière apporte 3 362,9 kW, la turbine rend 1 327,7 kW et le condenseur rejette 2 051,5 kW. **Rendement du cycle : 38,9 %.** La pompe est réglée en « Débit imposé » : sur sa courbe par défaut (2 à 30 m³/h, 44 m au plus), elle ne pourrait pas refouler à cette pression. Scène corrigée le 28/09/2026 : la source était réglée au-dessus de la saturation et délivrait de la vapeur à la pompe.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Eau condensat
     - Source
     - Temp. effective (°C) = 19.000 ; Pression effective (bar) = 0.023
   * - Pompe -> 165 bar
     - Pompe
     - Débit de fonctionnement (m³/h) = 3.606 ; Puissance à l'arbre (kW) = 19.369 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Chaudiere 560C
     - Heater_Cooler
     - Qth(kW) = 3362.943 ; Temp. sortie (°C) = 560.00 ; Débit (kg/h) = 3600.000
   * - Turbine 0.023 bar
     - Turbine
     - Q_turb(kW) = 1327.739 ; Temp. isentrop. (°C) = 19.73
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 2051.532 ; Tcond(°C) = 19.73
   * - Sortie
     - Sortie
     - Température (°C) = 19.7 °C ; Pression (bar) = 0.023 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Sortie : Pompe -> 165 bar
     - Capteur
     - 19.9 °C ; 165.00 bar
   * - Sortie : Chaudiere 560C
     - Capteur
     - 560.0 °C ; 165.00 bar
   * - Sortie : Turbine 0.023 bar
     - Capteur
     - 19.7 °C ; 0.02 bar
   * - Sortie : Condenseur
     - Capteur
     - 19.7 °C ; 0.02 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement du cycle : 38.9 % ; Turbine 0.023 bar : 1328 kW ; Condenseur : 2052 kW ; Chaudiere 560C : 3363 kW ; Pompe -> 165 bar, puissance à l'arbre : 19.4 kW ; Pompe -> 165 bar, débit de fonctionnement : 3.61 m³/h ; Valeurs = 38.9 ; 1328 ; 2052 ; 3363 ; 19.4 ; 3.61 ; Source = Turbine, Condenseur, Heater_Cooler, Pompe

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
