.. _scene_purgeur_vapeur_defaillant_ouvert_taplin_2014_tab_14_1:

Purgeur vapeur defaillant ouvert (Taplin 2014 tab. 14.1)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_purgeur_vapeur_defaillant_ouvert_taplin_2014_tab_14_1.svg
   :alt: Scène Purgeur vapeur defaillant ouvert (Taplin 2014 tab. 14.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** vapeur 100 psi, purgeur ouvert, orifices 1/8, 1/4 et 1/2 in, 5 $/1000 lb, 8 760 h

**Nœuds employés** (27 nœuds, 24 liaisons) : Capteur ×12, Source ×6, Purgeur de vapeur ×6, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Purgeur vapeur defaillant ouvert (Taplin 2014 tab. 14.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** coût annuel, estimation haute, 1/8 in : **3 162** (publié : 3 175) ; coût annuel, estimation basse, 1/8 in : 2 291 (publié : 2 300) ; coût annuel, estimation basse, 1/4 in : 9 164 (publié : 9 250). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de 0,93 % (coût annuel, estimation basse, 1/4 in).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Purgeur ouvert 1/8 in, estimation haute
     - Capteur
     - 169.9 °C ; 7.91 bar
   * - Sortie : Purgeur ouvert 1/8 in, estimation haute
     - Capteur
     - 145.6 °C ; 1.01 bar
   * - Sortie : Purgeur ouvert 1/8 in, estimation basse
     - Capteur
     - 169.9 °C ; 7.91 bar
   * - Sortie : Purgeur ouvert 1/8 in, estimation basse
     - Capteur
     - 145.6 °C ; 1.01 bar
   * - Sortie : Purgeur ouvert 1/4 in, estimation haute
     - Capteur
     - 169.9 °C ; 7.91 bar
   * - Sortie : Purgeur ouvert 1/4 in, estimation haute
     - Capteur
     - 145.6 °C ; 1.01 bar
   * - Sortie : Purgeur ouvert 1/4 in, estimation basse
     - Capteur
     - 169.9 °C ; 7.91 bar
   * - Sortie : Purgeur ouvert 1/4 in, estimation basse
     - Capteur
     - 145.6 °C ; 1.01 bar
   * - Sortie : Purgeur ouvert 1/2 in, estimation haute
     - Capteur
     - 169.9 °C ; 7.91 bar
   * - Sortie : Purgeur ouvert 1/2 in, estimation haute
     - Capteur
     - 145.6 °C ; 1.01 bar
   * - Sortie : Purgeur ouvert 1/2 in, estimation basse
     - Capteur
     - 169.9 °C ; 7.91 bar
   * - Sortie : Purgeur ouvert 1/2 in, estimation basse
     - Capteur
     - 145.6 °C ; 1.01 bar

Validation : ch. 14, Tableau 14.1 p. 265
----------------------------------------

**Source.** H. R. Taplin, *Boiler Plant and Distribution System Optimization Manual*, 3e, 2014 — ch. 14, Tableau 14.1 p. 265 (clé de registre ``taplin_2014``).

**L'exemple publié.** vapeur 100 psi, purgeur ouvert, orifices 1/8, 1/4 et 1/2 in, 5 $/1000 lb, 8 760 h

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - coût annuel, estimation haute, 1/8 in
     - 3 175
     - **3 162**
     - **−0,41 %**
     - ± 1 %
   * - coût annuel, estimation basse, 1/8 in
     - 2 300
     - **2 291**
     - **−0,39 %**
     - ± 1 %
   * - coût annuel, estimation basse, 1/4 in
     - 9 250
     - **9 164**
     - **−0,93 %**
     - ± 1 %
   * - coût annuel, estimation haute, 1/2 in
     - 51 000
     - **50 587**
     - **−0,81 %**
     - ± 1 %
   * - coût annuel, estimation basse, 1/2 in
     - 37 000
     - **36 658**
     - **−0,92 %**
     - ± 1 %

**Écart connu du modèle, déclaré.** 1/4 in, estimation haute : 16 600 $ publiés, incohérents avec la loi en d2 de ses deux voisines et de sa propre estimation basse (9 250 = 4 x 2 300) ; le modèle rend environ 12 650 $ (-24 %), non confronté. Vapeur à T_sat + 0,01 K (le nœud Source ne fixe pas de titre).

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
