.. _scene_froid_r_134a_9_bar_moran_2003_ex_8_6:

Froid R-134a 9 bar (Moran 2003 ex. 8.6)
=======================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_r_134a_9_bar_moran_2003_ex_8_6.svg
   :alt: Scène Froid R-134a 9 bar (Moran 2003 ex. 8.6)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** R-134a, 0,08 kg/s, évaporation -10 °C

**Nœuds employés** (11 nœuds, 12 liaisons) : Capteur ×4, Bouclage (recyclage), Compresseur, Condenseur, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid R-134a 9 bar (Moran 2003 ex. 8.6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance du compresseur (kW) : **2,498** (publié : 2,480) ; puissance frigorifique (tonnes) : 3,250 (publié : 3,230) ; COP : 4,575 (publié : 4,570).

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
     - Q_comp(kW) = 2.498 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 41.47
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 13.929 ; Tcond(°C) = 35.53
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -10.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 11.431 ; Tevap(°C) = -10.00
   * - Référence
     - Libelle
     - Texte = Moran & Shapiro 2003, Example 8.6 p. 214-215 : R-134a, 0,08 kg/s, évaporation -10 °C, ; condenseur 9 bar. ; Publié : W = 2.48 kW ; Q = 3.23 tonnes ; COP = 4.57.
   * - Sortie : Compresseur
     - Capteur
     - 41.5 °C ; 9.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 35.5 °C ; 9.00 bar
   * - Sortie : Détendeur
     - Capteur
     - -10.0 °C ; 2.01 bar
   * - Sortie : Évaporateur
     - Capteur
     - -10.0 °C ; 2.01 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP froid : 4.58 ; Compresseur : 2.50 kW ; Évaporateur : 11.4 kW ; Condenseur : 13.9 kW ; Valeurs = 4.58 ; 2.50 ; 11.4 ; 13.9 ; Source = Compresseur, Evaporateur, Condenseur

Validation : ch. 8, Example 8.6 p. 214-215
------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — ch. 8, Example 8.6 p. 214-215 (clé de registre ``moran_2003``).

**L'exemple publié.** R-134a, 0,08 kg/s, évaporation -10 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance du compresseur (kW)
     - 2,480
     - **2,498**
     - **+0,74 %**
     - ± 1 %
   * - puissance frigorifique (tonnes)
     - 3,230
     - **3,250**
     - **+0,63 %**
     - ± 1 %
   * - COP
     - 4,570
     - **4,575**
     - **+0,12 %**
     - ± 0,3 %

**Écart connu du modèle, déclaré.** Tables R-134a du livre contre CoolProp ; W et Q publiés à 2 ou 3 chiffres.

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
