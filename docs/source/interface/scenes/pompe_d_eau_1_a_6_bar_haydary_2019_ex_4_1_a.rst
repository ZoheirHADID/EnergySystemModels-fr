.. _scene_pompe_d_eau_1_a_6_bar_haydary_2019_ex_4_1_a:

Pompe d'eau 1 a 6 bar (Haydary 2019 ex. 4.1 a)
==============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pompe_d_eau_1_a_6_bar_haydary_2019_ex_4_1_a.svg
   :alt: Scène Pompe d'eau 1 a 6 bar (Haydary 2019 ex. 4.1 a)
   :align: center
   :width: 574px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 40 t/h d'eau à 20 °C, 1 -> 6 bar, rendement 70 % : puissance à l'arbre.

**Nœuds employés** (5 nœuds, 3 liaisons) : Source, Pompe, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Pompe d'eau 1 a 6 bar (Haydary 2019 ex. 4.1 a)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance à l'arbre (kW) : **7,950** (publié : 8,000).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Eau 40 t/h, 20 °C, 1 bar
     - Source
     - Temp. effective (°C) = 20.000 ; Pression effective (bar) = 1.000
   * - Pompe 1 -> 6 bar, rendement 70 %
     - Pompe
     - Débit de fonctionnement (m³/h) = 40.072 ; Puissance à l'arbre (kW) = 7.950 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Référence
     - Libelle
     - Texte = Haydary 2019, Chemical Process Design and Simulation, ch. 4, Example 4.1 a p. 86 ; Aspen Plus : 40 t/h d'eau 20 °C, 1 -> 6 bar, rendement 0,70. ; Publié (Fig. 4.4) : puissance à l'arbre « around 8 kW ».
   * - Sortie : Pompe 1 -> 6 bar, rendement 70 %
     - Capteur
     - 20.1 °C ; 6.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance à l'arbre : 7.95 kW ; Débit de fonctionnement : 40.1 m³/h ; HMT : 51.1 m ; NPSH disponible : 9.98 m ; Valeurs = 7.95 ; 40.1 ; 51.1 ; 9.98 ; Source = Pompe

Validation : ch. 4, Example 4.1 a, p. 86, Fig. 4.4
--------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — ch. 4, Example 4.1 a, p. 86, Fig. 4.4 (clé de registre ``haydary_2019``).

**L'exemple publié.** 40 t/h d'eau à 20 °C, 1 -> 6 bar, rendement 70 % : puissance à l'arbre.

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance à l'arbre (kW)
     - 8,000
     - **7,950**
     - **−0,62 %**
     - ± 1 %

**Écart connu du modèle, déclaré.** 7,95 kW pour « around 8 kW » : valeur publiée arrondie.

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
