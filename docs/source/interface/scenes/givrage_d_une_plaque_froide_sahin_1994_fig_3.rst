.. _scene_givrage_d_une_plaque_froide_sahin_1994_fig_3:

Givrage d'une plaque froide (Sahin 1994 fig. 3)
===============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_givrage_d_une_plaque_froide_sahin_1994_fig_3.svg
   :alt: Scène Givrage d'une plaque froide (Sahin 1994 fig. 3)
   :align: center
   :width: 406px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** plaque 248 K, air 286 K, w = 0,0069, Re = 3 700, 100 min

**Nœuds employés** (3 nœuds, 1 liaisons) : Givrage d'une plaque froide, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Givrage d'une plaque froide (Sahin 1994 fig. 3)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** hauteur de givre à 100 min (mm, lue sur la figure) : **4,690** (publié : 4,310).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Plaque à 248 K, 100 min (fig. 3)
     - Givrage d'une plaque froide
     - Épaisseur de givre (mm) = 4.690 ; Masse volumique du givre (kg/m³) = 93.9 ; Givre déposé (g) = 16.834
   * - Référence
     - Libelle
     - Texte = Sahin, Experimental Heat Transfer 7 (1994) 101-119, Fig. 3 p. 109 ; Air 286 K, w = 0,0069 kg/kg, Re = 3 700 (2,11 m/s), plaque 152 x 253 mm à 248 K. ; Lu sur la figure : 4,31 mm à 100 min (3,41 à 60 min), ± 0,1 mm. ; Calculé : 4,69 mm (+9 %) ; l'écart croît avec T paroi (+58 % à 264 K), documenté.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Masse volumique du givre : 93.9 kg/m³ ; Givre déposé : 16.8 g ; Coefficient d'échange air : 14.6 W/m²/K ; Épaisseur de givre : 4.69 mm ; Valeurs = 93.9 ; 16.8 ; 14.6 ; 4.69 ; Source = Givrage d'une plaque froide

Validation : Fig. 3 p. 109
--------------------------

**Source.** A. Z. Sahin, *An experimental study on the initiation and growth of frost formation on a horizontal plate*, Experimental Heat Transfer 7(2), p. 101-119 (doi 10.1080/08916159408946475), 1994 — Fig. 3 p. 109 (clé de registre ``sahin_1994``).

**L'exemple publié.** plaque 248 K, air 286 K, w = 0,0069, Re = 3 700, 100 min

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - hauteur de givre à 100 min (mm, lue sur la figure)
     - 4,310
     - **4,690**
     - **+8,82 %**
     - ± 10 %

**Écart connu du modèle, déclaré.** +9 % à 100 min (+1,5 % à 60 min) ; surestimation croissante avec T paroi, documentée.

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
