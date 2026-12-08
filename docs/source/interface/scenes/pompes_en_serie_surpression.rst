.. _scene_pompes_en_serie_surpression:

Pompes en serie (surpression)
=============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pompes_en_serie_surpression.svg
   :alt: Scène Pompes en serie (surpression)
   :align: center
   :width: 100%

   Export SVG de la scène livrée, par le chemin de l'action « Exporter la scène en
   SVG… » de l'IHM.

**Ce qu'elle montre.** Deux pompes en série : une pompe de gavage suivie d'une pompe de surpression.

**Nœuds employés** (12 nœuds, 11 liaisons) : Tuyau droit ×4, Pompe ×2, Coude courbe ×2, Source, Vanne TA, Sortie, Capteur.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Pompes > Pompes en serie (surpression)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Même débit dans les deux pompes (16,6 m³/h), et les hauteurs s'additionnent : la pression passe à 4,85 bar après la pompe de gavage puis à 7,70 bar après la surpression.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Aspiration
     - Tuyau droit
     - Vitesse (m/s) = 1.3871 ; Reynolds (-) = 89862 ; Perte de charge (Pa) = 1590.35
   * - Pompe 1 (gavage)
     - Pompe
     - P refoulement (bar) = 4.8492 ; Puissance à l'arbre (kW) = 1.909 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Liaison
     - Tuyau droit
     - Vitesse (m/s) = 1.3871 ; Reynolds (-) = 89862 ; Perte de charge (Pa) = 954.21
   * - Pompe 2 (surpression)
     - Pompe
     - P refoulement (bar) = 7.7048 ; Puissance à l'arbre (kW) = 1.909 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Réseau DN50 - 150 m
     - Tuyau droit
     - Vitesse (m/s) = 2.3442 ; Reynolds (-) = 116821 ; Perte de charge (Pa) = 178896.71
   * - Coude
     - Coude courbe
     - Perte de charge (Pa) = 710.05 ; Pression sortie (bar) = 5.9088
   * - Coude
     - Coude courbe
     - Perte de charge (Pa) = 710.05 ; Pression sortie (bar) = 5.9017
   * - Vanne d'équilibrage
     - Vanne TA
     - Perte de charge (Pa) = 211269.31 ; Pression sortie (bar) = 3.7890 ; Kv (-) = 11.400
   * - Retour DN50 - 150 m
     - Tuyau droit
     - Vitesse (m/s) = 2.3442 ; Reynolds (-) = 116821 ; Perte de charge (Pa) = 178896.71
   * - Q réseau
     - Capteur
     - 16.6 m³/h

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
