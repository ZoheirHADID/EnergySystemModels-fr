.. _scene_eau_glacee_glycolee_meg_30:

Eau glacee glycolee MEG 30
==========================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_eau_glacee_glycolee_meg_30.svg
   :alt: Scène Eau glacee glycolee MEG 30
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un réseau d'eau glacée en eau glycolée (éthylène glycol à 30 %) : évaporateur, pompe, deux batteries de CTA avec vanne 2 voies et vanne d'équilibrage.

**Nœuds employés** (17 nœuds, 21 liaisons) : Vanne générique (Kv) ×3, Tuyau droit ×3, Capteur ×3, Vanne TA ×2, Source, Pompe, Té divergent, Té convergent, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Fluides > Eau glacee glycolee MEG 30**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** En eau glycolée à 30 % (MEG), la pompe débite 14,41 m³/h sous 30,0 m de HMT. La batterie 1 (vanne 2 voies à 80 %) reçoit 10,0 m³/h, la batterie 2 (vanne à 50 %) 4,4 m³/h ; les capteurs lisent 7,1 °C, la température du vase.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Évaporateur (Kv 60)
     - Vanne générique (Kv)
     - Perte de charge (Pa) = 6017.11 ; Pression sortie (bar) = 2.4398 ; Débit (m³/h) = 14.406
   * - Pompe eau glacée
     - Pompe
     - P refoulement (bar) = 5.5037 ; Puissance à l'arbre (kW) = 1.850 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Départ batteries
     - Té divergent
     - Débit sortie straight (kg/s) = 1.2622
   * - Batterie CTA 1
     - Tuyau droit
     - Vitesse (m/s) = 2.2213 ; Reynolds (-) = 27977 ; Perte de charge (Pa) = 51701.10
   * - V2V batterie 1 (80 %)
     - Vanne générique (Kv)
     - Perte de charge (Pa) = 166956.41 ; Pression sortie (bar) = 3.2838 ; Débit (m³/h) = 10.049
   * - Équilibrage batterie 1
     - Vanne TA
     - Perte de charge (Pa) = 64329.60 ; Pression sortie (bar) = 2.6405 ; Kv (-) = 12.800
   * - Batterie CTA 2
     - Tuyau droit
     - Vitesse (m/s) = 0.9632 ; Reynolds (-) = 12131 ; Perte de charge (Pa) = 19042.34
   * - V2V batterie 2 (50 %)
     - Vanne générique (Kv)
     - Perte de charge (Pa) = 256338.08 ; Pression sortie (bar) = 2.7484 ; Débit (m³/h) = 4.357
   * - Équilibrage batterie 2
     - Vanne TA
     - Perte de charge (Pa) = 12094.91 ; Pression sortie (bar) = 2.6274 ; Kv (-) = 12.800
   * - Retour eau glacée
     - Tuyau droit
     - Vitesse (m/s) = 1.2059 ; Reynolds (-) = 24682 ; Perte de charge (Pa) = 12292.94
   * - Q batterie 1
     - Capteur
     - 10.0 m³/h
   * - Q batterie 2
     - Capteur
     - 4.4 m³/h
   * - Sortie : Pompe eau glacée
     - Capteur
     - 7.0 °C
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Pompe eau glacée, rendement : 66.3 % ; Pompe eau glacée, puissance à l'arbre : 1.85 kW ; Évaporateur (Kv 60), débit : 14.4 m³/h ; Pompe eau glacée, débit de fonctionnement : 14.4 m³/h ; V2V batterie 1 (80 %), débit : 10.0 m³/h ; Équilibrage batterie 1, débit volumique : 10.0 m³/h ; V2V batterie 1 (80 %), kv effectif : 7.95 m³/h ; V2V batterie 2 (50 %), débit : 4.36 m³/h ; Valeurs = 66.3 ; 1.85 ; 14.4 ; 14.4 ; 10.0 ; 10.0 ; 7.95 ; 4.36 ; Source = Pompe, Vanne générique (Kv), Vanne générique (Kv), Vanne TA, Vanne générique (Kv)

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
