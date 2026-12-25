.. _scene_recuperateur_a_plaques_ashrae_hvac_2008_ch_25_ex_4:

Récupérateur à plaques (ASHRAE HVAC 2008 ch. 25 ex. 4)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_recuperateur_a_plaques_ashrae_hvac_2008_ch_25_ex_4.svg
   :alt: Scène Récupérateur à plaques (ASHRAE HVAC 2008 ch. 25 ex. 4)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** récupération sensible en hiver, efficacité 60 %

**Nœuds employés** (9 nœuds, 7 liaisons) : Air Supply ×2, AirOutput ×2, Capteur air humide ×2, Récupérateur à plaques, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Récupérateur à plaques (ASHRAE HVAC 2008 ch. 25 ex. 4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance récupérée (kW) : **148,9** (publié : 148,0) ; air neuf préchauffé (°C) : 6,600 (publié : 6,700).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air neuf -18 °C, 60 % HR, 6 kg/s
     - Air Supply
     - Teneur en eau (g/kg as) = 0.4600 ; Enthalpie (kJ/kg as) = -16.9730 ; Débit d'air sec (kg/s) = 6.01291
   * - Air extrait 23 °C, 10 % HR, 6 kg/s
     - Air Supply
     - Teneur en eau (g/kg as) = 1.7300 ; Enthalpie (kJ/kg as) = 27.5390 ; Débit d'air sec (kg/s) = 6.01288
   * - Récupérateur à plaques
     - Récupérateur à plaques
     - Récupération (kW) = 148.934 ; T° sortie air neuf (°C) = 6.60 ; Efficacité effective (%) = 60.0
   * - Air neuf préchauffé
     - AirOutput
     - Humidité absolue (g/kg-as) = 0.46 g/kg-as ; Débit (kg/h) = 21656.4 kg/h ; Pression (bar) = 1.013 bar
   * - Air rejeté
     - AirOutput
     - Humidité absolue (g/kg-as) = 1.73 g/kg-as ; Débit (kg/h) = 21683.8 kg/h ; Pression (bar) = 1.013 bar
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Systems and Equipment (SI) 2008, ch. 25, Example 4 p. 25.18 ; Efficacité 60 %, débits égaux : q = 148 kW, air neuf 6,7 °C, air rejeté -1,7 °C (cp = 1 du livre).
   * - Sortie : Récupérateur à plaques
     - Capteur air humide
     - 6.6 °C ; 8 % HR
   * - Sortie : Récupérateur à plaques
     - Capteur air humide
     - -1.5 °C ; 52 % HR
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Récupération : 148.9 kW ; Valeurs = 148.9 ; Source = Récupérateur à plaques

Validation : ch. 25, Example 4 p. 25.18
---------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-HVAC Systems and Equipment*, 2008 SI, 2008 — ch. 25, Example 4 p. 25.18 (clé de registre ``ashrae_hvac_systems_equipment_2008``).

**L'exemple publié.** récupération sensible en hiver, efficacité 60 %

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance récupérée (kW)
     - 148,0
     - **148,9**
     - **+0,63 %**
     - ± 1 %
   * - air neuf préchauffé (°C)
     - 6,700
     - **6,600**
     - **−1,49 %**
     - ± 0,1500

**Écart connu du modèle, déclaré.** t2 6,60 pour 6,7 (q arrondi à 148 kW dans le livre) ; q +0,4 %.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
