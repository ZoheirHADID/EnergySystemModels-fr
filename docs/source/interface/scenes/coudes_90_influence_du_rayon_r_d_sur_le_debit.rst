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

**Ce qu'elle montre.** 20 m³/h d'eau à 25 °C se partagent entre deux branches DN 40 de seize coudes à 90°. Le rayon de courbure vaut 1,5 diamètre dans la branche A et 1 diamètre dans la branche B. Tout le reste est identique.

**Nœuds employés** (42 nœuds, 41 liaisons) : Coude courbe ×32, Capteur ×5, Sortie ×2, Source, Distributeur / Collecteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Loi des noeuds > Coudes 90 - influence du rayon R-D sur le debit**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La branche aux coudes larges prend **10,36 m³/h**, l'autre 9,64 : 7,4 % de plus, pour la même perte de charge de 112 mbar. L'effet est net parce que la branche ne contient que des coudes ; avec des tuyaux droits entre eux, il serait dilué. Les coefficients viennent d'Idel'chik, diagramme 6.1 (:doc:`../../004-hydraulic/coudes_tes_singularites`).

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
