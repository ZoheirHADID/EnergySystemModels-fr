.. _scene_audit_tirage_thermique_et_bain_ouvert:

Audit - tirage thermique et bain ouvert
=======================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_tirage_thermique_et_bain_ouvert.svg
   :alt: Scène Audit - tirage thermique et bain ouvert
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Doty (2016), p. 575 : 0,37 m², 9,1 m, −1,1 et 21,1 °C. Publié 1 884 cfm (3 201 m³/h), autre ouverture très grande.
- Deux ouvertures égales : débit divisé par 1,41 (ASHRAE 2021, p. 16.14). Doty applique toute la hauteur.
- Doty p. 579 : porte de 2,4 × 3 m, −6,7 °C dehors. Publié 4 780 et 3 100 cfm (8 121 et 5 267 m³/h).
- Çengel et Ghajar (2015), p. 885 : bain de 3,5 m². Publié 663 + 479 + 3 479 = 4 621 W.
- Boules : évaporation réduite de moitié, au mieux (Doty p. 126). Valeur à saisir, jamais supposée.
- Doty p. 999 : 9,3 m², air à 0,89 m/s. Le livre imprime 13 464 Btu/h ; son produit vaut 134 644 (39,5 kW).

**Nœuds employés** (20 nœuds, 7 liaisons) : Afficheur multi-signaux ×7, Libelle ×6, Infiltration par tirage thermique ×4, Pertes d'un bain chaud ouvert ×3.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - tirage thermique et bain ouvert**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Cheminée ouverte
     - Infiltration par tirage thermique
     - Débit d'air (m³/h) = 3200.2 ; Débit massique d'air (kg/s) = 1.1542 ; Puissance perdue (kW) = 25.799
   * - Afficheur
     - Afficheur multi-signaux
     - Cheminée ouverte, air : 3200 m³/h ; Chaleur perdue : 25.8 kW ; Pression : 8.82 Pa ; Valeurs = 3200 ; 25.8 ; 8.82 ; Source = Infiltration par tirage thermique
   * - Deux ouvertures égales
     - Infiltration par tirage thermique
     - Débit d'air (m³/h) = 2262.9 ; Débit massique d'air (kg/s) = 0.81612 ; Puissance perdue (kW) = 18.243
   * - Afficheur
     - Afficheur multi-signaux
     - Deux ouvertures égales, air : 2263 m³/h ; Chaleur perdue : 18.2 kW ; Pression : 8.82 Pa ; Valeurs = 2263 ; 18.2 ; 8.82 ; Source = Infiltration par tirage thermique
   * - Porte ouverte, 15,6 °C
     - Infiltration par tirage thermique
     - Débit d'air (m³/h) = 8116.8 ; Débit massique d'air (kg/s) = 2.9887 ; Puissance perdue (kW) = 66.797
   * - Afficheur
     - Afficheur multi-signaux
     - Porte ouverte, 15,6 °C, air : 8117 m³/h ; Chaleur perdue : 66.8 kW ; Pression : 1.53 Pa ; Valeurs = 8117 ; 66.8 ; 1.53 ; Source = Infiltration par tirage thermique
   * - Porte ouverte, 4,4 °C
     - Infiltration par tirage thermique
     - Débit d'air (m³/h) = 5267.9 ; Débit massique d'air (kg/s) = 1.9397 ; Puissance perdue (kW) = 21.674
   * - Afficheur
     - Afficheur multi-signaux
     - Porte ouverte, 4,4 °C, air : 5268 m³/h ; Chaleur perdue : 21.7 kW ; Pression : 0.80 Pa ; Valeurs = 5268 ; 21.7 ; 0.80 ; Source = Infiltration par tirage thermique
   * - Bain ouvert à 50 °C
     - Pertes d'un bain chaud ouvert
     - Perte totale sans couverture (W) = 4624.3 ; Évaporation (W) = 3473.3 ; Convection (W) = 487.34
   * - Afficheur
     - Afficheur multi-signaux
     - Bain ouvert à 50 °C, perte : 4624 W ; Évaporation : 3473 W ; Convection : 487 W ; Rayonnement : 664 W ; Valeurs = 4624 ; 3473 ; 487 ; 664 ; Source = Pertes d'un bain chaud ouvert
   * - Même bain, boules flottantes
     - Pertes d'un bain chaud ouvert
     - Perte totale sans couverture (W) = 4624.3 ; Évaporation (W) = 3473.3 ; Convection (W) = 487.34
   * - Afficheur
     - Afficheur multi-signaux
     - Même bain, boules flottantes, perte : 2888 W ; Économie : 1737 W ; Soit : 38 % ; Eau : 2.6 kg/h ; Valeurs = 2888 ; 1737 ; 38 ; 2.6 ; Source = Pertes d'un bain chaud ouvert
   * - Bain à 65,6 °C, air soufflé
     - Pertes d'un bain chaud ouvert
     - Perte totale sans couverture (W) = 40544 ; Évaporation (W) = 34777 ; Convection (W) = 3377
   * - Afficheur
     - Afficheur multi-signaux
     - Bain à 65,6 °C, air soufflé, perte : 40544 W ; Évaporation : 34777 W ; Convection : 3377 W ; Rayonnement : 2391 W ; Valeurs = 40544 ; 34777 ; 3377 ; 2391 ; Source = Pertes d'un bain chaud ouvert
   * - …
     - 
     - 6 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_mesures.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Cheminée ouverte
     - Débit d'air (m³/h)
     - 3 201
     - 3 200
   * - Deux ouvertures égales
     - Débit d'air (m³/h)
     - 2 263
     - 2 263
   * - Porte ouverte, 15,6 °C
     - Débit d'air (m³/h)
     - 8 121
     - 8 117
   * - Porte ouverte, 4,4 °C
     - Débit d'air (m³/h)
     - 5 267
     - 5 268
   * - Bain ouvert à 50 °C
     - Perte totale sans couverture (W)
     - 4 621
     - 4 624
   * - Bain ouvert à 50 °C
     - Rayonnement (W)
     - 663,0
     - 663,6
   * - Bain ouvert à 50 °C
     - Évaporation (W)
     - 3 479
     - 3 473
   * - Même bain, boules flottantes
     - Puissance économisée (W)
     - 1 740
     - 1 737
   * - Bain à 65,6 °C, air soufflé
     - Perte totale sans couverture (W)
     - 39 460
     - 40 544

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
