.. _scene_filtre_de_cristaux_cuso4_split_fractions_aspen_plus_haydary_2019_ex_7_3:

Filtre de cristaux CuSO4, split fractions (Aspen Plus, Haydary 2019 ex. 7.3)
============================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_filtre_de_cristaux_cuso4_split_fractions_aspen_plus_haydary_2019_ex_7_3.svg
   :alt: Scène Filtre de cristaux CuSO4, split fractions (Aspen Plus, Haydary 2019 ex. 7.3)
   :align: center
   :width: 388px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** filtre : 98 % des cristaux et 0,1 % du liquide vers CRYSTAL

**Nœuds employés** (3 nœuds, 1 liaisons) : Séparateur de constituants (split fractions), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Filtre de cristaux CuSO4, split fractions (Aspen Plus, Haydary 2019 ex. 7.3)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** CRYSTAL (kg/h) : **404,5** (publié : 404,5) ; WATER (kg/h) : 345,5 (publié : 345,5).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Filtre, 98 % des cristaux vers CRYSTAL
     - Séparateur de constituants (split fractions)
     - Produit 1, espèce:débit = H2O:0.30118; CuSO4.5H2O:404.124; Cu2+:0.0144899; SO4--:0.0219053 ; Débit total produit 1 = 404.461 ; Produit 2, espèce:débit = H2O:300.879; CuSO4.5H2O:8.24742; Cu2+:14.4754; SO4--:21.8834
   * - Référence
     - Libelle
     - Texte = Haydary 2019, ch. 7, Example 7.3 p. 162-163, Table 7.5 (Aspen Plus) ; Alimentation (kg/h) : produit du cristalliseur, Table 7.4 p. 162. ; Publié : CRYSTAL 404,46 kg/h, WATER 345,48 kg/h.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit total produit 1 : 404.5 ; Débit total produit 2 : 345.5 ; Valeurs = 404.5 ; 345.5 ; Source = Séparateur de constituants (split fractions)

Validation : ch. 7, Example 7.3 p. 162-163, Table 7.5
-----------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — ch. 7, Example 7.3 p. 162-163, Table 7.5 (clé de registre ``haydary_2019``).

**L'exemple publié.** filtre : 98 % des cristaux et 0,1 % du liquide vers CRYSTAL

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - CRYSTAL (kg/h)
     - 404,5
     - **404,5**
     - **+0,00 %**
     - ± 0,0100
   * - WATER (kg/h)
     - 345,5
     - **345,5**
     - **+0,00 %**
     - ± 0,0200

**Écart connu du modèle, déclaré.** aucun au-delà de l'arrondi d'affichage (WATER 345,49 : somme de valeurs publiées arrondies).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
