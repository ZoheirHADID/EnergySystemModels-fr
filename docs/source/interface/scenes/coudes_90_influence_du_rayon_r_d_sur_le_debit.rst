.. _scene_coudes_90_influence_du_rayon_r_d_sur_le_debit:

Coudes 90 - influence du rayon R-D sur le debit
===============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_coudes_90_influence_du_rayon_r_d_sur_le_debit.svg
   :alt: Scène Coudes 90 - influence du rayon R-D sur le debit
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (41 nœuds, 40 liaisons) : Coude courbe ×32, Capteur ×5, Sortie ×2, Source, Distributeur / Collecteur.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Loi des noeuds > Coudes 90 - influence du rayon R-D sur le debit**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** voir les valeurs affichées ci-dessous.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pression d'alimentation
     - Capteur
     - 1.1 bar
   * - Débit branche A
     - Capteur
     - 10.4 m³/h
   * - Pression avant sortie branche A
     - Capteur
     - 1.0 bar
   * - Débit branche B
     - Capteur
     - 9.6 m³/h
   * - Pression avant sortie branche B
     - Capteur
     - 1.0 bar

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
