.. _scene_audit_parois_toiture_et_vitrage_beggs_et_krarti:

Audit - parois, toiture et vitrage (Beggs et Krarti)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_parois_toiture_et_vitrage_beggs_et_krarti.svg
   :alt: Scène Audit - parois, toiture et vitrage (Beggs et Krarti)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- C. Beggs, 2e éd. (2009), ex. 10.1, 10.2 et 10.5, p. 192 à 203 du PDF. M. Krarti, 2e éd. (2011), ex. 6.4 p. 164.
- 10.1 : publié 0,995 et 0,452 W/m².K ; 54,6 % de pertes en moins. Retrouvé.
- 10.2 : 3 vol/h, 800 m³. Publié 8,39 + 17,60 = 25,99 kW. Air pris au même débit massique que le livre.
- Degrés-jours : la paroi travaille 8 760 h à l'écart moyen DJ/365.
- 10.5 : 2 350 DJ, rendement 0,70, 1,5 p/kWh. Publié 68,49 kWh/m², 1,03 £ et 1,94 an.
- 6.4 : publié 27 897 kWh/an. Erreur du livre : EER 8 pris pour un COP. Froid : 1 352 kWh/an et non 396 ; retour 10,3 ans.

**Nœuds employés** (24 nœuds, 9 liaisons) : Afficheur multi-signaux ×9, Paroi composite ×6, Libelle ×6, Rentabilité (retour, VAN, TRI) ×2, Volume de bâtiment.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - parois, toiture et vitrage (Beggs et Krarti)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_autres_livres.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Mur, lame d'air vide
     - Coefficient U (W/m².K)
     - 0,9950
     - 0,9950
   * - Mur, lame d'air remplie
     - Coefficient U (W/m².K)
     - 0,4520
     - 0,4520
   * - Bâtiment à -1 °C
     - Besoin de chauffage (kW)
     - 25,99
     - 25,97
   * - Bâtiment à -1 °C
     - Pertes par l'enveloppe (kW)
     - 8,386
     - 8,386
   * - Toiture, U = 1,1
     - Énergie perdue (MWh/an)
     - 62,04
     - 62,00
   * - Toiture, U = 0,25
     - Énergie perdue (MWh/an)
     - 14,10
     - 14,10
   * - Toiture, rentabilité
     - Temps de retour simple (ans)
     - 1,940
     - 1,947
   * - Vitrage, U = 4,61
     - Énergie perdue (MWh/an)
     - 49,66
     - 49,70
   * - Vitrage, U = 2,02
     - Énergie perdue (MWh/an)
     - 21,76
     - 21,80
   * - Vitrage, rentabilité
     - Temps de retour simple (ans)
     - 10,26
     - 10,26

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
