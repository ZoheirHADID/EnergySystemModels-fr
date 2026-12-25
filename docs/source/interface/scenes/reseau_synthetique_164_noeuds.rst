.. _scene_reseau_synthetique_164_noeuds:

Reseau synthetique - 164 noeuds
===============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reseau_synthetique_164_noeuds.svg
   :alt: Scène Reseau synthetique - 164 noeuds
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un réseau d'eau de 164 nœuds : une pompe, 65 tuyaux, 60 coudes, 9 vannes TA et un té. Il montre que le solveur traite un grand réseau ; ce n'est pas une installation réelle.

**Nœuds employés** (165 nœuds, 167 liaisons) : Tuyau droit ×65, Coude courbe ×60, Capteur ×18, Vanne TA ×9, Retrecissement ×4, Elargissement ×4, Source, Sortie, Té divergent, Pompe, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Reseau synthetique - 164 noeuds**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La pompe monte la pression de 7,32 à 11,66 bar, pour 1,61 m³/h. Les 9 vannes TA consomment à elles seules 8,39 bar : la pression se perd dans les réglages, pas dans les tuyaux. **Piège.** La pompe affiche « hors courbe, extrapolé » : son débit sort de la courbe saisie. Sur un projet, ce message impose de changer de pompe ou de compléter la courbe.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Noeud synthetique 1
     - Capteur
     - 11.63 bar
   * - Noeud synthetique 2
     - Capteur
     - 9.83 bar
   * - Noeud synthetique 3
     - Capteur
     - 9.82 bar
   * - Noeud synthetique 4
     - Capteur
     - 8.94 bar
   * - Noeud synthetique 5
     - Capteur
     - 7.64 bar
   * - Noeud synthetique 6
     - Capteur
     - 1.47 bar
   * - Noeud synthetique 7
     - Capteur
     - 1.23 bar
   * - Noeud synthetique 8
     - Capteur
     - 7.3 bar
   * - Noeud synthetique 9
     - Capteur
     - 1.6 Nm³/h
   * - Noeud synthetique 10
     - Capteur
     - 11.7 bar
   * - Noeud synthetique 11
     - Capteur
     - 10.1 bar
   * - Noeud synthetique 12
     - Capteur
     - 11.7 bar
   * - Noeud synthetique 13
     - Capteur
     - 11.7 bar
   * - Noeud synthetique 14
     - Capteur
     - 11.6 bar
   * - …
     - 
     - 5 autres nœuds non reproduits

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
