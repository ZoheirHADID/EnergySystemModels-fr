.. _scene_remplissage_regule_par_niveau:

Remplissage regule par niveau
=============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_remplissage_regule_par_niveau.svg
   :alt: Scène Remplissage regule par niveau
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une bâche de stockage remplie par une pompe (avec clapet) et vidée par un usage (vanne Kv 4) : la base d'une régulation de niveau.

**Nœuds employés** (12 nœuds, 13 liaisons) : Capteur ×3, Tuyau droit ×2, Source, Pompe, Clapet anti-retour, Bâche (niveau variable), Vanne générique (Kv), Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Baches > Remplissage regule par niveau**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La pompe de remplissage débite 8,19 m³/h sous 14,8 m de HMT, l'usage soutire 2,0 m³/h : la bâche reçoit un débit net de **6,22 m³/h**. L'ouverture donne l'instant initial ; l'évolution du niveau, l'arrêt de la pompe au niveau haut et son redémarrage relèvent de la simulation temporelle (:doc:`../../013-simulation-temporelle/index`).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe de remplissage
     - Pompe
     - P refoulement (bar) = 2.4674 ; Puissance à l'arbre (kW) = 0.507 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Clapet
     - Clapet anti-retour
     - Perte de charge (Pa) = 1340.55 ; Pression sortie (bar) = 2.4540
   * - Refoulement DN32
     - Tuyau droit
     - Vitesse (m/s) = 2.8293 ; Reynolds (-) = 90230 ; Perte de charge (Pa) = 119601.77
   * - Bâche de stockage
     - Bâche (niveau variable)
     - Débit net entrant (m³/h) = 6.2213 ; Pression au fond (bar) = 1.25798
   * - Départ usage
     - Tuyau droit
     - Vitesse (m/s) = 0.2787 ; Reynolds (-) = 13889 ; Perte de charge (Pa) = 233.91
   * - Usage (Kv 4)
     - Vanne générique (Kv)
     - Perte de charge (Pa) = 24238.76 ; Pression sortie (bar) = 1.0132 ; Débit (m³/h) = 1.970
   * - Q remplissage
     - Capteur
     - 8.2 m³/h
   * - Q usage
     - Capteur
     - 2.0 m³/h
   * - Sortie : Pompe de remplissage
     - Capteur
     - 20.0 °C
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Pompe de remplissage, rendement : 65.2 % ; Pompe de remplissage, puissance à l'arbre : 0.507 kW ; Pompe de remplissage, débit de fonctionnement : 8.19 m³/h ; Bâche de stockage, débit net entrant : 6.22 m³/h ; Usage (Kv 4), débit : 1.97 m³/h ; Valeurs = 65.2 ; 0.507 ; 8.19 ; 6.22 ; 1.97 ; Source = Pompe, Bâche (niveau variable), Vanne générique (Kv)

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
