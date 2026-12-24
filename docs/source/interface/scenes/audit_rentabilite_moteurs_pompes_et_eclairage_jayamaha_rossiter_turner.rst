.. _scene_audit_rentabilite_moteurs_pompes_et_eclairage_jayamaha_rossiter_turner:

Audit - rentabilite, moteurs, pompes et eclairage (Jayamaha, Rossiter, Turner)
==============================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_rentabilite_moteurs_pompes_et_eclairage_jayamaha_rossiter_turner.svg
   :alt: Scène Audit - rentabilite, moteurs, pompes et eclairage (Jayamaha, Rossiter, Turner)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- L. Jayamaha (2007), p. 47, 217 et 227 du PDF. A. Rossiter et B. Jones (2015), p. 210 à 214. W. Turner, 5e éd. (2005), p. 202, 315, 328 et 409.
- Ex. 2.2 : groupe à 0,50 contre 0,55 kW/RT. Publié 984 358 et 1 027 793 $ sur dix ans, soit 43 435 $ d'écart.
- Ex. 8.1 : 88 à 93 %. Publié 10 008 kWh/an.
- P. 315 : 904 $/an à vitesse égale. À 1 790 tr/min au lieu de 1 775, la charge monte de 2,6 % : publié 262 $/an.
- P. 214 : 41,6 kW évités par la vitesse variable. Publié 7 mois. P. 211 : vannes de débit minimal, publié 5 mois.
- P. 328 : volet remplacé par un variateur. Publié 88 000 kWh/an et 4 ans.
- P. 409 : tubes, fluocompactes, détecteurs, sorties à DEL. Publié 5 621, 10 999, 2 016 et 3 851 $/an.
- Ex. 8.4 : pointe de 1 200 à 900 kW. Publié 28 500 $/an avec 10 $/kW. Erreur du livre : l'énoncé dit 1 $/kW, soit une perte de 3 900 $/an.
- Ex. 6 : 17,2 M$ de plus, 5,4 M$/an de moins. Publié 3,2 ans.

**Nœuds employés** (27 nœuds, 9 liaisons) : Afficheur multi-signaux ×9, Libelle ×9, Rentabilité (retour, VAN, TRI) ×4, Remplacement d'équipement (économie) ×3, Synthèse des actions d'audit, Facture d'électricité générique.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - rentabilite, moteurs, pompes et eclairage (Jayamaha, Rossiter, Turner)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_free_cooling.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Groupe froid, dix ans
     - VAN (monnaie)
     - 43 435
     - 43 436
   * - Moteur de 18,7 kW
     - Économie (unité/an)
     - 10 008
     - 10 008
   * - Moteur neuf plus rapide
     - Gain annuel (monnaie/an)
     - 262,0
     - 261,6
   * - Pompe étranglée, variateur
     - Temps de retour simple (ans)
     - 0,5833
     - 0,5634
   * - Pompes, recirculation
     - Temps de retour simple (ans)
     - 0,4167
     - 0,4001
   * - Ventilateur de chaudière
     - Économie (unité/an)
     - 88 000
     - 88 000
   * - Ventilateur de chaudière
     - Temps de retour simple (ans)
     - 4,000
     - 3,977
   * - Éclairage, quatre actions
     - Gain total (monnaie/an)
     - 22 487
     - 22 487
   * - Pointe écrêtée
     - Économie de toutes les périodes (monnaie)
     - 28 500
     - 28 500
   * - Cogénération, 28 MW
     - Temps de retour simple (ans)
     - 3,200
     - 3,185

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
