.. _scene_absorption_nh3_lino3_sun_1998_tab_4_et_5:

Absorption NH3-LiNO3 (Sun 1998 tab. 4 et 5)
===========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_absorption_nh3_lino3_sun_1998_tab_4_et_5.svg
   :alt: Scène Absorption NH3-LiNO3 (Sun 1998 tab. 4 et 5)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** NH3-LiNO3 Tg 100 / Tc 30 / Ta 25 / Te -5 °C, échangeur de solution 80 %, 1 kg/min de NH3

**Nœuds employés** (11 nœuds, 12 liaisons) : Bouclage solution ×2, Absorbeur, Pompe de solution, Échangeur de solution (SHE), Générateur (désorbeur), Détendeur de solution, Condenseur, Détendeur, Evaporateur, Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Absorption NH3-LiNO3 (Sun 1998 tab. 4 et 5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** X sortie absorbeur (5) : **0,5357** (publié : 0,5351) ; X sortie générateur (8) : 0,3845 (publié : 0,3849) ; débit de solution riche (kg/s) : 0,0679 (publié : 0,0682). Sur les 8 grandeurs comparées ci-dessous, le plus grand écart est de 3,3 % (Qex (kW) : efficacité en enthalpie (nœud) contre en température (Sun, éq. 8)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Absorbeur
     - Absorbeur
     - Fraction réfrigérant riche (-) = 0.5357 ; Débit solution riche (kg/s) = 0.06787 ; Chaleur absorbeur (kW) = 26.783
   * - Bouclage solution
     - Bouclage solution
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 1 ; Statut = convergé
   * - Bouclage solution pauvre
     - Bouclage solution
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 1 ; Statut = convergé
   * - Pompe solution
     - Pompe de solution
     - Puissance (kW, majorant) = 0.05527 ; Échauffement (K) = 0.2608
   * - Échangeur de solution
     - Échangeur de solution (SHE)
     - T° riche préchauffée (°C) = 64.79 ; T° pauvre refroidie (°C) = 41.71 ; Chaleur échangée (kW) = 8.892
   * - Générateur
     - Générateur (désorbeur)
     - Fraction réfrigérant pauvre (-) = 0.3845 ; Débit réfrigérant (kg/s) = 0.01667 ; Chaleur générateur (kW) = 26.403
   * - Détendeur solution
     - Détendeur de solution
     - T° sortie (°C) = 41.71 ; Écart à l'équilibre aval (K) = non évalué (couple NH3-LiNO3 (Infante Ferreira 1984))
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 18.253 ; Tcond(°C) = 30.00
   * - Détendeur réfrigérant
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -5.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 18.577 ; Tevap(°C) = -5.00
   * - Référence
     - Libelle
     - Texte = Sun 1998, Tables 4 et 5 p. 362-363 : NH3-LiNO3, Tg 100, Tc 30, Ta 25, Te -5 °C, échangeur 80 %, 1 kg/min de NH3. ; Propriétés : Infante Ferreira 1984, éq. (11), (16)-(18). Publié : X 53,51 / 38,49 %, 4,09 kg/min de solution, ; Qe 18,5974, Qc 18,4611, Qex 9,1952, Qg 29,7138, Qa 29,9067 kW. Qg et Qa de Sun portent 1 kg/min x 198,79 kJ/kg ; (NH3 pur sur la référence ASHRAE, solution sur celle d'Infante Ferreira) : la scène, cohérente, est comparée après ajout. ; Vapeur du générateur saturée à 100 °C, convention de Sun (éq. 17). Surchauffée à P condenseur, elle donne Qc 22,28 et Qg 30,43 kW.

Validation : Tables 4 et 5 p. 362-363 (propriétés : Infante Ferreira 1984 éq. 11, 16-18)
----------------------------------------------------------------------------------------

**Source.** D.-W. Sun, *Comparison of the performances of NH3-H2O, NH3-LiNO3 and NH3-NaSCN absorption refrigeration systems*, Energy Conversion and Management 39(5/6), p. 357-368, 1998 — Tables 4 et 5 p. 362-363 (propriétés : Infante Ferreira 1984 éq. 11, 16-18) (clé de registre ``sun_1998``).

**L'exemple publié.** NH3-LiNO3 Tg 100 / Tc 30 / Ta 25 / Te -5 °C, échangeur de solution 80 %, 1 kg/min de NH3

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - X sortie absorbeur (5)
     - 0,5351
     - **0,5357**
     - **+0,11 %**
     - ± 0,0006
   * - X sortie générateur (8)
     - 0,3849
     - **0,3845**
     - **−0,10 %**
     - ± 0,0006
   * - débit de solution riche (kg/s)
     - 0,0682
     - **0,0679**
     - **−0,44 %**
     - ± 0,6 %
   * - Qe (kW)
     - 18,60
     - **18,58**
     - **−0,11 %**
     - ± 0,2 %
   * - Qc (kW)
     - 18,46
     - **18,25**
     - **−1,13 %**
     - ± 1,2 %
   * - Qex (kW) : efficacité en enthalpie (nœud) contre en température (Sun, éq. 8)
     - 9,195
     - **8,892**
     - **−3,30 %**
     - ± 3,5 %
   * - Qg + m1 b0 (kW, référence de Sun)
     - 29,71
     - **29,72**
     - **+0,01 %**
     - ± 1 %
   * - Qa + m1 b0 (kW, référence de Sun)
     - 29,91
     - **30,10**
     - **+0,63 %**
     - ± 1 %

**Écart connu du modèle, déclaré.** Sun mêle deux références d'enthalpie (NH3 pur ASHRAE, b0 = 198,79 kJ/kg ; solution Infante Ferreira, 0) : Qg et Qa comparés après ajout de m1 b0. Vapeur saturée à 100 °C : CoolProp contre son polynôme, Qc -1,1 %.

**Conclusion.** Relevé du 2026-12-23 : les **8 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
