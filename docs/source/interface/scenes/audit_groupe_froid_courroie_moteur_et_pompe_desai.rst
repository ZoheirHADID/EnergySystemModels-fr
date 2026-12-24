.. _scene_audit_groupe_froid_courroie_moteur_et_pompe_desai:

Audit - groupe froid, courroie, moteur et pompe (Desai)
=======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_groupe_froid_courroie_moteur_et_pompe_desai.svg
   :alt: Scène Audit - groupe froid, courroie, moteur et pompe (Desai)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Desai, Handbook of Energy Audit, McGraw Hill Education (India), 2015. Pages du PDF. Prix en roupies.
- Quatre équipements différents : ne pas additionner leurs économies.
- Groupe froid 800 kW, COP 3,5 puis 4,5. Publié : 50 800 kWh, 304 800 roupies/an, retour de moins de 2,5 ans.
- Courroie de 93 à 98 %, moteur de 100 hp. Publié : 27 300 kWh/an ; le livre prend 5,2 % au lieu de 5,10 %.
- Moteur de 3,7 kW, rendement de 85 à 88,3 %. Publié : 2 600 roupies/an, retour 10 mois.
- Pompe à 76 ou 82 %, 8 000 m3/h. Publié : 10,94 kW et 4 mois. Ses données donnent 83,95 kW et 0,5 mois.

**Nœuds employés** (14 nœuds, 4 liaisons) : Libelle ×6, Remplacement d'équipement (économie) ×4, Afficheur multi-signaux ×4.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - groupe froid, courroie, moteur et pompe (Desai)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Groupe froid de 800 kW
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 2.2857e+05 ; Consommation après (unité/an) = 1.7778e+05 ; Économie (unité/an) = 50794
   * - Afficheur
     - Afficheur multi-signaux
     - Économie : 50794 kWh/an ; Soit : 22.2 % ; Gain : 304762 roupies/an ; Retour : 29.5 mois ; Valeurs = 50794 ; 22.2 ; 304762 ; 29.5 ; Source = Remplacement d'équipement (économie)
   * - Courroie d'un moteur de 100 hp
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 5.25e+05 ; Consommation après (unité/an) = 4.9821e+05 ; Économie (unité/an) = 26786
   * - Afficheur
     - Afficheur multi-signaux
     - Économie : 26786 kWh/an ; Soit : 5.1 % ; Gain : 160714 roupies/an ; Valeurs = 26786 ; 5.1 ; 160714 ; Source = Remplacement d'équipement (économie)
   * - Moteur de 3,7 kW
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 13929 ; Consommation après (unité/an) = 13409 ; Économie (unité/an) = 520.58
   * - Afficheur
     - Afficheur multi-signaux
     - Économie : 521 kWh/an ; Soit : 3.7 % ; Gain : 2603 roupies/an ; Retour : 10.0 mois ; Valeurs = 521 ; 3.7 ; 2603 ; 10.0 ; Source = Remplacement d'équipement (économie)
   * - Choix d'une pompe, 8 000 m3/h
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 5.0467e+06 ; Consommation après (unité/an) = 4.6774e+06 ; Économie (unité/an) = 3.6927e+05
   * - Afficheur
     - Afficheur multi-signaux
     - Économie : 369270 kWh/an ; Soit : 7.3 % ; Gain : 2584893 roupies/an ; Retour : 0.5 mois ; Valeurs = 369270 ; 7.3 ; 2584893 ; 0.5 ; Source = Remplacement d'équipement (économie)
   * - Référence
     - Libelle
     - Texte = S. Desai, Handbook of Energy ; Audit, McGraw Hill Education ; (India), 2015. Pages du PDF. ; Prix en roupies.
   * - Cas indépendants
     - Libelle
     - Texte = Quatre équipements différents : ; ne pas additionner leurs ; économies.
   * - Ex. 9.2 p. 201, retrouvé
     - Libelle
     - Texte = Groupe froid 800 kW, COP 3,5 ; puis 4,5. Publié : 50 800 kWh, ; 304 800 roupies/an, retour de ; moins de 2,5 ans.
   * - Ex. 11.3 p. 248, écart 1,9 %
     - Libelle
     - Texte = Courroie de 93 à 98 %, moteur de ; 100 hp. Publié : 27 300 kWh/an ; ; le livre prend 5,2 % au lieu ; de 5,10 %.
   * - Ex. 11.4 p. 254, retrouvé
     - Libelle
     - Texte = Moteur de 3,7 kW, rendement de ; 85 à 88,3 %. Publié : 2 600 ; roupies/an, retour 10 mois.
   * - Ex. 12.A.3 p. 269, livre faux
     - Libelle
     - Texte = Pompe à 76 ou 82 %, 8 000 m3/h. ; Publié : 10,94 kW et 4 mois. ; Ses données donnent 83,95 kW ; et 0,5 mois.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_desai_electricite.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Groupe froid de 800 kW
     - Économie (unité/an)
     - 50 800
     - 50 794
   * - Groupe froid de 800 kW
     - Gain annuel (monnaie/an)
     - 304 800
     - 304 762
   * - Groupe froid de 800 kW
     - Temps de retour simple (ans)
     - 2,460
     - 2,461
   * - Courroie d'un moteur de 100 hp
     - Économie (unité/an)
     - 26 786
     - 26 786
   * - Moteur de 3,7 kW
     - Gain annuel (monnaie/an)
     - 2 600
     - 2 603
   * - Moteur de 3,7 kW
     - Temps de retour simple (ans)
     - 0,8333
     - 0,8318
   * - Choix d'une pompe, 8 000 m3/h
     - Économie (unité/an)
     - 369 380
     - 369 270

**7 grandeurs sur 7** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
