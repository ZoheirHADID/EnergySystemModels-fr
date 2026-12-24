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

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Doty, Commercial Energy Auditing Reference Handbook, 3e éd. (2016). Pages du PDF.
- Coude (p. 159) : C de 0,90 à 0,20, 20 000 cfm. Publié 0,55 hp (410 W). Ventilateur (p. 402) : publié 0,57 kW.
- Froid (p. 414) : 100 kW d'informatique. Publié 34,1 kW à COP 2,93 et 14,8 kW à COP 6,74.
- Osmose (p. 665) : 600 mg/L, 75 % récupérés. Publié 2 364 mg/L et 25 gpm (1,58 kg/s) rejetés.
- Projet (p. 984) : 200 000 $ et 40 000 $/an sur 10 ans. Publié : retour 5 ans, TRI 15 %.
- Hotte de four (p. 106) : 5 348 cfm de 40 à 60 °F. Publié 115 517 Btu/h (33,9 kW).

**Nœuds employés** (20 nœuds, 8 liaisons) : Afficheur multi-signaux ×6, Libelle ×6, Ventilateur (puissance, SFP) ×2, Remplacement d'équipement (économie), Osmose inverse, Rentabilité (retour, VAN, TRI), Air Supply, Heating Coil, AirOutput.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - ventilateurs, froid, eau et air neuf (Doty)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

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
   * - Coude de gaine remplacé
     - Puissance à l'arbre (kW)
     - 0,4101
     - 0,4110
   * - Ventilateur de 0,5 hp d'air
     - Puissance électrique (kW)
     - 0,5700
     - 0,5690
   * - Froid pour 100 kW
     - Consommation avant (unité/an)
     - 34,10
     - 34,13
   * - Froid pour 100 kW
     - Consommation après (unité/an)
     - 14,80
     - 14,84
   * - Osmose inverse, 100 gpm
     - Salinité saumure (g/L)
     - 2,364
     - 2,360
   * - Osmose inverse, 100 gpm
     - Taux de rétention (-)
     - 0,9800
     - 0,9800
   * - Projet de 200 000 $
     - Temps de retour simple (ans)
     - 5,000
     - 5,000
   * - Projet de 200 000 $
     - TRI (%)
     - 15,00
     - 15,10
   * - Réchauffage à 60 °F
     - Qth(kW)
     - 33,85
     - 33,94

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
