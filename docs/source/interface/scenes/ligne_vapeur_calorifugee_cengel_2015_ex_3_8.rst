.. _scene_ligne_vapeur_calorifugee_cengel_2015_ex_3_8:

Ligne vapeur calorifugee (Cengel 2015 ex. 3-8)
==============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_ligne_vapeur_calorifugee_cengel_2015_ex_3_8.svg
   :alt: Scène Ligne vapeur calorifugee (Cengel 2015 ex. 3-8)
   :align: center
   :width: 503px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** vapeur 320 °C, fonte 5 / 5,5 cm, laine de verre 3 cm, h1 60, h2 18, ambiance 5 °C

**Nœuds employés** (4 nœuds, 2 liaisons) : Source, Ligne vapeur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Ligne vapeur calorifugee (Cengel 2015 ex. 3-8)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** déperdition linéique (W/m), publiée à l'unité : **120,8** (publié : 121,0).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Vapeur 320 °C
     - Source
     - Temp. effective (°C) = 320.000 ; Pression effective (bar) = 10.000
   * - Fonte 5 / 5,5 cm, laine de verre 3 cm, 1 m
     - Ligne vapeur
     - Déperdition (kW) = 0.121 ; Déperdition linéique (W/m) = 120.8 ; Condensat (kg/h) = 0.00
   * - Référence
     - Libelle
     - Texte = Çengel & Ghajar, Heat and Mass Transfer 5e éd. SI (2015), Example 3-8 p. 166-167 ; Fonte k 80, laine de verre k 0,05, h1 = 60, h2 combiné = 18 W/m2K, ambiance 5 °C. ; Publié : 121 W par mètre (R total 2,61 K/W).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Déperdition : 0.121 kW ; Déperdition linéique : 120.8 W/m ; Valeurs = 0.121 ; 120.8 ; Source = Ligne vapeur

Validation : Example 3-8 p. 166-167
-----------------------------------

**Source.** Y. A. Cengel, A. J. Ghajar, *Heat and Mass Transfer: Fundamentals and Applications*, 5e (SI), 2015 — Example 3-8 p. 166-167 (clé de registre ``cengel_2015``).

**L'exemple publié.** vapeur 320 °C, fonte 5 / 5,5 cm, laine de verre 3 cm, h1 60, h2 18, ambiance 5 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - déperdition linéique (W/m), publiée à l'unité
     - 121,0
     - **120,8**
     - **−0,17 %**
     - ± 0,5000

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
