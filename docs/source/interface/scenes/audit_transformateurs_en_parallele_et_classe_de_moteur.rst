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

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (20 nœuds, 8 liaisons) : Afficheur multi-signaux ×7, Libelle ×6, Pertes de transformateur ×5, Rendement minimal d'un moteur (UE), Remplacement d'équipement (économie).

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - transformateurs en parallele et classe de moteur**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** voir les valeurs affichées ci-dessous.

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

**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le
fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à
aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent
l'être séparément : voir l'encadré *Validation* de leur page. Une scène de
validation par un cas publié reste **à construire** pour cette configuration
(demande du 08/12/2026, suivie dans la feuille de route du guide).

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
