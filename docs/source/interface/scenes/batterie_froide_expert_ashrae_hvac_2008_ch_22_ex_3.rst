.. _scene_batterie_froide_expert_ashrae_hvac_2008_ch_22_ex_3:

Batterie froide expert (ASHRAE HVAC 2008 ch. 22 ex. 3)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_batterie_froide_expert_ashrae_hvac_2008_ch_22_ex_3.svg
   :alt: Scène Batterie froide expert (ASHRAE HVAC 2008 ch. 22 ex. 3)
   :align: center
   :width: 578px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** air 27 °C / 19,5 °C humide, 3,84 kg/s, sortie saturée 13,5 °C

**Nœuds employés** (5 nœuds, 3 liaisons) : Air Supply, Cooling Coil Expert, Libelle, Capteur air humide, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Batterie froide expert (ASHRAE HVAC 2008 ch. 22 ex. 3)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance froide (kW), 67,6 kW publiés : **−67,45** (publié : −67,60) ; température de sortie (°C) : 13,58 (publié : 13,50).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air 27 °C, 11,2 g/kg, 3,84 kg/s sec
     - Air Supply
     - Teneur en eau (g/kg as) = 11.2000 ; Enthalpie (kJ/kg as) = 55.7360 ; Débit d'air sec (kg/s) = 3.84000
   * - Batterie expert, sortie saturée (ASHRAE Ex. 3)
     - Cooling Coil Expert
     - Qth(kW) = -67.453 ; Efficacité = 0.2885 ; Facteur bypass = 0.7115
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Systems and Equipment (SI) 2008, ch. 22, Example 3 p. 22.13 ; Air standard 3,2 m3/s (3,84 kg/s), 27 °C sec / 19,5 °C humide, W1 11,2 g/kg. ; Sortie supposée saturée : 13,5 °C, W2 9,7 g/kg, ha2 38,0 kJ/kg. ; Publié : qt = 67,6 kW (eau condensée déduite).
   * - Sortie : Batterie expert, sortie saturée (ASHRAE Ex. 3)
     - Capteur air humide
     - 13.6 °C ; 100 % HR
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Efficacité : 28.8 % ; Puissance thermique : -67.5 kW ; Facteur bypass : 0.712 ; Valeurs = 28.8 ; -67.5 ; 0.712 ; Source = Cooling Coil Expert

Validation : ch. 22, Example 3 p. 22.13
---------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-HVAC Systems and Equipment*, 2008 SI, 2008 — ch. 22, Example 3 p. 22.13 (clé de registre ``ashrae_hvac_systems_equipment_2008``).

**L'exemple publié.** air 27 °C / 19,5 °C humide, 3,84 kg/s, sortie saturée 13,5 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance froide (kW), 67,6 kW publiés
     - −67,60
     - **−67,45**
     - **−0,22 %**
     - ± 0,5 %
   * - température de sortie (°C)
     - 13,50
     - **13,58**
     - **+0,59 %**
     - ± 0,1000

**Écart connu du modèle, déclaré.** Q -0,2 % : eau condensée non comptée par la classe, enthalpies lues sur le diagramme.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
