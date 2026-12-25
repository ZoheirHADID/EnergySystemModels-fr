.. _scene_ballon_stratifie:

Ballon stratifie
================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_ballon_stratifie.svg
   :alt: Scène Ballon stratifie
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un ballon de stockage d'eau chaude **stratifié** (30 strates), chargé en eau chaude par le haut et en eau froide par le bas, avec capteurs de débit et de température sur chaque piquage.

**Nœuds employés** (12 nœuds, 11 liaisons) : Capteur ×8, Source ×2, Ballon stratifie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Ballon stratifie**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le ballon de 2,5 m³ en 30 strates, initialement à 50 °C, reçoit en haut 10 m³/h d'eau chaude à 70 °C et en bas 8 m³/h d'eau froide à 12 °C pendant un pas de 3600 s. On lit **69,99 °C en haut et 19,41 °C en bas**, et le ballon stocke 37,93 kWh. Les capteurs d'entrée relisent bien 10,0 et 8,0 m³/h. Scène corrigée le 28/09/2026 : l'unité était écrite « m³/h » avec un exposant, que le nœud Source remplaçait sans le dire par des kg/s (10 « m³/h » valaient 36,8 m³/h) ; le nœud lit désormais l'exposant et refuse toute unité inconnue. Le ballon se simule aussi dans le temps : voir :doc:`../../013-simulation-temporelle/index`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Source
     - Source
     - Temp. effective (°C) = 70.000 ; Pression effective (bar) = 1.013
   * - Source
     - Source
     - Temp. effective (°C) = 12.000 ; Pression effective (bar) = 1.013
   * - Ballon stratifie
     - Ballon stratifie
     - Temperature haute (degC) = 69.99 ; Temperature basse (degC) = 19.41 ; Energie stockee (kWh) = 37.93235
   * - Capteur
     - Capteur
     - 8.2 m³/h
   * - Capteur
     - Capteur
     - 9.8 m³/h
   * - Capteur
     - Capteur
     - 70.0 °C
   * - Capteur
     - Capteur
     - 12.0 °C
   * - Capteur
     - Capteur
     - 70.0 °C
   * - Capteur
     - Capteur
     - 19.4 °C
   * - Capteur
     - Capteur
     - 8.0 m³/h
   * - Capteur
     - Capteur
     - 10.0 m³/h
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance ballon : 35.7 kW ; Masse eau ballon : 2500 kg ; Energie du pas : 37.9 kWh ; Volume ballon : 2.50 m³ ; Valeurs = 35.7 ; 2500 ; 37.9 ; 2.50 ; Source = Ballon stratifie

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
