.. _scene_pouvoir_calorifique_du_gaz_naturel_dewerdt_1984_ti_a_1755:

Pouvoir calorifique du gaz naturel (Dewerdt 1984 TI A 1755)
===========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pouvoir_calorifique_du_gaz_naturel_dewerdt_1984_ti_a_1755.svg
   :alt: Scène Pouvoir calorifique du gaz naturel (Dewerdt 1984 TI A 1755)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** gaz à 6 constituants (exemple) et gaz de Lacq, 0 °C et 1,01325 bar

**Nœuds employés** (5 nœuds, 2 liaisons) : Pouvoir calorifique du gaz naturel ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Pouvoir calorifique du gaz naturel (Dewerdt 1984 TI A 1755)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** PCS (MJ/m3(n)) de l'exemple : **46,91** (publié : 46,92) ; facteur de compressibilité de l'exemple : 0,9961 (publié : 0,9961) ; PCS (kWh/m3(n)) du gaz de Lacq : 11,22 (publié : 11,22).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Gaz de l'exemple résolu p. 6
     - Pouvoir calorifique du gaz naturel
     - PCS (MJ/m³(n)) = 46.9146 ; PCS (kWh/m³(n)) = 13.0318 ; PCI (kWh/m³(n)) = 11.7956
   * - Gaz de Lacq (tableau 1)
     - Pouvoir calorifique du gaz naturel
     - PCS (MJ/m³(n)) = 40.4070 ; PCS (kWh/m³(n)) = 11.2242 ; PCI (kWh/m³(n)) = 10.0964
   * - Référence
     - Libelle
     - Texte = Dewerdt, Combustibles gazeux - Gaz naturel, Techniques de l'Ingénieur A 1 755 (1984) ; Constantes ATG 1983 à 0 °C, 1,01325 bar (tableau 2 p. 3), méthode de sommation. ; Publié : exemple p. 6, PCS 46,9157 MJ/m3 et Z 0,99608 ; Lacq (tableau 1) 11,225 kWh/m3.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Indice de Wobbe réel (MJ/m³(n)) : 55.5 ; PCS massique : 50.8 MJ/kg ; PCS (MJ/m³(n)) : 46.9 ; PCS (kWh/m³(n)) : 13.0 ; PCI (kWh/m³(n)) : 11.8 ; Facteur de compressibilité Z : 0.996 ; Valeurs = 55.5 ; 50.8 ; 46.9 ; 13.0 ; 11.8 ; 0.996 ; Source = Pouvoir calorifique du gaz naturel
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - PCS massique : 55.2 MJ/kg ; Indice de Wobbe réel (MJ/m³(n)) : 53.7 ; PCS (MJ/m³(n)) : 40.4 ; PCS (kWh/m³(n)) : 11.2 ; PCI (kWh/m³(n)) : 10.1 ; Facteur de compressibilité Z : 0.998 ; Valeurs = 55.2 ; 53.7 ; 40.4 ; 11.2 ; 10.1 ; 0.998 ; Source = Pouvoir calorifique du gaz naturel

Validation : tableau 2 p. 3, exemple p. 6, tableau 1 p. 3
---------------------------------------------------------

**Source.** F. Dewerdt, *Combustibles gazeux -- Gaz naturel*, Techniques de l'Ingénieur, traité Génie énergétique, A 1 755, 1984 — tableau 2 p. 3, exemple p. 6, tableau 1 p. 3 (clé de registre ``dewerdt_1984_a1755``).

**L'exemple publié.** gaz à 6 constituants (exemple) et gaz de Lacq, 0 °C et 1,01325 bar

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - PCS (MJ/m3(n)) de l'exemple
     - 46,92
     - **46,91**
     - **−0,00 %**
     - ± 0,01 %
   * - facteur de compressibilité de l'exemple
     - 0,9961
     - **0,9961**
     - **+0,00 %**
     - ± 0,0000
   * - PCS (kWh/m3(n)) du gaz de Lacq
     - 11,22
     - **11,22**
     - **−0,01 %**
     - ± 0,1 %

**Écart connu du modèle, déclaré.** Constantes ATG 1983 : exemple à 2,4e-5 (volume molaire R T / P contre 22,41383 L du texte) ; Lacq 11,2242 pour 11,225 (-7e-5).

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
