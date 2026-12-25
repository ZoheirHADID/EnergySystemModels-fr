.. _scene_cycle_de_rankine_reel_moran_2003_ex_8_2:

Cycle de Rankine reel (Moran 2003 ex. 8.2)
==========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cycle_de_rankine_reel_moran_2003_ex_8_2.svg
   :alt: Scène Cycle de Rankine reel (Moran 2003 ex. 8.2)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** idem 8.1, rendements isentropiques de la turbine et de la pompe 85 %

**Nœuds employés** (11 nœuds, 13 liaisons) : Capteur ×4, Bouclage (recyclage), Pompe, Evaporateur, Turbine, Condenseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Cycle de Rankine reel (Moran 2003 ex. 8.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** rendement thermique : **0,3143** (publié : 0,3140) ; débit de vapeur pour 100 MW (kg/h) : 444 684 (publié : 444 900) ; chaleur fournie (MW) : 318,1 (publié : 318,2). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 0,11 % (rendement thermique).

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
     - Débit de fonctionnement (m³/h) = 3.631 ; Puissance à l'arbre (kW) = 9.466 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Chaudière
     - Evaporateur
     - Q_evap (kW) = 2575.377 ; Tevap(°C) = 295.01
   * - Turbine
     - Turbine
     - Q_turb(kW) = 819.030 ; Temp. isentrop. (°C) = 41.51
   * - Condenseur
     - Condenseur
     - Q_cond (kW) = 1765.814 ; Tcond(°C) = 41.51
   * - Référence
     - Libelle
     - Texte = Moran & Shapiro, Fundamentals of Engineering Thermodynamics 5e éd. (2003), ; Example 8.2 p. 196-197 : turbine et pompe à 85 %, vapeur saturée 8 MPa, condenseur 0,008 MPa, 100 MW nets. ; Publié : rendement 31,4 % ; 4,449e5 kg/h ; Q fourni 318,2 MW ; Q cédé 218,2 MW.
   * - Sortie : Pompe
     - Capteur
     - 42.1 °C ; 80.00 bar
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
     - Rendement du cycle : 31.4 % ; Turbine : 819.0 kW ; Chaudière : 2575 kW ; Condenseur : 1766 kW ; Pompe, puissance à l'arbre : 9.47 kW ; Pompe, débit de fonctionnement : 3.63 m³/h ; Valeurs = 31.4 ; 819.0 ; 2575 ; 1766 ; 9.47 ; 3.63 ; Source = Turbine, Evaporateur, Condenseur, Pompe

Validation : ch. 8, Example 8.2 p. 196-197
------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — ch. 8, Example 8.2 p. 196-197 (clé de registre ``moran_2003``).

**L'exemple publié.** idem 8.1, rendements isentropiques de la turbine et de la pompe 85 %

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - rendement thermique
     - 0,3140
     - **0,3143**
     - **+0,11 %**
     - ± 0,0010
   * - débit de vapeur pour 100 MW (kg/h)
     - 444 900
     - **444 684**
     - **−0,05 %**
     - ± 0,1 %
   * - chaleur fournie (MW)
     - 318,2
     - **318,1**
     - **−0,03 %**
     - ± 0,1 %
   * - chaleur cédée au condenseur (MW)
     - 218,2
     - **218,1**
     - **−0,04 %**
     - ± 0,1 %

**Écart connu du modèle, déclaré.** Tables de vapeur du livre contre CoolProp (IAPWS-95) : < 0,1 %.

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
