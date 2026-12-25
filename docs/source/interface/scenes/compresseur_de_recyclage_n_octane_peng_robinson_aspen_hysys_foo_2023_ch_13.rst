.. _scene_compresseur_de_recyclage_n_octane_peng_robinson_aspen_hysys_foo_2023_ch_13:

Compresseur de recyclage n-octane, Peng-Robinson (Aspen HYSYS, Foo 2023 ch. 13)
===============================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_compresseur_de_recyclage_n_octane_peng_robinson_aspen_hysys_foo_2023_ch_13.svg
   :alt: Scène Compresseur de recyclage n-octane, Peng-Robinson (Aspen HYSYS, Foo 2023 ch. 13)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** vapeur recyclée 92,4 °C, 15 -> 20 psia, rendement isentropique 0,75 (défaut HYSYS)

**Nœuds employés** (6 nœuds, 4 liaisons) : Source, Compresseur, Sortie, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Compresseur de recyclage n-octane, Peng-Robinson (Aspen HYSYS, Foo 2023 ch. 13)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** T de refoulement (°C) : **101,4** (publié : 101,3) ; puissance Q-103 (kW) : 1,575 (publié : 1,583).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Courant 6, vapeur recyclée 4,938 kmol/h
     - Source
     - Temp. effective (°C) = 92.400 ; Pression effective (bar) = 1.034
   * - Compresseur K-100, 15 -> 20 psia
     - Compresseur
     - Q_comp(kW) = 1.575 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 101.36
   * - Courant 8
     - Sortie
     - Température (°C) = 101.4 °C ; Pression (bar) = 1.379 bar ; Débit (kg/h) = 346.518 kg/h
   * - Référence
     - Libelle
     - Texte = Foo (éd.) 2023, ch. 13, Table 13.4 p. 290 et Table 13.2 p. 281 (Aspen HYSYS, Peng-Robinson) ; Rendement isentropique 0,75 : défaut de HYSYS, non écrit dans l'ouvrage (hypothèse déclarée). ; Publié : 101,3 °C au refoulement, Q-103 = 5,7 MJ/h.
   * - Sortie : Compresseur K-100, 15 -> 20 psia
     - Capteur
     - 101.4 °C ; 1.38 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance : 1.57 kW ; Valeurs = 1.57 ; Source = Compresseur

Validation : ch. 13, Table 13.4 p. 290, Table 13.2 p. 281
---------------------------------------------------------

**Source.** D. C. Y. Foo (ed.), *Chemical Engineering Process Simulation*, 2e (Elsevier), ISBN 978-0-323-90168-0, 2023 — ch. 13, Table 13.4 p. 290, Table 13.2 p. 281 (clé de registre ``foo_2023_ceps``).

**L'exemple publié.** vapeur recyclée 92,4 °C, 15 -> 20 psia, rendement isentropique 0,75 (défaut HYSYS)

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - T de refoulement (°C)
     - 101,3
     - **101,4**
     - **+0,06 %**
     - ± 0,2000
   * - puissance Q-103 (kW)
     - 1,583
     - **1,575**
     - **−0,53 %**
     - ± 1 %

**Écart connu du modèle, déclaré.** T +0,06 K ; puissance 5,671 MJ/h pour 5,7 publiés (-0,5 %, valeur publiée arrondie au dixième).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
