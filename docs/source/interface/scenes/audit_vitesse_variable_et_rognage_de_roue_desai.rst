.. _scene_audit_vitesse_variable_et_rognage_de_roue_desai:

Audit - vitesse variable et rognage de roue (Desai)
===================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_vitesse_variable_et_rognage_de_roue_desai.svg
   :alt: Scène Audit - vitesse variable et rognage de roue (Desai)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Desai, Handbook of Energy Audit, McGraw Hill Education (India), 2015. Pages du PDF. Prix en roupies.
- Ventilateur 50 hp, 6 roupies/kWh, 2 500 h/an. Publié : 559 500 à pleine vitesse, 313 320 ici : 246 180 économisées.
- Le livre ne donne que 50 hp : 26,11 m3/s et 1 000 Pa sont choisis pour 37,3 kW.
- Publié : 139 875 roupies. Retrouvé.
- Publié : 143 232 roupies. Retrouvé.
- Publié : 30 213 roupies. Retrouvé.
- De 3 500 à 2 900 tr/min. Publié : 911 L/min, 60,4 m, 15,07 kW au lieu de 26,5.
- Roue de 11 à 9 pouces. Publié : 5,75 kW au lieu de 10,5. En pratique : choisir la correction « stepanoff ».
- Publié : 12 pouces, 75,6 kW, diamètre arrondi. Débit imprimé en L/h : lire L/min. Il tombe de 720 à 619 m3/h.

**Nœuds employés** (21 nœuds, 6 liaisons) : Libelle ×9, Afficheur multi-signaux ×6, Ventilateur (puissance, SFP) ×3, Adaptation de pompe (vitesse ou rognage) ×3.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - vitesse variable et rognage de roue (Desai)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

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
   * - Ventilateur à 100 %, 625 h
     - Énergie (kWh/an)
     - 23 312
     - 23 312
   * - Ventilateur à 80 %, 1 250 h
     - Énergie (kWh/an)
     - 23 872
     - 23 872
   * - Ventilateur à 60 %, 625 h
     - Énergie (kWh/an)
     - 5 036
     - 5 036
   * - Pompe ralentie à 2 900 tr/min
     - Vitesse retenue (tr/min)
     - 2 900
     - 2 900
   * - Pompe ralentie à 2 900 tr/min
     - Puissance à l'arbre (W)
     - 15 070
     - 15 071
   * - Roue de 11 à 9 pouces
     - Diamètre de roue retenu (m)
     - 0,2286
     - 0,2286
   * - Roue de 11 à 9 pouces
     - Puissance à l'arbre (W)
     - 5 750
     - 5 751
   * - Roue rognée pour 37 m
     - Diamètre de roue retenu (m)
     - 0,3059
     - 0,3059
   * - Roue rognée pour 37 m
     - Puissance à l'arbre (W)
     - 76 390
     - 76 389

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
