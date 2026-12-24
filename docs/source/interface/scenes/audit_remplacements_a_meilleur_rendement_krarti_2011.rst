.. _scene_audit_remplacements_a_meilleur_rendement_krarti_2011:

Audit - remplacements a meilleur rendement (Krarti 2011)
========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_remplacements_a_meilleur_rendement_krarti_2011.svg
   :alt: Scène Audit - remplacements a meilleur rendement (Krarti 2011)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- M. Krarti, Energy Audit of Building Systems, 2e éd. (2011), exemples 5.2, 5.5, 8.2, 9.2 et 9.3 (p. 111, 127, 207, 229 et 231 du PDF). Publié : 2 565 kWh/an et 1,2 an ; 5 710 kWh/an et 5,0 ans ; 107 140 L/an et 1,0 an ; 50 800 kWh/an et 4,2 ans ; 13 890 kWh/an et 970 $/an. Tout est retrouvé. Transformateur : l'énoncé donne 0,10 $/kWh, la solution calcule avec 0,07 ; c'est la seconde valeur qui est saisie. Les cinq cas sont indépendants : ne pas additionner leurs économies.

**Nœuds employés** (11 nœuds, 5 liaisons) : Remplacement d'équipement (économie) ×5, Afficheur multi-signaux ×5, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - remplacements a meilleur rendement (Krarti 2011)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Moteur de 7,46 kW
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 35106 ; Consommation après (unité/an) = 32541 ; Économie (unité/an) = 2565
   * - Afficheur
     - Afficheur multi-signaux
     - Moteur de 7,46 kW, économie : 2565 kWh/an ; Soit : 7.3 % ; Gain : 256 $/an ; Retour : 1.2 ans ; Valeurs = 2565 ; 7.3 ; 256 ; 1.2 ; Source = Remplacement d'équipement (économie)
   * - Transformateur de 500 kVA
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 1.1364e+06 ; Consommation après (unité/an) = 1.1307e+06 ; Économie (unité/an) = 5710.4
   * - Afficheur
     - Afficheur multi-signaux
     - Transformateur de 500 kVA, économie : 5710 kWh/an ; Soit : 0.5 % ; Gain : 400 $/an ; Retour : 5.0 ans ; Valeurs = 5710 ; 0.5 ; 400 ; 5.0 ; Source = Remplacement d'équipement (économie)
   * - Réglage d'une chaudière
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 1.5e+06 ; Consommation après (unité/an) = 1.3929e+06 ; Économie (unité/an) = 1.0714e+05
   * - Afficheur
     - Afficheur multi-signaux
     - Réglage d'une chaudière, économie : 107143 L/an ; Soit : 7.1 % ; Gain : 21429 $/an ; Retour : 0.9 ans ; Valeurs = 107143 ; 7.1 ; 21429 ; 0.9 ; Source = Remplacement d'équipement (économie)
   * - Groupe froid de 800 kW
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 2.2857e+05 ; Consommation après (unité/an) = 1.7778e+05 ; Économie (unité/an) = 50794
   * - Afficheur
     - Afficheur multi-signaux
     - Groupe froid de 800 kW, économie : 50794 kWh/an ; Soit : 22.2 % ; Gain : 3556 $/an ; Retour : 4.2 ans ; Valeurs = 50794 ; 22.2 ; 3556 ; 4.2 ; Source = Remplacement d'équipement (économie)
   * - Eau glacée relevée de 2,5 K
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 1.875e+05 ; Consommation après (unité/an) = 1.7361e+05 ; Économie (unité/an) = 13889
   * - Afficheur
     - Afficheur multi-signaux
     - Eau glacée relevée de 2,5 K, économie : 13889 kWh/an ; Soit : 7.4 % ; Gain : 972 $/an ; Valeurs = 13889 ; 7.4 ; 972 ; Source = Remplacement d'équipement (économie)
   * - Référence
     - Libelle
     - Texte = M. Krarti, Energy Audit of Building Systems, 2e éd. (2011), exemples 5.2, 5.5, 8.2, 9.2 et 9.3 (p. 111, 127, 207, ; 229 et 231 du PDF). Publié : 2 565 kWh/an et 1,2 an ; 5 710 kWh/an et 5,0 ans ; 107 140 L/an et 1,0 an ; ; 50 800 kWh/an et 4,2 ans ; 13 890 kWh/an et 970 $/an. Tout est retrouvé. ; Transformateur : l'énoncé donne 0,10 $/kWh, la solution calcule avec 0,07 ; c'est la seconde valeur qui est saisie. ; Les cinq cas sont indépendants : ne pas additionner leurs économies.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_energetique.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Moteur de 7,46 kW
     - Économie (unité/an)
     - 2 565
     - 2 565
   * - Moteur de 7,46 kW
     - Temps de retour simple (ans)
     - 1,200
     - 1,170
   * - Transformateur de 500 kVA
     - Économie (unité/an)
     - 5 710
     - 5 710
   * - Transformateur de 500 kVA
     - Temps de retour simple (ans)
     - 5,000
     - 5,003
   * - Réglage d'une chaudière
     - Économie (unité/an)
     - 107 140
     - 107 143
   * - Réglage d'une chaudière
     - Temps de retour simple (ans)
     - 0,9330
     - 0,9333
   * - Groupe froid de 800 kW
     - Économie (unité/an)
     - 50 800
     - 50 794
   * - Groupe froid de 800 kW
     - Temps de retour simple (ans)
     - 4,200
     - 4,219
   * - Eau glacée relevée de 2,5 K
     - Économie (unité/an)
     - 13 890
     - 13 889
   * - Eau glacée relevée de 2,5 K
     - Gain annuel (monnaie/an)
     - 970,0
     - 972,2

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
