.. _scene_montage_en_repartition_decharge:

Montage en repartition-decharge
===============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_montage_en_repartition_decharge.svg
   :alt: Scène Montage en repartition-decharge
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Vanne 3 voies en montage **en répartition** (décharge) : la vanne partage le débit primaire entre l'utilisateur et un circuit de décharge.

**Nœuds employés** (15 nœuds, 17 liaisons) : Tuyau droit ×4, Capteur ×3, Vanne TA ×2, Source, Pompe, Vanne 3 voies, Té convergent, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Vanne 3 voies > Montage en repartition-decharge**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La pompe primaire (9,66 m³/h sous 13,6 m de HMT) voit un débit presque constant ; la vanne le répartit entre l'utilisateur (6,4 m³/h) et la décharge (3,2 m³/h). Voir :doc:`../../004-hydraulic/valve_3_voies`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe primaire
     - Pompe
     - P refoulement (bar) = 3.3082 ; Puissance à l'arbre (kW) = 0.534 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Aller
     - Tuyau droit
     - Vitesse (m/s) = 2.1347 ; Reynolds (-) = 206883 ; Perte de charge (Pa) = 12099.50
   * - Circuit utilisateur
     - Tuyau droit
     - Vitesse (m/s) = 1.4242 ; Reynolds (-) = 138027 ; Perte de charge (Pa) = 22090.50
   * - Équilibrage circuit
     - Vanne TA
     - Perte de charge (Pa) = 24796.75 ; Pression sortie (bar) = 2.1300 ; Kv (-) = 12.800
   * - Décharge (bypass)
     - Tuyau droit
     - Vitesse (m/s) = 0.7105 ; Reynolds (-) = 68856 ; Perte de charge (Pa) = 730.99
   * - Équilibrage décharge
     - Vanne TA
     - Perte de charge (Pa) = 25883.05 ; Pression sortie (bar) = 2.1239 ; Kv (-) = 6.250
   * - Retour
     - Tuyau droit
     - Vitesse (m/s) = 2.1347 ; Reynolds (-) = 206883 ; Perte de charge (Pa) = 12099.50
   * - Q circuit
     - Capteur
     - 6.4 m³/h
   * - Q décharge
     - Capteur
     - 3.2 m³/h
   * - Sortie : Pompe primaire
     - Capteur
     - 70.0 °C
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Pompe primaire, rendement : 65.7 % ; Pompe primaire, puissance à l'arbre : 0.534 kW ; Pompe primaire, débit de fonctionnement : 9.66 m³/h ; Équilibrage circuit, débit volumique : 6.44 m³/h ; Équilibrage décharge, débit volumique : 3.21 m³/h ; Valeurs = 65.7 ; 0.534 ; 9.66 ; 6.44 ; 3.21 ; Source = Pompe, Vanne TA, Vanne TA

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
