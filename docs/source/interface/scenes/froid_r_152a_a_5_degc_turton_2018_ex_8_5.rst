.. _scene_froid_r_152a_a_5_degc_turton_2018_ex_8_5:

Froid R-152a a 5 degC (Turton 2018 ex. 8.5)
===========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_r_152a_a_5_degc_turton_2018_ex_8_5.svg
   :alt: Scène Froid R-152a a 5 degC (Turton 2018 ex. 8.5)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Cycle simple au R-152a, 5 °C / 45 °C, compresseur 75 %, 1 GJ/h à l'évaporateur.

**Nœuds employés** (11 nœuds, 12 liaisons) : Capteur ×4, Bouclage (recyclage), Compresseur, Condenseur, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Froid R-152a a 5 degC (Turton 2018 ex. 8.5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance du compresseur (kW) : **64,03** (publié : 63,80) ; condenseur (GJ/h) : 1,231 (publié : 1,230) ; évaporateur (GJ/h) : 1,0000 (publié : 1,000).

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
     - Q_comp(kW) = 64.030 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 66.48
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 341.808 ; Tcond(°C) = 45.00
   * - Détendeur
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = 5.00
   * - Évaporateur
     - Evaporateur
     - Q_evap (kW) = 277.778 ; Tevap(°C) = 5.00
   * - Référence
     - Libelle
     - Texte = Turton et al. 2018, 5e éd., ch. 8, Example 8.5 p. 227-228, Table E8.5 : ; R-152a, évaporation 5 °C, condensation 45 °C, compresseur 75 %, 1 GJ/h froid. ; Publié : W = 63,8 kW ; condenseur 1,23 GJ/h ; refoulement 74,2 °C.
   * - Sortie : Compresseur
     - Capteur
     - 66.5 °C ; 10.37 bar
   * - Sortie : Condenseur
     - Capteur
     - 45.0 °C ; 10.37 bar
   * - Sortie : Détendeur
     - Capteur
     - 5.0 °C ; 3.15 bar
   * - Sortie : Évaporateur
     - Capteur
     - 5.0 °C ; 3.15 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - COP froid : 4.34 ; Compresseur : 64.0 kW ; Évaporateur : 277.8 kW ; Condenseur : 341.8 kW ; Valeurs = 4.34 ; 64.0 ; 277.8 ; 341.8 ; Source = Compresseur, Evaporateur, Condenseur

Validation : ch. 8, Example 8.5, p. 227-228, Table E8.5
-------------------------------------------------------

**Source.** R. Turton, J. A. Shaeiwitz, D. Bhattacharyya, W. B. Whiting, *Analysis, Synthesis, and Design of Chemical Processes*, 5e (Prentice Hall / Pearson), ISBN 978-0-13-417740-3, 2018 — ch. 8, Example 8.5, p. 227-228, Table E8.5 (clé de registre ``turton_2018``).

**L'exemple publié.** Cycle simple au R-152a, 5 °C / 45 °C, compresseur 75 %, 1 GJ/h à l'évaporateur.

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance du compresseur (kW)
     - 63,80
     - **64,03**
     - **+0,36 %**
     - ± 0,5 %
   * - condenseur (GJ/h)
     - 1,230
     - **1,231**
     - **+0,04 %**
     - ± 0,2 %
   * - évaporateur (GJ/h)
     - 1,000
     - **1,0000**
     - **−0,00 %**
     - ± 0,0001 %

**Écart connu du modèle, déclaré.** Refoulement 66,5 °C pour 74,2 °C publiés (-7,7 K) ; pressions 3,148 / 10,368 bar pour 3,19 / 10,41 ; 65,93 kmol/h pour 64,87 (+1,6 %) : équation d'état de référence de CoolProp contre le modèle (non nommé) du simulateur du livre.

**Conclusion.** Relevé du 2026-12-25 : les **3 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
