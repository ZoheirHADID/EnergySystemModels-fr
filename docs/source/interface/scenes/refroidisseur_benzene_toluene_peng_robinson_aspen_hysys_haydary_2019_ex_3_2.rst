.. _scene_refroidisseur_benzene_toluene_peng_robinson_aspen_hysys_haydary_2019_ex_3_2:

Refroidisseur benzene-toluene, Peng-Robinson (Aspen HYSYS, Haydary 2019 ex. 3.2)
================================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_refroidisseur_benzene_toluene_peng_robinson_aspen_hysys_haydary_2019_ex_3_2.svg
   :alt: Scène Refroidisseur benzene-toluene, Peng-Robinson (Aspen HYSYS, Haydary 2019 ex. 3.2)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 6 000 kg/h de benzène-toluène (44 % mol) du point de bulle à 101 kPa jusqu'à 30 °C

**Nœuds employés** (11 nœuds, 8 liaisons) : Source ×2, Heater_Cooler ×2, Sortie ×2, Capteur ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Refroidisseur benzene-toluene, Peng-Robinson (Aspen HYSYS, Haydary 2019 ex. 3.2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance (kW), impliquée par l'eau publiée : **−181,7** (publié : −175,9) ; débit d'eau (kg/h) : 15 631 (publié : 15 130).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Benzène-toluène 44 % mol, point de bulle
     - Source
     - Temp. effective (°C) = 93.863 ; Pression effective (bar) = 1.010
   * - Refroidisseur, bulle -> 30 °C
     - Heater_Cooler
     - Qth(kW) = -181.683 ; Temp. sortie (°C) = 30.00 ; Débit (kg/h) = 6000.000
   * - Sortie 30 °C
     - Sortie
     - Température (°C) = 30.0 °C ; Pression (bar) = 1.010 bar ; Débit (kg/h) = 6000.000 kg/h
   * - Eau de refroidissement 15 °C
     - Source
     - Temp. effective (°C) = 15.000 ; Pression effective (bar) = 1.010
   * - Eau de refroidissement, 15 -> 25 °C
     - Heater_Cooler
     - Qth(kW) = 181.686 ; Temp. sortie (°C) = 25.00 ; Débit (kg/h) = 15631.406
   * - Eau 25 °C
     - Sortie
     - Température (°C) = 25.0 °C ; Pression (bar) = 1.010 bar ; Débit (kg/h) = 15631.406 kg/h
   * - Référence
     - Libelle
     - Texte = Haydary 2019, ch. 3, Example 3.2 p. 67-69, Fig. 3.8 (HYSYS, Peng-Robinson) ; Publié : 15 130 kg/h d'eau 15 -> 25 °C, soit 175,9 kW (enthalpie de l'eau IAPWS). ; Côté eau : puissance du côté chaud reportée (181.686 kW), débit calculé.
   * - Sortie : Refroidisseur, bulle -> 30 °C
     - Capteur
     - 30.0 °C ; 1.01 bar
   * - Sortie : Eau de refroidissement, 15 -> 25 °C
     - Capteur
     - 25.0 °C ; 1.01 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance thermique : -181.7 kW ; Valeurs = -181.7 ; Source = Heater_Cooler
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit : 15631 kg/h ; Valeurs = 15631 ; Source = Heater_Cooler

Validation : ch. 3, Example 3.2 p. 67-69, Fig. 3.8
--------------------------------------------------

**Source.** J. Haydary, *Chemical Process Design and Simulation: Aspen Plus and Aspen HYSYS Applications*, 1re (Wiley / AIChE), 2019 — ch. 3, Example 3.2 p. 67-69, Fig. 3.8 (clé de registre ``haydary_2019``).

**L'exemple publié.** 6 000 kg/h de benzène-toluène (44 % mol) du point de bulle à 101 kPa jusqu'à 30 °C

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance (kW), impliquée par l'eau publiée
     - −175,9
     - **−181,7**
     - **+3,31 %**
     - ± 4 %
   * - débit d'eau (kg/h)
     - 15 130
     - **15 631**
     - **+3,31 %**
     - ± 4 %

**Écart connu du modèle, déclaré.** Q = 181,7 kW pour 175,9 kW impliqués par 15 130 kg/h d'eau : +3,3 % ; eau 15 631 kg/h (+3,3 %). Enthalpie de liquide de la cubique PR de CoolProp ; le traitement de l'eau par HYSYS n'est pas publié (PR des deux côtés : -4,2 %). DOCUMENTÉ, NON CORRIGÉ.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
