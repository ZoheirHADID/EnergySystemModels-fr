.. _scene_turbine_vapeur_hp_vers_mp_et_lp_turton_2018_ex_8_6:

Turbine vapeur HP vers MP et LP (Turton 2018 ex. 8.6)
=====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_vapeur_hp_vers_mp_et_lp_turton_2018_ex_8_6.svg
   :alt: Scène Turbine vapeur HP vers MP et LP (Turton 2018 ex. 8.6)
   :align: center
   :width: 589px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 1000 kg/h à 44,3 barg et 400 °C, turbine à 75 % vers 10 barg et vers 6,2 bar.

**Nœuds employés** (9 nœuds, 6 liaisons) : Source ×2, Turbine ×2, Capteur ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Turbine vapeur HP vers MP et LP (Turton 2018 ex. 8.6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** h sortie turbine MP (kJ/kg) : **2 940** (publié : 2 940) ; travail (kWh/t) : 73,54 (publié : 73,60) ; T isentropique (°C) : 212,2 (publié : 212,0). Sur les 5 grandeurs comparées ci-dessous, le plus grand écart est de 0,11 % (travail (kWh/t)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Vapeur HP 44,3 barg, 400 °C (MP 10 barg)
     - Source
     - Temp. effective (°C) = 400.000 ; Pression effective (bar) = 45.313
   * - Turbine HP -> MP 10 barg
     - Turbine
     - Q_turb(kW) = 73.542 ; Temp. isentrop. (°C) = 212.22
   * - Vapeur HP 44,3 barg, 400 °C (LP 160 °C)
     - Source
     - Temp. effective (°C) = 400.000 ; Pression effective (bar) = 45.313
   * - Turbine HP -> LP 160 °C
     - Turbine
     - Q_turb(kW) = 97.404 ; Temp. isentrop. (°C) = 160.00
   * - Référence
     - Libelle
     - Texte = Turton et al. 2018, ch. 8, Example 8.6 p. 231-233 : 1000 kg/h de vapeur à 44,3 barg, ; 400 °C, turbine à 75 % vers 10 barg et vers 160 °C saturé (6,2 bar). ; Publié : 2940,2 kJ/kg et 73,6 kWh ; 2854,8 kJ/kg, 202,4 °C et 97,3 kWh.
   * - Sortie : Turbine HP -> MP 10 barg
     - Capteur
     - 250.4 °C ; 11.01 bar
   * - Sortie : Turbine HP -> LP 160 °C
     - Capteur
     - 202.2 °C ; 6.18 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance : 73.5 kW ; Valeurs = 73.5 ; Source = Turbine
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance : 97.4 kW ; Valeurs = 97.4 ; Source = Turbine

Validation : ch. 8, Example 8.6, p. 231-233
-------------------------------------------

**Source.** R. Turton, J. A. Shaeiwitz, D. Bhattacharyya, W. B. Whiting, *Analysis, Synthesis, and Design of Chemical Processes*, 5e (Prentice Hall / Pearson), ISBN 978-0-13-417740-3, 2018 — ch. 8, Example 8.6, p. 231-233 (clé de registre ``turton_2018``).

**L'exemple publié.** 1000 kg/h à 44,3 barg et 400 °C, turbine à 75 % vers 10 barg et vers 6,2 bar.

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - h sortie turbine MP (kJ/kg)
     - 2 940
     - **2 940**
     - **+0,00 %**
     - ± 0,5000
   * - travail (kWh/t)
     - 73,60
     - **73,54**
     - **−0,08 %**
     - ± 0,2 %
   * - T isentropique (°C)
     - 212,0
     - **212,2**
     - **+0,10 %**
     - ± 0,5000
   * - h sortie turbine LP (kJ/kg)
     - 2 855
     - **2 854**
     - **−0,01 %**
     - ± 0,5000
   * - travail (kWh/t)
     - 97,30
     - **97,40**
     - **+0,11 %**
     - ± 0,2 %

**Écart connu du modèle, déclaré.** Tables de vapeur du livre contre IAPWS-95 : < 0,4 kJ/kg. Le livre écrit 0,75 x 98,14 pour 98,08 kWh isentropiques (coquille sans effet sur 73,6).

**Conclusion.** Relevé du 2026-12-25 : les **5 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
