.. _scene_capteur_solaire_plan_kalogirou_2014_ex_4_2:

Capteur solaire plan (Kalogirou 2014 ex. 4.2)
=============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_capteur_solaire_plan_kalogirou_2014_ex_4_2.svg
   :alt: Scène Capteur solaire plan (Kalogirou 2014 ex. 4.2)
   :align: center
   :width: 564px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** capteur plan 2 m2, base Ti, 12 h solaire

**Nœuds employés** (5 nœuds, 3 liaisons) : Source_P_h, Capteur solaire thermique, Libelle, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Capteur solaire plan (Kalogirou 2014 ex. 4.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance utile (kW) : **1,241** (publié : 1,239).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Capteur plan 2 m2, 12 h (Kalogirou 4.2)
     - Capteur solaire thermique
     - Puissance utile (kW) = 1.241 ; Rendement instantané (-) = 0.653 ; T° sortie (°C) = 59.90
   * - Référence
     - Libelle
     - Texte = Kalogirou, Solar Energy Engineering 2e éd. (2014), Example 4.2 p. 244-245 ; eta = 0,76 Ktheta - 5,6 (Ti - Ta)/Gt, base Ti (ISO 9806-1), 2 m2, Ti 50 °C. ; 12 h solaire : Ta 35 °C, Gt 950 W/m2, Ktheta 0,976 (Table 4.4). ; Publié : 4 460,8 kJ dans l'heure (1,2391 kW ; DT/Gt arrondi à 0,016).
   * - Sortie : Capteur plan 2 m2, 12 h (Kalogirou 4.2)
     - Capteur
     - 59.9 °C ; 2.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement instantané : 65.3 % ; Puissance utile : 1.24 kW ; Valeurs = 65.3 ; 1.24 ; Source = Capteur solaire thermique

Validation : Example 4.2 p. 244-245, Table 4.4
----------------------------------------------

**Source.** S. A. Kalogirou, *Solar Energy Engineering: Processes and Systems*, 2e ed., Academic Press / Elsevier, 2014 — Example 4.2 p. 244-245, Table 4.4 (clé de registre ``kalogirou_2014``).

**L'exemple publié.** capteur plan 2 m2, base Ti, 12 h solaire

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance utile (kW)
     - 1,239
     - **1,241**
     - **+0,15 %**
     - ± 0,3 %

**Écart connu du modèle, déclaré.** +0,18 % : l'ouvrage arrondit DT/Gt à 0,016 (15/950 = 0,01579).

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
