.. _scene_vanne_grande_ouverte:

Vanne grande ouverte
====================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_vanne_grande_ouverte.svg
   :alt: Scène Vanne grande ouverte
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le montage en mélange, vanne grande ouverte et bypass fermé.

**Nœuds employés** (15 nœuds, 17 liaisons) : Tuyau droit ×5, Capteur ×3, Source, Vanne 3 voies, Pompe, Vanne TA, Té divergent, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 3 - Hydraulique > Vanne 3 voies > Vanne grande ouverte**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Voie directe grande ouverte, bypass fermé : 0,0 m³/h dans le bypass, et le secondaire (7,3 m³/h) prend tout le primaire (7,3 m³/h). C'est le cas limite du montage en mélange.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Aller primaire
     - Tuyau droit
     - Vitesse (m/s) = 1.6068 ; Reynolds (-) = 155715 ; Perte de charge (Pa) = 3485.92
   * - Pompe secondaire
     - Pompe
     - P refoulement (bar) = 4.0871 ; Puissance à l'arbre (kW) = 0.471 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Émetteurs (aller)
     - Tuyau droit
     - Vitesse (m/s) = 1.6068 ; Reynolds (-) = 155715 ; Perte de charge (Pa) = 41831.03
   * - Équilibrage émetteurs
     - Vanne TA
     - Perte de charge (Pa) = 31562.16 ; Pression sortie (bar) = 3.3532 ; Kv (-) = 12.800
   * - Émetteurs (retour)
     - Tuyau droit
     - Vitesse (m/s) = 1.6068 ; Reynolds (-) = 155715 ; Perte de charge (Pa) = 41831.03
   * - Té de retour
     - Té divergent
     - Débit sortie straight (kg/s) = 1.9744
   * - Bypass de mélange
     - Tuyau droit
     - Vitesse (m/s) = 0.0000 ; Reynolds (-) = 0 ; Perte de charge (Pa) = 0.00
   * - Retour primaire
     - Tuyau droit
     - Vitesse (m/s) = 1.6068 ; Reynolds (-) = 155715 ; Perte de charge (Pa) = 3485.92
   * - Q primaire (voie directe)
     - Capteur
     - 7.3 m³/h
   * - Q bypass
     - Capteur
     - 0.0 m³/h
   * - Q secondaire
     - Capteur
     - 7.3 m³/h
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Pompe secondaire, rendement : 63.8 % ; Pompe secondaire, puissance à l'arbre : 0.471 kW ; Pompe secondaire, débit de fonctionnement : 7.27 m³/h ; Équilibrage émetteurs, débit volumique : 7.27 m³/h ; Té de retour, débit sortie directe : 1.97 kg/s ; Valeurs = 63.8 ; 0.471 ; 7.27 ; 7.27 ; 1.97 ; Source = Pompe, Vanne TA, Té divergent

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
