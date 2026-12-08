.. _scene_montage_en_repartition_decharge:

Montage en repartition-decharge
===============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_montage_en_repartition_decharge.svg
   :alt: Scène Montage en repartition-decharge
   :align: center
   :width: 100%

   Export SVG de la scène livrée, par le chemin de l'action « Exporter la scène en
   SVG… » de l'IHM.

**Ce qu'elle montre.** Vanne 3 voies en montage **en répartition** (décharge) : la vanne partage le débit primaire entre l'utilisateur et un circuit de décharge.

**Nœuds employés** (13 nœuds, 13 liaisons) : Tuyau droit ×4, Vanne TA ×2, Capteur ×2, Source, Pompe, Vanne 3 voies, Té convergent, Sortie.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Vanne 3 voies > Montage en repartition-decharge**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La pompe primaire (9,64 m³/h sous 13,7 m de HMT) voit un débit presque constant ; la vanne le répartit entre l'utilisateur (6,4 m³/h) et la décharge (3,2 m³/h). Voir :doc:`../../004-hydraulic/valve_3_voies`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe primaire
     - Pompe
     - P refoulement (bar) = 3.3095 ; Puissance à l'arbre (kW) = 0.533 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Aller
     - Tuyau droit
     - Vitesse (m/s) = 2.1313 ; Reynolds (-) = 206552 ; Perte de charge (Pa) = 12061.84
   * - Circuit utilisateur
     - Tuyau droit
     - Vitesse (m/s) = 1.4220 ; Reynolds (-) = 137811 ; Perte de charge (Pa) = 22023.78
   * - Équilibrage circuit
     - Vanne TA
     - Perte de charge (Pa) = 25257.43 ; Pression sortie (bar) = 2.1296 ; Kv (-) = 12.800
   * - Décharge (bypass)
     - Tuyau droit
     - Vitesse (m/s) = 0.7093 ; Reynolds (-) = 68742 ; Perte de charge (Pa) = 728.69
   * - Équilibrage décharge
     - Vanne TA
     - Perte de charge (Pa) = 26358.65 ; Pression sortie (bar) = 2.1236 ; Kv (-) = 6.250
   * - Retour
     - Tuyau droit
     - Vitesse (m/s) = 2.1313 ; Reynolds (-) = 206552 ; Perte de charge (Pa) = 12061.84
   * - Q circuit
     - Capteur
     - 6.4 m³/h
   * - Q décharge
     - Capteur
     - 3.2 m³/h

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
