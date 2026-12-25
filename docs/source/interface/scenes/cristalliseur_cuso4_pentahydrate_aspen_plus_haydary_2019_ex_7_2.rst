.. _scene_cristalliseur_cuso4_pentahydrate_aspen_plus_haydary_2019_ex_7_2:

Cristalliseur CuSO4 pentahydrate (Aspen Plus, Haydary 2019 ex. 7.2)
===================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cristalliseur_cuso4_pentahydrate_aspen_plus_haydary_2019_ex_7_2.svg
   :alt: Scène Cristalliseur CuSO4 pentahydrate (Aspen Plus, Haydary 2019 ex. 7.2)
   :align: center
   :width: 391px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 5 000 kg/h à 6 % de CuSO4, évaporé à 40 %, refroidi à 20 °C

**Nœuds employés** (3 nœuds, 1 liaisons) : Cristalliseur évaporatif, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Cristalliseur CuSO4 pentahydrate (Aspen Plus, Haydary 2019 ex. 7.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** cristaux (kg/h) : **366,4** (publié : 412,4).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Cristalliseur CuSO4.5H2O, 20 °C
     - Cristalliseur évaporatif
     - Cristaux (hydrate compris) = 366.3898 ; Eau évaporée = 4250.0000 ; Sel anhydre resté en solution = 65.7890
   * - Référence
     - Libelle
     - Texte = Haydary 2019, ch. 7, Example 7.2 p. 160-162, Table 7.3 et 7.4 (Aspen Plus) ; 5 000 kg/h à 6 % de CuSO4, évaporé jusqu'à 40 %, refroidi à 20 °C ; solubilité 207 g/kg d'eau. ; Publié : 412,371 kg/h de cristaux. Écart -11,1 % : base de solubilité d'Aspen non publiée.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Eau évaporée : 4250 ; Cristaux : 366.4 ; Eau de la solution mère : 317.8 ; Sel anhydre resté en solution : 65.8 ; Valeurs = 4250 ; 366.4 ; 317.8 ; 65.8 ; Source = Cristalliseur évaporatif

Validation : ch. 7, Example 7.2 p. 160-162, Tables 7.3-7.4
----------------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — ch. 7, Example 7.2 p. 160-162, Tables 7.3-7.4 (clé de registre ``haydary_2019``).

**L'exemple publié.** 5 000 kg/h à 6 % de CuSO4, évaporé à 40 %, refroidi à 20 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - cristaux (kg/h)
     - 412,4
     - **366,4**
     - **−11,15 %**
     - ± 12 %

**Écart connu du modèle, déclaré.** 366,39 kg/h pour 412,371 (-11,1 %). La solubilité qu'Aspen applique, déduite de sa Table 7.4, vaut 120,9 g/kg d'eau à 20 °C pour 207 dans la Table 7.3 ; la base de sa donnée « concentration » n'est pas publiée. DOCUMENTÉ, NON CORRIGÉ.

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
