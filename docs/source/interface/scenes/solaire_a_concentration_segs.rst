.. _scene_solaire_a_concentration_segs:

Solaire a concentration (SEGS)
==============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_solaire_a_concentration_segs.svg
   :alt: Scène Solaire a concentration (SEGS)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le cycle vapeur d'une centrale solaire à concentration de type SEGS : 1 kg/s de condensat à 41 °C sous 0,082 bar, pompe à 100 bar, « chaudière solaire » (champ de capteurs cylindro-paraboliques) à 371 °C, turbine, condenseur à 42 °C.

**Nœuds employés** (11 nœuds, 13 liaisons) : Capteur ×4, Source, Pompe, Heater_Cooler, Turbine, Condenseur, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Solaire a concentration (SEGS)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Pour 1 kg/s de condensat pris à 41 °C sous 0,082 bar (la saturation est à 41,98 °C : c'est bien du liquide), la pompe demande 14,36 kW à l'arbre pour 1 027 m de hauteur, la chaudière apporte 2 816,3 kW, la turbine rend 937,2 kW et le condenseur rejette 1 889,4 kW. **Rendement du cycle : 32,8 %.** La pompe est réglée en « Débit imposé » : sur sa courbe par défaut (2 à 30 m³/h, 44 m au plus), elle ne pourrait pas refouler à cette pression. Scène corrigée le 28/09/2026 : la source était réglée au-dessus de la saturation et délivrait de la vapeur à la pompe.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Condensat 42C
     - Source
     - Temp. effective (°C) = 41.000 ; Pression effective (bar) = 0.082
   * - Pompe -> 100 bar
     - Pompe
     - Débit de fonctionnement (m³/h) = 3.630 ; Puissance à l'arbre (kW) = 14.362 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Chaudiere solaire 371C
     - Heater_Cooler
     - Qth(kW) = 2816.329 ; Temp. sortie (°C) = 371.00 ; Débit (kg/h) = 3600.000
   * - Turbine
     - Turbine
     - Q_turb(kW) = 937.165 ; Temp. isentrop. (°C) = 41.98
   * - Condenseur 42C
     - Condenseur
     - Q_cond (kW) = 1889.439 ; Tcond(°C) = 41.98
   * - Sortie
     - Sortie
     - Température (°C) = 42.0 °C ; Pression (bar) = 0.082 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Sortie : Pompe -> 100 bar
     - Capteur
     - 42.3 °C ; 100.00 bar
   * - Sortie : Chaudiere solaire 371C
     - Capteur
     - 371.0 °C ; 100.00 bar
   * - Sortie : Turbine
     - Capteur
     - 42.0 °C ; 0.08 bar
   * - Sortie : Condenseur 42C
     - Capteur
     - 42.0 °C ; 0.08 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement du cycle : 32.8 % ; Turbine : 937.2 kW ; Condenseur 42C : 1889 kW ; Chaudiere solaire 371C : 2816 kW ; Pompe -> 100 bar, puissance à l'arbre : 14.4 kW ; Pompe -> 100 bar, débit de fonctionnement : 3.63 m³/h ; Valeurs = 32.8 ; 937.2 ; 1889 ; 2816 ; 14.4 ; 3.63 ; Source = Turbine, Condenseur, Heater_Cooler, Pompe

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
