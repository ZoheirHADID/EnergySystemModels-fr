.. _scene_pompe_deux_branches_en_pression:

Pompe - deux branches en pression
=================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pompe_deux_branches_en_pression.svg
   :alt: Scène Pompe - deux branches en pression
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une pompe qui alimente deux branches débouchant à des pressions différentes : la démonstration de la loi des nœuds.

**Nœuds employés** (16 nœuds, 17 liaisons) : Capteur ×8, Tuyau droit ×2, Sortie ×2, Source, Pompe, Té divergent, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Loi des noeuds > Pompe - deux branches en pression**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La source est en **pression imposée** : c'est le réseau qui fixe le débit. La pompe s'établit à 24,04 m³/h sous 26,6 m de HMT ; le nœud de distribution partage le débit entre les branches A (3,5 kg/s) et B (3,2 kg/s), dont les sorties sont à 1,0 et 1,2 bar. La somme des deux retrouve le débit de la pompe : c'est la loi des nœuds (:doc:`../../004-hydraulic/loi_des_noeuds`). Le titre du nœud pompe annonce un autre débit : c'est un libellé saisi, pas un résultat.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe à courbe — point réseau 25,87 m³/h (solveur nodal, tés Idel'chik)
     - Pompe
     - P refoulement (bar) = 3.6019 ; Puissance à l'arbre (kW) = 2.273 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Nœud de distribution — Q = Q₁ + Q₂
     - Té divergent
     - Débit sortie straight (kg/s) = 3.4705
   * - Branche A — DN40 — 150 m
     - Tuyau droit
     - Vitesse (m/s) = 2.7642 ; Reynolds (-) = 97109 ; Perte de charge (Pa) = 260454.55
   * - Branche B — DN40 — 150 m
     - Tuyau droit
     - Vitesse (m/s) = 2.5490 ; Reynolds (-) = 89548 ; Perte de charge (Pa) = 225115.69
   * - Capteur — Source débit massique
     - Capteur
     - 6.7 kg/s
   * - Capteur — Pompe débit massique
     - Capteur
     - 6.7 kg/s
   * - Capteur — Branche B débit massique
     - Capteur
     - 3.2 kg/s
   * - Capteur — Branche A débit massique
     - Capteur
     - 3.5 kg/s
   * - Capteur — Source pression
     - Capteur
     - 1.0 bar
   * - Capteur — Pompe pression
     - Capteur
     - 3.6 bar
   * - Capteur — Branche B pression
     - Capteur
     - 3.6 bar
   * - Capteur — Branche A pression
     - Capteur
     - 3.6 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Pompe à courbe — point réseau 25…, rendement : 76.4 % ; Pompe à courbe — point réseau 25…, débit de fonctionnement : 24.0 m³/h ; Nœud de distribution — Q = Q₁ + Q₂, débit sortie directe : 3.47 kg/s ; Branche A — DN40 — 150 m, reynolds : 97109 ; Pompe à courbe — point réseau 25…, HMT : 26.6 m ; Valeurs = 76.4 ; 24.0 ; 3.47 ; 97109 ; 26.6 ; Source = Pompe, Té divergent, Tuyau droit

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
