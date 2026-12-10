.. _scene_chaudiere:

Chaudiere
=========

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_chaudiere.svg
   :alt: Scène Chaudiere
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une chaudière au gaz naturel seule : bilan de combustion (composition du gaz, excès d'air, fumées) et capteurs sur l'eau et les fumées.

**Nœuds employés** (6 nœuds, 5 liaisons) : Capteur ×2, Chaudière GN, Source, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Chaudiere**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La chaudière affiche un rendement de 91,3 % sur PCI (81,7 % sur PCS), un excès d'air de 18,1 % pour 3,5 % d'O₂ et des fumées à 120,3 °C. L'eau (0,278 kg/s à 15 °C) est portée à 180 °C **sous 1,013 bar** : elle sort en vapeur surchauffée, d'où une puissance demandée de 770,2 kW. Pour de l'eau chaude liquide, relever la pression de la source ou baisser la température de sortie. Scène corrigée le 28/09/2026 : la source avait gardé le fluide par défaut du nœud (ammoniac). Le modèle est documenté dans :doc:`../../002-thermodynamic_cycles/ng_boiler_efficiency`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Chaudière GN
     - Chaudière GN
     - Rendement sur PCI (%) = 91.33 ; Puissance combustible PCS (kW) = 935.41 ; Puissance utile calculée, bilan PCI (kW) = 770.22
   * - Source
     - Source
     - Temp. effective (°C) = 15.000 ; Pression effective (bar) = 1.013
   * - Capteur
     - Capteur
     - 1.000 Nm³/h
   * - Capteur
     - Capteur
     - 120.337 °C
   * - Output
     - Sortie
     - Température (°C) = 120.3 °C ; Pression (bar) = 1.013 bar ; Débit (kg/h) = 1310.258 kg/h
   * - Afficheur multi-signaux
     - Afficheur multi-signaux
     - Rendement PCI : 91.3 % ; Rendement PCS : 81.7 % ; Puissance utile : 770 kW ; Débit de gaz : 85.5 Nm3/h ; Pertes fumées : 38.3 kW ; Valeurs = 91.3 ; 81.7 ; 770 ; 85.5 ; 38.3 ; Source = Chaudière GN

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
