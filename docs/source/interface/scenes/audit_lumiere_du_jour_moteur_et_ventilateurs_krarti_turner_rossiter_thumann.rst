.. _scene_audit_lumiere_du_jour_moteur_et_ventilateurs_krarti_turner_rossiter_thumann:

Audit - lumiere du jour, moteur et ventilateurs (Krarti, Turner, Rossiter, Thumann)
===================================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_lumiere_du_jour_moteur_et_ventilateurs_krarti_turner_rossiter_thumann.svg
   :alt: Scène Audit - lumiere du jour, moteur et ventilateurs (Krarti, Turner, Rossiter, Thumann)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- Krarti 2011, p. 121 : bureaux à Denver, lampes graduées près des vitrages. Publié : 25,3 %, 22 753 kWh/an.
- Turner 2005, p. 315 : le moteur neuf tourne plus vite, sa charge monte de 2,6 %. Publié : 262 $/an, 904 sinon.
- Rossiter 2015, p. 226 : 75 % de la puissance avec registre, 30 % en vitesse variable. Publié : 345 500 $/an.
- Rossiter 2015, p. 221 : 216 MWh/an avec aubages, 95,4 avec variateur. Publié : retour de 1,9 an.
- Thumann 2012, SIM 7-2 : ventilateurs arrêtés par horloge, 8 736 à 2 600 h/an. Publié : 47 600 $/an.
- Thumann 2012, SIM 8-1 : 10 000 cfm d'air neuf en moins. Publié : 6 698 $/an de chaleur.

**Nœuds employés** (18 nœuds, 6 liaisons) : Afficheur multi-signaux ×6, Libelle ×6, Remplacement d'équipement (économie) ×4, Éclairage (installation existante), Chauffage par degrés-jours.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - lumiere du jour, moteur et ventilateurs (Krarti, Turner, Rossiter, Thumann)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Lumière du jour
     - Éclairage (installation existante)
     - Indice du local = 15.517 ; Facteur d'utilisation = 0.6 ; Éclairement moyen maintenu (lx) = 480
   * - Afficheur
     - Afficheur multi-signaux
     - Lumière du jour : 25.3 % ; Économie : 22753 kWh/an ; Valeurs = 25.3 ; 22753 ; Source = Éclairage (installation existante)
   * - Moteur plus rapide
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 3.2541e+05 ; Consommation après (unité/an) = 3.2214e+05 ; Économie (unité/an) = 3272.9
   * - Afficheur
     - Afficheur multi-signaux
     - Moteur neuf : 262 $/an ; Économie : 3273 kWh/an ; Valeurs = 262 ; 3273 ; Source = Remplacement d'équipement (économie)
   * - Registre ou vitesse
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 7.2007e+06 ; Consommation après (unité/an) = 2.8803e+06 ; Économie (unité/an) = 4.3204e+06
   * - Afficheur
     - Afficheur multi-signaux
     - Ventilateur 1 096 kW : 345635 $/an ; Économie : 60 % ; Valeurs = 345635 ; 60 ; Source = Remplacement d'équipement (économie)
   * - Aubages ou variateur
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 216 ; Consommation après (unité/an) = 95.4 ; Économie (unité/an) = 120.6
   * - Afficheur
     - Afficheur multi-signaux
     - Variateur, retour : 1.9 ans ; Économie : 120.6 MWh/an ; Gain : 7839 $/an ; Valeurs = 1.9 ; 120.6 ; 7839 ; Source = Remplacement d'équipement (économie)
   * - Horloge
     - Remplacement d'équipement (économie)
     - Consommation avant (unité/an) = 8.4722e+05 ; Consommation après (unité/an) = 2.5215e+05 ; Économie (unité/an) = 5.9507e+05
   * - Afficheur
     - Afficheur multi-signaux
     - Horloge : 47606 $/an ; Économie : 595069 kWh/an ; Valeurs = 47606 ; 595069 ; Source = Remplacement d'équipement (économie)
   * - Air neuf réduit
     - Chauffage par degrés-jours
     - Consommation (kWh/an) = 4.9084e+05 ; Besoin de chaleur (kWh/an) = 3.1905e+05 ; Coefficient de pertes (W/K) = 5697.3
   * - Afficheur
     - Afficheur multi-signaux
     - Chaleur évitée : 6699 $/an ; Soit : 490844 kWh/an ; Valeurs = 6699 ; 490844 ; Source = Chauffage par degrés-jours
   * - Référence
     - Libelle
     - Texte = Krarti 2011, p. 121 : bureaux à ; Denver, lampes graduées près des ; vitrages. Publié : 25,3 %, 22 753 ; kWh/an.
   * - Référence
     - Libelle
     - Texte = Turner 2005, p. 315 : le moteur neuf ; tourne plus vite, sa charge monte de ; 2,6 %. Publié : 262 $/an, 904 sinon.
   * - …
     - 
     - 4 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_combustion.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Lumière du jour
     - Lumière du jour : part économisée (%)
     - 25,30
     - 25,28
   * - Lumière du jour
     - Lumière du jour : économie annuelle (kWh)
     - 22 753
     - 22 753
   * - Moteur plus rapide
     - Gain annuel (monnaie/an)
     - 262,0
     - 261,8
   * - Registre ou vitesse
     - Gain annuel (monnaie/an)
     - 345 500
     - 345 635
   * - Aubages ou variateur
     - Temps de retour simple (ans)
     - 1,900
     - 1,914
   * - Aubages ou variateur
     - Économie (unité/an)
     - 120,5
     - 120,6
   * - Horloge
     - Gain annuel (monnaie/an)
     - 47 600
     - 47 606
   * - Air neuf réduit
     - Coût annuel (monnaie/an)
     - 6 698
     - 6 699

**8 grandeurs sur 8** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
