.. _scene_audit_chaudieres_rendement_et_exces_d_air_desai:

Audit - chaudieres, rendement et exces d'air (Desai)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_chaudieres_rendement_et_exces_d_air_desai.svg
   :alt: Scène Audit - chaudieres, rendement et exces d'air (Desai)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Desai, Handbook of Energy Audit, ex. 4.1 et 4.3 (p. 96 et 101 du PDF).
- 4.1 : publié 79,58 % ; la formule imprimée donne 69,4 % (79,58 % à 750 kg/h de fioul).
- 4.1 : le fioul est remplacé par du méthane de même puissance PCS.
- 4.3 : 58 GJ/h, 78,2 puis 83,1 %. Publié 3 000 ₹/h ; calculé 3 010 ₹/h.
- 4.3 par les pertes, à vapeur égale : 4,7 % et non 5,9 %. Air 25 °C, eau 105 °C supposés.

**Nœuds employés** (19 nœuds, 10 liaisons) : Libelle ×5, Afficheur multi-signaux ×4, Source ×3, Chaudière vapeur à tubes d'eau ×3, Sortie ×3, Remplacement d'équipement (économie).

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - chaudieres, rendement et exces d'air (Desai)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Eau 105 °C (1)
     - Source
     - Temp. effective (°C) = 105.000 ; Pression effective (bar) = 15.000
   * - Rendement direct (ex. 4.1)
     - Chaudière vapeur à tubes d'eau
     - Mode de calcul (A vapeur, B combustible, C audit) = C ; Débit de vapeur (kg/s) = 2.7778 ; Débit de purge (kg/s) = 0
   * - Vapeur (1)
     - Sortie
     - Température (°C) = 240.0 °C ; Pression (bar) = 15.000 bar ; Débit (kg/h) = 10000.001 kg/h
   * - Afficheur
     - Afficheur multi-signaux
     - Fioul (4.1), rendement : 69.4 % PCS ; Puissance utile : 6830 kW ; Combustible : 9842 kW PCS ; Valeurs = 69.4 ; 6830 ; 9842 ; Source = Chaudière vapeur à tubes d'eau
   * - Eau 105 °C (2)
     - Source
     - Temp. effective (°C) = 105.000 ; Pression effective (bar) = 10.000
   * - Gaz : O2 7 %, fumées 200 °C
     - Chaudière vapeur à tubes d'eau
     - Mode de calcul (A vapeur, B combustible, C audit) = A ; Débit de vapeur (kg/s) = 5.5637 ; Débit de purge (kg/s) = 0
   * - Vapeur (2)
     - Sortie
     - Température (°C) = 180.0 °C ; Pression (bar) = 10.000 bar ; Débit (kg/h) = 20029.320 kg/h
   * - Afficheur
     - Afficheur multi-signaux
     - Gaz, avant réglage, rendement : 80.8 % PCS ; Combustible : 58.00 GJ/h PCS ; Excès d'air : 44.9 % ; Valeurs = 80.8 ; 58.00 ; 44.9 ; Source = Chaudière vapeur à tubes d'eau
   * - Eau 105 °C (3)
     - Source
     - Temp. effective (°C) = 105.000 ; Pression effective (bar) = 10.000
   * - Gaz : O2 2 %, fumées 150 °C
     - Chaudière vapeur à tubes d'eau
     - Mode de calcul (A vapeur, B combustible, C audit) = A ; Débit de vapeur (kg/s) = 5.5637 ; Débit de purge (kg/s) = 0
   * - Vapeur (3)
     - Sortie
     - Température (°C) = 180.0 °C ; Pression (bar) = 10.000 bar ; Débit (kg/h) = 20029.320 kg/h
   * - Afficheur
     - Afficheur multi-signaux
     - Gaz, après réglage, rendement : 84.7 % PCS ; Combustible : 55.30 GJ/h PCS ; Excès d'air : 9.5 % ; Valeurs = 84.7 ; 55.30 ; 9.5 ; Source = Chaudière vapeur à tubes d'eau
   * - Réglage, rendements du livre (ex. 4.3)
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 4.64e+05 ; Consommation après (unité/an) = 4.3664e+05 ; Économie (unité/an) = 27360
   * - Afficheur
     - Afficheur multi-signaux
     - Selon le livre, gaz économisé : 27360 GJ/an ; Soit : 5.90 % ; Gain : 24.08 millions ₹/an ; Valeurs = 27360 ; 5.90 ; 24.08 ; Source = Remplacement d'équipement (économie)
   * - …
     - 
     - 5 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_desai_thermique.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Rendement direct (ex. 4.1)
     - Puissance utile (vapeur + purge) (kW)
     - 6 831
     - 6 830
   * - Rendement direct (ex. 4.1)
     - Rendement direct (PCS)
     - 0,6940
     - 0,6939
   * - Gaz : O2 7 %, fumées 200 °C
     - Énergie du combustible (PCS) (kW)
     - 16 111
     - 16 111
   * - Gaz : O2 2 %, fumées 150 °C
     - Énergie du combustible (PCS) (kW)
     - 15 360
     - 15 360
   * - Réglage, rendements du livre (ex. 4.3)
     - Gain annuel (monnaie/an)
     - 24 076 800
     - 24 076 631
   * - Réglage, rendements du livre (ex. 4.3)
     - Économie (%)
     - 5,897
     - 5,897

**6 grandeurs sur 6** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
