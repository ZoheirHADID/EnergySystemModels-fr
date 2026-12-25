.. _scene_lit_d_oxyde_de_zinc_gaz_naturel_higman_2003:

Lit d'oxyde de zinc - gaz naturel (Higman 2003)
===============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_lit_d_oxyde_de_zinc_gaz_naturel_higman_2003.svg
   :alt: Scène Lit d'oxyde de zinc - gaz naturel (Higman 2003)
   :align: center
   :width: 624px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 397 kmol/h de gaz naturel à 100 ppmv de soufre traversent un lit d'oxyde de zinc à 375 °C. Un nœud calcule la durée d'un lit de 50 t, l'autre la charge nécessaire pour un an. Les 8 000 h/an et la pression de 36 bar sont ajoutées : la source ne les donne pas.

**Nœuds employés** (9 nœuds, 6 liaisons) : Source_P_h ×2, Capteur ×2, Afficheur multi-signaux ×2, Lit d'oxyde de zinc (existant), Lit d'oxyde de zinc (dimensionnement), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Lit d'oxyde de zinc - gaz naturel (Higman 2003)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le lit retient **10,2 t de soufre par an** et consomme 50,9 t d'oxyde de zinc (la source publie « environ 10 » et « environ 50 » t/an). Un lit de 50 t dure 7 856 h. Pour 8 000 h, il faut 50,9 t. Voir :doc:`../../002-thermodynamic_cycles/lit_oxyde_zinc`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Lit de 50 t de ZnO
     - Lit d'oxyde de zinc (existant)
     - Soufre retenu (kg/s) = 0.00035361 ; Soufre retenu par an (t/an) = 10.184 ; Oxyde de zinc consommé par an (t/an) = 50.919
   * - Charge de ZnO pour un an
     - Lit d'oxyde de zinc (dimensionnement)
     - Masse d'oxyde de zinc nécessaire (kg) = 50919 ; Soufre retenu (kg/s) = 0.00035361
   * - Référence
     - Libelle
     - Texte = Higman et van der Burgt, Gasification (2003), p. 312 : 100 ppmv de soufre, environ 10 t/an de soufre et ; 50 t/an de ZnO, capacité 20 % en masse de 350 à 400 °C ; débit de gaz : table 7-5 p. 253. ; La source ne donne ni les heures de marche (8 000 h/an ajoutées) ni la pression (36 bar ajoutés).
   * - Sortie : Lit de 50 t de ZnO
     - Capteur
     - 375.0 °C ; 36.00 bar
   * - Sortie : Charge de ZnO pour un an
     - Capteur
     - 375.0 °C ; 36.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Soufre retenu : 0.0004 kg/s ; Durée du lit neuf : 7856 h ; Oxyde de zinc consommé par an : 50.9 t/an ; Soufre retenu par an : 10.2 t/an ; Valeurs = 0.0004 ; 7856 ; 50.9 ; 10.2 ; Source = Lit d'oxyde de zinc (existant)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Soufre retenu : 0.0004 kg/s ; Masse d'oxyde de zinc nécessaire : 50919 kg ; Valeurs = 0.0004 ; 50919 ; Source = Lit d'oxyde de zinc (dimensionnement)

Validation
----------

**Exemples publiés rejoués : Higman et van der Burgt 2003, p. 312.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../002-thermodynamic_cycles/lit_oxyde_zinc`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_filtre_debitmetre_zno.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
