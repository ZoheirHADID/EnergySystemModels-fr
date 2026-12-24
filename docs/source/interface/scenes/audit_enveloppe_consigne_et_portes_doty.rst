.. _scene_audit_enveloppe_consigne_et_portes_doty:

Audit - enveloppe, consigne et portes (Doty)
============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_enveloppe_consigne_et_portes_doty.svg
   :alt: Scène Audit - enveloppe, consigne et portes (Doty)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (20 nœuds, 7 liaisons) : Afficheur multi-signaux ×7, Volume de bâtiment ×6, Libelle ×6, Cheminée (tirage).

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - enveloppe, consigne et portes (Doty)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** voir les valeurs affichées ci-dessous.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Équilibre, apports du livre
     - Volume de bâtiment
     - Besoin de chauffage (kW) = -0.040 ; Température de zone (°C) = 21.11 ; Pertes par l'enveloppe (kW) = 9.716
   * - Afficheur
     - Afficheur multi-signaux
     - Équilibre, apports du livre : -0.04 kW ; Parois : 9.72 kW ; Air : 6.12 kW ; Valeurs = -0.04 ; 9.72 ; 6.12 ; Source = Volume de bâtiment
   * - Équilibre, apports corrigés
     - Volume de bâtiment
     - Besoin de chauffage (kW) = -0.699 ; Température de zone (°C) = 21.11 ; Pertes par l'enveloppe (kW) = 9.716
   * - Afficheur
     - Afficheur multi-signaux
     - Équilibre, apports corrigés : -0.70 kW ; Parois : 9.72 kW ; Air : 6.12 kW ; Valeurs = -0.70 ; 9.72 ; 6.12 ; Source = Volume de bâtiment
   * - Consigne 70 °F (21,1 °C)
     - Volume de bâtiment
     - Besoin de chauffage (kW) = 47.952 ; Température de zone (°C) = 21.11 ; Pertes par l'enveloppe (kW) = 47.952
   * - Afficheur
     - Afficheur multi-signaux
     - Consigne 70 °F (21,1 °C) : 47.95 kW ; Valeurs = 47.95 ; Source = Volume de bâtiment
   * - Consigne 69 °F (20,6 °C)
     - Volume de bâtiment
     - Besoin de chauffage (kW) = 47.153 ; Température de zone (°C) = 20.56 ; Pertes par l'enveloppe (kW) = 47.153
   * - Afficheur
     - Afficheur multi-signaux
     - Consigne 69 °F (20,6 °C) : 47.15 kW ; Valeurs = 47.15 ; Source = Volume de bâtiment
   * - Air évité par un sas
     - Volume de bâtiment
     - Besoin de chauffage (kW) = 55.868 ; Température de zone (°C) = 21.11 ; Pertes par l'enveloppe (kW) = 0.000
   * - Afficheur
     - Afficheur multi-signaux
     - Air évité par un sas : 55.9 kW ; Valeurs = 55.9 ; Source = Volume de bâtiment
   * - Air évité, porte tournante
     - Volume de bâtiment
     - Besoin de chauffage (kW) = 100.137 ; Température de zone (°C) = 21.11 ; Pertes par l'enveloppe (kW) = 0.000
   * - Afficheur
     - Afficheur multi-signaux
     - Air évité, porte tournante : 100.1 kW ; Valeurs = 100.1 ; Source = Volume de bâtiment
   * - Cheminée abandonnée
     - Cheminée (tirage)
     - Tirage théorique (Pa) = 8.7783 ; Pertes de charge (Pa) = 8.7783 ; Dépression disponible au raccordement (Pa) = -2.3604e-06
   * - Afficheur
     - Afficheur multi-signaux
     - Cheminée, air aspiré : 3328 m³/h ; Tirage : 8.78 Pa ; Reste : -0.00 Pa ; Valeurs = 3328 ; 8.78 ; -0.00 ; Source = Cheminée (tirage)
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
