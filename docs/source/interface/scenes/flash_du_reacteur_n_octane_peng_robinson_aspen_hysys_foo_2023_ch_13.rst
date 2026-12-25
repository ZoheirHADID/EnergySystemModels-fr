.. _scene_flash_du_reacteur_n_octane_peng_robinson_aspen_hysys_foo_2023_ch_13:

Flash du reacteur n-octane, Peng-Robinson (Aspen HYSYS, Foo 2023 ch. 13)
========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_flash_du_reacteur_n_octane_peng_robinson_aspen_hysys_foo_2023_ch_13.svg
   :alt: Scène Flash du reacteur n-octane, Peng-Robinson (Aspen HYSYS, Foo 2023 ch. 13)
   :align: center
   :width: 536px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 15,585 kmol/h C2H4/iC4/N2/nC4/nC8, 93 °C, 13 psia

**Nœuds employés** (4 nœuds, 2 liaisons) : Source, Flash multi-constituants, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Flash du reacteur n-octane, Peng-Robinson (Aspen HYSYS, Foo 2023 ch. 13)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** vapeur (kmol/h) : **6,142** (publié : 6,141) ; liquide (kmol/h) : 9,443 (publié : 9,443) ; Ethylene vapeur (kmol/h) : 0,4018 (publié : 0,4020). Sur les 7 grandeurs comparées ci-dessous, le plus grand écart est de 0,43 % (n-Butane vapeur (kmol/h)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Produit du réacteur CRV-100 (2 + 3)
     - Source
     - Temp. effective (°C) = 93.000 ; Pression effective (bar) = 0.896
   * - Produit du réacteur, flash 93 °C / 13 psia (PR)
     - Flash multi-constituants
     - Etat du melange = diphasique ; Taux de vaporisation V/F (-) = 0.3941 ; Debit molaire vapeur = 6.1424
   * - Référence
     - Libelle
     - Texte = Foo (éd.), Chemical Engineering Process Simulation, 2e éd., Elsevier 2023, ; ch. 13, Table 13.4 p. 290 (Aspen HYSYS, Peng-Robinson) : courants 2 (vapeur) ; et 3 (liquide) à 93 °C / 13 psia. Publié : V = 6,141 kmol/h, L = 9,443.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Debit molaire liquide : 9.44 ; Debit molaire vapeur : 6.14 ; Taux de vaporisation V/F : 0.394 ; Valeurs = 9.44 ; 6.14 ; 0.394 ; Source = Flash multi-constituants

Validation : ch. 13, Table 13.4 p. 290 (courants 2 et 3)
--------------------------------------------------------

**Source.** D. C. Y. Foo (ed.), *Chemical Engineering Process Simulation*, 2e (Elsevier), ISBN 978-0-323-90168-0, 2023 — ch. 13, Table 13.4 p. 290 (courants 2 et 3) (clé de registre ``foo_2023_ceps``).

**L'exemple publié.** 15,585 kmol/h C2H4/iC4/N2/nC4/nC8, 93 °C, 13 psia

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - vapeur (kmol/h)
     - 6,141
     - **6,142**
     - **+0,02 %**
     - ± 0,1 %
   * - liquide (kmol/h)
     - 9,443
     - **9,443**
     - **−0,00 %**
     - ± 0,1 %
   * - Ethylene vapeur (kmol/h)
     - 0,4020
     - **0,4018**
     - **−0,05 %**
     - ± 0,0020 / 0,6 %
   * - IsoButane vapeur (kmol/h)
     - 0,1130
     - **0,1127**
     - **−0,26 %**
     - ± 0,0020 / 0,6 %
   * - Nitrogen vapeur (kmol/h)
     - 0,9820
     - **0,9813**
     - **−0,07 %**
     - ± 0,0020 / 0,6 %
   * - n-Butane vapeur (kmol/h)
     - 2,107
     - **2,098**
     - **−0,43 %**
     - ± 0,0020 / 0,6 %
   * - n-Octane vapeur (kmol/h)
     - 2,538
     - **2,549**
     - **+0,42 %**
     - ± 0,0020 / 0,6 %

**Écart connu du modèle, déclaré.** V 6,1424 contre 6,141 (+0,02 %) ; n-octane vapeur 2,549 contre 2,538 (+0,4 %), n-butane 2,098 contre 2,107 (-0,4 %) : PR de CoolProp, kij = 0, constantes critiques de la banque HYSYS non publiées.

**Conclusion.** Relevé du 2026-12-25 : les **7 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
