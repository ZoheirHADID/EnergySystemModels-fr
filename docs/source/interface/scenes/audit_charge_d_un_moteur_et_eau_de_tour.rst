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

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (20 nœuds, 7 liaisons) : Afficheur multi-signaux ×7, Libelle ×6, Eau d'une tour de refroidissement ×4, Charge d'un moteur (audit) ×3.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - charge d'un moteur et eau de tour**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** voir les valeurs affichées ci-dessous.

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
