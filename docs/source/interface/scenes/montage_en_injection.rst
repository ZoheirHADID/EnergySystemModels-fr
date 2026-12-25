.. _scene_montage_en_injection:

Montage en injection
====================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_montage_en_injection.svg
   :alt: Scène Montage en injection
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Vanne 3 voies en montage **en injection** : deux pompes, primaire et secondaire.

**Nœuds employés** (19 nœuds, 23 liaisons) : Tuyau droit ×6, Capteur ×3, Pompe ×2, Té divergent ×2, Source, Vanne 3 voies, Té convergent, Vanne TA, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Vanne 3 voies > Montage en injection**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La pompe primaire (3,25 m³/h sous 17,6 m de HMT) injecte 3,4 m³/h dans la boucle secondaire, dont la pompe fait circuler 8,4 m³/h. Montage expliqué dans :doc:`../../004-hydraulic/valve_3_voies`.

**Pourquoi le montage découple primaire et secondaire.** Chaque boucle a sa pompe : la pompe secondaire fait circuler un débit à peu près constant dans les émetteurs, quelle que soit la position de la vanne. La vanne 3 voies ne règle que la part de débit **primaire injectée** ; le reste du secondaire recircule par le bypass. La puissance livrée varie donc par la température de départ, pas par le débit des émetteurs, et les deux pompes ne se « voient » qu'à travers la vanne et le bypass.

**Paramètres à changer.** Dans la *Vanne 3 voies* : l'« Ouverture (%) », la « Caractéristique vanne », le « DN (déduit le Kvs) », et pour juger l'autorité la « ΔP branche variable (bar) » avec le « Débit design autorité » (à saisir : à 0, le calcul prend le débit maximal du nœud, pas le débit réel). Dans les deux *Pompes* : leurs courbes ; dans la *Vanne TA* : son réglage, qui équilibre la branche primaire.

**Pièges.** L'ouverture est une **commande** : la vanne ne se règle pas seule sur une température (la régulation interne a été retirée, voir :doc:`../../004-hydraulic/valve_3_voies`) ; pour une régulation, reliez un régulateur à son signal d'ouverture. Le verdict de dimensionnement affiché (« Dimensionnement ») qualifie la **vanne** : autorité trop faible = vanne surdimensionnée. Signaux publiés (``alpha`` en fraction, ``opening`` en %, ``dp_valve_bar`` en bar) : même page.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe primaire
     - Pompe
     - P refoulement (bar) = 3.1898 ; Puissance à l'arbre (kW) = 0.317 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Aller primaire
     - Tuyau droit
     - Vitesse (m/s) = 0.7184 ; Reynolds (-) = 69620 ; Perte de charge (Pa) = 1492.74
   * - Injection
     - Tuyau droit
     - Vitesse (m/s) = 0.7486 ; Reynolds (-) = 72551 ; Perte de charge (Pa) = 807.01
   * - Pompe secondaire
     - Pompe
     - P refoulement (bar) = 2.8897 ; Puissance à l'arbre (kW) = 0.502 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Émetteurs
     - Tuyau droit
     - Vitesse (m/s) = 1.8553 ; Reynolds (-) = 179812 ; Perte de charge (Pa) = 55274.49
   * - Équilibrage émetteurs
     - Vanne TA
     - Perte de charge (Pa) = 82170.55 ; Pression sortie (bar) = 1.5153 ; Kv (-) = 9.160
   * - Retour secondaire
     - Té divergent
     - Débit sortie straight (kg/s) = 0.9198
   * - Découplage
     - Tuyau droit
     - Vitesse (m/s) = 1.1067 ; Reynolds (-) = 107261 ; Perte de charge (Pa) = 680.07
   * - Retour vers primaire
     - Té divergent
     - Débit sortie straight (kg/s) = 0.8827
   * - Bypass vanne
     - Tuyau droit
     - Vitesse (m/s) = 0.0303 ; Reynolds (-) = 2932 ; Perte de charge (Pa) = 1.23
   * - Retour primaire
     - Tuyau droit
     - Vitesse (m/s) = 0.7184 ; Reynolds (-) = 69620 ; Perte de charge (Pa) = 1492.74
   * - Q injecté
     - Capteur
     - 3.4 m³/h
   * - Q secondaire
     - Capteur
     - 8.4 m³/h
   * - Sortie : Pompe primaire
     - Capteur
     - 70.1 °C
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
