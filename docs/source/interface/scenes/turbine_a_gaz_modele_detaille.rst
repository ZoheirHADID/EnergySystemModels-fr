.. _scene_turbine_a_gaz_modele_detaille:

Turbine a gaz - modele detaille
===============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_a_gaz_modele_detaille.svg
   :alt: Scène Turbine a gaz - modele detaille
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une turbine à gaz détaillée : air comprimé, injection d'un débit de combustible par un mélangeur, chambre de combustion (réchauffeur à 1065 °C), turbine, avec des nœuds *Sortie* intermédiaires.

**Nœuds employés** (15 nœuds, 16 liaisons) : Sortie ×4, Capteur ×4, Source ×2, Compresseur, Heater_Cooler, Mélangeur, Turbine, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turbine a gaz - modele detaille**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** 1 kg/s d'air à 15 °C est comprimé à 16 bar (410,8 kW, sortie à 413 °C) ; le mélangeur y ajoute 0,05 kg/s d'un second courant (le « combustible », représenté par de l'air à 20 bar) ; la chambre de combustion (un réchauffeur) apporte 801,7 kW pour atteindre 1065 °C, et la turbine rend 768,8 kW jusqu'à 1 bar. Travail net 358,0 kW, **rendement 44,7 %** — sans modèle de combustion : pour le bilan d'une vraie combustion, voir le nœud « Turbine à gaz ». Scène réécrite le 28/09/2026 depuis l'ancien format (réglages en liste, ignorés) ; la perte de charge de −4 bar du fichier d'origine, qui faisait **monter** la pression dans la chambre, a été ramenée à 0.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Source
     - Source
     - Temp. effective (°C) = 15.000 ; Pression effective (bar) = 1.000
   * - Output
     - Sortie
     - Température (°C) = 15.0 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 410.810 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 413.15
   * - Output
     - Sortie
     - Température (°C) = 413.2 °C ; Pression (bar) = 16.000 bar ; Débit (kg/h) = 3600.000 kg/h
   * - Heater_Cooler
     - Heater_Cooler
     - Qth(kW) = 801.744 ; Temp. sortie (°C) = 1065.00 ; Débit (kg/h) = 3780.000
   * - Source
     - Source
     - Temp. effective (°C) = 15.000 ; Pression effective (bar) = 20.000
   * - Output
     - Sortie
     - Température (°C) = 1065.0 °C ; Pression (bar) = 16.000 bar ; Débit (kg/h) = 3780.000 kg/h
   * - Turbine
     - Turbine
     - Q_turb(kW) = 768.819 ; Temp. isentrop. (°C) = 388.09
   * - Output
     - Sortie
     - Température (°C) = 424.1 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 3780.000 kg/h
   * - Sortie : Compresseur
     - Capteur
     - 413.2 °C ; 16.00 bar
   * - Sortie : Heater_Cooler
     - Capteur
     - 1065.0 °C ; 16.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - 394.7 °C ; 16.00 bar
   * - Sortie : Turbine
     - Capteur
     - 424.1 °C ; 1.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement du cycle : 44.7 % ; Compresseur : 410.8 kW ; Turbine : 768.8 kW ; Heater_Cooler, puissance thermique : 801.7 kW ; Heater_Cooler, débit : 3780 kg/h ; Valeurs = 44.7 ; 410.8 ; 768.8 ; 801.7 ; 3780 ; Source = Compresseur, Turbine, Heater_Cooler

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
