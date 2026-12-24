.. _scene_diffuseur_de_turboreacteur_moran_2003_ex_9_6:

Diffuseur de turboreacteur (Moran 2003 ex. 9.6)
===============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_diffuseur_de_turboreacteur_moran_2003_ex_9_6.svg
   :alt: Scène Diffuseur de turboreacteur (Moran 2003 ex. 9.6)
   :align: center
   :width: 561px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** air 11,8 lbf/in2, 430 degR, 909,3 ft/s, diffuseur isentrope jusqu'au repos

**Nœuds employés** (4 nœuds, 2 liaisons) : Source, Diffuseur, Libelle, Capteur.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Diffuseur de turboreacteur (Moran 2003 ex. 9.6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** pression d'arrêt p1 (bar) : **1,368** (publié : 1,364).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air 11,8 lbf/in2, 430 degR
     - Source
     - Temp. effective (°C) = -34.261 ; Pression effective (bar) = 0.814
   * - Diffuseur isentrope (Ex. 9.6)
     - Diffuseur
     - Pression sortie (bar) = 1.3683 ; Enthalpie isentr. sortie (kJ/kg) = 403.31
   * - Référence
     - Libelle
     - Texte = Moran et al., Introduction to Thermal Systems Engineering (2003), Example 9.6 p. 313-314 ; Air à 11,8 lbf/in2, 430 degR, 909,3 ft/s ralenti jusqu'au repos, isentrope. ; Publié : p1 = 19,79 lbf/in2 (1,3645 bar) ; h1 - ha = 16,5 Btu/lb.
   * - Sortie : Diffuseur isentrope (Ex. 9.6)
     - Capteur
     - 4.1 °C ; 1.37 bar

Validation : ch. 9, Example 9.6 p. 313-314
------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — ch. 9, Example 9.6 p. 313-314 (clé de registre ``moran_2003``).

**L'exemple publié.** air 11,8 lbf/in2, 430 degR, 909,3 ft/s, diffuseur isentrope jusqu'au repos

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - pression d'arrêt p1 (bar)
     - 1,364
     - **1,368**
     - **+0,28 %**
     - ± 0,4 %

**Écart connu du modèle, déclaré.** +0,28 % : air réel (CoolProp) contre gaz parfait et interpolation de la Table T-9E.

**Conclusion.** Relevé du 2026-12-24 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
