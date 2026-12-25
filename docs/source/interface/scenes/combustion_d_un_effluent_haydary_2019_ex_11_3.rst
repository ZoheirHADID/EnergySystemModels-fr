.. _scene_combustion_d_un_effluent_haydary_2019_ex_11_3:

Combustion d'un effluent (Haydary 2019 ex. 11.3)
================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_combustion_d_un_effluent_haydary_2019_ex_11_3.svg
   :alt: Scène Combustion d'un effluent (Haydary 2019 ex. 11.3)
   :align: center
   :width: 381px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** refroidissement des fumées d'un effluent brûlé

**Nœuds employés** (3 nœuds, 1 liaisons) : Réacteur d'équilibre (Gibbs), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Combustion d'un effluent (Haydary 2019 ex. 11.3)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance rendue (kW) : **−1 080** (publié : −1 081).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Fumées FGW 1 250,28 -> 150 °C
     - Réacteur d'équilibre (Gibbs)
     - T d'équilibre (K) = 423.15 ; Puissance échangée (kW) = -1079.620 ; Espèce majoritaire = N2 (0.7721)
   * - Référence
     - Libelle
     - Texte = Haydary (2019), ch. 11, Example 11.3 p. 249-250, Table 11.6 ; Fumées 102,32 kmol/h, 2 990,70 kg/h ; FGW 1,15E4 kJ/h, FGW1 -3,88E6 kJ/h. ; Publié : chaleur rendue 3,8915E6 kJ/h (1 081 kW), « 3.9E+6 kJ/h ».
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance échangée : -1080 kW ; Valeurs = -1080 ; Source = Réacteur d'équilibre (Gibbs)

Validation : ch. 11, Example 11.3 p. 250, Table 11.6
----------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — ch. 11, Example 11.3 p. 250, Table 11.6 (clé de registre ``haydary_2019``).

**L'exemple publié.** refroidissement des fumées d'un effluent brûlé

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance rendue (kW)
     - −1 081
     - **−1 080**
     - **−0,12 %**
     - ± 0,3 %

**Écart connu du modèle, déclaré.** Gaz parfait NASA (Cantera) contre Peng-Robinson (HYSYS) : -0,13 %.

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
