.. _scene_batterie_froide_seche_ashrae_2008_ch_22_ex_1:

Batterie froide seche (ASHRAE 2008 ch. 22 ex. 1)
================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_batterie_froide_seche_ashrae_2008_ch_22_ex_1.svg
   :alt: Scène Batterie froide seche (ASHRAE 2008 ch. 22 ex. 1)
   :align: center
   :width: 585px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** air standard 4,2 m3/s refroidi de 29,5 à 24 °C, batterie sèche

**Nœuds employés** (5 nœuds, 3 liaisons) : Air Supply, Cooling Coil Sensible, Libelle, Capteur air humide, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Batterie froide seche (ASHRAE 2008 ch. 22 ex. 1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance sensible (kW, négative en froid) : **−27,89** (publié : −27,72).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air standard 4,2 m3/s (5,04 kg/s), 29,5 °C
     - Air Supply
     - Teneur en eau (g/kg as) = 0.0000 ; Enthalpie (kJ/kg as) = 29.6770 ; Débit d'air sec (kg/s) = 5.04000
   * - Batterie froide sèche -> 24 °C
     - Cooling Coil Sensible
     - Qth(kW) = -27.886
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Systems and Equipment 2008 (SI), ch. 22, Example 1 p. 22.8 ; Air standard 4,2 m3/s (1,20 kg/m3) refroidi de 29,5 à 24 °C, sans déshumidification. ; Publié : q_td = 1000 x 1,20 x 1,4 x 3 x 1,0 x 5,5 = 27 700 W.
   * - Sortie : Batterie froide sèche -> 24 °C
     - Capteur air humide
     - 24.0 °C ; 0 % HR
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance thermique : -27.9 kW ; Valeurs = -27.9 ; Source = Cooling Coil Sensible

Validation : ch. 22, Example 1 p. 22.8
--------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-HVAC Systems and Equipment*, 2008 SI, 2008 — ch. 22, Example 1 p. 22.8 (clé de registre ``ashrae_hvac_systems_equipment_2008``).

**L'exemple publié.** air standard 4,2 m3/s refroidi de 29,5 à 24 °C, batterie sèche

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance sensible (kW, négative en froid)
     - −27,72
     - **−27,89**
     - **+0,60 %**
     - ± 1 %

**Écart connu du modèle, déclaré.** cp de l'exemple arrondi à 1,0 kJ/(kg.K) ; la classe utilise l'enthalpie de l'air humide (1,006 pour W = 0) : +0,6 %.

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
