.. _scene_roue_de_recuperation_ashrae_2008_ch_25_ex_1:

Roue de recuperation (ASHRAE 2008 ch. 25 ex. 1)
===============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_roue_de_recuperation_ashrae_2008_ch_25_ex_1.svg
   :alt: Scène Roue de recuperation (ASHRAE 2008 ch. 25 ex. 1)
   :align: center
   :width: 647px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** air neuf 35 °C / 20 % HR 4,41 m³/s ; extrait 24 °C / 50 % HR 4,27 m³/s ; efficacités sensible et latente 50 %

**Nœuds employés** (7 nœuds, 5 liaisons) : Air Supply ×2, Capteur air humide ×2, Roue enthalpique, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Roue de recuperation (ASHRAE 2008 ch. 25 ex. 1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** t2, éq. 3a : **29,50** (publié : 29,50) ; t4, éq. 3b : 29,47 (publié : 29,50).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air neuf 35 °C, 20 % HR, 4,41 m³/s
     - Air Supply
     - Teneur en eau (g/kg as) = 6.9870 ; Enthalpie (kJ/kg as) = 53.1390 ; Débit d'air sec (kg/s) = 4.99570
   * - Air extrait 24 °C, 50 % HR, 4,27 m³/s
     - Air Supply
     - Teneur en eau (g/kg as) = 9.2990 ; Enthalpie (kJ/kg as) = 47.8160 ; Débit d'air sec (kg/s) = 4.99779
   * - Roue enthalpique, efficacités 50 %
     - Roue enthalpique
     - Récupération flux 1 (kW) = -13.296 ; T° sortie flux 1 (°C) = 29.50 ; Rendement enthalpique (%) = 50.0
   * - Air neuf soufflé t2 (29,5 °C publié)
     - Capteur air humide
     - 29.50 °C
   * - Air rejeté t4 (29,5 °C publié)
     - Capteur air humide
     - 29.47 °C
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Systems and Equipment 2008 (SI), ch. 25, Example 1 p. 25.3-25.4 ; Efficacités sensible et latente 50 % (ASHRAE Standard 84), débits d'air sec 5,0 kg/s. ; Publié : t2 = t4 = 29,5 °C ; w2 = w4 = 0,00795 kg/kg ; qs 27,5 kW, qL -10,88 kW.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Récupération flux 1 : -13.3 kW ; Valeurs = -13.3 ; Source = Roue enthalpique

Validation : ch. 25, Example 1 p. 25.3-25.4
-------------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-HVAC Systems and Equipment*, 2008 SI, 2008 — ch. 25, Example 1 p. 25.3-25.4 (clé de registre ``ashrae_hvac_systems_equipment_2008``).

**L'exemple publié.** air neuf 35 °C / 20 % HR 4,41 m³/s ; extrait 24 °C / 50 % HR 4,27 m³/s ; efficacités sensible et latente 50 %

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - t2, éq. 3a
     - 29,50
     - **29,50**
     - **+0,00 %**
     - ± 0,0500
   * - t4, éq. 3b
     - 29,50
     - **29,47**
     - **−0,10 %**
     - ± 0,0500

**Écart connu du modèle, déclaré.** Humidités et échange total NON confrontés : l'exemple lit ses états d'entrée sur l'abaque, et ces lectures s'écartent des équations d'ASHRAE Fundamentals ch. 1 (voie d'AHU.air_humide) comme de CoolProp. À 24 °C / 50 % HR : w3 = 0,0088 publié contre 0,0093 calculé ; à 35 °C / 20 % HR : h1 = 54,2 publié contre 53,1. La roue applique exactement la méthode publiée (w2 = w1 - eps (w1 - w3), éq. 5a ; h idem) sur les vraies propriétés : w2 = w4 = 8,14 g/kg (7,95 publié), échange total 13,3 kW (15,5 avec les enthalpies publiées ; 16,62 avec cp = 1 et hfg = 2560, hypothèses de l'énoncé). Mesuré le 06/12/2026.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
