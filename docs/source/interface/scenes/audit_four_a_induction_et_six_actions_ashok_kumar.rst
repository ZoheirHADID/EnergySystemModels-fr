.. _scene_audit_four_a_induction_et_six_actions_ashok_kumar:

Audit - four a induction et six actions (Ashok Kumar)
=====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_four_a_induction_et_six_actions_ashok_kumar.svg
   :alt: Scène Audit - four a induction et six actions (Ashok Kumar)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- L. Ashok Kumar, G. Ganesan (éd.), Energy Audit and Management (2023). Pages du PDF.
- Four à induction (p. 156) : 626 puis 617 kWh/t, 14 t/jour déduites. Publié 37 800 kWh/an et 283 500 Rs/an.
- Retours publiés : 2, 22 et 24 mois (p. 72, 76, 173), puis 3, 13 et 25 mois (p. 173, 185, 186).
- Usines différentes : ne pas additionner. TRI : 10 ans, hypothèse de la scène, absente du livre.

**Nœuds employés** (18 nœuds, 7 liaisons) : Afficheur multi-signaux ×7, Rentabilité (retour, VAN, TRI) ×6, Libelle ×4, Remplacement d'équipement (économie).

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - four a induction et six actions (Ashok Kumar)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Four à induction, 600 à 630 kW
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 2.6292e+06 ; Consommation après (unité/an) = 2.5914e+06 ; Économie (unité/an) = 37800
   * - Afficheur
     - Afficheur multi-signaux
     - Four à induction, économie : 37800 kWh/an ; Soit : 1.4 % ; Gain : 283500 Rs/an ; Valeurs = 37800 ; 1.4 ; 283500 ; Source = Remplacement d'équipement (économie)
   * - Chauffage à la vapeur
     - Rentabilité (retour, VAN, TRI)
     - Temps de retour simple (ans) = 0.15 ; VAN (monnaie) = 1.1989e+07 ; TRI (%) = 666.67
   * - Afficheur
     - Afficheur multi-signaux
     - Chauffage à la vapeur, retour : 1.8 mois ; TRI sur 10 ans : 667 % ; Valeurs = 1.8 ; 667 ; Source = Rentabilité (retour, VAN, TRI)
   * - Thyristors de fours
     - Rentabilité (retour, VAN, TRI)
     - Temps de retour simple (ans) = 1.8477 ; VAN (monnaie) = 8.6044e+05 ; TRI (%) = 53.369
   * - Afficheur
     - Afficheur multi-signaux
     - Thyristors de fours, retour : 22.2 mois ; TRI sur 10 ans : 53 % ; Valeurs = 22.2 ; 53 ; Source = Rentabilité (retour, VAN, TRI)
   * - Stabilisateur 500 kVA
     - Rentabilité (retour, VAN, TRI)
     - Temps de retour simple (ans) = 1.9611 ; VAN (monnaie) = 1.1108e+06 ; TRI (%) = 50.114
   * - Afficheur
     - Afficheur multi-signaux
     - Stabilisateur 500 kVA, retour : 23.5 mois ; TRI sur 10 ans : 50 % ; Valeurs = 23.5 ; 50 ; Source = Rentabilité (retour, VAN, TRI)
   * - Condensateurs 115 kvar
     - Rentabilité (retour, VAN, TRI)
     - Temps de retour simple (ans) = 0.27093 ; VAN (monnaie) = 3.4904e+05 ; TRI (%) = 369.1
   * - Afficheur
     - Afficheur multi-signaux
     - Condensateurs 115 kvar, retour : 3.3 mois ; TRI sur 10 ans : 369 % ; Valeurs = 3.3 ; 369 ; Source = Rentabilité (retour, VAN, TRI)
   * - Moteur à la bonne taille
     - Rentabilité (retour, VAN, TRI)
     - Temps de retour simple (ans) = 1.0716 ; VAN (monnaie) = 44972 ; TRI (%) = 93.187
   * - Afficheur
     - Afficheur multi-signaux
     - Moteur à la bonne taille, retour : 12.9 mois ; TRI sur 10 ans : 93 % ; Valeurs = 12.9 ; 93 ; Source = Rentabilité (retour, VAN, TRI)
   * - Variateur de pompe
     - Rentabilité (retour, VAN, TRI)
     - Temps de retour simple (ans) = 2.1466 ; VAN (monnaie) = 3.0731e+05 ; TRI (%) = 45.49
   * - Afficheur
     - Afficheur multi-signaux
     - Variateur de pompe, retour : 25.8 mois ; TRI sur 10 ans : 45 % ; Valeurs = 25.8 ; 45 ; Source = Rentabilité (retour, VAN, TRI)
   * - …
     - 
     - 4 autres nœuds non reproduits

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
   * - Four à induction, 600 à 630 kW
     - Économie (unité/an)
     - 37 800
     - 37 800
   * - Four à induction, 600 à 630 kW
     - Gain annuel (monnaie/an)
     - 283 500
     - 283 500
   * - Four à induction, 600 à 630 kW
     - Économie (%)
     - 1,400
     - 1,438
   * - Chauffage à la vapeur
     - Temps de retour simple (ans)
     - 0,1667
     - 0,1500
   * - Thyristors de fours
     - Temps de retour simple (ans)
     - 1,833
     - 1,848
   * - Stabilisateur 500 kVA
     - Temps de retour simple (ans)
     - 2,000
     - 1,961
   * - Condensateurs 115 kvar
     - Temps de retour simple (ans)
     - 0,2500
     - 0,2709
   * - Moteur à la bonne taille
     - Temps de retour simple (ans)
     - 1,083
     - 1,072
   * - Variateur de pompe
     - Temps de retour simple (ans)
     - 2,083
     - 2,147

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
