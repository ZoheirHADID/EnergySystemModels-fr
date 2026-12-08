.. _scene_montage_en_melange:

Montage en melange
==================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_montage_en_melange.svg
   :alt: Scène Montage en melange
   :align: center
   :width: 100%

   Export SVG de la scène livrée, par le chemin de l'action « Exporter la scène en
   SVG… » de l'IHM.

**Ce qu'elle montre.** Vanne 3 voies en montage **en mélange** : une pompe secondaire, un bypass de mélange.

**Nœuds employés** (14 nœuds, 14 liaisons) : Tuyau droit ×5, Capteur ×3, Source, Vanne 3 voies, Pompe, Vanne TA, Té divergent, Sortie.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Vanne 3 voies > Montage en melange**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La vanne 3 voies mélange 2,0 m³/h venus du primaire et 1,9 m³/h repris sur le retour : le secondaire circule à 3,9 m³/h. Voir :doc:`../../004-hydraulic/valve_3_voies`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Aller primaire
     - Tuyau droit
     - Vitesse (m/s) = 0.4445 ; Reynolds (-) = 43073 ; Perte de charge (Pa) = 303.02
   * - Pompe secondaire
     - Pompe
     - P refoulement (bar) = 3.2574 ; Puissance à l'arbre (kW) = 0.351 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Émetteurs (aller)
     - Tuyau droit
     - Vitesse (m/s) = 0.8728 ; Reynolds (-) = 84590 ; Perte de charge (Pa) = 12964.12
   * - Équilibrage émetteurs
     - Vanne TA
     - Perte de charge (Pa) = 9516.44 ; Pression sortie (bar) = 3.0326 ; Kv (-) = 12.800
   * - Émetteurs (retour)
     - Tuyau droit
     - Vitesse (m/s) = 0.8728 ; Reynolds (-) = 84590 ; Perte de charge (Pa) = 12964.12
   * - Té de retour
     - Té divergent
     - Débit sortie straight (kg/s) = 0.5461
   * - Bypass de mélange
     - Tuyau droit
     - Vitesse (m/s) = 0.4284 ; Reynolds (-) = 41516 ; Perte de charge (Pa) = 169.77
   * - Retour primaire
     - Tuyau droit
     - Vitesse (m/s) = 0.4445 ; Reynolds (-) = 43073 ; Perte de charge (Pa) = 303.02
   * - Q primaire (voie directe)
     - Capteur
     - 2.0 m³/h
   * - Q bypass
     - Capteur
     - 1.9 m³/h
   * - Q secondaire
     - Capteur
     - 3.9 m³/h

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
