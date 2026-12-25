.. _scene_colonne_ipa_eau_dmso_recuperation_du_solvant_aspen_radfrac_nrtl_luyben_2010:

Colonne IPA-eau-DMSO, recuperation du solvant (Aspen RadFrac NRTL, Luyben 2010)
===============================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_colonne_ipa_eau_dmso_recuperation_du_solvant_aspen_radfrac_nrtl_luyben_2010.svg
   :alt: Scène Colonne IPA-eau-DMSO, recuperation du solvant (Aspen RadFrac NRTL, Luyben 2010)
   :align: center
   :width: 356px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** colonne C2 de récupération du DMSO : 2 542,50 mol/min d'IPA-eau-DMSO liquide à sa bulle, 24 étages, alimentation à l'étage 9, D2 = 834,17 mol/min, reflux 371,77 mol/min, NRTL

**Nœuds employés** (3 nœuds, 1 liaisons) : Colonne rigoureuse NRTL (RadFrac), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Colonne IPA-eau-DMSO, recuperation du solvant (Aspen RadFrac NRTL, Luyben 2010)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** fraction molaire d'eau du distillat D2 (mesuré 0,998992) : **0,9990** (publié : 0,9990) ; fraction molaire d'IPA du distillat D2 (mesuré 1,006e-3) : 0,0010 (publié : 0,0010) ; fraction molaire de DMSO du résidu B2 : 1,0000 (publié : 1,0000). Sur les 7 grandeurs comparées ci-dessous, le plus grand écart est de 4,7 % (puissance du rebouilleur (kW), mesuré 1 083,47).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Colonne C2 de récupération du DMSO (NRTL)
     - Colonne rigoureuse NRTL (RadFrac)
     - x distillat (ordre des constituants) = 0.00100582016 / 0.998992435 / 1.74527393e-06 ; x résidu (ordre des constituants) = 3.13712748e-20 / 1.64403338e-07 / 0.999999836 ; T condenseur / T rebouilleur (°C) = 99.413 / 196.610
   * - Référence
     - Libelle
     - Texte = Luyben & Chien, Design and Control of Distillation Systems for Separating Azeotropes, Wiley 2010, ; ch. 10, Tables 10.1-10.2 p. 302 (NRTL, Antoine), Fig. 10.14 p. 312 : F2 = 2 542,50 mol/min liquide à sa bulle, ; N2 = 24, NF2 = 9, D2 = 834,17 mol/min, reflux 371,77 mol/min, condenseur à 1 atm ; P rebouilleur déduite de T(B2) 196,61 °C. ; Publié : x_D eau 0,999 ; Q_C -820,89 kW ; Q_R 1 034,71 kW. Ici : 0,998992 ; -817,91 kW (-0,36 %) ; 1 083,47 kW (+4,7 %).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance du rebouilleur : 1083 kW ; Puissance du condenseur : -817.9 kW ; Valeurs = 1083 ; -817.9 ; Source = Colonne rigoureuse NRTL (RadFrac)

Validation : ch. 10, Tables 10.1-10.2 p. 302, Fig. 10.14 p. 312
---------------------------------------------------------------

**Source.** W. L. Luyben, I-L. Chien, *Design and Control of Distillation Systems for Separating Azeotropes*, 1re (Wiley-AIChE), ISBN 978-0-470-44862-5, 2010 — ch. 10, Tables 10.1-10.2 p. 302, Fig. 10.14 p. 312 (clé de registre ``luyben_chien_2010``).

**L'exemple publié.** colonne C2 de récupération du DMSO : 2 542,50 mol/min d'IPA-eau-DMSO liquide à sa bulle, 24 étages, alimentation à l'étage 9, D2 = 834,17 mol/min, reflux 371,77 mol/min, NRTL

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - fraction molaire d'eau du distillat D2 (mesuré 0,998992)
     - 0,9990
     - **0,9990**
     - **−0,00 %**
     - ± 0,0000
   * - fraction molaire d'IPA du distillat D2 (mesuré 1,006e-3)
     - 0,0010
     - **0,0010**
     - **+0,68 %**
     - ± 1 %
   * - fraction molaire de DMSO du résidu B2
     - 1,0000
     - **1,0000**
     - **+0,00 %**
     - ± 0,0000
   * - T du rebouilleur (°C), sert à déduire sa pression
     - 196,6
     - **196,6**
     - **+0,00 %**
     - ± 0,0100
   * - puissance du condenseur (kW), mesuré -817,91
     - −820,9
     - **−817,9**
     - **−0,36 %**
     - ± 0,5 %
   * - puissance du rebouilleur (kW), mesuré 1 083,47
     - 1 035
     - **1 083**
     - **+4,71 %**
     - ± 5 %
   * - résidu MESH mesuré
     - 0
     - **0,0000**
     - **0,0000**
     - ± 0,0000

**Écart connu du modèle, déclaré.** Cp gaz parfait et ΔH_vap de thermo, pas ceux de la banque d'Aspen : Q_C -0,36 %, Q_R +4,7 % ; profil de pression non publié (pied déduit de T(B2), linéaire) : trace de DMSO en tête 1,7e-6 pour 8,91e-8, non reproduite. DOCUMENTÉ, NON CORRIGÉ.

**Conclusion.** Relevé du 2026-12-25 : les **7 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
