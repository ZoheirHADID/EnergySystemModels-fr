.. _scene_audit_charge_d_un_moteur_et_eau_de_tour:

Audit - charge d'un moteur et eau de tour
=========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_charge_d_un_moteur_et_eau_de_tour.svg
   :alt: Scène Audit - charge d'un moteur et eau de tour
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Desai, Handbook of Energy Audit (2015), p. 241-242. Publié : charge 80 % et rendement 82,88 % ; charge 61,2 %.
- A. Emadi (2005), p. 104 : 64,8 A à demi-charge. L'estimation donne 47 % : méthode à quelques points près.
- Glissement : jamais sur un moteur rebobiné. Courant : moteurs d'au moins 5,6 kW.
- S. Doty (2016), p. 681 : 4 cycles. Publié : appoint 4 gpm (0,91 m³/h) avec 1 000 Btu/lb ; 0,87 avec la vraie chaleur latente.
- Doty p. 719 : 1 000 mg/L admis, 1 000 gal/h évaporés. Publié : 1 250 et 1 667 gal/h (4,73 et 6,31 m³/h).
- L. Ashok Kumar (2023), p. 95 : 76 m³/h d'appoint. Le livre annonce 50 % d'économie ; le bilan de sels donne 33 %.

**Nœuds employés** (20 nœuds, 7 liaisons) : Afficheur multi-signaux ×7, Libelle ×6, Eau d'une tour de refroidissement ×4, Charge d'un moteur (audit) ×3.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - charge d'un moteur et eau de tour**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Moteur 25 hp, glissement
     - Charge d'un moteur (audit)
     - Taux de charge (%) = 80 ; Puissance utile à l'arbre (kW) = 14.92 ; Rendement (%) = 82.889
   * - Afficheur
     - Afficheur multi-signaux
     - Moteur 25 hp, charge : 80.0 % ; Rendement : 82.9 % ; Puissance utile : 14.9 kW ; Valeurs = 80.0 ; 82.9 ; 14.9 ; Source = Charge d'un moteur (audit)
   * - Moteur 20 hp, courant
     - Charge d'un moteur (audit)
     - Taux de charge (%) = 61.24 ; Puissance utile à l'arbre (kW) = 9.1371 ; Charge par le courant (%) = 61.24
   * - Afficheur
     - Afficheur multi-signaux
     - Moteur 20 hp, charge : 61.2 % ; Puissance utile : 9.1 kW ; Valeurs = 61.2 ; 9.1 ; Source = Charge d'un moteur (audit)
   * - Moteur 50 hp à demi-charge
     - Charge d'un moteur (audit)
     - Taux de charge (%) = 46.897 ; Puissance utile à l'arbre (kW) = 17.492 ; Charge par le courant (%) = 46.897
   * - Afficheur
     - Afficheur multi-signaux
     - Moteur 50 hp à demi-charge, charge : 46.9 % ; Puissance utile : 17.5 kW ; Valeurs = 46.9 ; 17.5 ; Source = Charge d'un moteur (audit)
   * - Tour, 440 kW rejetés
     - Eau d'une tour de refroidissement
     - Évaporation (m³/h) = 0.65417 ; Entraînement (m³/h) = 0 ; Cycles retenus = 4
   * - Afficheur
     - Afficheur multi-signaux
     - Tour, appoint : 0.87 m³/h ; Purge : 0.22 m³/h ; Évaporation : 0.65 m³/h ; Valeurs = 0.87 ; 0.22 ; 0.65 ; Source = Eau d'une tour de refroidissement
   * - Eau à 200 mg/L
     - Eau d'une tour de refroidissement
     - Évaporation (m³/h) = 3.7854 ; Entraînement (m³/h) = 0 ; Cycles retenus = 5
   * - Afficheur
     - Afficheur multi-signaux
     - Eau à 200 mg/L, appoint : 4.73 m³/h ; Purge : 0.95 m³/h ; Évaporation : 3.79 m³/h ; Valeurs = 4.73 ; 0.95 ; 3.79 ; Source = Eau d'une tour de refroidissement
   * - Eau à 400 mg/L
     - Eau d'une tour de refroidissement
     - Évaporation (m³/h) = 3.7854 ; Entraînement (m³/h) = 0 ; Cycles retenus = 2.5
   * - Afficheur
     - Afficheur multi-signaux
     - Eau à 400 mg/L, appoint : 6.31 m³/h ; Purge : 2.52 m³/h ; Évaporation : 3.79 m³/h ; Valeurs = 6.31 ; 2.52 ; 3.79 ; Source = Eau d'une tour de refroidissement
   * - De 2 à 4 cycles
     - Eau d'une tour de refroidissement
     - Évaporation (m³/h) = 38 ; Entraînement (m³/h) = 0 ; Cycles retenus = 2
   * - Afficheur
     - Afficheur multi-signaux
     - De 2 à 4 cycles, appoint : 76.00 m³/h ; Économie : 25.3 m³/h ; Soit : 33.3 % ; Valeurs = 76.00 ; 25.3 ; 33.3 ; Source = Eau d'une tour de refroidissement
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
   * - Moteur 25 hp, glissement
     - Taux de charge (%)
     - 80,00
     - 80,00
   * - Moteur 25 hp, glissement
     - Rendement (%)
     - 82,88
     - 82,89
   * - Moteur 20 hp, courant
     - Taux de charge (%)
     - 61,20
     - 61,24
   * - Moteur 50 hp à demi-charge
     - Taux de charge (%)
     - 46,90
     - 46,90
   * - Tour, 440 kW rejetés
     - Appoint (m³/h)
     - 0,8695
     - 0,8722
   * - Eau à 200 mg/L
     - Appoint (m³/h)
     - 4,732
     - 4,732
   * - Eau à 400 mg/L
     - Appoint (m³/h)
     - 6,310
     - 6,309
   * - De 2 à 4 cycles
     - Appoint (m³/h)
     - 76,00
     - 76,00
   * - De 2 à 4 cycles
     - Économie sur l'appoint (%)
     - 33,30
     - 33,33

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
