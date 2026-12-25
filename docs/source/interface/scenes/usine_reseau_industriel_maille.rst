.. _scene_usine_reseau_industriel_maille:

Usine - reseau industriel maille
================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_usine_reseau_industriel_maille.svg
   :alt: Scène Usine - reseau industriel maille
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le réseau d'eau d'une usine, **maillé** : deux pompes, clapets, vanne d'isolement, régulateur de pression différentielle, cinq branches.

**Nœuds employés** (69 nœuds, 78 liaisons) : Tuyau droit ×22, Capteur ×10, Coude courbe ×6, Té divergent ×5, Té convergent ×5, Vanne générique (Kv) ×5, Vanne TA ×5, Pompe ×2, Clapet anti-retour ×2, Confuseur conique ×2, Source, Vanne d'isolement (Gate), Régulateur de Δp, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Reseaux mailles > Usine - reseau industriel maille**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Deux pompes en parallèle (P1 47,5 m³/h, P2 46,2 m³/h) alimentent un réseau **maillé** : branches A 14,3, B1 6,5, B2 3,1, C 24,8 et tour 45,0 m³/h. Seul le solveur nodal répartit correctement les débits dans une maille ; l'IHM le choisit d'elle-même pour cette scène.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - P1
     - Pompe
     - P refoulement (bar) = 5.6018 ; Puissance à l'arbre (kW) = 4.774 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - P2
     - Pompe
     - P refoulement (bar) = 5.5985 ; Puissance à l'arbre (kW) = 4.646 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Q P1
     - Capteur
     - 47.5 m³/h
   * - Q P2
     - Capteur
     - 46.2 m³/h
   * - Q A
     - Capteur
     - 14.3 m³/h
   * - Q B1
     - Capteur
     - 6.5 m³/h
   * - Q B2
     - Capteur
     - 3.1 m³/h
   * - Q C
     - Capteur
     - 24.8 m³/h
   * - Q tour
     - Capteur
     - 45.0 m³/h
   * - Sortie : P1
     - Capteur
     - 20.0 °C
   * - Sortie : P2
     - Capteur
     - 20.0 °C
   * - Sortie : STAP atelier B
     - Capteur
     - 20.1 °C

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
