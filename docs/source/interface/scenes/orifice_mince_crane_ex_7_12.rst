.. _scene_orifice_mince_crane_ex_7_12:

Orifice mince (Crane ex. 7-12)
==============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_orifice_mince_crane_ex_7_12.svg
   :alt: Scène Orifice mince (Crane ex. 7-12)
   :align: center
   :width: 566px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** orifice mince beta 0,67, Cd 0,6094, conduite 12 in Sch. 40

**Nœuds employés** (5 nœuds, 3 liaisons) : Source_P_h, Orifice, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Orifice mince (Crane ex. 7-12)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** K rapporté à la conduite (-) : **5,838** (publié : 5,840).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Orifice beta 0,67 (Crane 7-12)
     - Orifice
     - Vitesse (m/s) = 6.7899 ; Reynolds (-) = 1229419 ; ζ (-) = 1.17637
   * - Référence
     - Libelle
     - Texte = Crane TP-410 (2009), Example 7-12 p. 7-7, étapes 7 et 10 ; Conduite 12 in Sch. 40 (11,938 in), orifice mince centré, beta = 0,67. ; Cd = C sqrt(1 - beta^4) = 0,6094 (C = 0,682, abaque A-21). ; Publié : K orifice = 5,84 (rapporté à la vitesse en conduite).
   * - Sortie : Orifice beta 0,67 (Crane 7-12)
     - Capteur
     - 15.6 °C ; 1.73 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Reynolds : 1229419 ; Vitesse : 6.79 m/s ; K rapporté à la conduite : 5.84 ; Ζ : 1.18 ; Perte de charge : 27092 Pa ; Valeurs = 1229419 ; 6.79 ; 5.84 ; 1.18 ; 27092 ; Source = Orifice

Validation : Example 7-12 p. 7-7, étapes 7 à 10
-----------------------------------------------

**Source.** Crane Co., *Flow of Fluids Through Valves, Fittings and Pipe*, Technical Paper No. 410, ed. 2009, 2009 — Example 7-12 p. 7-7, étapes 7 à 10 (clé de registre ``crane_tp410``).

**L'exemple publié.** orifice mince beta 0,67, Cd 0,6094, conduite 12 in Sch. 40

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - K rapporté à la conduite (-)
     - 5,840
     - **5,838**
     - **−0,03 %**
     - ± 0,0060

**Écart connu du modèle, déclaré.** K 5,838 pour 5,84 : arrondi de l'ouvrage.

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
