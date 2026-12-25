.. _scene_paroi_composite_en_reseau_thermique:

Paroi composite en reseau thermique
===================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_paroi_composite_en_reseau_thermique.svg
   :alt: Scène Paroi composite en reseau thermique
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une paroi extérieure (parpaings, laine de verre, plâtre) montée en réseau thermique : cinq éléments en série, de la convection extérieure à la convection intérieure, entre deux limites à −10 et 20 °C.

**Nœuds employés** (8 nœuds, 7 liaisons) : Élément thermique ×5, Limite thermique ×2, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Paroi composite en reseau thermique**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Entre −10 et 20 °C, la paroi laisse passer **91,5 W** (résistance totale 0,3279 K/W). La laine de verre porte 89,7 % de la résistance : la température y passe de -8,3 à 18,6 °C. Chaque couche est un élément thermique en série, chaque limite une température imposée : le calcul de :doc:`../../001-heat_transfer/composite_wall_heat_transfer`, assemblé en réseau.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Extérieur -10 °C
     - Limite thermique
     - Flux fourni au réseau (W) = -91.50 ; Température (°C) = -10.000
   * - Convection extérieure
     - Élément thermique
     - Flux a → b (W) = -91.50 ; T côté a (°C) = -10.000 ; T côté b (°C) = -9.602
   * - Parpaings creux
     - Élément thermique
     - Flux a → b (W) = -91.50 ; T côté a (°C) = -9.602 ; T côté b (°C) = -8.295
   * - Laine de verre
     - Élément thermique
     - Flux a → b (W) = -91.50 ; T côté a (°C) = -8.295 ; T côté b (°C) = 18.618
   * - Plâtre
     - Élément thermique
     - Flux a → b (W) = -91.50 ; T côté a (°C) = 18.618 ; T côté b (°C) = 18.856
   * - Convection intérieure
     - Élément thermique
     - Flux a → b (W) = -91.50 ; T côté a (°C) = 18.856 ; T côté b (°C) = 20.000
   * - Intérieur 20 °C
     - Limite thermique
     - Flux fourni au réseau (W) = 91.50 ; Température (°C) = 20.000
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Flux fourni au réseau : -91.5 W ; Valeurs = -91.5 ; Source = Limite thermique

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
