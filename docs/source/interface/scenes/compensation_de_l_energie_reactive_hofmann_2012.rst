.. _scene_compensation_de_l_energie_reactive_hofmann_2012:

Compensation de l'energie reactive (Hofmann 2012)
=================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_compensation_de_l_energie_reactive_hofmann_2012.svg
   :alt: Scène Compensation de l'energie reactive (Hofmann 2012)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** usine 385 kW 0,65 -> 0,9 (855 A) ; moteur 60 kW 0,6 -> 0,9

**Nœuds employés** (5 nœuds, 2 liaisons) : Compensation d'un moteur ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Compensation de l'energie reactive (Hofmann 2012)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance active depuis I1 = 855 A publié (kW) : **385,0** (publié : 385,0) ; compensation requise (kvar) : 263,7 (publié : 264,0) ; courant après compensation I2 (A) : 617,3 (publié : 618,0). Sur les 6 grandeurs comparées ci-dessous, le plus grand écart est de 0,12 % (compensation requise (kvar)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Usine 385 kW, 0,65 -> 0,9, batterie 264 kvar (§ 10.3)
     - Compensation d'un moteur
     - Puissance active (kW) = 385.035 ; Réactif initial (kVAr) = 450.156 ; Qc théorique (kVAr) = 263.67
   * - Moteur 60 kW, 0,6 -> 0,9 (Example 1)
     - Compensation d'un moteur
     - Puissance active (kW) = 60.000 ; Réactif initial (kVAr) = 80.000 ; Qc théorique (kVAr) = 50.94
   * - Référence
     - Libelle
     - Texte = Hofmann, Schlabbach & Just, Reactive Power Compensation, Wiley 2012 : ; QC = P (tan phi_a - tan phi_d), éq. (8.4) p. 77. ; § 10.3 p. 118-119 : 385 kW, 0,65 -> 0,9 sous 0,4 kV, I1 = 855 A, QC = 264 kvar, I2 = 618 A. ; Example 1 p. 83 : moteur 60 kW, cos 0,6, Q = 80 kvar, QC = 51 kvar vers 0,9 (I calculé à 400 V).
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Gain de pertes Joule : 47.9 % ; Gain de courant : 27.8 % ; Puissance active : 385.0 kW ; Courant après compensation : 617.3 A ; Qc théorique : 263.7 kVAr ; Cos φ après compensation : 0.900 ; Valeurs = 47.9 ; 27.8 ; 385.0 ; 617.3 ; 263.7 ; 0.900 ; Source = Compensation d'un moteur
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Gain de pertes Joule : 63.8 % ; Gain de courant : 39.8 % ; Courant après compensation : 86.9 A ; Réactif initial : 80.0 kVAr ; Qc théorique : 50.9 kVAr ; Valeurs = 63.8 ; 39.8 ; 86.9 ; 80.0 ; 50.9 ; Source = Compensation d'un moteur

Validation : éq. (8.4) p. 77 ; § 10.3 p. 118-119 ; ch. 8 Example 1 p. 83
------------------------------------------------------------------------

**Source.** W. Hofmann, J. Schlabbach, W. Just, *Reactive Power Compensation -- A Practical Guide*, John Wiley & Sons, 2012, 2012 — éq. (8.4) p. 77 ; § 10.3 p. 118-119 ; ch. 8 Example 1 p. 83 (clé de registre ``hofmann_schlabbach_just_2012``).

**L'exemple publié.** usine 385 kW 0,65 -> 0,9 (855 A) ; moteur 60 kW 0,6 -> 0,9

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance active depuis I1 = 855 A publié (kW)
     - 385,0
     - **385,0**
     - **+0,01 %**
     - ± 0,1 %
   * - compensation requise (kvar)
     - 264,0
     - **263,7**
     - **−0,12 %**
     - ± 0,3 %
   * - courant après compensation I2 (A)
     - 618,0
     - **617,3**
     - **−0,11 %**
     - ± 0,2 %
   * - cos phi après compensation
     - 0,9000
     - **0,9003**
     - **+0,03 %**
     - ± 0,0010
   * - réactif du moteur (kvar)
     - 80,00
     - **80,00**
     - **+0,00 %**
     - ± 0,1 %
   * - compensation vers 0,9 (kvar)
     - 51,00
     - **50,94**
     - **−0,12 %**
     - ± 0,2 %

**Écart connu du modèle, déclaré.** Le livre arrondit tan phi (1,17 ; 0,484 ; 1,33) : écarts 0,1 %. Le courant du moteur de l'Example 1 n'est pas publié : calculé à 400 V pour P = 60 kW.

**Conclusion.** Relevé du 2026-12-25 : les **6 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
