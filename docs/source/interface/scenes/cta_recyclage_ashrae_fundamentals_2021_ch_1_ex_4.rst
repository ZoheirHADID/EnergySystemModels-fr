.. _scene_cta_recyclage_ashrae_fundamentals_2021_ch_1_ex_4:

CTA recyclage (ASHRAE Fundamentals 2021 ch. 1 ex. 4)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cta_recyclage_ashrae_fundamentals_2021_ch_1_ex_4.svg
   :alt: Scène CTA recyclage (ASHRAE Fundamentals 2021 ch. 1 ex. 4)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** mélange de 2 m3/s d'air neuf et 6,25 m3/s d'air recyclé

**Nœuds employés** (7 nœuds, 5 liaisons) : Air Supply ×2, CTA recyclage air, AirOutput, Libelle, Capteur air humide, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > CTA recyclage (ASHRAE Fundamentals 2021 ch. 1 ex. 4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** température du mélange (°C) : **19,63** (publié : 19,50) ; taux de recyclage en volume (%) : 75,76 (publié : 75,76).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air neuf 4 °C / 2 °C humide, 2 m3/s
     - Air Supply
     - Teneur en eau (g/kg as) = 3.5550 ; Enthalpie (kJ/kg as) = 12.9420 ; Débit d'air sec (kg/s) = 2.53286
   * - Air recyclé 25 °C, 50 % HR, 6,25 m3/s
     - Air Supply
     - Teneur en eau (g/kg as) = 9.8820 ; Enthalpie (kJ/kg as) = 50.3240 ; Débit d'air sec (kg/s) = 7.28401
   * - Caisson de mélange
     - CTA recyclage air
     - Température soufflage (°C) = 19.63 ; Humidité soufflage (%) = 58.03 ; Débit soufflage (kg/s) = 9.8979
   * - Air mélangé
     - AirOutput
     - Humidité absolue (g/kg-as) = 8.25 g/kg-as ; Débit (kg/h) = 35632.3 kg/h ; Pression (bar) = 1.013 bar
   * - Référence
     - Libelle
     - Texte = ASHRAE Fundamentals (SI) 2021, ch. 1, Example 4 p. 1.14 (mélange adiabatique) ; Publiés, lus à la règle sur le diagramme : t3 = 19,5 °C, t3\* = 14,6 °C ; rapport 0,742.
   * - Sortie : Caisson de mélange
     - Capteur air humide
     - 19.6 °C ; 58 % HR
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit soufflage : 9.90 kg/s ; Taux recyclage : 75.8 % ; Valeurs = 9.90 ; 75.8 ; Source = CTA recyclage air

Validation : ch. 1, Example 4 p. 1.14
-------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-Fundamentals*, 2021 SI, 2021 — ch. 1, Example 4 p. 1.14 (clé de registre ``ashrae_fundamentals_2021``).

**L'exemple publié.** mélange de 2 m3/s d'air neuf et 6,25 m3/s d'air recyclé

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - température du mélange (°C)
     - 19,50
     - **19,63**
     - **+0,67 %**
     - ± 0,2000
   * - taux de recyclage en volume (%)
     - 75,76
     - **75,76**
     - **+0,00 %**
     - ± 0,0100

**Écart connu du modèle, déclaré.** +0,13 K : lecture du diagramme à la règle.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
