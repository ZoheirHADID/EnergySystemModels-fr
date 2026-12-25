.. _scene_detendeur_autonome_kv_et_laminage_isa_75_01_01_et_bref_2009:

Detendeur autonome - Kv et laminage (ISA 75.01.01 et BREF 2009)
===============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_detendeur_autonome_kv_et_laminage_isa_75_01_01_et_bref_2009.svg
   :alt: Scène Detendeur autonome - Kv et laminage (ISA 75.01.01 et BREF 2009)
   :align: center
   :width: 608px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Deux exemples publiés : le Kv d'un détendeur de CO₂ de 680 à 310 kPa (ANSI/ISA-75.01.01-2002, exemple 3 p. 59-60), et la température de la vapeur détendue de 40 à 8 kg/cm² (BREF Efficacité énergétique 2009, p. 339-340).

**Nœuds employés** (9 nœuds, 6 liaisons) : Source_P_h ×2, Capteur ×2, Afficheur multi-signaux ×2, Détendeur autonome (dimensionnement), Détendeur autonome (existant), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Detendeur autonome - Kv et laminage (ISA 75.01.01 et BREF 2009)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le CO₂ demande un Kv de **62,8 m³/h** (la norme ISA publie 62,7). La vapeur sort à **318 °C** (le BREF publie 319 °C) : elle perd 32 K à enthalpie constante. Son détendeur travaille à 68 % de son Kvs. Réglages et pièges : :doc:`../../004-hydraulic/detendeur_autonome`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - CO2 680 -> 310 kPa, Kv
     - Détendeur autonome (dimensionnement)
     - Kv nécessaire (m3/h) = 62.837 ; Cv nécessaire = 72.644 ; Écoulement critique = False
   * - Vapeur 40 -> 8 kg/cm²
     - Détendeur autonome (existant)
     - État du détendeur = régulée ; Kv nécessaire à la consigne (m3/h) = 108.94 ; Part du Kvs utilisée = 0.68087
   * - Référence
     - Libelle
     - Texte = ANSI/ISA-75.01.01-2002, exemple 3 p. 59-60 : Kv publié 62,7 m³/h (sans raccords). ; Commission européenne, BREF Efficacité énergétique (2009), p. 339-340 : 319 °C en aval, publié. ; Kvs = 160 et xT = 0,72 du second détendeur sont ajoutés (la source ne donne pas de vanne).
   * - Sortie : CO2 680 -> 310 kPa, Kv
     - Capteur
     - 158.2 °C ; 3.10 bar
   * - Sortie : Vapeur 40 -> 8 kg/cm²
     - Capteur
     - 318.0 °C ; 7.85 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Kv nécessaire : 62.8 m³/h ; Cv nécessaire : 72.6 ; Facteur de détente Y : 0.674 ; Valeurs = 62.8 ; 72.6 ; 0.674 ; Source = Détendeur autonome (dimensionnement)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Kv nécessaire à la consigne : 108.9 m³/h ; Débit maximal à la consigne : 18.4 kg/s ; Part du Kvs utilisée : 0.681 ; Valeurs = 108.9 ; 18.4 ; 0.681 ; Source = Détendeur autonome (existant)

Validation
----------

**Exemples publiés rejoués : ISA-75.01.01 ex. 3 p. 60 ; BREF 2009 p. 340.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../004-hydraulic/detendeur_autonome`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_soupape_detendeur.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
