.. _scene_montage_en_injection:

Montage en injection
====================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_montage_en_injection.svg
   :alt: Scène Montage en injection
   :align: center
   :width: 100%

   Export SVG de la scène livrée, par le chemin de l'action « Exporter la scène en
   SVG… » de l'IHM.

**Ce qu'elle montre.** Vanne 3 voies en montage **en injection** : deux pompes, primaire et secondaire.

**Nœuds employés** (17 nœuds, 18 liaisons) : Tuyau droit ×6, Pompe ×2, Té divergent ×2, Capteur ×2, Source, Vanne 3 voies, Té convergent, Vanne TA, Sortie.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Vanne 3 voies > Montage en injection**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** La pompe primaire (3,25 m³/h sous 17,6 m de HMT) injecte 3,4 m³/h dans la boucle secondaire, dont la pompe fait circuler 8,4 m³/h. Montage expliqué dans :doc:`../../004-hydraulic/valve_3_voies`.

**Pourquoi le montage découple primaire et secondaire.** Chaque boucle a sa pompe : la pompe secondaire fait circuler un débit à peu près constant dans les émetteurs, quelle que soit la position de la vanne. La vanne 3 voies ne règle que la part de débit **primaire injectée** ; le reste du secondaire recircule par le bypass. La puissance livrée varie donc par la température de départ, pas par le débit des émetteurs, et les deux pompes ne se « voient » qu'à travers la vanne et le bypass.

**Paramètres à changer.** Dans la *Vanne 3 voies* : l'« Ouverture (%) », la « Caractéristique vanne », le « DN (déduit le Kvs) », et pour juger l'autorité la « ΔP branche variable (bar) » avec le « Débit design autorité » (à saisir : à 0, le calcul prend le débit maximal du nœud, pas le débit réel). Dans les deux *Pompes* : leurs courbes ; dans la *Vanne TA* : son réglage, qui équilibre la branche primaire.

**Pièges.** L'ouverture est une **commande** : la vanne ne se règle pas seule sur une température (la régulation interne a été retirée, voir :doc:`../../004-hydraulic/valve_3_voies`) ; pour une régulation, reliez un régulateur à son signal d'ouverture. Le verdict de dimensionnement affiché (« Dimensionnement ») est **inversé** par rapport à son message : lisez l'autorité et le message. Signaux publiés (``alpha`` en fraction, ``opening`` en %, ``dp_valve_bar`` en bar) : même page.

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
     - Vitesse (m/s) = 0.7183 ; Reynolds (-) = 69613 ; Perte de charge (Pa) = 1492.47
   * - Injection
     - Tuyau droit
     - Vitesse (m/s) = 0.7482 ; Reynolds (-) = 72511 ; Perte de charge (Pa) = 806.16
   * - Pompe secondaire
     - Pompe
     - P refoulement (bar) = 2.8934 ; Puissance à l'arbre (kW) = 0.501 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Émetteurs
     - Tuyau droit
     - Vitesse (m/s) = 1.8457 ; Reynolds (-) = 178882 ; Perte de charge (Pa) = 54720.79
   * - Équilibrage émetteurs
     - Vanne TA
     - Perte de charge (Pa) = 83095.27 ; Pression sortie (bar) = 1.5153 ; Kv (-) = 9.160
   * - Retour secondaire
     - Té divergent
     - Débit sortie straight (kg/s) = 0.9193
   * - Découplage
     - Tuyau droit
     - Vitesse (m/s) = 1.0976 ; Reynolds (-) = 106370 ; Perte de charge (Pa) = 669.30
   * - Retour vers primaire
     - Té divergent
     - Débit sortie straight (kg/s) = 0.8826
   * - Bypass vanne
     - Tuyau droit
     - Vitesse (m/s) = 0.0299 ; Reynolds (-) = 2898 ; Perte de charge (Pa) = 1.20
   * - Retour primaire
     - Tuyau droit
     - Vitesse (m/s) = 0.7183 ; Reynolds (-) = 69613 ; Perte de charge (Pa) = 1492.47
   * - Q injecté
     - Capteur
     - 3.4 m³/h
   * - Q secondaire
     - Capteur
     - 8.4 m³/h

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
