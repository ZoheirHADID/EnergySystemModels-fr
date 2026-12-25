.. _scene_rankine_centrale_a_vapeur:

Rankine - centrale a vapeur
===========================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_rankine_centrale_a_vapeur.svg
   :alt: Scène Rankine - centrale a vapeur
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un cycle de Rankine idéal à vapeur d'eau : 1 kg/s de condensat à 26 °C et 0,0356 bar, pompé à 128 bar (nœud compresseur, rendement 1), vaporisé et surchauffé de 117,4 K, détendu dans une turbine isentropique jusqu'à 0,0356 bar puis condensé, avec des nœuds *Sortie* branchés entre chaque organe pour lire l'état du fluide.

**Nœuds employés** (15 nœuds, 17 liaisons) : Sortie ×5, Capteur ×4, Evaporateur, Source, Compresseur, Turbine, Condenseur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Rankine - centrale a vapeur**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Pour 1 kg/s d'eau, la « compression » du condensat à 128 bar (rendement 1) demande 12,8 kW, l'évaporateur apporte 3 065,6 kW et sort la vapeur à 447 °C, la turbine isentropique rend 1 318,3 kW jusqu'à 0,0356 bar et le condenseur rejette 1 756,1 kW. **Rendement du cycle idéal : 42,6 %** (travail net / chaleur apportée). Les nœuds *Sortie* intercalés donnent l'état du fluide entre chaque organe. La scène était enregistrée dans l'ancien format (réglages en liste, que les nœuds ne relisaient pas) : elle a été réécrite le 28/09/2026, source réglée à 26 °C, sous la saturation (26,96 °C à 0,0356 bar), pour que la pompe reçoive bien du liquide.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Output
     - Sortie
     - Température (°C) = 447.0 °C ; Pression (bar) = 128.000 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Evaporateur
     - Evaporateur
     - Q_evap (kW) = 3065.615 ; Tevap(°C) = 329.65
   * - Source
     - Source
     - Temp. effective (°C) = 26.000 ; Pression effective (bar) = 0.036
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 12.802 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 26.25
   * - Output
     - Sortie
     - Température (°C) = 26.3 °C ; Pression (bar) = 128.000 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Output
     - Sortie
     - Température (°C) = 26.0 °C ; Pression (bar) = 0.036 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Turbine
     - Turbine
     - Q_turb(kW) = 1318.319 ; Temp. isentrop. (°C) = 26.96
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 1756.121 ; Tcond(°C) = 26.96
   * - Output
     - Sortie
     - Température (°C) = 27.0 °C ; Pression (bar) = 0.036 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Output
     - Sortie
     - Température (°C) = 27.0 °C ; Pression (bar) = 0.036 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Sortie : Evaporateur
     - Capteur
     - 447.0 °C ; 128.00 bar
   * - Sortie : Compresseur
     - Capteur
     - 26.3 °C ; 128.00 bar
   * - Sortie : Turbine
     - Capteur
     - 27.0 °C ; 0.04 bar
   * - Sortie : Condenseur
     - Capteur
     - 27.0 °C ; 0.04 bar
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
