.. _scene_decanteur_acetone_eau_mibk_aspen_plus_al_malah_2017_ch_4:

Decanteur acetone-eau-MIBK (Aspen Plus, Al-Malah 2017 ch. 4)
============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_decanteur_acetone_eau_mibk_aspen_plus_al_malah_2017_ch_4.svg
   :alt: Scène Decanteur acetone-eau-MIBK (Aspen Plus, Al-Malah 2017 ch. 4)
   :align: center
   :width: 372px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Flash3 à 50 °C et 1 atm ; 10,177 kg/h d'acétone, 42,865 d'eau, 51,428 de MIBK

**Nœuds employés** (3 nœuds, 1 liaisons) : Flash triphasique (NRTL), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Decanteur acetone-eau-MIBK (Aspen Plus, Al-Malah 2017 ch. 4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** FL2-H2O (kg/h) : **45,42** (publié : 45,42) ; FL2-MIBK (kg/h) : 59,05 (publié : 59,05) ; fraction massique d'eau de FL2-H2O : 0,8998 (publié : 0,9000). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 0,023 % (fraction massique d'eau de FL2-H2O).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - FLSH3-2 (50 °C, 1 atm)
     - Flash triphasique (NRTL)
     - Phases présentes = 2 ; Vapeur (kg/h) = 0.000 ; 1re phase liquide (kg/h) = 59.052
   * - Référence
     - Libelle
     - Texte = Al-Malah, Aspen Plus: Chemical Engineering Applications, Wiley 2017, ch. 4 p. 100 : ; FL1-H2O (acétone 10,177, eau 42,865, MIBK 1,428 kg/h) + MIBK2 50 kg/h, Flash3 à 50 °C, 1 atm, ; NRTL APV88 VLE-IG (Fig. 3.2 p. 73). Publié (Fig. 4.2) : FL2-H2O 45,419 kg/h (eau 0,90), ; FL2-MIBK 59,051 kg/h.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - 1re phase liquide : 59.1 kg/h ; 2e phase liquide : 45.4 kg/h ; Phases présentes : 2.00 ; Valeurs = 59.1 ; 45.4 ; 2.00 ; Source = Flash triphasique (NRTL)

Validation : ch. 4, Fig. 4.2 p. 100 ; NRTL Fig. 3.2 p. 73
---------------------------------------------------------

**Source.** K. I. M. Al-Malah, *Aspen Plus: Chemical Engineering Applications*, 1re (Wiley), 2017 — ch. 4, Fig. 4.2 p. 100 ; NRTL Fig. 3.2 p. 73 (clé de registre ``al_malah_2017``).

**L'exemple publié.** Flash3 à 50 °C et 1 atm ; 10,177 kg/h d'acétone, 42,865 d'eau, 51,428 de MIBK

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - FL2-H2O (kg/h)
     - 45,42
     - **45,42**
     - **−0,00 %**
     - ± 0,0020
   * - FL2-MIBK (kg/h)
     - 59,05
     - **59,05**
     - **+0,00 %**
     - ± 0,0020
   * - fraction massique d'eau de FL2-H2O
     - 0,9000
     - **0,8998**
     - **−0,02 %**
     - ± 0,0005
   * - acétone dans FL2-MIBK (kg/h)
     - 6,556
     - **6,556**
     - **+0,00 %**
     - ± 0,0020

**Écart connu du modèle, déclaré.** Aucun au-delà de l'arrondi d'affichage d'Aspen (3 décimales) : mêmes paramètres NRTL, même modèle gamma-phi ; ThreePhaseFlash délègue à thermo. Spécification de conception (Fig. 4.8) : 193,32 kg/h de MIBK contre 192,877 (+0,23 %), test_three_phase_flash.py.

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
