.. _scene_air_humide_humidification_vapeur_ashrae_2021_ex_5:

Air humide - humidification vapeur (ASHRAE 2021 ex. 5)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_air_humide_humidification_vapeur_ashrae_2021_ex_5.svg
   :alt: Scène Air humide - humidification vapeur (ASHRAE 2021 ex. 5)
   :align: center
   :width: 589px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 20 °C sec / 8 °C humide -> point de rosée 13 °C, vapeur 110 °C, 2 kgda/s

**Nœuds employés** (5 nœuds, 3 liaisons) : Air Supply, Humidifier, Capteur air humide, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Air humide - humidification vapeur (ASHRAE 2021 ex. 5)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** t2 : **21,02** (publié : 21,00) ; débit de vapeur (g/s) : 15,16 (publié : 15,00).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air 20 °C sec / 8 °C humide, 2 kg/s d'air sec
     - Air Supply
     - Teneur en eau (g/kg as) = 1.7770 ; Enthalpie (kJ/kg as) = 24.6300 ; Débit d'air sec (kg/s) = 1.99572
   * - Humidificateur vapeur (point de rosée 13 °C)
     - Humidifier
     - débit d'eau g/s = 15.16
   * - t2 (publié 21 °C)
     - Capteur air humide
     - 21.02 °C
   * - Référence
     - Libelle
     - Texte = ASHRAE Handbook Fundamentals 2021 (SI), ch. 1, Example 5 p. 1.15 ; Vapeur saturée 110 °C, point de rosée final 13 °C, 2 kg/s d'air sec. ; Publié : t2 = 21 °C ; vapeur 15,0 g/s.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit d'eau g/s : 15.2 ; Valeurs = 15.2 ; Source = Humidifier

Validation : ch. 1, Example 5 p. 1.15
-------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-Fundamentals*, 2021 SI, 2021 — ch. 1, Example 5 p. 1.15 (clé de registre ``ashrae_fundamentals_2021``).

**L'exemple publié.** 20 °C sec / 8 °C humide -> point de rosée 13 °C, vapeur 110 °C, 2 kgda/s

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - t2
     - 21,00
     - **21,02**
     - **+0,10 %**
     - ± 0,1500
   * - débit de vapeur (g/s)
     - 15,00
     - **15,16**
     - **+1,07 %**
     - ± 1,5 %

**Écart connu du modèle, déclaré.** La classe fige h_vap à 100 °C (2683,4 kJ/kg) au lieu de 110 °C (2691,07) : t2 +0,07 °C, vapeur +0,9 % (story 8-x).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
