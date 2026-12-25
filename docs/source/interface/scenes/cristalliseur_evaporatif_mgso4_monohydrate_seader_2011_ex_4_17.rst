.. _scene_cristalliseur_evaporatif_mgso4_monohydrate_seader_2011_ex_4_17:

Cristalliseur evaporatif MgSO4, monohydrate (Seader 2011 ex. 4.17)
==================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cristalliseur_evaporatif_mgso4_monohydrate_seader_2011_ex_4_17.svg
   :alt: Scène Cristalliseur evaporatif MgSO4, monohydrate (Seader 2011 ex. 4.17)
   :align: center
   :width: 399px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 5 000 lb de MgSO4 à 20 %, 75 % de l'eau évaporée, solubilité 36 % à 160 °F

**Nœuds employés** (3 nœuds, 1 liaisons) : Cristalliseur évaporatif, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Cristalliseur evaporatif MgSO4, monohydrate (Seader 2011 ex. 4.17)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** eau évaporée (lb) : **3 000** (publié : 3 000) ; cristaux (lb) : 549,1 (publié : 550,0).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Cristalliseur MgSO4.H2O, 160 °F
     - Cristalliseur évaporatif
     - Cristaux (hydrate compris) = 549.0818 ; Eau évaporée = 3000.0000 ; Sel anhydre resté en solution = 522.3305
   * - Référence
     - Libelle
     - Texte = Seader, Henley & Roper 2011, ch. 4 §4.10.1, exemple 4.17 p. 166 ; 5 000 lb de MgSO4 à 20 %, 75 % de l'eau évaporée, monohydrate, M = 120,4 et 18. ; Solubilité 36 % massique à 160 °F = 562,5 g/kg d'eau. Publié : 3 000 lb d'eau, 550 lb de cristaux.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Eau évaporée : 3000 ; Eau de la solution mère : 928.6 ; Cristaux : 549.1 ; Sel anhydre resté en solution : 522.3 ; Valeurs = 3000 ; 928.6 ; 549.1 ; 522.3 ; Source = Cristalliseur évaporatif

Validation : ch. 4 §4.10.1, exemple 4.17 p. 166
-----------------------------------------------

**Source.** J. D. Seader, E. J. Henley, D. K. Roper, *Separation Process Principles - Chemical and Biochemical Operations*, 3e, Wiley, 2011 — ch. 4 §4.10.1, exemple 4.17 p. 166 (clé de registre ``seader_2011``).

**L'exemple publié.** 5 000 lb de MgSO4 à 20 %, 75 % de l'eau évaporée, solubilité 36 % à 160 °F

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - eau évaporée (lb)
     - 3 000
     - **3 000**
     - **+0,00 %**
     - ± 1e-07 %
   * - cristaux (lb)
     - 550,0
     - **549,1**
     - **−0,17 %**
     - ± 1,000

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
