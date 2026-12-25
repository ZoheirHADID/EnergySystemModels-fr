.. _scene_chaudiere_biomasse_haydary_2019_ex_14_2:

Chaudiere biomasse (Haydary 2019 ex. 14.2)
==========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_chaudiere_biomasse_haydary_2019_ex_14_2.svg
   :alt: Scène Chaudiere biomasse (Haydary 2019 ex. 14.2)
   :align: center
   :width: 389px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** biomasse 16 t/h sèche + air 150 t/h, équilibre de Gibbs à 1 286 °C, 2 bar

**Nœuds employés** (3 nœuds, 1 liaisons) : Réacteur d'équilibre (Gibbs), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Chaudiere biomasse (Haydary 2019 ex. 14.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** CO2 dans les fumées (kg/h) : **28 737** (publié : 28 737) ; O2 dans les fumées (kg/h) : 9 681 (publié : 9 674) ; H2O dans les fumées (kg/h) : 9 600 (publié : 9 601).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Fumées biomasse, RGibbs 1 286 °C, 2 bar
     - Réacteur d'équilibre (Gibbs)
     - T d'équilibre (K) = 1559.15 ; Puissance échangée (kW) = -31536.837 ; Espèce majoritaire = N2 (0.7392)
   * - Référence
     - Libelle
     - Texte = Haydary 2019, Example 14.2, Table 14.5 p. 330-331 : ; 16 000 kg/h de biomasse sèche (Table 14.3) + 150 000 kg/h d'air, RGibbs 1 286 °C. ; Publié (FG) : CO2 28 737,45 ; O2 9 674,33 ; NO 145,27 kg/h.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance échangée : -31.5 MW ; Valeurs = -31.5 ; Source = Réacteur d'équilibre (Gibbs)

Validation : Example 14.2, Table 14.5 p. 330-331 (Table 14.3 p. 322)
--------------------------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — Example 14.2, Table 14.5 p. 330-331 (Table 14.3 p. 322) (clé de registre ``haydary_2019``).

**L'exemple publié.** biomasse 16 t/h sèche + air 150 t/h, équilibre de Gibbs à 1 286 °C, 2 bar

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - CO2 dans les fumées (kg/h)
     - 28 737
     - **28 737**
     - **−0,00 %**
     - ± 0,01 %
   * - O2 dans les fumées (kg/h)
     - 9 674
     - **9 681**
     - **+0,07 %**
     - ± 0,1 %
   * - H2O dans les fumées (kg/h)
     - 9 601
     - **9 600**
     - **−0,01 %**
     - ± 0,1 %

**Écart connu du modèle, déclaré.** NO 135,5 kg/h pour 145,27 (−6,7 %) : données de Gibbs de NO (NASA gri30 contre banque Aspen). S et Cl absents de gri30 : O de SO2 et H de HCl publiés retirés de l'alimentation. Débit d'eau chauffée +2,1 % (Δh IAPWS contre IDEAL d'Aspen), voir test_haydary_ch12_15_combustion_biomasse.py.

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
