.. _scene_ballon_melange_kalogirou_2014_ex_5_2:

Ballon melange (Kalogirou 2014 ex. 5.2)
=======================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_ballon_melange_kalogirou_2014_ex_5_2.svg
   :alt: Scène Ballon melange (Kalogirou 2014 ex. 5.2)
   :align: center
   :width: 584px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** ballon 500 kg, UA 12 W/K, 1re heure (Qu 0, Ql 12 MJ)

**Nœuds employés** (5 nœuds, 3 liaisons) : Source_P_h, Ballon de stockage, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Ballon melange (Kalogirou 2014 ex. 5.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** température du ballon après 1 h (°C) : **38,81** (publié : 38,70).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Ballon 500 kg, 5 h (Kalogirou 5.2)
     - Ballon de stockage
     - T° ballon (°C) = 38.81 ; Puissance stockage (kW) = -3.594
   * - Référence
     - Libelle
     - Texte = Kalogirou, Solar Energy Engineering 2e éd. (2014), Example 5.2 p. 286-287 ; Ballon mélangé 500 kg, UA 12 W/K, local 20 °C, 45 °C au départ. ; 1re heure : Qu = 0, Ql = 12 MJ -> Q_in = -3 333,3 W. ; Publié (Euler horaire) : 38,7 °C ; solution exacte de la classe : 38,81 °C.
   * - Sortie : Ballon 500 kg, 5 h (Kalogirou 5.2)
     - Capteur
     - 38.8 °C ; 2.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance stockage : -3.59 kW ; Valeurs = -3.59 ; Source = Ballon de stockage

Validation : Example 5.2 p. 286-287, Table 5.3
----------------------------------------------

**Source.** S. A. Kalogirou, *Solar Energy Engineering: Processes and Systems*, 2e ed., Academic Press / Elsevier, 2014 — Example 5.2 p. 286-287, Table 5.3 (clé de registre ``kalogirou_2014``).

**L'exemple publié.** ballon 500 kg, UA 12 W/K, 1re heure (Qu 0, Ql 12 MJ)

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - température du ballon après 1 h (°C)
     - 38,70
     - **38,81**
     - **+0,28 %**
     - ± 0,1500

**Écart connu du modèle, déclaré.** +0,11 K : solution exacte contre Euler explicite horaire de l'ouvrage.

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
