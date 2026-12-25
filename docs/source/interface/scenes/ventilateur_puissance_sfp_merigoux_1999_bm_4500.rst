.. _scene_ventilateur_puissance_sfp_merigoux_1999_bm_4500:

Ventilateur puissance SFP (Merigoux 1999 BM 4500)
=================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_ventilateur_puissance_sfp_merigoux_1999_bm_4500.svg
   :alt: Scène Ventilateur puissance SFP (Merigoux 1999 BM 4500)
   :align: center
   :width: 385px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 2,78 m3/s, 800 Pa total, rendement 0,73, transmission + 5 %

**Nœuds employés** (3 nœuds, 1 liaisons) : Ventilateur (puissance, SFP), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Ventilateur puissance SFP (Merigoux 1999 BM 4500)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance à l'arbre (kW), lue sur la Fig. 39 : **3,047** (publié : 3,000) ; puissance avec transmission (kW) : 3,199 (publié : 3,150).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Ventilateur du banc d'essai (puissance)
     - Ventilateur (puissance, SFP)
     - Puissance à l'arbre (kW) = 3.047 ; Puissance électrique (kW) = 3.199 ; SFP (W/(m³/s)) = 1151
   * - Référence
     - Libelle
     - Texte = Mérigoux, Ventilateurs. Compresseurs, Techniques de l'Ingénieur BM 4 500 (1999), § 3.4 p. 28-29 ; Point M (Fig. 39) : 2,78 m3/s, 800 Pa total (320 + 480 Pa), rendement 0,73. ; Publié : « 3 kW » lus sur la figure, + 5 % de transmission -> 3,15 kW (η_t = 1/1,05).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance électrique : 3.20 kW ; Puissance à l'arbre : 3.05 kW ; Énergie : 28022 kWh/an ; SFP (W/(m³/s)) : 1151 ; Valeurs = 3.20 ; 3.05 ; 28022 ; 1151 ; Source = Ventilateur (puissance, SFP)

Validation : § 3.4 p. 28-29, Fig. 39
------------------------------------

**Source.** J.-M. Mérigoux, *Ventilateurs. Compresseurs -- Notions fondamentales. Dimensionnement*, Techniques de l'Ingénieur, traité Génie mécanique, BM 4 500, 1999 — § 3.4 p. 28-29, Fig. 39 (clé de registre ``merigoux_1999_bm4500``).

**L'exemple publié.** 2,78 m3/s, 800 Pa total, rendement 0,73, transmission + 5 %

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance à l'arbre (kW), lue sur la Fig. 39
     - 3,000
     - **3,047**
     - **+1,57 %**
     - ± 2 %
   * - puissance avec transmission (kW)
     - 3,150
     - **3,199**
     - **+1,56 %**
     - ± 2 %

**Écart connu du modèle, déclaré.** P = Qv ΔP / η = 3,047 kW pour « 3 kW » lus sur la figure (+1,6 %) ; transmission : le livre ajoute 5 % à la valeur lue, 3,199 kW calculés (+1,6 %).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
