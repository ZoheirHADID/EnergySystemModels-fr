.. _scene_refroidisseur_evaporatif_indirect_ashrae_2008_ch_40_fig_5:

Refroidisseur evaporatif indirect (ASHRAE 2008 ch. 40 fig. 5)
=============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_refroidisseur_evaporatif_indirect_ashrae_2008_ch_40_fig_5.svg
   :alt: Scène Refroidisseur evaporatif indirect (ASHRAE 2008 ch. 40 fig. 5)
   :align: center
   :width: 587px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** air neuf 39 / 21,1 °C, reprise 17 °C humide, sortie 23 °C sec

**Nœuds employés** (5 nœuds, 3 liaisons) : Air Supply, Refroidisseur évaporatif, Capteur air humide, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Refroidisseur evaporatif indirect (ASHRAE 2008 ch. 40 fig. 5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** T humide de sortie (résultat, publiée au dixième) : **15,85** (publié : 15,80) ; T sèche de sortie (imposée par l'efficacité déduite) : 23,00 (publié : 23,00).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air neuf 39 °C sec / 21,1 °C humide
     - Air Supply
     - Teneur en eau (g/kg as) = 8.2980 ; Enthalpie (kJ/kg as) = 60.5890 ; Débit d'air sec (kg/s) = 1.11597
   * - Refroidisseur indirect (WBDE 16/22, reprise 17 °C humide)
     - Refroidisseur évaporatif
     - T sortie (°C) = 23.00 ; T humide entrée / sortie (°C) = 21.10 / 15.85 ; HR sortie (%) = 47.5
   * - T sortie (23 °C publié)
     - Capteur air humide
     - 23.00 °C
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Systems and Equipment 2008 (SI), ch. 40, Fig. 5 p. 40.3-40.4 ; Air neuf 39 / 21,1 °C refroidi indirectement par de l'air de reprise à ; 17 °C humide. Publié : 23 °C sec, 15,8 °C humide en sortie.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance sensible : -18.2 kW ; HR sortie : 47.5 % ; Valeurs = -18.2 ; 47.5 ; Source = Refroidisseur évaporatif

Validation : ch. 40, Fig. 5 p. 40.3-40.4
----------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-HVAC Systems and Equipment*, 2008 SI, 2008 — ch. 40, Fig. 5 p. 40.3-40.4 (clé de registre ``ashrae_hvac_systems_equipment_2008``).

**L'exemple publié.** air neuf 39 / 21,1 °C, reprise 17 °C humide, sortie 23 °C sec

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - T humide de sortie (résultat, publiée au dixième)
     - 15,80
     - **15,85**
     - **+0,32 %**
     - ± 0,0600
   * - T sèche de sortie (imposée par l'efficacité déduite)
     - 23,00
     - **23,00**
     - **+0,00 %**
     - ± 0,0100

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
