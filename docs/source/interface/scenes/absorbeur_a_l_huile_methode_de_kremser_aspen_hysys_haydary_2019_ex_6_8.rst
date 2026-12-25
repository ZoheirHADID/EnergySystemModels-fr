.. _scene_absorbeur_a_l_huile_methode_de_kremser_aspen_hysys_haydary_2019_ex_6_8:

Absorbeur a l'huile, methode de Kremser (Aspen HYSYS, Haydary 2019 ex. 6.8)
===========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_absorbeur_a_l_huile_methode_de_kremser_aspen_hysys_haydary_2019_ex_6_8.svg
   :alt: Scène Absorbeur a l'huile, methode de Kremser (Aspen HYSYS, Haydary 2019 ex. 6.8)
   :align: center
   :width: 353px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** gaz léger 1 970 kmol/h lavé par 3 000 kmol/h de n-dodécane, 32 °C, 30 plateaux à efficacité 0,2, 510/495 kPa, Peng-Robinson

**Nœuds employés** (3 nœuds, 1 liaisons) : Absorbeur / stripper de Kremser, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Absorbeur a l'huile, methode de Kremser (Aspen HYSYS, Haydary 2019 ex. 6.8)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** débit de gaz épuré G-out (kmol/h) : **1 721** (publié : 1 738) ; y CH4 du gaz épuré : 0,9090 (publié : 0,9035) ; y C2H6 du gaz épuré : 0,0748 (publié : 0,0767). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 16 % (y C3H8 du gaz épuré).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Absorbeur à l'huile, 6 étages (Kremser)
     - Absorbeur / stripper de Kremser
     - Vapeur sortante V1 (même unité) = 1721.44 ; Composition de V1 (fraction molaire) = methane 0.909, ethane 0.0748, propane 0.01593, isobutane 0.0001373, butane 4.764e-05, isopentane 7.539e-08, pentane 3.163e-08, dodecane 0.0001199 ; Liquide sortant LN (même unité) = 3248.56
   * - Référence
     - Libelle
     - Texte = Haydary, Chemical Process Design and Simulation (Aspen Plus / Aspen HYSYS), Wiley 2019, ; Example 6.8 p. 145-148, Tables 6.7-6.8 : 1 970 kmol/h de gaz léger, 3 000 kmol/h de n-dodécane, 32 °C, ; 30 plateaux à efficacité 0,2 (= 6 étages), 510/495 kPa, PR. Publié : G-out 1 738,41 kmol/h, CH4 0,9035. ; Ici (Kremser, K par flash PR des entrées à 32 °C / 502,5 kPa) : 1 721,4 (-1,0 %), CH4 0,9090 ; C3 -16 %.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Liquide sortant LN : 3249 ; Vapeur sortante V1 : 1721 ; Valeurs = 3249 ; 1721 ; Source = Absorbeur / stripper de Kremser

Validation : Example 6.8 p. 145-148, Tables 6.7 et 6.8
------------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — Example 6.8 p. 145-148, Tables 6.7 et 6.8 (clé de registre ``haydary_2019``).

**L'exemple publié.** gaz léger 1 970 kmol/h lavé par 3 000 kmol/h de n-dodécane, 32 °C, 30 plateaux à efficacité 0,2, 510/495 kPa, Peng-Robinson

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - débit de gaz épuré G-out (kmol/h)
     - 1 738
     - **1 721**
     - **−0,98 %**
     - ± 1,5 %
   * - y CH4 du gaz épuré
     - 0,9035
     - **0,9090**
     - **+0,60 %**
     - ± 1 %
   * - y C2H6 du gaz épuré
     - 0,0767
     - **0,0748**
     - **−2,47 %**
     - ± 3 %
   * - y C3H8 du gaz épuré
     - 0,0190
     - **0,0159**
     - **−16,17 %**
     - ± 20 %

**Écart connu du modèle, déclaré.** Méthode de groupe de Kremser (Seader 2011 §5.4.1), isotherme, K constantes (flash PR des entrées) ; HYSYS calcule étage par étage (pied à 34,83 °C) : G-out -1,0 %, CH4 +0,6 %, C2 -2,5 %, C3 -16 % ; efficacité 0,2 = 6 étages théoriques par hypothèse. DOCUMENTÉ, NON CORRIGÉ.

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
