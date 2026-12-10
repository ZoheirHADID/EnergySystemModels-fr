.. _scene_mise_en_froid_d_une_saumure_ashrae_refrigeration_2018_ch_13:

Mise en froid d'une saumure (ASHRAE Refrigeration 2018 ch. 13)
==============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_mise_en_froid_d_une_saumure_ashrae_refrigeration_2018_ch_13.svg
   :alt: Scène Mise en froid d'une saumure (ASHRAE Refrigeration 2018 ch. 13)
   :align: center
   :width: 218px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** saumure 37,8 -> 21,1 °C, 12,51 GJ, 104,35 kW nets

**Nœuds employés** (2 nœuds, 0 liaisons) : Chambre froide bang-bang, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Mise en froid d'une saumure (ASHRAE Refrigeration 2018 ch. 13)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs publiées et celles que la scène affiche sont comparées dans la section *Validation* ci-dessous.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Saumure 37,8 -> 21,1 °C (ASHRAE ch. 13)
     - Chambre froide bang-bang
     - Temperature finale (degC) = 21.09 ; Temperature minimale (degC) = 21.09 ; Temperature maximale (degC) = 37.79
   * - Référence
     - Libelle
     - Texte = ASHRAE Refrigeration (2018), ch. 13, Example 1 Pulldown Time, p. 13.4 ; 37,8 -> 21,1 °C : 12,51 GJ à évacuer, puissance nette 105,1 -> 103,6 kW. ; m Cp = 12,51 GJ / 16,7 K (V 749,1 m3 à rho Cp = 1 MJ/m3.K), Q_air = 0. ; Publié : 33,3 h, soit 104,35 kW x 33,3 h = 3 475 kWh.

Validation : ch. 13, Example 1 Pulldown Time, p. 13.4
-----------------------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-Refrigeration*, 2018 SI, 2018 — ch. 13, Example 1 Pulldown Time, p. 13.4 (clé de registre ``ashrae_refrigeration_2018``).

**L'exemple publié.** saumure 37,8 -> 21,1 °C, 12,51 GJ, 104,35 kW nets

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - énergie évacuée en 33,3 h à 104,35 kW (kWh)
     - 3 475
     - **3 477**
     - **+0,05 %**
     - ± 0,2 %

**Écart connu du modèle, déclaré.** 33,32 h pour 33,3 : pas de 60 s.

**Conclusion.** Relevé du 2026-12-10 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
