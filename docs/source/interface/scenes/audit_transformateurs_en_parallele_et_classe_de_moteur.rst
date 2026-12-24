.. _scene_audit_transformateurs_en_parallele_et_classe_de_moteur:

Audit - transformateurs en parallele et classe de moteur
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_transformateurs_en_parallele_et_classe_de_moteur.svg
   :alt: Scène Audit - transformateurs en parallele et classe de moteur
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- Formation d'audit, Algérie. Charge de 777,75 kVA sur un ou deux transformateurs de 1 000 kVA, Ucc 5,8 %. Seuils de couplage dans le nœud.
- Pcc 78,8 kW est impossible : 7,88 % dépasse Ucc. Le second transformateur paraît alors utile. Avec 10,5 kW, il coûte.
- W. Hofmann (2012), p. 49 : 5 558 W à cos φ 0,7 et 3 310 W à cos φ 1, dont 1 150 W à vide. Gain publié : 3 956 kWh/an.
- W. Hofmann (2012), p. 55 : 2 500 kVA, 24 kW, 6 %. Publié : chute ohmique 0,96 %, inductive 5,92 %.
- P. Waide (AIE, 2011), p. 93 : règlement européen 640/2009, 37 kW, 4 pôles, IE3 : 93,9 % au moins. Seuil propre à l'UE.
- Moteur de 37 kW, 6 000 h, 92 % avant. Le rendement après vient du nœud IE3, par le signal. Économie attendue : 4 883 kWh/an.

**Nœuds employés** (20 nœuds, 8 liaisons) : Afficheur multi-signaux ×7, Libelle ×6, Pertes de transformateur ×5, Rendement minimal d'un moteur (UE), Remplacement d'équipement (économie).

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - transformateurs en parallele et classe de moteur**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pcc 78,8 kW (impossible)
     - Pertes de transformateur
     - Taux de charge (%) = 77.78 ; Pertes actives à vide (kW) = 2.700 ; Pertes actives en charge (kW) = 47.666
   * - Afficheur
     - Afficheur multi-signaux
     - Nombre économique : 2 ; Gain : 218817 DA/an ; 100·Pcc/Sn : 7.88 % ; Valeurs = 2 ; 218817 ; 7.88 ; Source = Pertes de transformateur
   * - Pcc 10,5 kW
     - Pertes de transformateur
     - Taux de charge (%) = 38.89 ; Pertes actives à vide (kW) = 5.400 ; Pertes actives en charge (kW) = 3.176
   * - Afficheur
     - Afficheur multi-signaux
     - Nombre économique : 1 ; Gain : 84673 DA/an ; 100·Pcc/Sn : 1.05 % ; Valeurs = 1 ; 84673 ; 1.05 ; Source = Pertes de transformateur
   * - 500 kVA, cos φ 0,7
     - Pertes de transformateur
     - Taux de charge (%) = 85.71 ; Pertes actives à vide (kW) = 1.150 ; Pertes actives en charge (kW) = 4.408
   * - Afficheur
     - Afficheur multi-signaux
     - Pertes en charge : 4408 W ; Énergie perdue : 9782 kWh/an ; Valeurs = 4408 ; 9782 ; Source = Pertes de transformateur
   * - 500 kVA, cos φ 1
     - Pertes de transformateur
     - Taux de charge (%) = 60.00 ; Pertes actives à vide (kW) = 1.150 ; Pertes actives en charge (kW) = 2.160
   * - Afficheur
     - Afficheur multi-signaux
     - Pertes en charge : 2160 W ; Énergie perdue : 5826 kWh/an ; Valeurs = 2160 ; 5826 ; Source = Pertes de transformateur
   * - Plaque 2 500 kVA
     - Pertes de transformateur
     - Taux de charge (%) = 100.00 ; Pertes actives à vide (kW) = 0.000 ; Pertes actives en charge (kW) = 24.000
   * - Afficheur
     - Afficheur multi-signaux
     - Chute ohmique : 0.96 % ; Chute inductive : 5.92 % ; Valeurs = 0.96 ; 5.92 ; Source = Pertes de transformateur
   * - Moteur IE3, 37 kW
     - Rendement minimal d'un moteur (UE)
     - Rendement minimal à pleine charge (%) = 93.9 ; Rendement minimal (fraction) = 0.939 ; Puissance électrique à pleine charge (kW) = 39.404
   * - Afficheur
     - Afficheur multi-signaux
     - Rendement minimal : 93.9 % ; Absorbé : 39.404 kW ; Valeurs = 93.9 ; 39.404 ; Source = Rendement minimal d'un moteur (UE)
   * - Moteur remplacé
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 2.413e+05 ; Consommation après (unité/an) = 2.3642e+05 ; Économie (unité/an) = 4882.6
   * - Afficheur
     - Afficheur multi-signaux
     - Économie : 4883 kWh/an ; Économie : 2.0 % ; Valeurs = 4883 ; 2.0 ; Source = Remplacement d'équipement (économie)
   * - …
     - 
     - 6 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_electricite.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Pcc 78,8 kW (impossible)
     - Nombre économique en service (-)
     - 2,000
     - 2,000
   * - Pcc 78,8 kW (impossible)
     - Gain au nombre économique (kWh/an ou /an)
     - 218 817
     - 218 817
   * - Pcc 78,8 kW (impossible)
     - Coût des pertes (/an)
     - 958 135
     - 958 135
   * - Pcc 10,5 kW
     - Nombre économique en service (-)
     - 1,000
     - 1,000
   * - Pcc 10,5 kW
     - Gain au nombre économique (kWh/an ou /an)
     - 84 673
     - 84 673
   * - Pcc 10,5 kW
     - Coût des pertes (/an)
     - 435 827
     - 435 827
   * - 500 kVA, cos φ 0,7
     - Pertes actives en charge (kW)
     - 4,408
     - 4,408
   * - 500 kVA, cos φ 1
     - Pertes actives en charge (kW)
     - 2,160
     - 2,160
   * - Moteur IE3, 37 kW
     - Rendement minimal à pleine charge (%)
     - 93,90
     - 93,90
   * - Moteur remplacé
     - Économie (unité/an)
     - 4 883
     - 4 883

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
