.. _scene_pompes_en_parallele_avec_clapets:

Pompes en parallele avec clapets
================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pompes_en_parallele_avec_clapets.svg
   :alt: Scène Pompes en parallele avec clapets
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Deux pompes en parallèle, chacune avec son clapet anti-retour.

**Nœuds employés** (20 nœuds, 23 liaisons) : Capteur ×5, Tuyau droit ×3, Pompe ×2, Clapet anti-retour ×2, Coude courbe ×2, Source, Té divergent, Té convergent, Vanne TA, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Pompes > Pompes en parallele avec clapets**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Les deux pompes identiques se partagent le débit : P1 12,4 m³/h, P2 12,1 m³/h, total **24,5 m³/h** — moins du double d'une pompe seule, parce que la perte de charge du réseau croît avec le débit.

**Pourquoi pas le double.** Une pompe ne fixe pas son débit : il se lit à l'intersection de sa courbe HMT(Q) et de la courbe du réseau, dont la perte de charge croît comme le carré du débit. Deux pompes en parallèle ajoutent leurs débits **à hauteur égale** ; or doubler le débit du réseau exigerait environ quatre fois la hauteur. Le point de fonctionnement s'établit donc plus haut sur les deux courbes, à un débit total inférieur au double. La mécanique de la courbe de pompe est décrite dans :doc:`../../002-thermodynamic_cycles/pompe`.

**Paramètres à changer.** Dans chaque nœud *Pompe* (double-clic) : la courbe (« Débits courbe », « HMT courbe », « Rendements courbe ») et la « Fréquence de fonctionnement (Hz) » pour une pompe à variateur. Dans la *Vanne TA* : son ouverture, qui déplace la courbe du réseau (:doc:`../../004-hydraulic/TA_valve`). Le *Clapet anti-retour* empêche une pompe arrêtée ou plus faible d'être traversée à l'envers ; son état (« État clapet ») est affiché.

**Pièges.** Deux pompes **différentes** en parallèle : la plus faible peut se retrouver contre un clapet fermé si la hauteur commune dépasse sa hauteur à débit nul — lisez son débit et l'état du clapet. Le débit saisi sur la source n'est qu'un point de départ : c'est le réseau qui le fixe. Pour afficher les grandeurs d'une pompe ailleurs dans la scène, voir les signaux publiés (``F_m3h``, ``hmt``, ``Q_pump`` en W…) dans :doc:`../../002-thermodynamic_cycles/pompe`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Aspiration DN80
     - Tuyau droit
     - Vitesse (m/s) = 1.3558 ; Reynolds (-) = 108105 ; Perte de charge (Pa) = 1177.90
   * - Collecteur aspiration
     - Té divergent
     - Débit sortie straight (kg/s) = 3.4461
   * - Pompe P1
     - Pompe
     - P refoulement (bar) = 4.9760 ; Puissance à l'arbre (kW) = 1.637 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe P2
     - Pompe
     - P refoulement (bar) = 4.9743 ; Puissance à l'arbre (kW) = 1.614 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Clapet P1
     - Clapet anti-retour
     - Perte de charge (Pa) = 1080.36 ; Pression sortie (bar) = 4.9652
   * - Clapet P2
     - Clapet anti-retour
     - Perte de charge (Pa) = 1025.24 ; Pression sortie (bar) = 4.9641
   * - Réseau DN80 - 60 m
     - Tuyau droit
     - Vitesse (m/s) = 1.3558 ; Reynolds (-) = 108105 ; Perte de charge (Pa) = 14134.84
   * - Coude
     - Coude courbe
     - Perte de charge (Pa) = 240.58 ; Pression sortie (bar) = 4.8166
   * - Coude
     - Coude courbe
     - Perte de charge (Pa) = 240.58 ; Pression sortie (bar) = 4.8142
   * - Vanne d'équilibrage réseau
     - Vanne TA
     - Perte de charge (Pa) = 267287.30 ; Pression sortie (bar) = 2.1413 ; Kv (-) = 15.000
   * - Retour DN80 - 60 m
     - Tuyau droit
     - Vitesse (m/s) = 1.3558 ; Reynolds (-) = 108105 ; Perte de charge (Pa) = 14134.84
   * - Q pompe P1
     - Capteur
     - 12.4 m³/h
   * - Q pompe P2
     - Capteur
     - 12.1 m³/h
   * - Q total
     - Capteur
     - 24.5 m³/h
   * - …
     - 
     - 3 autres nœuds non reproduits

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
