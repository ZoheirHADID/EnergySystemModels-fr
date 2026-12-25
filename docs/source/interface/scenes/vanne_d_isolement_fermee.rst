.. _scene_vanne_d_isolement_fermee:

Vanne d isolement fermee
========================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_vanne_d_isolement_fermee.svg
   :alt: Scène Vanne d isolement fermee
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Deux circuits en parallèle, dont l'un est fermé par sa vanne d'isolement.

**Nœuds employés** (16 nœuds, 18 liaisons) : Tuyau droit ×3, Capteur ×3, Vanne d'isolement (Gate) ×2, Vanne TA ×2, Source, Pompe, Té divergent, Té convergent, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Regulation > Vanne d isolement fermee**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La vanne B est fermée : le circuit B affiche 0,0 m³/h et tout le débit passe par A (24,8 m³/h). La pompe remonte sur sa courbe : 24,80 m³/h sous 25,9 m de HMT. Modèle : :doc:`../../004-hydraulic/vanne_isolement`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe
     - Pompe
     - P refoulement (bar) = 4.5331 ; Puissance à l'arbre (kW) = 2.396 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Départ
     - Té divergent
     - Débit sortie straight (kg/s) = 6.8767
   * - Circuit A
     - Tuyau droit
     - Vitesse (m/s) = 3.5084 ; Reynolds (-) = 174839 ; Perte de charge (Pa) = 103496.54
   * - Vanne A (ouverte)
     - Vanne d'isolement (Gate)
     - Vitesse (m/s) = 3.5084 ; Reynolds (-) = 174839 ; Perte de charge (Pa) = 3225.42
   * - Équilibrage A
     - Vanne TA
     - Perte de charge (Pa) = 132932.60 ; Pression sortie (bar) = 2.1365 ; Kv (-) = 21.500
   * - Circuit B
     - Tuyau droit
     - Vitesse (m/s) = 0.0000 ; Reynolds (-) = 0 ; Perte de charge (Pa) = 0.00
   * - Vanne B (FERMÉE)
     - Vanne d'isolement (Gate)
     - Vitesse (m/s) = 0.0000 ; Reynolds (-) = 0 ; Perte de charge (Pa) = 0.00
   * - Équilibrage B
     - Vanne TA
     - Perte de charge (Pa) = 0.00 ; Pression sortie (bar) = 4.5116 ; Kv (-) = 21.500
   * - Retour
     - Tuyau droit
     - Vitesse (m/s) = 2.0760 ; Reynolds (-) = 134491 ; Perte de charge (Pa) = 13654.42
   * - Q circuit A
     - Capteur
     - 24.8 m³/h
   * - Q circuit B
     - Capteur
     - 0.0 m³/h
   * - Sortie : Pompe
     - Capteur
     - 20.0 °C
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Pompe, rendement : 72.8 % ; Pompe, puissance à l'arbre : 2.40 kW ; Pompe, débit de fonctionnement : 24.8 m³/h ; Équilibrage A, débit volumique : 24.8 m³/h ; Départ, débit sortie directe : 6.88 kg/s ; Valeurs = 72.8 ; 2.40 ; 24.8 ; 24.8 ; 6.88 ; Source = Pompe, Vanne TA, Té divergent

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
