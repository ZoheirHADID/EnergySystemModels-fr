.. _scene_batterie_froide_a_sortie_imposee_trott_2000_ex_24_8_ashrae_2008_ch_22_ex_2:

Batterie froide a sortie imposee (Trott 2000 ex. 24.8, ASHRAE 2008 ch. 22 ex. 2)
================================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_batterie_froide_a_sortie_imposee_trott_2000_ex_24_8_ashrae_2008_ch_22_ex_2.svg
   :alt: Scène Batterie froide a sortie imposee (Trott 2000 ex. 24.8, ASHRAE 2008 ch. 22 ex. 2)
   :align: center
   :width: 587px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** ADP 7 °C, contact 0,78, 24 -> 10,7 °C ; batterie sèche 35 °C, Ea 0,441, 46 600 W

**Nœuds employés** (9 nœuds, 6 liaisons) : Air Supply ×2, Batterie froide (Tc) ×2, Capteur air humide ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Batterie froide a sortie imposee (Trott 2000 ex. 24.8, ASHRAE 2008 ch. 22 ex. 2)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** facteur de contact (10,7 °C publié arrondi : 0,7824) : **0,7824** (publié : 0,7800) ; facteur de bypass = 1 - contact : 0,2176 (publié : 0,2200) ; puissance sensible (kW), 46 600 W publié : −46,85 (publié : −46,57). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 1,1 % (facteur de bypass = 1 - contact).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air 24 °C, 8 g/kg
     - Air Supply
     - Teneur en eau (g/kg as) = 7.9990 ; Enthalpie (kJ/kg as) = 44.5070 ; Débit d'air sec (kg/s) = 1.17286
   * - Batterie ADP 7 °C -> 10,7 °C (Trott Ex. 24.8)
     - Batterie froide (Tc)
     - Puissance (kW) = -15.925 ; T° sortie (°C) = 10.70 ; HR sortie (%) = 100.0
   * - Air standard 4,8 kg/s, 35 °C
     - Air Supply
     - Teneur en eau (g/kg as) = 0.0000 ; Enthalpie (kJ/kg as) = 35.2100 ; Débit d'air sec (kg/s) = 4.80000
   * - Batterie sèche, eau 13 °C (ASHRAE Ex. 2)
     - Batterie froide (Tc)
     - Puissance (kW) = -46.849 ; T° sortie (°C) = 25.30 ; HR sortie (%) = 0.0
   * - Référence
     - Libelle
     - Texte = Trott & Welch, Refrigeration and Air-Conditioning (2000), ch. 24 p. 249-250, Ex. 24.8 : ; ADP 7 °C, facteur de contact 0,78, air 24 °C -> 10,7 °C publié. ; ASHRAE HVAC S&E 2008, ch. 22, Ex. 2 p. 22.8 : air 35 °C, 1,0 m2 à 4 m/s, eau 13 °C, ; Ea = 0,441, q_td = 46 600 W publié.
   * - Sortie : Batterie ADP 7 °C -> 10,7 °C (Trott Ex. 24.8)
     - Capteur air humide
     - 10.7 °C ; 100 % HR
   * - Sortie : Batterie sèche, eau 13 °C (ASHRAE Ex. 2)
     - Capteur air humide
     - 25.3 °C ; 0 % HR
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance : -15.9 kW ; Facteur de contact : 0.782 ; Facteur de bypass (calculé) : 0.218 ; Valeurs = -15.9 ; 0.782 ; 0.218 ; Source = Batterie froide (Tc)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance : -46.8 kW ; Facteur de bypass (calculé) : 0.559 ; Facteur de contact : 0.441 ; Valeurs = -46.8 ; 0.559 ; 0.441 ; Source = Batterie froide (Tc)

Validation : Trott & Welch 2000 ch. 24 Ex. 24.8 p. 249-250 ; ASHRAE S&E 2008 ch. 22 Ex. 2 p. 22.8
-------------------------------------------------------------------------------------------------

**Source.** ASHRAE, *ASHRAE Handbook-HVAC Systems and Equipment*, 2008 SI, 2008 — Trott & Welch 2000 ch. 24 Ex. 24.8 p. 249-250 ; ASHRAE S&E 2008 ch. 22 Ex. 2 p. 22.8 (clé de registre ``ashrae_hvac_systems_equipment_2008``).

**L'exemple publié.** ADP 7 °C, contact 0,78, 24 -> 10,7 °C ; batterie sèche 35 °C, Ea 0,441, 46 600 W

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - facteur de contact (10,7 °C publié arrondi : 0,7824)
     - 0,7800
     - **0,7824**
     - **+0,31 %**
     - ± 0,0050
   * - facteur de bypass = 1 - contact
     - 0,2200
     - **0,2176**
     - **−1,09 %**
     - ± 0,0050
   * - puissance sensible (kW), 46 600 W publié
     - −46,57
     - **−46,85**
     - **+0,60 %**
     - ± 1 %
   * - efficacité Ea rapportée à l'eau d'entrée
     - 0,4410
     - **0,4410**
     - **+0,00 %**
     - ± 0,0010

**Écart connu du modèle, déclaré.** ASHRAE : cp arrondi à 1,0 dans l'exemple, +0,6 % sur q. Trott : la partie humide (85 % de saturation) n'est pas couverte, la classe ne déshumidifie pas.

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
