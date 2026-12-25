.. _scene_pompes_en_serie_surpression:

Pompes en serie (surpression)
=============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pompes_en_serie_surpression.svg
   :alt: Scène Pompes en serie (surpression)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Deux pompes en série : une pompe de gavage suivie d'une pompe de surpression.

**Nœuds employés** (15 nœuds, 16 liaisons) : Tuyau droit ×4, Capteur ×3, Pompe ×2, Coude courbe ×2, Source, Vanne TA, Sortie, Afficheur multi-signaux.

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
     - Vitesse (m/s) = 1.3873 ; Reynolds (-) = 89876 ; Perte de charge (Pa) = 1590.79
   * - Pompe 1 (gavage)
     - Pompe
     - P refoulement (bar) = 4.8491 ; Puissance à l'arbre (kW) = 1.909 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Liaison
     - Tuyau droit
     - Vitesse (m/s) = 1.3873 ; Reynolds (-) = 89876 ; Perte de charge (Pa) = 954.47
   * - Pompe 2 (surpression)
     - Pompe
     - P refoulement (bar) = 7.7047 ; Puissance à l'arbre (kW) = 1.909 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Réseau DN50 - 150 m
     - Tuyau droit
     - Vitesse (m/s) = 2.3445 ; Reynolds (-) = 116838 ; Perte de charge (Pa) = 178946.96
   * - Coude
     - Coude courbe
     - Perte de charge (Pa) = 710.24 ; Pression sortie (bar) = 5.9081
   * - Coude
     - Coude courbe
     - Perte de charge (Pa) = 710.24 ; Pression sortie (bar) = 5.9010
   * - Vanne d'équilibrage
     - Vanne TA
     - Perte de charge (Pa) = 211151.58 ; Pression sortie (bar) = 3.7895 ; Kv (-) = 11.400
   * - Retour DN50 - 150 m
     - Tuyau droit
     - Vitesse (m/s) = 2.3445 ; Reynolds (-) = 116838 ; Perte de charge (Pa) = 178946.96
   * - Q réseau
     - Capteur
     - 16.6 m³/h
   * - Sortie : Pompe 1 (gavage)
     - Capteur
     - 20.0 °C
   * - Sortie : Pompe 2 (surpression)
     - Capteur
     - 20.1 °C
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Pompe 1 (gavage), rendement : 69.1 % ; Pompe 1 (gavage), puissance à l'arbre : 1.91 kW ; Pompe 1 (gavage), débit de fonctionnement : 16.6 m³/h ; Vanne d'équilibrage, débit volumique : 16.6 m³/h ; Réseau DN50 - 150 m, reynolds : 116838 ; Valeurs = 69.1 ; 1.91 ; 16.6 ; 16.6 ; 116838 ; Source = Pompe, Vanne TA, Tuyau droit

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
