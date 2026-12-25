.. _scene_montage_en_melange:

Montage en melange
==================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_montage_en_melange.svg
   :alt: Scène Montage en melange
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Vanne 3 voies en montage **en mélange** : une pompe secondaire, un bypass de mélange.

**Nœuds employés** (15 nœuds, 17 liaisons) : Tuyau droit ×5, Capteur ×3, Source, Vanne 3 voies, Pompe, Vanne TA, Té divergent, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Vanne 3 voies > Montage en melange**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La vanne 3 voies mélange 2,0 m³/h venus du primaire et 1,9 m³/h repris sur le retour : le secondaire circule à 4,0 m³/h. Voir :doc:`../../004-hydraulic/valve_3_voies`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Aller primaire
     - Tuyau droit
     - Vitesse (m/s) = 0.4447 ; Reynolds (-) = 43097 ; Perte de charge (Pa) = 303.33
   * - Pompe secondaire
     - Pompe
     - P refoulement (bar) = 3.2558 ; Puissance à l'arbre (kW) = 0.351 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Émetteurs (aller)
     - Tuyau droit
     - Vitesse (m/s) = 0.8733 ; Reynolds (-) = 84638 ; Perte de charge (Pa) = 12978.18
   * - Équilibrage émetteurs
     - Vanne TA
     - Perte de charge (Pa) = 9324.64 ; Pression sortie (bar) = 3.0328 ; Kv (-) = 12.800
   * - Émetteurs (retour)
     - Tuyau droit
     - Vitesse (m/s) = 0.8733 ; Reynolds (-) = 84638 ; Perte de charge (Pa) = 12978.18
   * - Té de retour
     - Té divergent
     - Débit sortie straight (kg/s) = 0.5464
   * - Bypass de mélange
     - Tuyau droit
     - Vitesse (m/s) = 0.4286 ; Reynolds (-) = 41541 ; Perte de charge (Pa) = 169.95
   * - Retour primaire
     - Tuyau droit
     - Vitesse (m/s) = 0.4447 ; Reynolds (-) = 43097 ; Perte de charge (Pa) = 303.33
   * - Q primaire (voie directe)
     - Capteur
     - 2.0 m³/h
   * - Q bypass
     - Capteur
     - 1.9 m³/h
   * - Q secondaire
     - Capteur
     - 4.0 m³/h
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Pompe secondaire, rendement : 52.0 % ; Pompe secondaire, puissance à l'arbre : 0.351 kW ; Pompe secondaire, débit de fonctionnement : 3.95 m³/h ; Équilibrage émetteurs, débit volumique : 3.95 m³/h ; Té de retour, débit sortie directe : 0.546 kg/s ; Valeurs = 52.0 ; 0.351 ; 3.95 ; 3.95 ; 0.546 ; Source = Pompe, Vanne TA, Té divergent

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
