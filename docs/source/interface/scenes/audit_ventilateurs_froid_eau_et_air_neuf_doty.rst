.. _scene_audit_ventilateurs_froid_eau_et_air_neuf_doty:

Audit - ventilateurs, froid, eau et air neuf (Doty)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_ventilateurs_froid_eau_et_air_neuf_doty.svg
   :alt: Scène Audit - ventilateurs, froid, eau et air neuf (Doty)
   :align: center
   :width: 687px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (20 nœuds, 8 liaisons) : Afficheur multi-signaux ×6, Libelle ×6, Ventilateur (puissance, SFP) ×2, Remplacement d'équipement (économie), Osmose inverse, Rentabilité (retour, VAN, TRI), Air Supply, Heating Coil, AirOutput.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - ventilateurs, froid, eau et air neuf (Doty)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** voir les valeurs affichées ci-dessous.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Coude de gaine remplacé
     - Ventilateur (puissance, SFP)
     - Puissance à l'arbre (kW) = 0.411 ; Puissance électrique (kW) = 0.411 ; SFP (W/(m³/s)) = 44
   * - Afficheur
     - Afficheur multi-signaux
     - Coude remplacé, économie : 411 W ; Valeurs = 411 ; Source = Ventilateur (puissance, SFP)
   * - Ventilateur de 0,5 hp d'air
     - Ventilateur (puissance, SFP)
     - Puissance à l'arbre (kW) = 0.497 ; Puissance électrique (kW) = 0.569 ; SFP (W/(m³/s)) = 569
   * - Afficheur
     - Afficheur multi-signaux
     - Ventilateur, moteur : 569 W ; Valeurs = 569 ; Source = Ventilateur (puissance, SFP)
   * - Froid pour 100 kW
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 34.13 ; Consommation après (unité/an) = 14.837 ; Économie (unité/an) = 19.293
   * - Afficheur
     - Afficheur multi-signaux
     - Froid, COP 2,93 : 34.1 kW ; Froid, COP 6,74 : 14.8 kW ; Valeurs = 34.1 ; 14.8 ; Source = Remplacement d'équipement (économie)
   * - Osmose inverse, 100 gpm
     - Osmose inverse
     - Pression osmotique alim. (bar) = 0.51 ; Pression osmotique perméat (bar) = 0.01 ; Δ pression osmotique (bar) = 0.50
   * - Afficheur
     - Afficheur multi-signaux
     - Osmose, rejet : 2364 mg/L ; Débit rejeté : 1.58 kg/s ; Rétention : 98 % ; Valeurs = 2364 ; 1.58 ; 98 ; Source = Osmose inverse
   * - Projet de 200 000 $
     - Rentabilité (retour, VAN, TRI)
     - Temps de retour simple (ans) = 5 ; VAN (monnaie) = 750.75 ; TRI (%) = 15.098
   * - Afficheur
     - Afficheur multi-signaux
     - Projet, TRI : 15.1 % ; Retour : 5.0 ans ; Valeurs = 15.1 ; 5.0 ; Source = Rentabilité (retour, VAN, TRI)
   * - Air neuf à 40 °F
     - Air Supply
     - Teneur en eau (g/kg as) = 2.5870 ; Enthalpie (kJ/kg as) = 10.9630 ; Débit d'air sec (kg/s) = 3.02216
   * - Réchauffage à 60 °F
     - Heating Coil
     - Qth(kW) = 33.942
   * - Vers le four
     - AirOutput
     - Humidité absolue (g/kg-as) = 2.59 g/kg-as ; Débit (kg/h) = 10907.9 kg/h ; Pression (bar) = 1.013 bar
   * - Afficheur
     - Afficheur multi-signaux
     - Air neuf, chaleur à fournir : 33.9 kW ; Valeurs = 33.9 ; Source = Heating Coil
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
