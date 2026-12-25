.. _scene_decanteur_acetate_d_ethyle_aspen_plus_haydary_2019_ch_8:

Decanteur acetate d'ethyle (Aspen Plus, Haydary 2019 ch. 8)
===========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_decanteur_acetate_d_ethyle_aspen_plus_haydary_2019_ch_8.svg
   :alt: Scène Decanteur acetate d'ethyle (Aspen Plus, Haydary 2019 ch. 8)
   :align: center
   :width: 392px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** D1 + H2O + S3 du procédé d'acétate d'éthyle, décanteur à 25 °C et 1 bar

**Nœuds employés** (3 nœuds, 1 liaisons) : Flash triphasique (NRTL), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Decanteur acetate d'ethyle (Aspen Plus, Haydary 2019 ch. 8)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** ORG (kg/h) : **20 520** (publié : 20 533) ; AQUA (kg/h) : 4 242 (publié : 4 230) ; acétate dans ORG (kmol/h) : 201,0 (publié : 201,0). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 0,96 % (éthanol dans AQUA (kmol/h)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Décanteur DEC (25 °C, 1 bar)
     - Flash triphasique (NRTL)
     - Phases présentes = 2 ; Vapeur (kg/h) = 0.000 ; 1re phase liquide (kg/h) = 20519.514
   * - Référence
     - Libelle
     - Texte = Haydary, Chemical Process Design and Simulation, Wiley/AIChE 2019, ch. 8 p. 190-192 : ; D1 + H2O + S3 (éthanol 57,70, eau 216,97, acétate 206,51 kmol/h), décanteur 25 °C, 1 bar, ; NRTL Aspen Fig. 2.27 p. 34. Publié (Table 8.7) : ORG 20 533 kg/h, AQUA 4 229,62 kg/h.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - 1re phase liquide : 20520 kg/h ; 2e phase liquide : 4242 kg/h ; Phases présentes : 2.00 ; Valeurs = 20520 ; 4242 ; 2.00 ; Source = Flash triphasique (NRTL)

Validation : ch. 8 Table 8.7 p. 192 ; NRTL Fig. 2.27 p. 34 ; MW Table 8.1 p. 183
--------------------------------------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — ch. 8 Table 8.7 p. 192 ; NRTL Fig. 2.27 p. 34 ; MW Table 8.1 p. 183 (clé de registre ``haydary_2019``).

**L'exemple publié.** D1 + H2O + S3 du procédé d'acétate d'éthyle, décanteur à 25 °C et 1 bar

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - ORG (kg/h)
     - 20 533
     - **20 520**
     - **−0,07 %**
     - ± 0,1 %
   * - AQUA (kg/h)
     - 4 230
     - **4 242**
     - **+0,30 %**
     - ± 0,4 %
   * - acétate dans ORG (kmol/h)
     - 201,0
     - **201,0**
     - **−0,03 %**
     - ± 0,2500
   * - éthanol dans AQUA (kmol/h)
     - 17,56
     - **17,73**
     - **+0,96 %**
     - ± 0,2500

**Écart connu du modèle, déclaré.** Débits par constituant à ≤ 0,18 kmol/h (éthanol ORG −0,45 %, AQUA +1 %), totaux −0,07 % et +0,30 % : arrondi des courants d'alimentation et recycles non convergés exactement dans le livre. Mêmes paramètres NRTL ; HOC sans objet (pas de vapeur). test_haydary_ch7_9_decanteur_acetate_ethyle.py.

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
