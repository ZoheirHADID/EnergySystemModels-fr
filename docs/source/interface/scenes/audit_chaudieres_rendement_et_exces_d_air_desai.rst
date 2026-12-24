.. _scene_audit_chaudieres_rendement_et_exces_d_air_desai:

Audit - chaudieres, rendement et exces d'air (Desai)
====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_chaudieres_rendement_et_exces_d_air_desai.svg
   :alt: Scène Audit - chaudieres, rendement et exces d'air (Desai)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Desai, Handbook of Energy Audit, ex. 4.1 et 4.3 (p. 96 et 101 du PDF).
- 4.1 : publié 79,58 % ; la formule imprimée donne 69,4 % (79,58 % à 750 kg/h de fioul).
- 4.1 : le fioul est remplacé par du méthane de même puissance PCS.
- 4.3 : 58 GJ/h, 78,2 puis 83,1 %. Publié 3 000 ₹/h ; calculé 3 010 ₹/h.
- 4.3 par les pertes, à vapeur égale : 4,7 % et non 5,9 %. Air 25 °C, eau 105 °C supposés.

**Nœuds employés** (25 nœuds, 16 liaisons) : Capteur ×6, Libelle ×5, Afficheur multi-signaux ×4, Source ×3, Chaudière vapeur à tubes d'eau ×3, Sortie ×3, Remplacement d'équipement (économie).

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - chaudieres, rendement et exces d'air (Desai)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Rendement direct (ex. 4.1)
     - Capteur
     - 240.0 °C ; 15.00 bar
   * - Sortie : Rendement direct (ex. 4.1)
     - Capteur
     - 198.3 °C ; 15.00 bar
   * - Sortie : Gaz : O2 7 %, fumées 200 °C
     - Capteur
     - 180.0 °C ; 10.00 bar
   * - Sortie : Gaz : O2 7 %, fumées 200 °C
     - Capteur
     - 179.9 °C ; 10.00 bar
   * - Sortie : Gaz : O2 2 %, fumées 150 °C
     - Capteur
     - 180.0 °C ; 10.00 bar
   * - Sortie : Gaz : O2 2 %, fumées 150 °C
     - Capteur
     - 179.9 °C ; 10.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_desai_thermique.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Rendement direct (ex. 4.1)
     - Puissance utile (vapeur + purge) (kW)
     - 6 831
     - 6 830
   * - Rendement direct (ex. 4.1)
     - Rendement direct (PCS)
     - 0,6940
     - 0,6939
   * - Gaz : O2 7 %, fumées 200 °C
     - Énergie du combustible (PCS) (kW)
     - 16 111
     - 16 111
   * - Gaz : O2 2 %, fumées 150 °C
     - Énergie du combustible (PCS) (kW)
     - 15 360
     - 15 360
   * - Réglage, rendements du livre (ex. 4.3)
     - Gain annuel (monnaie/an)
     - 24 076 800
     - 24 076 631
   * - Réglage, rendements du livre (ex. 4.3)
     - Économie (%)
     - 5,897
     - 5,897

**6 grandeurs sur 6** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
