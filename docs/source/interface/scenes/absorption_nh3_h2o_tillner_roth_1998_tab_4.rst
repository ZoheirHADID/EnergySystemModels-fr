.. _scene_absorption_nh3_h2o_tillner_roth_1998_tab_4:

Absorption NH3-H2O (Tillner-Roth 1998 tab. 4)
=============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_absorption_nh3_h2o_tillner_roth_1998_tab_4.svg
   :alt: Scène Absorption NH3-H2O (Tillner-Roth 1998 tab. 4)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** NH3-H2O, absorbeur 20 °C / 150,56 kPa, générateur 110 °C / 693,71 kPa, échangeur 80 %, 1 kg/min de NH3

**Nœuds employés** (22 nœuds, 28 liaisons) : Capteur ×10, Bouclage solution ×2, Absorbeur, Pompe de solution, Échangeur de solution (SHE), Générateur (désorbeur), Détendeur de solution, Condenseur, Détendeur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Absorption NH3-H2O (Tillner-Roth 1998 tab. 4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** fraction massique NH3, solution riche : **0,4019** (publié : 0,4000) ; fraction massique NH3, solution pauvre : 0,1971 (publié : 0,2000).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Échangeur de solution
     - Capteur
     - 71.8 °C ; 6.94 bar
   * - Sortie : Échangeur de solution
     - Capteur
     - 38.4 °C ; 6.94 bar
   * - Sortie : Générateur
     - Capteur
     - 110.0 °C ; 6.94 bar
   * - Sortie : Générateur
     - Capteur
     - 13.5 °C ; 6.94 bar
   * - Sortie : Détendeur solution
     - Capteur
     - 38.4 °C ; 1.51 bar
   * - Sortie : Condenseur
     - Capteur
     - 13.5 °C ; 6.94 bar
   * - Sortie : Détendeur réfrigérant
     - Capteur
     - -25.1 °C ; 1.51 bar
   * - Sortie : Évaporateur
     - Capteur
     - -25.1 °C ; 1.51 bar
   * - Sortie : Absorbeur
     - Capteur
     - 20.0 °C ; 1.51 bar
   * - Sortie : Pompe solution
     - Capteur
     - 20.1 °C ; 6.94 bar

Validation : Table 4 p. 79 et 82 (propriétés : Pátek & Klomfar 1995 éq. 6, 9, 10)
---------------------------------------------------------------------------------

**Source.** R. Tillner-Roth, D. G. Friend, *A Helmholtz free energy formulation of the thermodynamic properties of the mixture {water + ammonia}*, Journal of Physical and Chemical Reference Data 27(1), p. 63-96, 1998 — Table 4 p. 79 et 82 (propriétés : Pátek & Klomfar 1995 éq. 6, 9, 10) (clé de registre ``tillner_roth_friend_1998``).

**L'exemple publié.** NH3-H2O, absorbeur 20 °C / 150,56 kPa, générateur 110 °C / 693,71 kPa, échangeur 80 %, 1 kg/min de NH3

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - fraction massique NH3, solution riche
     - 0,4000
     - **0,4019**
     - **+0,47 %**
     - ± 0,0050
   * - fraction massique NH3, solution pauvre
     - 0,2000
     - **0,1971**
     - **−1,45 %**
     - ± 0,0050

**Écart connu du modèle, déclaré.** Pátek & Klomfar contre Tillner-Roth : T de bulle à 0,3 K (20 °C) et 0,7 K (110 °C), soit 1,9e-3 et 2,9e-3 en fraction massique.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
