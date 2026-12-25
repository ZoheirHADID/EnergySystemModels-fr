.. _scene_tuyere_de_turboreacteur_moran_2003_ex_9_6:

Tuyere de turboreacteur (Moran 2003 ex. 9.6)
============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_tuyere_de_turboreacteur_moran_2003_ex_9_6.svg
   :alt: Scène Tuyere de turboreacteur (Moran 2003 ex. 9.6)
   :align: center
   :width: 616px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** air 77,2 -> 11,8 lbf/in2, tuyère isentrope, entrée au repos

**Nœuds employés** (5 nœuds, 3 liaisons) : Source, Tuyère, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Tuyere de turboreacteur (Moran 2003 ex. 9.6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** vitesse de sortie V5 (m/s) : **924,2** (publié : 924,8).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air 77,2 lbf/in2 (état 4)
     - Source
     - Temp. effective (°C) = 725.800 ; Pression effective (bar) = 5.323
   * - Tuyère isentrope (Ex. 9.6)
     - Tuyère
     - Vitesse sortie (m/s) = 924.23 ; Titre vapeur (-) = 1.000 ; Section requise par le débit amont (m²) = 0.00233127
   * - Référence
     - Libelle
     - Texte = Moran et al., Introduction to Thermal Systems Engineering (2003), Example 9.6 p. 313-315 ; Tuyère isentrope 77,2 -> 11,8 lbf/in2 ; h4 = 449,5, h5 = 265,8 Btu/lb. ; Publié : V5 = 3034 ft/s (924,8 m/s).
   * - Sortie : Tuyère isentrope (Ex. 9.6)
     - Capteur
     - 337.4 °C ; 0.81 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Vitesse sortie : 924.2 m/s ; Écart section saisie / requise : -57.1 % ; Section requise par le débit amont : 0.0023 m² ; Valeurs = 924.2 ; -57.1 ; 0.0023 ; Source = Tuyère

Validation : ch. 9, Example 9.6 p. 313-315
------------------------------------------

**Source.** M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt, *Introduction to Thermal Systems Engineering: Thermodynamics, Fluid Mechanics, and Heat Transfer*, 1re, 2003 — ch. 9, Example 9.6 p. 313-315 (clé de registre ``moran_2003``).

**L'exemple publié.** air 77,2 -> 11,8 lbf/in2, tuyère isentrope, entrée au repos

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - vitesse de sortie V5 (m/s)
     - 924,8
     - **924,2**
     - **−0,06 %**
     - ± 0,2 %

**Écart connu du modèle, déclaré.** -0,06 % : air réel (CoolProp) contre gaz parfait de la Table T-9E.

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
