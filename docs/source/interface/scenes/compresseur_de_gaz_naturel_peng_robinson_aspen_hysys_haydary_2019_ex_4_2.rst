.. _scene_compresseur_de_gaz_naturel_peng_robinson_aspen_hysys_haydary_2019_ex_4_2:

Compresseur de gaz naturel, Peng-Robinson (Aspen HYSYS, Haydary 2019 ex. 4.2)
=============================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_compresseur_de_gaz_naturel_peng_robinson_aspen_hysys_haydary_2019_ex_4_2.svg
   :alt: Scène Compresseur de gaz naturel, Peng-Robinson (Aspen HYSYS, Haydary 2019 ex. 4.2)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 10^6 Nm3/j de gaz naturel à 25 °C, 55 -> 82,5 bar, rendement polytropique 0,76

**Nœuds employés** (6 nœuds, 4 liaisons) : Source, Compresseur, Sortie, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Compresseur de gaz naturel, Peng-Robinson (Aspen HYSYS, Haydary 2019 ex. 4.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** T de refoulement (°C) : **62,93** (publié : 62,70) ; puissance (kW) : 643,2 (publié : 642,5).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Gaz naturel 10^6 Nm3/j, 25 °C, 55 bar
     - Source
     - Temp. effective (°C) = 25.000 ; Pression effective (bar) = 55.000
   * - Compresseur centrifuge, 55 -> 82,5 bar
     - Compresseur
     - Q_comp(kW) = 643.237 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 62.93
   * - Refoulement
     - Sortie
     - Température (°C) = 62.9 °C ; Pression (bar) = 82.500 bar ; Débit (kg/h) = 32571.994 kg/h
   * - Référence
     - Libelle
     - Texte = Haydary 2019, ch. 4, Example 4.2 p. 89-92, Table 4.2 (HYSYS, Peng-Robinson) ; CH4 92 / C2H6 3 / C3H8 2 / N2 2,5 / CO2 0,5 % mol ; rapport 1,5 ; rendement polytropique 0,76. ; Publié : 62,7 °C en sortie, 642,5 kW.
   * - Sortie : Compresseur centrifuge, 55 -> 82,5 bar
     - Capteur
     - 62.9 °C ; 82.50 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance : 643.2 kW ; Valeurs = 643.2 ; Source = Compresseur

Validation : ch. 4, Example 4.2 p. 89-92, Table 4.2, Fig. 4.10
--------------------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — ch. 4, Example 4.2 p. 89-92, Table 4.2, Fig. 4.10 (clé de registre ``haydary_2019``).

**L'exemple publié.** 10^6 Nm3/j de gaz naturel à 25 °C, 55 -> 82,5 bar, rendement polytropique 0,76

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - T de refoulement (°C)
     - 62,70
     - **62,93**
     - **+0,37 %**
     - ± 0,5000
   * - puissance (kW)
     - 642,5
     - **643,2**
     - **+0,11 %**
     - ± 0,5 %

**Écart connu du modèle, déclaré.** T +0,23 K, puissance +0,11 % (PR de CoolProp, kij de sa base, 10 étages d'intégration polytropique) ; débit massique +0,33 % au-dessus de celui qu'implique HYSYS (convention Nm3 non publiée).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
