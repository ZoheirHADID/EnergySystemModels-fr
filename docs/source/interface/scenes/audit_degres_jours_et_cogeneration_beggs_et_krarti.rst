.. _scene_audit_degres_jours_et_cogeneration_beggs_et_krarti:

Audit - degres-jours et cogeneration (Beggs et Krarti)
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_degres_jours_et_cogeneration_beggs_et_krarti.svg
   :alt: Scène Audit - degres-jours et cogeneration (Beggs et Krarti)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- C. Beggs (2009), p. 201 : bureaux de 190 kW. Publié 461 636 kWh/an ; avec 48 kW d'apports, base 14,9 °C et 430 245 kWh/an.
- La base de 15,5 °C contient déjà 43,5 kW d'apports : elle ne décrit pas un bâtiment sans apports.
- M. Krarti (2011), p. 163 et 165. Publié : 35 413 kWh/an et 3,0 ans ; 19 920 kWh/an et 1,5 an.
- Beggs p. 245 : 263,2 kW de gaz contre 402,9 kW en production séparée, pour 80 kW électriques et 122 kW de chaleur.
- Beggs p. 256 : 3,8 et 5,02 ans publiés. Avec la chaudière d'appoint, que le livre oublie : 4,7 et 5,6 ans.
- Krarti p. 303 : publié 21 580 $/an et 7,0 ans, chaudière à 65 %. L'énoncé dit 70 % : 19 947 $/an et 7,5 ans.

**Nœuds employés** (22 nœuds, 8 liaisons) : Afficheur multi-signaux ×8, Libelle ×6, Chauffage par degrés-jours ×4, Cogénération ou production séparée ×4.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - degres-jours et cogeneration (Beggs et Krarti)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_bilans.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Bureaux, base 15,5 °C
     - Consommation (kWh/an)
     - 461 636
     - 461 636
   * - Bureaux, base 15,5 °C
     - Apports compris dans la base (kW)
     - 43,54
     - 43,54
   * - Bureaux, 48 kW d'apports
     - Consommation (kWh/an)
     - 430 245
     - 430 439
   * - Bureaux, 48 kW d'apports
     - Base retenue (température d'équilibre) (°C)
     - 14,94
     - 14,94
   * - Toiture isolée, 500 m²
     - Économie (kWh/an)
     - 35 413
     - 35 413
   * - Toiture isolée, 500 m²
     - Temps de retour simple (ans)
     - 3,000
     - 3,026
   * - Infiltrations réduites
     - Économie (kWh/an)
     - 19 920
     - 19 920
   * - Infiltrations réduites
     - Temps de retour simple (ans)
     - 1,500
     - 1,506
   * - Cogénération 80 kW
     - Combustible consommé (kW)
     - 263,2
     - 263,2
   * - Cogénération 80 kW
     - Production séparée équivalente (kW)
     - 402,9
     - 402,8
   * - Cogénération 80 kW
     - Chaleur récupérée (kW)
     - 122,0
     - 122,0
   * - Calée sur l'électricité
     - Coût avec cogénération (monnaie/an)
     - 53 904
     - 53 904
   * - Calée sur l'électricité
     - Temps de retour simple (ans)
     - 3,830
     - 3,831
   * - Calée sur la chaleur
     - Coût avec cogénération (monnaie/an)
     - 46 293
     - 46 291
   * - Calée sur la chaleur
     - Temps de retour simple (ans)
     - 5,020
     - 5,018
   * - Hôpital, 60 kW
     - Gain annuel (monnaie/an)
     - 19 947
     - 19 947
   * - Hôpital, 60 kW
     - Temps de retour simple (ans)
     - 7,520
     - 7,520

**17 grandeurs sur 17** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
