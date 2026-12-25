.. _scene_soupape_de_surete_vapeur_gaz_et_liquide_crosby_1997:

Soupape de surete - vapeur, gaz et liquide (Crosby 1997)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_soupape_de_surete_vapeur_gaz_et_liquide_crosby_1997.svg
   :alt: Scène Soupape de surete - vapeur, gaz et liquide (Crosby 1997)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Trois exemples du manuel Crosby de 1997 : la section d'une soupape pour 9 750 kg/h de vapeur saturée (p. 6-6), le débit d'une soupape G sur du gaz naturel (p. 7-10), et la section d'une soupape équilibrée pour 475 l/min de liquide (p. 6-7).

**Nœuds employés** (12 nœuds, 9 liaisons) : Source_P_h ×3, Capteur ×3, Soupape de sûreté (dimensionnement) ×2, Afficheur multi-signaux ×2, Soupape de sûreté (existante), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Soupape de surete - vapeur, gaz et liquide (Crosby 1997)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Pour la vapeur, il faut **1 054 mm²** et l'orifice K (Crosby publie 1 054 mm², orifice K). La soupape de gaz évacue **0,945 kg/s** (publié : 0,945 kg/s). Pour le liquide, il faut **412 mm²** et l'orifice H (publié : 412 mm², orifice H). Le choix final d'une soupape revient au constructeur ou à l'organisme de contrôle : voir :doc:`../../004-hydraulic/soupape_surete`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Vapeur 9 750 kg/h, section
     - Soupape de sûreté (dimensionnement)
     - Section requise (total) (mm2) = 1054.3 ; Orifice retenu (chaque soupape) = K ; Section retenue (chaque soupape) (mm2) = 1186
   * - Gaz naturel, orifice G
     - Soupape de sûreté (existante)
     - Débit de décharge (kg/s) = 0.94542 ; Débit de décharge / débit à évacuer = 1.2718 ; État de la soupape = ouverte
   * - Liquide 475 l/min, section
     - Soupape de sûreté (dimensionnement)
     - Section requise (total) (mm2) = 411.68 ; Orifice retenu (chaque soupape) = H ; Section retenue (chaque soupape) (mm2) = 506
   * - Référence
     - Libelle
     - Texte = Crosby, Pressure Relief Valve Engineering Handbook, TP-V300 (1997). ; Publié : vapeur saturée à 1 550 kPa, 1 054 mm², orifice K (p. 6-6, ex. 1) ; gaz naturel, orifice G, ; 7 502 lb/h soit 0,9452 kg/s (p. 7-10) ; liquide de densité 1,23, 412 mm², orifice H (p. 6-7, ex. 1).
   * - Sortie : Vapeur 9 750 kg/h, section
     - Capteur
     - 159.8 °C ; 1.01 bar
   * - Sortie : Gaz naturel, orifice G
     - Capteur
     - 44.4 °C ; 4.46 bar
   * - Sortie : Liquide 475 l/min, section
     - Capteur
     - 16.1 °C ; 3.08 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Vapeur 9 750 kg/h, section, débit de décharge des soupapes retenues : 3.05 kg/s ; Gaz naturel, orifice G, débit de décharge : 0.945 kg/s ; Vapeur 9 750 kg/h, section, section retenue (chaque soupape) : 1186 mm² ; Vapeur 9 750 kg/h, section, section requise (total) : 1054 mm² ; Gaz naturel, orifice G, coefficient C du gaz : 344.1 ; Gaz naturel, orifice G, débit de décharge / débit à évacuer : 1.27 ; Valeurs = 3.05 ; 0.945 ; 1186 ; 1054 ; 344.1 ; 1.27 ; Source = Soupape de sûreté (dimensionnement), Soupape de sûreté (existante)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Débit de décharge des soupapes retenues : 11.9 kg/s ; Section retenue (chaque soupape) : 506.0 mm² ; Section requise (total) : 411.7 mm² ; Valeurs = 11.9 ; 506.0 ; 411.7 ; Source = Soupape de sûreté (dimensionnement)

Validation
----------

**Exemples publiés rejoués : Crosby 1997, p. 6-6, 6-7 et 7-10.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../004-hydraulic/soupape_surete`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_soupape_detendeur.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
