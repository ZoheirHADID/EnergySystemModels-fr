.. _scene_batterie_chaude_nut_cengel_2015_ex_11_6:

Batterie chaude NUT (Çengel 2015 ex. 11-6)
==========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_batterie_chaude_nut_cengel_2015_ex_11_6.svg
   :alt: Scène Batterie chaude NUT (Çengel 2015 ex. 11-6)
   :align: center
   :width: 641px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** radiateur croisé non brassé, eau 0,6 kg/s 90 °C, air 20 °C, UA 1 366 W/K

**Nœuds employés** (7 nœuds, 5 liaisons) : Air Supply, Source_P_h, Batterie chaude à eau, Libelle, Capteur air humide, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Batterie chaude NUT (Çengel 2015 ex. 11-6)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance (kW) : **62,93** (publié : 62,93) ; température de sortie d'eau (°C) : 65,00 (publié : 65,00).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air sec 20 °C, C = Q / 20 K
     - Air Supply
     - Teneur en eau (g/kg as) = 0.0000 ; Enthalpie (kJ/kg as) = 20.1200 ; Débit d'air sec (kg/s) = 3.12773
   * - Radiateur, UA = 1 366 W/K (Çengel 11-6)
     - Batterie chaude à eau
     - Puissance (kW) = 62.929 ; Efficacité ε (-) = 0.356 ; NUT (-) = 0.541
   * - Référence
     - Libelle
     - Texte = Çengel & Ghajar, Heat and Mass Transfer 5e éd. (2015), Example 11-6 p. 671 ; Radiateur à courants croisés, deux fluides non brassés. ; Eau 0,6 kg/s 90 -> 65 °C, air 20 -> 40 °C, Ui 3 347 W/m2.K sur 0,408 m2. ; Publié : Q = 62,93 kW. Consigne 100 °C : la batterie n'est pas bridée.
   * - Sortie : Radiateur, UA = 1 366 W/K (Çengel 11-6)
     - Capteur air humide
     - 40.0 °C ; 0 % HR
   * - Sortie : Radiateur, UA = 1 366 W/K (Çengel 11-6)
     - Capteur
     - 65.0 °C ; 3.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Efficacité ε : 35.6 % ; Puissance : 62.9 kW ; NUT : 0.541 ; Valeurs = 35.6 ; 62.9 ; 0.541 ; Source = Batterie chaude à eau

Validation : Example 11-6 p. 671
--------------------------------

**Source.** Y. A. Cengel, A. J. Ghajar, *Heat and Mass Transfer: Fundamentals and Applications*, 5e (SI), 2015 — Example 11-6 p. 671 (clé de registre ``cengel_2015``).

**L'exemple publié.** radiateur croisé non brassé, eau 0,6 kg/s 90 °C, air 20 °C, UA 1 366 W/K

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance (kW)
     - 62,93
     - **62,93**
     - **−0,00 %**
     - ± 0,2 %
   * - température de sortie d'eau (°C)
     - 65,00
     - **65,00**
     - **+0,00 %**
     - ± 0,1500

**Écart connu du modèle, déclaré.** Q < 0,01 % ; le défaut historique (formule à un NUT de trop) donne 37,4 kW.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
