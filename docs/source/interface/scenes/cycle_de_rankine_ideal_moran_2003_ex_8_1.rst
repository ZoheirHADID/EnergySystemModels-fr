.. _scene_cycle_de_rankine_ideal_moran_2003_ex_8_1:

Cycle de Rankine ideal (Moran 2003 ex. 8.1)
===========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cycle_de_rankine_ideal_moran_2003_ex_8_1.svg
   :alt: Scène Cycle de Rankine ideal (Moran 2003 ex. 8.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** vapeur saturée 8 MPa, condenseur 0,008 MPa, 100 MW nets, cycle idéal

**Nœuds employés** (11 nœuds, 13 liaisons) : Capteur ×4, Bouclage (recyclage), Pompe, Evaporateur, Turbine, Condenseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Cycle de Rankine ideal (Moran 2003 ex. 8.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** rendement thermique : **0,3708** (publié : 0,3710) ; débit de vapeur pour 100 MW (kg/h) : 376 759 (publié : 377 000) ; chaleur fournie (MW) : 269,7 (publié : 269,8). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 0,064 % (débit de vapeur pour 100 MW (kg/h)).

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
   * - Pompe
     - Pompe
     - Débit de fonctionnement (m³/h) = 3.631 ; Puissance à l'arbre (kW) = 8.046 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Chaudière
     - Evaporateur
     - Q_evap (kW) = 2576.797 ; Tevap(°C) = 295.01
   * - Turbine
     - Turbine
     - Q_turb(kW) = 963.564 ; Temp. isentrop. (°C) = 41.51
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 1621.279 ; Tcond(°C) = 41.51
   * - Référence
     - Libelle
     - Texte = Moran & Shapiro, Fundamentals of Engineering Thermodynamics 5e éd. (2003), ; Example 8.1 p. 191-193 : cycle idéal, vapeur saturée 8 MPa, condenseur 0,008 MPa, 100 MW nets. ; Publié : rendement 37,1 % ; 3,77e5 kg/h ; Q fourni 269,77 MW ; Q cédé 169,75 MW.
   * - Sortie : Pompe
     - Capteur
     - 41.8 °C ; 80.00 bar
   * - Sortie : Chaudière
     - Capteur
     - 295.0 °C ; 80.00 bar
   * - Sortie : Turbine
     - Capteur
     - 41.5 °C ; 0.08 bar
   * - Sortie : Condenseur
     - Capteur
     - 41.5 °C ; 0.08 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement du cycle : 37.1 % ; Turbine : 963.6 kW ; Chaudière : 2577 kW ; Condenseur : 1621 kW ; Pompe, puissance à l'arbre : 8.05 kW ; Pompe, débit de fonctionnement : 3.63 m³/h ; Valeurs = 37.1 ; 963.6 ; 2577 ; 1621 ; 8.05 ; 3.63 ; Source = Turbine, Evaporateur, Condenseur, Pompe

Validation : ch. 8, Example 8.1 p. 191-193
------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — ch. 8, Example 8.1 p. 191-193 (clé de registre ``moran_2003``).

**L'exemple publié.** vapeur saturée 8 MPa, condenseur 0,008 MPa, 100 MW nets, cycle idéal

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - rendement thermique
     - 0,3710
     - **0,3708**
     - **−0,05 %**
     - ± 0,0010
   * - débit de vapeur pour 100 MW (kg/h)
     - 377 000
     - **376 759**
     - **−0,06 %**
     - ± 0,1 %
   * - chaleur fournie (MW)
     - 269,8
     - **269,7**
     - **−0,04 %**
     - ± 0,1 %
   * - chaleur cédée au condenseur (MW)
     - 169,8
     - **169,7**
     - **−0,04 %**
     - ± 0,1 %

**Écart connu du modèle, déclaré.** Tables de vapeur du livre contre CoolProp (IAPWS-95) : < 0,1 %.

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
