.. _scene_pompe_et_vanne_d_equilibrage:

Pompe et vanne d equilibrage
============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pompe_et_vanne_d_equilibrage.svg
   :alt: Scène Pompe et vanne d equilibrage
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le montage minimal : une pompe et une vanne d'équilibrage TA, avec capteurs de débit et de pression.

**Nœuds employés** (11 nœuds, 11 liaisons) : Capteur ×5, Source, Sortie, Pompe, Afficheur, Vanne TA, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Pompe et vanne d equilibrage**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Point de fonctionnement : 20,18 m³/h sous 30,4 m de HMT. La vanne d'équilibrage prend 39,0 kPa. La scène est détaillée dans :doc:`../../004-hydraulic/TA_valve`.

**À quoi sert ce montage.** C'est le cas d'école de l'équilibrage : la pompe fournit une hauteur, le réseau et la vanne TA la consomment, et c'est le réglage de la vanne (en tours) qui place le point de fonctionnement sur la courbe de la pompe. Fermer la TA fait monter sa perte de charge, baisser le débit et remonter la HMT ; l'ouvrir fait l'inverse.

**Paramètres à changer.** Dans la *Vanne TA* : l'« Ouverture (tours) » ; pour obtenir un débit visé, renseignez « Débit visé pour TAValveOptim » et lisez « Réglage conseillé par TAValveOptim (tours) ». Dans la *Pompe* : sa courbe et sa fréquence (:doc:`../../002-thermodynamic_cycles/pompe`). L'*Afficheur* regroupe les grandeurs lues sur les nœuds par liaison de signal.

**Pièges.** Le réglage est borné par la plage de la vanne (« Ouvertures admises ») : un nombre de tours hors plage est refusé. Le Kv affiché par le nœud **n'est pas un signal publié** : l'afficheur peut montrer ``q``, ``delta_P`` et ``nb_tours`` de la vanne, pas son Kv (voir :doc:`../../004-hydraulic/TA_valve`, section « Signaux publiés »).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe
     - Pompe
     - P refoulement (bar) = 3.9902 ; Puissance à l'arbre (kW) = 2.057 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Capteur
     - Capteur
     - 20.2 Nm³/h
   * - Capteur
     - Capteur
     - 20.2 Nm³/h
   * - Capteur
     - Capteur
     - 4.0 bar
   * - Capteur
     - Capteur
     - 1.0 bar
   * - Afficheur de signal
     - Afficheur
     - Puissance à l'arbre : 2.06 kW ; Source = Pompe.q
   * - Vanne TA
     - Vanne TA
     - Perte de charge (Pa) = 39015.92 ; Pression sortie (bar) = 3.6000 ; Kv (-) = 32.300
   * - Capteur
     - Capteur
     - 3.6 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Pompe, rendement : 81.1 % ; Pompe, débit de fonctionnement : 20.2 m³/h ; Vanne TA, débit volumique : 20.2 m³/h ; Vanne TA, Kv : 32.3 ; Pompe, HMT : 30.4 m ; Valeurs = 81.1 ; 20.2 ; 20.2 ; 32.3 ; 30.4 ; Source = Pompe, Vanne TA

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
