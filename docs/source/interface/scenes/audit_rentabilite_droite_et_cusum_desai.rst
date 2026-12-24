.. _scene_audit_rentabilite_droite_et_cusum_desai:

Audit - rentabilite, droite et CUSUM (Desai)
============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_rentabilite_droite_et_cusum_desai.svg
   :alt: Scène Audit - rentabilite, droite et CUSUM (Desai)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Desai, Handbook of Energy Audit, McGraw Hill Education (India), 2015. Pages du PDF. Prix en roupies.
- Il donne une VAN de 7 139 à 16 %. Elle vaut 2 036. À 17 et 18 % : retrouvé.
- 530 tep pour 950 t : ce mois fait à lui seul un tiers de l'économie.
- Flux nets d'entretien, revente en année 4. Publié : VAN 8 955 à 12 %, TRI 17,28 %.
- Atelier, 12 semaines. Publié : 0,9572 × tonnes + 20,277 ; R² 0,9049.
- Roue de récupération au mois 12. Publié : 0,5651 × t + 216,69 ; CUSUM −643,5 (droite arrondie), −647,3 sans arrondi.

**Nœuds employés** (12 nœuds, 3 liaisons) : Libelle ×6, Afficheur multi-signaux ×3, Droite énergie-production ×2, Rentabilité (retour, VAN, TRI).

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - rentabilite, droite et CUSUM (Desai)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Machine de 83 200 roupies
     - Rentabilité (retour, VAN, TRI)
     - Temps de retour simple (ans) = 2.7803 ; VAN (monnaie) = 8956 ; TRI (%) = 17.282
   * - Afficheur
     - Afficheur multi-signaux
     - VAN à 12 % : 8956 roupies ; TRI : 17.28 % ; Retour : 2.8 ans ; Valeurs = 8956 ; 17.28 ; 2.8 ; Source = Rentabilité (retour, VAN, TRI)
   * - Atelier, 12 semaines
     - Droite énergie-production
     - Conformité du modèle = NON CONFORME : /t/ de la constante 2,04 < 2,23 ; Droite = E (kWh) = 20,2774 + 0,957167 × tonnes ; Pente (première variable) (énergie/unité) = 0.95717
   * - Afficheur
     - Afficheur multi-signaux
     - Pente : 0.9572 kWh/t ; Constante : 20.28 kWh ; R² : 0.9049 ; Valeurs = 0.9572 ; 20.28 ; 0.9049 ; Source = Droite énergie-production
   * - Traitement thermique, 24 mois
     - Droite énergie-production
     - Conformité du modèle = conforme ; Droite = E (tep) = 216,685 + 0,565097 × tonnes ; Pente (première variable) (énergie/unité) = 0.5651
   * - Afficheur
     - Afficheur multi-signaux
     - Pente : 0.5651 tep/t ; Constante : 216.69 tep ; CUSUM final : -647.3 tep ; Économie : 647.3 tep ; Valeurs = 0.5651 ; 216.69 ; -647.3 ; 647.3 ; Source = Droite énergie-production
   * - Référence
     - Libelle
     - Texte = S. Desai, Handbook of Energy ; Audit, McGraw Hill Education ; (India), 2015. Pages du PDF. ; Prix en roupies.
   * - Tableau 2.3 p. 65, livre faux
     - Libelle
     - Texte = Il donne une VAN de 7 139 à ; 16 %. Elle vaut 2 036. ; À 17 et 18 % : retrouvé.
   * - Mois 21 à vérifier
     - Libelle
     - Texte = 530 tep pour 950 t : ce mois ; fait à lui seul un tiers de ; l'économie.
   * - Ex. 2.1 et 2.2 p. 64, retrouvé
     - Libelle
     - Texte = Flux nets d'entretien, revente ; en année 4. Publié : VAN 8 955 ; à 12 %, TRI 17,28 %.
   * - Tableau 2.4 p. 67, retrouvé
     - Libelle
     - Texte = Atelier, 12 semaines. Publié : ; 0,9572 × tonnes + 20,277 ; ; R² 0,9049.
   * - Ex. 2.3 p. 68 à 71
     - Libelle
     - Texte = Roue de récupération au mois 12. ; Publié : 0,5651 × t + 216,69 ; ; CUSUM −643,5 (droite arrondie), ; −647,3 sans arrondi.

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
   * - Machine de 83 200 roupies
     - VAN (monnaie)
     - 8 955
     - 8 956
   * - Machine de 83 200 roupies
     - TRI (%)
     - 17,28
     - 17,28
   * - Atelier, 12 semaines
     - Pente (première variable) (énergie/unité)
     - 0,9572
     - 0,9572
   * - Atelier, 12 semaines
     - Constante de la droite (énergie)
     - 20,28
     - 20,28
   * - Atelier, 12 semaines
     - R²
     - 0,9049
     - 0,9049
   * - Traitement thermique, 24 mois
     - Pente (première variable) (énergie/unité)
     - 0,5651
     - 0,5651
   * - Traitement thermique, 24 mois
     - Constante de la droite (énergie)
     - 216,7
     - 216,7
   * - Traitement thermique, 24 mois
     - CUSUM final (réel − modèle) (énergie)
     - −647,3
     - −647,3

**8 grandeurs sur 8** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
