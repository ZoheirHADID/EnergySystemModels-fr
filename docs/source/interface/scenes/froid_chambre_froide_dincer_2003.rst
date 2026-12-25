.. _scene_froid_chambre_froide_dincer_2003:

Froid - chambre froide (Dincer 2003)
====================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_froid_chambre_froide_dincer_2003.svg
   :alt: Scène Froid - chambre froide (Dincer 2003)
   :align: center
   :width: 391px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- I. Dincer, Refrigeration Systems and Applications (2003), exemple 6.1, p. 405 et 406 : chambre de 20 x 10 x 10 m, 50 t par jour, air extérieur à 45 °C. Publié : parois 11 540 W, produits 12 114 W, air 10 467 W, dégivrage 1 406 W, total 40 179 W et machine de 53 573 W sur 18 h. Le total calculé est 0,5 % plus bas : la source compte les 1 250 W de ventilateurs pour 1 250 kcal/h.

**Nœuds employés** (3 nœuds, 1 liaisons) : Chambre froide (bilan frigorifique), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Froid - chambre froide (Dincer 2003)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Chambre à -18 °C
     - Chambre froide (bilan frigorifique)
     - Charge moyenne sur 24 h (W) = 39976 ; Puissance de la machine (W) = 53302 ; Parois (W) = 11540
   * - Référence
     - Libelle
     - Texte = I. Dincer, Refrigeration Systems and Applications (2003), exemple 6.1, p. 405 et 406 : chambre de 20 x 10 x 10 m, ; 50 t par jour, air extérieur à 45 °C. Publié : parois 11 540 W, produits 12 114 W, air 10 467 W, dégivrage ; 1 406 W, total 40 179 W et machine de 53 573 W sur 18 h. Le total calculé est 0,5 % plus bas : la source compte ; les 1 250 W de ventilateurs pour 1 250 kcal/h.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance de la machine : 53.3 kW ; Charge moyenne sur 24 h : 40.0 kW ; Produits (moyenne sur 24 h) : 12.1 kW ; Parois : 11.5 kW ; Entrée d'air : 10.5 kW ; Entrée d'air, part sensible : 4692 W ; Éclairage, personnes, ventilateurs : 4448 W ; Dégivrage : 1407 W ; Valeurs = 53.3 ; 40.0 ; 12.1 ; 11.5 ; 10.5 ; 4692 ; 4448 ; 1407 ; Source = Chambre froide (bilan frigorifique)

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_froid_sechage_adsorption.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Chambre à -18 °C
     - Parois (W)
     - 11 540
     - 11 540
   * - Chambre à -18 °C
     - Produits (moyenne sur 24 h) (W)
     - 12 115
     - 12 115
   * - Chambre à -18 °C
     - Entrée d'air (W)
     - 10 467
     - 10 467
   * - Chambre à -18 °C
     - Puissance de la machine (W)
     - 53 573
     - 53 302

**4 grandeurs sur 4** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
