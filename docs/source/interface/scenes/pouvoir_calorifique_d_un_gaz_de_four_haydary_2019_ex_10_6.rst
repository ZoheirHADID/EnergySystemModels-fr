.. _scene_pouvoir_calorifique_d_un_gaz_de_four_haydary_2019_ex_10_6:

Pouvoir calorifique d'un gaz de four (Haydary 2019 ex. 10.6)
============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pouvoir_calorifique_d_un_gaz_de_four_haydary_2019_ex_10_6.svg
   :alt: Scène Pouvoir calorifique d'un gaz de four (Haydary 2019 ex. 10.6)
   :align: center
   :width: 365px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** PCI molaire d'un gaz naturel 90/5/3/2 (CH4/C2H6/CO2/N2)

**Nœuds employés** (3 nœuds, 1 liaisons) : Pouvoir calorifique du gaz naturel, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Pouvoir calorifique d'un gaz de four (Haydary 2019 ex. 10.6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** PCI molaire (kcal/kmol) : **189 577** (publié : 188 000).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Gaz naturel du four de pyrolyse
     - Pouvoir calorifique du gaz naturel
     - PCS (MJ/m³(n)) = 39.4399 ; PCS (kWh/m³(n)) = 10.9555 ; PCI (kWh/m³(n)) = 9.8634
   * - Référence
     - Libelle
     - Texte = Haydary, Chemical Process Design and Simulation (2019), ch. 10, Example 10.6 p. 234-236 ; Gaz naturel 90 % CH4, 5 % C2H6, 3 % CO2, 2 % N2 (HYSYS). ; Publié : chaleur de combustion -1,88E5 kcal/kmol (somme de valeurs arrondies).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Indice de Wobbe réel (MJ/m³(n)) : 50.2 ; PCS massique : 49.5 MJ/kg ; PCS (MJ/m³(n)) : 39.4 ; PCS (kWh/m³(n)) : 11.0 ; PCI (kWh/m³(n)) : 9.86 ; Facteur de compressibilité Z : 0.997 ; Densité relative réelle : 0.617 ; Valeurs = 50.2 ; 49.5 ; 39.4 ; 11.0 ; 9.86 ; 0.997 ; 0.617 ; Source = Pouvoir calorifique du gaz naturel

Validation : ch. 10, Example 10.6 p. 235
----------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — ch. 10, Example 10.6 p. 235 (clé de registre ``haydary_2019``).

**L'exemple publié.** PCI molaire d'un gaz naturel 90/5/3/2 (CH4/C2H6/CO2/N2)

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - PCI molaire (kcal/kmol)
     - 188 000
     - **189 577**
     - **+0,84 %**
     - ± 1 %

**Écart connu du modèle, déclaré.** +0,84 % (constantes ATG 1983 du nœud, 1,8958e5 kcal/kmol) : HYSYS somme 0,9 x 1,9e5 + 0,05 x 3,4e5, valeurs arrondies. La masse publiée (1 420 kg/h pour 82,5 kmol/h) est incohérente avec la composition (1 470 kg/h).

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
