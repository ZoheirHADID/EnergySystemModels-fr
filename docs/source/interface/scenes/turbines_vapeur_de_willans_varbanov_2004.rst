.. _scene_turbines_vapeur_de_willans_varbanov_2004:

Turbines vapeur de Willans (Varbanov 2004)
==========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbines_vapeur_de_willans_varbanov_2004.svg
   :alt: Scène Turbines vapeur de Willans (Varbanov 2004)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** HP 42 bara / 400 °C -> MP 9,6 bara, turbines T3 et T4

**Nœuds employés** (15 nœuds, 12 liaisons) : Source ×4, Turbine vapeur (Willans) ×4, Capteur ×4, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Turbines vapeur de Willans (Varbanov 2004)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance (MW), T3, Fig. 24 (20,0 t/h) : **0,0925** (publié : 0,0920) ; puissance (MW), T3, Fig. 25 (63,6 t/h) : 4,543 (publié : 4,545) ; puissance (MW), T4, Fig. 24 (20,9 t/h) : 0,5184 (publié : 0,5200). Sur les 4 grandeurs comparées ci-dessous, le plus grand écart est de 0,54 % (puissance (MW), T3, Fig. 24 (20,0 t/h)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Collecteur HP 42 bara, 400 °C, 20 t/h
     - Source
     - Temp. effective (°C) = 400.000 ; Pression effective (bar) = 42.000
   * - Turbine T3, Fig. 24 (20,0 t/h)
     - Turbine vapeur (Willans)
     - Puissance (MW) = 0.0925 ; Puissance maxi (MW) = 4.5427 ; Charge (%) = 31.4
   * - Collecteur HP 42 bara, 400 °C, 63.6 t/h
     - Source
     - Temp. effective (°C) = 400.000 ; Pression effective (bar) = 42.000
   * - Turbine T3, Fig. 25 (63,6 t/h)
     - Turbine vapeur (Willans)
     - Puissance (MW) = 4.5427 ; Puissance maxi (MW) = 4.5427 ; Charge (%) = 100.0
   * - Collecteur HP 42 bara, 400 °C, 20.9 t/h
     - Source
     - Temp. effective (°C) = 400.000 ; Pression effective (bar) = 42.000
   * - Turbine T4, Fig. 24 (20,9 t/h)
     - Turbine vapeur (Willans)
     - Puissance (MW) = 0.5184 ; Puissance maxi (MW) = 4.6831 ; Charge (%) = 31.0
   * - Collecteur HP 42 bara, 400 °C, 67.4 t/h
     - Source
     - Temp. effective (°C) = 400.000 ; Pression effective (bar) = 42.000
   * - Turbine T4, Fig. 25 (67,4 t/h)
     - Turbine vapeur (Willans)
     - Puissance (MW) = 4.6831 ; Puissance maxi (MW) = 4.6831 ; Charge (%) = 100.0
   * - Référence
     - Libelle
     - Texte = Varbanov, Doyle & Smith, Chem. Eng. Res. Des. 82 (2004) 561, étude de cas : ; Table 9 p. 574 (L, B, A = 0), Fig. 24 et 25 : HP 42 bara / 400 °C -> MP 9,6 bara. ; Publié : T3 0,092 / 4,545 MW ; T4 0,520 / 4,686 MW.
   * - Sortie : Turbine T3, Fig. 24 (20,0 t/h)
     - Capteur
     - 366.6 °C ; 9.60 bar
   * - Sortie : Turbine T3, Fig. 25 (63,6 t/h)
     - Capteur
     - 253.5 °C ; 9.60 bar
   * - Sortie : Turbine T4, Fig. 24 (20,9 t/h)
     - Capteur
     - 332.2 °C ; 9.60 bar
   * - Sortie : Turbine T4, Fig. 25 (67,4 t/h)
     - Capteur
     - 256.7 °C ; 9.60 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance maxi : 4.54 MW ; Puissance : 0.092 MW ; Δh isentropique : 367.7 kJ/kg ; Valeurs = 4.54 ; 0.092 ; 367.7 ; Source = Turbine vapeur (Willans)
   * - …
     - 
     - 1 autres nœuds non reproduits

Validation : étude de cas, Table 9 p. 574, Fig. 24 et 25
--------------------------------------------------------

**Source.** P. Varbanov, S. Doyle, R. Smith, *Modelling and Optimization of Utility Systems*, Chemical Engineering Research and Design 82(5), 561-578, 2004 — étude de cas, Table 9 p. 574, Fig. 24 et 25 (clé de registre ``varbanov_2004``).

**L'exemple publié.** HP 42 bara / 400 °C -> MP 9,6 bara, turbines T3 et T4

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance (MW), T3, Fig. 24 (20,0 t/h)
     - 0,0920
     - **0,0925**
     - **+0,54 %**
     - ± 0,6 %
   * - puissance (MW), T3, Fig. 25 (63,6 t/h)
     - 4,545
     - **4,543**
     - **−0,05 %**
     - ± 0,1 %
   * - puissance (MW), T4, Fig. 24 (20,9 t/h)
     - 0,5200
     - **0,5184**
     - **−0,31 %**
     - ± 0,5 %
   * - puissance (MW), T4, Fig. 25 (67,4 t/h)
     - 4,686
     - **4,683**
     - **−0,06 %**
     - ± 0,1 %

**Écart connu du modèle, déclaré.** <= 0,6 % à charge partielle, <= 0,07 % à pleine charge : delta h isentropique CoolProp (IAPWS-95) contre les tables de vapeur des auteurs.

**Conclusion.** Relevé du 2026-12-25 : les **4 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
