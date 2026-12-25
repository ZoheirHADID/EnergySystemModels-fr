.. _scene_froid_r_134a_ideal_moran_2003_ex_8_5:

Froid R-134a ideal (Moran 2003 ex. 8.5)
=======================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_r_134a_ideal_moran_2003_ex_8_5.svg
   :alt: Scène Froid R-134a ideal (Moran 2003 ex. 8.5)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-134a, 0,08 kg/s, évaporation 0 °C

**Nœuds employés** (11 nœuds, 12 liaisons) : Capteur ×4, Bouclage (recyclage), Compresseur, Condenseur, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid R-134a ideal (Moran 2003 ex. 8.5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance du compresseur (kW) : **1,409** (publié : 1,400) ; puissance frigorifique (tonnes) : 3,700 (publié : 3,670) ; COP : 9,236 (publié : 9,240).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Bouclage
     - Bouclage (recyclage)
     - Résidu relatif (-) = 0.00e+00 ; Itérations = 2 ; Statut = convergé
   * - Compresseur
     - Compresseur
     - Q_comp(kW) = 1.409 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 29.27
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 14.419 ; Tcond(°C) = 26.00
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -0.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 13.010 ; Tevap(°C) = -0.00
   * - Référence
     - Libelle
     - Texte = Moran & Shapiro 2003, Example 8.5 p. 212-213 : R-134a, 0,08 kg/s, évaporation 0 °C, ; condensation 26 °C. ; Publié : W = 1.4 kW ; Q = 3.67 tonnes ; COP = 9.24.
   * - Sortie : Compresseur
     - Capteur
     - 29.3 °C ; 6.85 bar
   * - Sortie : Condenseur
     - Capteur
     - 26.0 °C ; 6.85 bar
   * - Sortie : Détendeur
     - Capteur
     - -0.0 °C ; 2.93 bar
   * - Sortie : Évaporateur
     - Capteur
     - -0.0 °C ; 2.93 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP froid : 9.23 ; Compresseur : 1.41 kW ; Évaporateur : 13.0 kW ; Condenseur : 14.4 kW ; Valeurs = 9.23 ; 1.41 ; 13.0 ; 14.4 ; Source = Compresseur, Evaporateur, Condenseur

Validation : ch. 8, Example 8.5 p. 212-213
------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — ch. 8, Example 8.5 p. 212-213 (clé de registre ``moran_2003``).

**L'exemple publié.** R-134a, 0,08 kg/s, évaporation 0 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance du compresseur (kW)
     - 1,400
     - **1,409**
     - **+0,62 %**
     - ± 1 %
   * - puissance frigorifique (tonnes)
     - 3,670
     - **3,700**
     - **+0,81 %**
     - ± 1 %
   * - COP
     - 9,240
     - **9,236**
     - **−0,04 %**
     - ± 0,3 %

**Écart connu du modèle, déclaré.** Tables R-134a du livre contre CoolProp ; W et Q publiés à 2 ou 3 chiffres.

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
