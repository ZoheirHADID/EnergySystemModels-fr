.. _scene_air_neuf_ashrae_fundamentals_2021_ch_1_ex_2_et_3:

Air neuf (ASHRAE Fundamentals 2021 ch. 1 ex. 2 et 3)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_air_neuf_ashrae_fundamentals_2021_ch_1_ex_2_et_3.svg
   :alt: Scène Air neuf (ASHRAE Fundamentals 2021 ch. 1 ex. 2 et 3)
   :align: center
   :width: 347px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** air saturé 2 °C, 10 m3/s ; air 30 °C 50 % HR

**Nœuds employés** (5 nœuds, 2 liaisons) : Air Supply ×2, AirOutput ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Air neuf (ASHRAE Fundamentals 2021 ch. 1 ex. 2 et 3)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** débit d'air sec (kg/s) : **12,74** (publié : 12,74) ; enthalpie (kJ/kg) : 12,94 (publié : 13,00) ; teneur en eau (g/kg) : 13,31 (publié : 13,30). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 0,44 % (enthalpie (kJ/kg)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air saturé 2 °C, 10 m3/s (ex. 2)
     - Air Supply
     - Teneur en eau (g/kg as) = 4.3640 ; Enthalpie (kJ/kg as) = 12.9430 ; Débit d'air sec (kg/s) = 12.73987
   * - Sortie Air saturé 2
     - AirOutput
     - Humidité absolue (g/kg-as) = 4.36 g/kg-as ; Débit (kg/h) = 46063.7 kg/h ; Pression (bar) = 1.013 bar
   * - Air 30 °C, 50 % HR, 5 m3/s (ex. 3)
     - Air Supply
     - Teneur en eau (g/kg as) = 13.3110 ; Enthalpie (kJ/kg as) = 64.2140 ; Débit d'air sec (kg/s) = 5.70016
   * - Sortie Air 30 °C, 5
     - AirOutput
     - Humidité absolue (g/kg-as) = 13.31 g/kg-as ; Débit (kg/h) = 20793.7 kg/h ; Pression (bar) = 1.013 bar
   * - Référence
     - Libelle
     - Texte = ASHRAE Fundamentals (SI) 2021, ch. 1, p. 1.12 (lectures du diagramme n° 1) ; Ex. 2 : saturé à 2 °C -> W 4,38 g/kg, h 13,0 kJ/kg, 12,74 kg/s d'air sec. ; Ex. 3 : 30 °C, 50 % HR -> W 13,3 g/kg, h 64,3 kJ/kg, v 0,877 m3/kg. ; Le nœud Air Supply calcule ces états par la classe FreshAir.

Validation : ch. 1, Examples 2 et 3 p. 1.12
-------------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-Fundamentals*, 2021 SI, 2021 — ch. 1, Examples 2 et 3 p. 1.12 (clé de registre ``ashrae_fundamentals_2021``).

**L'exemple publié.** air saturé 2 °C, 10 m3/s ; air 30 °C 50 % HR

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - débit d'air sec (kg/s)
     - 12,74
     - **12,74**
     - **−0,00 %**
     - ± 0,3 %
   * - enthalpie (kJ/kg)
     - 13,00
     - **12,94**
     - **−0,44 %**
     - ± 0,5 %
   * - teneur en eau (g/kg)
     - 13,30
     - **13,31**
     - **+0,08 %**
     - ± 0,5 %
   * - enthalpie (kJ/kg)
     - 64,30
     - **64,21**
     - **−0,13 %**
     - ± 0,5 %

**Écart connu du modèle, déclaré.** Écarts de 0,1 à 0,4 % : lectures du diagramme psychrométrique.

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
