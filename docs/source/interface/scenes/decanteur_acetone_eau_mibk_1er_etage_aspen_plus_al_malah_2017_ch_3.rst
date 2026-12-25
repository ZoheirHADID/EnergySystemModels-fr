.. _scene_decanteur_acetone_eau_mibk_1er_etage_aspen_plus_al_malah_2017_ch_3:

Decanteur acetone-eau-MIBK, 1er etage (Aspen Plus, Al-Malah 2017 ch. 3)
=======================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_decanteur_acetone_eau_mibk_1er_etage_aspen_plus_al_malah_2017_ch_3.svg
   :alt: Scène Decanteur acetone-eau-MIBK, 1er etage (Aspen Plus, Al-Malah 2017 ch. 3)
   :align: center
   :width: 372px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Flash3 à 50 °C et 1 atm ; 100 kg/h d'acétone-eau 50/50 + 100 kg/h de MIBK

**Nœuds employés** (3 nœuds, 1 liaisons) : Flash triphasique (NRTL), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Decanteur acetone-eau-MIBK, 1er etage (Aspen Plus, Al-Malah 2017 ch. 3)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** FL1-H2O (kg/h) : **54,47** (publié : 54,47) ; FL1-MIBK (kg/h) : 145,5 (publié : 145,5) ; fraction massique d'eau de FL1-H2O : 0,7870 (publié : 0,7870).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - FLSH3-1 (50 °C, 1 atm)
     - Flash triphasique (NRTL)
     - Phases présentes = 2 ; Vapeur (kg/h) = 0.000 ; 1re phase liquide (kg/h) = 145.530
   * - Référence
     - Libelle
     - Texte = Al-Malah, Aspen Plus: Chemical Engineering Applications, Wiley 2017, ch. 3 p. 90 : ; 100 kg/h d'acétone-eau 50/50 + 100 kg/h de MIBK, Flash3 à 50 °C, 1 atm, NRTL APV88 VLE-IG. ; Publié (Fig. 4.2 p. 100) : FL1-H2O 54,47 kg/h (eau 0,787), FL1-MIBK 145,53 kg/h.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - 1re phase liquide : 145.5 kg/h ; 2e phase liquide : 54.5 kg/h ; Phases présentes : 2.00 ; Valeurs = 145.5 ; 54.5 ; 2.00 ; Source = Flash triphasique (NRTL)

Validation : ch. 3 p. 90 ; résultats Fig. 4.2 p. 100 ; NRTL Fig. 3.2 p. 73
--------------------------------------------------------------------------

**Source.** K. I. M. Al-Malah, *Aspen Plus: Chemical Engineering Applications*, 1re (Wiley), 2017 — ch. 3 p. 90 ; résultats Fig. 4.2 p. 100 ; NRTL Fig. 3.2 p. 73 (clé de registre ``al_malah_2017``).

**L'exemple publié.** Flash3 à 50 °C et 1 atm ; 100 kg/h d'acétone-eau 50/50 + 100 kg/h de MIBK

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - FL1-H2O (kg/h)
     - 54,47
     - **54,47**
     - **+0,00 %**
     - ± 0,0020
   * - FL1-MIBK (kg/h)
     - 145,5
     - **145,5**
     - **+0,00 %**
     - ± 0,0020
   * - fraction massique d'eau de FL1-H2O
     - 0,7870
     - **0,7870**
     - **−0,01 %**
     - ± 0,0005

**Écart connu du modèle, déclaré.** Aucun au-delà de l'arrondi d'affichage d'Aspen : mêmes paramètres NRTL.

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
