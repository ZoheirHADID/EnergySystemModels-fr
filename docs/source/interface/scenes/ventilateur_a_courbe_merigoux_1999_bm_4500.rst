.. _scene_ventilateur_a_courbe_merigoux_1999_bm_4500:

Ventilateur a courbe (Merigoux 1999 BM 4500)
============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_ventilateur_a_courbe_merigoux_1999_bm_4500.svg
   :alt: Scène Ventilateur a courbe (Merigoux 1999 BM 4500)
   :align: center
   :width: 507px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** air 40 °C, 2,78 m3/s, 800 Pa, rendement 0,73, 2 450 tr/min

**Nœuds employés** (4 nœuds, 2 liaisons) : Source, Ventilateur (courbe), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Ventilateur a courbe (Merigoux 1999 BM 4500)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance à l'arbre (kW), lue sur la Fig. 39 : **3,045** (publié : 3,000) ; puissance moteur (kW) : 3,205 (publié : 3,150).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air 40 °C, 2,78 m3/s
     - Source
     - Temp. effective (°C) = 40.000 ; Pression effective (bar) = 1.013
   * - Ventilateur du banc d'essai
     - Ventilateur (courbe)
     - Débit volumique (m³/s) = 2.7800 ; Surpression (Pa) = 799.6 ; Rendement (-) = 0.730
   * - Référence
     - Libelle
     - Texte = Mérigoux, Ventilateurs. Compresseurs, Techniques de l'Ingénieur BM 4 500 (1999), § 3.4 p. 28-29 ; Banc d'essai moteur : 2,78 m3/s, 800 Pa total, rendement 0,73 (point M, Fig. 39), air 40 °C. ; Publié : puissance « 3 kW » lue sur la Fig. 39 ; moteur 3,15 kW (+5 %).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance moteur : 3.21 kW ; Puissance à l'arbre : 3.04 kW ; Valeurs = 3.21 ; 3.04 ; Source = Ventilateur (courbe)

Validation : § 3.4 p. 28-29, Fig. 39
------------------------------------

**Source.** J.-M. Mérigoux, *Ventilateurs. Compresseurs -- Notions fondamentales. Dimensionnement*, Techniques de l'Ingénieur, traité Génie mécanique, BM 4 500, 1999 — § 3.4 p. 28-29, Fig. 39 (clé de registre ``merigoux_1999_bm4500``).

**L'exemple publié.** air 40 °C, 2,78 m3/s, 800 Pa, rendement 0,73, 2 450 tr/min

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
     - **3,045**
     - **+1,50 %**
     - ± 2 %
   * - puissance moteur (kW)
     - 3,150
     - **3,205**
     - **+1,75 %**
     - ± 2 %

**Écart connu du modèle, déclaré.** Contrôle faible : la courbe du nœud est construite pour passer par le point M publié ; seule la puissance (lue « 3 kW » sur la figure) est confrontée, +1,6 %. Le moteur ajoute 5 % de la valeur LUE dans le livre, du calculé ici.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
