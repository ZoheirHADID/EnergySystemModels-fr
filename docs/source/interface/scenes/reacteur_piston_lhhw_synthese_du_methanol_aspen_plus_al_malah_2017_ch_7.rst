.. _scene_reacteur_piston_lhhw_synthese_du_methanol_aspen_plus_al_malah_2017_ch_7:

Reacteur piston LHHW, synthese du methanol (Aspen Plus, Al-Malah 2017 ch. 7)
============================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_reacteur_piston_lhhw_synthese_du_methanol_aspen_plus_al_malah_2017_ch_7.svg
   :alt: Scène Reacteur piston LHHW, synthese du methanol (Aspen Plus, Al-Malah 2017 ch. 7)
   :align: center
   :width: 381px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 36 962 kmol/h CO/H2/CO2, 110 bar, 8 000 tubes 12,2 m x 37,5 mm, profil de T imposé

**Nœuds employés** (3 nœuds, 1 liaisons) : Réacteur piston (gaz), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Reacteur piston LHHW, synthese du methanol (Aspen Plus, Al-Malah 2017 ch. 7)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** methanol en sortie (kmol/h) : **3 678** (publié : 3 678) ; water en sortie (kmol/h) : 846,8 (publié : 846,9) ; carbon monoxide en sortie (kmol/h) : 1 234 (publié : 1 234). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de moins de 0,01 % (water en sortie (kmol/h)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Synthèse du méthanol, 8 000 tubes, 110 bar
     - Réacteur piston (gaz)
     - Conversion du 1er réactif (-) = 0.2130 ; T de sortie (°C) = 267.00 ; Débits de sortie (kmol/h) = methanol 3678.295, water 846.790, carbon monoxide 1234.495, hydrogen 20716.621, carbon dioxide 3129.210
   * - Référence
     - Libelle
     - Texte = Al-Malah, Aspen Plus: Chemical Engineering Applications, Wiley 2017, ch. 7 p. 197-214 : ; CO2 + 3 H2 = CH3OH + H2O et CO2 + H2 = CO + H2O, cinétique LHHW (Bussche & Froment, éq. 7.3b, 7.6b), ; réacteur de Luyben, profil 150 -> 280 -> 267 °C. Publié (Fig. 7.17) : méthanol 3 678,42 kmol/h. ; Puissance -54,31 MW en gaz parfait contre -63,65 (SRK d'Aspen) : écart déclaré.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Conversion du 1er réactif : 0.213 ; Valeurs = 0.213 ; Source = Réacteur piston (gaz)

Validation : ch. 7 p. 197-214, Fig. 7.3-7.5 et 7.16-7.17
--------------------------------------------------------

**Source.** K. I. M. Al-Malah, *Aspen Plus: Chemical Engineering Applications*, 1re (Wiley), 2017 — ch. 7 p. 197-214, Fig. 7.3-7.5 et 7.16-7.17 (clé de registre ``al_malah_2017``).

**L'exemple publié.** 36 962 kmol/h CO/H2/CO2, 110 bar, 8 000 tubes 12,2 m x 37,5 mm, profil de T imposé

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - methanol en sortie (kmol/h)
     - 3 678
     - **3 678**
     - **−0,00 %**
     - ± 0,4000
   * - water en sortie (kmol/h)
     - 846,9
     - **846,8**
     - **−0,01 %**
     - ± 0,4000
   * - carbon monoxide en sortie (kmol/h)
     - 1 234
     - **1 234**
     - **+0,01 %**
     - ± 0,4000
   * - hydrogen en sortie (kmol/h)
     - 20 716
     - **20 717**
     - **+0,00 %**
     - ± 0,4000
   * - carbon dioxide en sortie (kmol/h)
     - 3 129
     - **3 129**
     - **+0,00 %**
     - ± 0,4000

**Écart connu du modèle, déclaré.** Débits à 0,33 kmol/h sur 36 962. Puissance non contrôlée : -54,31 MW (gaz parfait) contre -63,6452 (SRK) ; avec les écarts SRK de thermo -56,39 ; le reste vient des enthalpies de courant d'Aspen (alimentation +2,8 %, produit +1,2 %), données de corps purs non publiées.

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
