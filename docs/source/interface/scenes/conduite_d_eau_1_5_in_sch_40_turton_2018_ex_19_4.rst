.. _scene_conduite_d_eau_1_5_in_sch_40_turton_2018_ex_19_4:

Conduite d'eau 1,5 in Sch 40 (Turton 2018 ex. 19.4)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_conduite_d_eau_1_5_in_sch_40_turton_2018_ex_19_4.svg
   :alt: Scène Conduite d'eau 1,5 in Sch 40 (Turton 2018 ex. 19.4)
   :align: center
   :width: 655px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 10 lb/s d'eau dans 60 ft de 1,5 in Sch 40 en acier du commerce.

**Nœuds employés** (5 nœuds, 3 liaisons) : Source, Tuyau droit, Sortie, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Conduite d'eau 1,5 in Sch 40 (Turton 2018 ex. 19.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le solveur nodal des réseaux (Newton sur les pressions) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Reynolds : **141 010** (publié : 141 200) ; perte de charge (Pa), f = 0,0055 du livre : 59 116 (publié : 58 696).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - 60 ft de 1,5 in Sch 40
     - Tuyau droit
     - Vitesse (m/s) = 3.4594 ; Reynolds (-) = 141010 ; Perte de charge (Pa) = 59115.52
   * - Référence
     - Libelle
     - Texte = Turton et al. 2018, ch. 19, Example 19.4 p. 712-714 : 10 lb/s d'eau, refoulement ; 60 ft de 1,5 in Sch 40 (d = 1,61 in), acier du commerce e = 0,0018 in. ; Publié : Re = 141 200 ; f (Fanning) = 0,0055 -> 58,7 kPa (0,48 hp à 75 %).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Reynolds : 141010 ; Vitesse : 3.46 m/s ; Perte de charge : 59116 Pa ; Valeurs = 141010 ; 3.46 ; 59116 ; Source = Tuyau droit

Validation : ch. 19, Example 19.4, p. 712-714
---------------------------------------------

**Source.** R. Turton, J. A. Shaeiwitz, D. Bhattacharyya, W. B. Whiting, *Analysis, Synthesis, and Design of Chemical Processes*, 5e (Prentice Hall / Pearson), ISBN 978-0-13-417740-3, 2018 — ch. 19, Example 19.4, p. 712-714 (clé de registre ``turton_2018``).

**L'exemple publié.** 10 lb/s d'eau dans 60 ft de 1,5 in Sch 40 en acier du commerce.

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - Reynolds
     - 141 200
     - **141 010**
     - **−0,13 %**
     - ± 2 %
   * - perte de charge (Pa), f = 0,0055 du livre
     - 58 696
     - **59 116**
     - **+0,71 %**
     - ± 1,5 %

**Écart connu du modèle, déclaré.** Eau CoolProp à 20 °C (998,2 kg/m3, 1,0016 mPa.s) pour 62,4 lb/ft3 et 1 cP ; Swamee-Jain contre f = 0,0055 arrondi : +0,7 % sur la perte de charge.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
