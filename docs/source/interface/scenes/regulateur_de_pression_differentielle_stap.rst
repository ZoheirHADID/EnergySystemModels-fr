.. _scene_regulateur_de_pression_differentielle_stap:

Regulateur de pression differentielle (STAP)
============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_regulateur_de_pression_differentielle_stap.svg
   :alt: Scène Regulateur de pression differentielle (STAP)
   :align: center
   :width: 100%

   Export SVG de la scène livrée, par le chemin de l'action « Exporter la scène en
   SVG… » de l'IHM.

**Ce qu'elle montre.** Un réseau à deux étages dont une branche est tenue par un régulateur de pression différentielle (type STAP).

**Nœuds employés** (19 nœuds, 20 liaisons) : Tuyau droit ×6, Vanne TA ×3, Té divergent ×2, Té convergent ×2, Capteur ×2, Source, Pompe, Régulateur de Δp, Sortie.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Regulation > Regulateur de pression differentielle (STAP)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La pompe réseau débite 28,49 m³/h sous 24,0 m de HMT ; le régulateur de pression différentielle tient la pression de sa branche quelle que soit la demande des autres : étage 1 2,8 m³/h, étage 2 2,0 m³/h. Modèle : :doc:`../../004-hydraulic/regulateur_dp`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe réseau
     - Pompe
     - P refoulement (bar) = 4.3458 ; Puissance à l'arbre (kW) = 2.619 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Départ colonnes
     - Té divergent
     - Débit sortie straight (kg/s) = 6.5701
   * - Aller colonne
     - Tuyau droit
     - Vitesse (m/s) = 0.6788 ; Reynolds (-) = 33827 ; Perte de charge (Pa) = 2337.46
   * - STAP colonne
     - Régulateur de Δp
     - Perte de charge absorbée (Pa) = 189729.17 ; Pression sortie (bar) = 2.3949 ; Régime = régule (consigne tenue)
   * - Étage 1 / étage 2
     - Té divergent
     - Débit sortie straight (kg/s) = 0.5528
   * - Étage 1
     - Tuyau droit
     - Vitesse (m/s) = 0.9686 ; Reynolds (-) = 30892 ; Perte de charge (Pa) = 5935.62
   * - Équilibrage étage 1
     - Vanne TA
     - Perte de charge (Pa) = 13025.83 ; Pression sortie (bar) = 2.1983 ; Kv (-) = 7.770
   * - Étage 2
     - Tuyau droit
     - Vitesse (m/s) = 0.6886 ; Reynolds (-) = 21962 ; Perte de charge (Pa) = 5278.99
   * - Équilibrage étage 2
     - Vanne TA
     - Perte de charge (Pa) = 14587.25 ; Pression sortie (bar) = 2.1962 ; Kv (-) = 5.220
   * - Retour colonne
     - Tuyau droit
     - Vitesse (m/s) = 0.6788 ; Reynolds (-) = 33827 ; Perte de charge (Pa) = 2337.46
   * - Autre circuit
     - Tuyau droit
     - Vitesse (m/s) = 3.3520 ; Reynolds (-) = 167045 ; Perte de charge (Pa) = 94779.42
   * - Équilibrage autre circuit
     - Vanne TA
     - Perte de charge (Pa) = 121448.58 ; Pression sortie (bar) = 2.1846 ; Kv (-) = 21.500
   * - Retour
     - Tuyau droit
     - Vitesse (m/s) = 2.3851 ; Reynolds (-) = 154516 ; Perte de charge (Pa) = 17797.48
   * - Q étage 1
     - Capteur
     - 2.8 m³/h
   * - …
     - 
     - 1 autres nœuds non reproduits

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
