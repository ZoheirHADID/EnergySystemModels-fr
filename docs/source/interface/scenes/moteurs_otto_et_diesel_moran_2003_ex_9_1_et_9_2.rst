.. _scene_moteurs_otto_et_diesel_moran_2003_ex_9_1_et_9_2:

Moteurs Otto et Diesel (Moran 2003 ex. 9.1 et 9.2)
==================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_moteurs_otto_et_diesel_moran_2003_ex_9_1_et_9_2.svg
   :alt: Scène Moteurs Otto et Diesel (Moran 2003 ex. 9.1 et 9.2)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Otto r 8, T3 2000 K ; Diesel r 18, rc 2

**Nœuds employés** (5 nœuds, 2 liaisons) : Moteur alternatif ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Moteurs Otto et Diesel (Moran 2003 ex. 9.1 et 9.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** rendement Otto (-) : **0,5120** (publié : 0,5096) ; rendement Diesel (-) : 0,5820 (publié : 0,5780) ; travail net Diesel (kJ/kg) : 618,6 (publié : 617,9).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Otto r = 8 (Moran 9.1)
     - Moteur alternatif
     - Rendement (-) = 0.512 ; Travail net (kJ/kg) = 606.62 ; Chaleur admise (kJ/kg) = 1185.64
   * - Diesel r = 18 (Moran 9.2)
     - Moteur alternatif
     - Rendement (-) = 0.582 ; Travail net (kJ/kg) = 618.63 ; Chaleur admise (kJ/kg) = 1062.24
   * - Référence
     - Libelle
     - Texte = Moran & Shapiro (2003), Example 9.1 p. 228 (Otto) et 9.2 p. 232 (Diesel) ; Otto : r 8, 300 K, 1 atm, T3 2000 K -> eta 0,51 (0,5096), T4 1878 R. ; Diesel : r 18, 300 K, 0,1 MPa, rc 2 -> T3 1796,6 K (imposée ici), ; eta 0,578, W 617,9 kJ/kg. Air réel CoolProp contre tables T-9.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement idéal gaz parfait : 56.6 % ; Rendement : 51.2 % ; Chaleur admise : 1186 kJ/kg ; Travail net : 606.6 kJ/kg ; Valeurs = 56.6 ; 51.2 ; 1186 ; 606.6 ; Source = Moteur alternatif
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement idéal gaz parfait : 68.7 % ; Rendement : 58.2 % ; Chaleur admise : 1062 kJ/kg ; Travail net : 618.6 kJ/kg ; Rapport de coupure : 1.97 ; Valeurs = 68.7 ; 58.2 ; 1062 ; 618.6 ; 1.97 ; Source = Moteur alternatif

Validation : Example 9.1 p. 228-229 et 9.2 p. 232-234
-----------------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — Example 9.1 p. 228-229 et 9.2 p. 232-234 (clé de registre ``moran_2003``).

**L'exemple publié.** Otto r 8, T3 2000 K ; Diesel r 18, rc 2

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - rendement Otto (-)
     - 0,5096
     - **0,5120**
     - **+0,47 %**
     - ± 0,6 %
   * - rendement Diesel (-)
     - 0,5780
     - **0,5820**
     - **+0,69 %**
     - ± 1 %
   * - travail net Diesel (kJ/kg)
     - 617,9
     - **618,6**
     - **+0,12 %**
     - ± 0,3 %

**Écart connu du modèle, déclaré.** eta +0,4 % (Otto), +0,8 % (Diesel) : air réel CoolProp contre tables T-9.

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
