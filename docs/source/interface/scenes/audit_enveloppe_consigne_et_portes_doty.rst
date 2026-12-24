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

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Doty, Commercial Energy Auditing Reference Handbook, 3e éd. (2016). Pages du PDF.
- Équilibre (p. 565) : publié, plus de chauffage au-dessus de 50,1 °F (10,1 °C). Calculé : besoin nul à 0,1 kW près.
- Erreur du livre : 937,5 W ajoutés à des Btu/h sans conversion. Apports corrigés : équilibre à 49,3 °F (9,6 °C).
- Consigne (p. 205), 10 °F dehors : 1,7 % de moins par °F. Publié 1,4 % : le livre divise par 70 au lieu de 60.
- Portes (p. 584) : 55,9 et 100 kW évités. Sur 105 h à 80 % de rendement : 250 et 448 therms, comme publié.
- Cheminée (p. 575) : publié 1 884 cfm (3 201 m³/h), 4 % de moins. Le livre divise par T intérieure, le bilan par T extérieure.

**Nœuds employés** (20 nœuds, 7 liaisons) : Afficheur multi-signaux ×7, Volume de bâtiment ×6, Libelle ×6, Cheminée (tirage).

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - enveloppe, consigne et portes (Doty)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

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

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_doty.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Équilibre, apports du livre
     - Pertes par l'enveloppe (kW)
     - 9,716
     - 9,716
   * - Équilibre, apports du livre
     - Pertes par renouvellement (kW)
     - 6,192
     - 6,123
   * - Consigne 70 °F (21,1 °C)
     - Besoin de chauffage (kW)
     - 47,95
     - 47,95
   * - Consigne 69 °F (20,6 °C)
     - Besoin de chauffage (kW)
     - 47,15
     - 47,15
   * - Air évité par un sas
     - Besoin de chauffage (kW)
     - 55,86
     - 55,87
   * - Air évité, porte tournante
     - Besoin de chauffage (kW)
     - 100,1
     - 100,1
   * - Cheminée abandonnée
     - Tirage théorique (Pa)
     - 8,778
     - 8,778

**7 grandeurs sur 7** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
