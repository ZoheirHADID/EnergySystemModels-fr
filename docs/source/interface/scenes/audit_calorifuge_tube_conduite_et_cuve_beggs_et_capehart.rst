.. _scene_audit_calorifuge_tube_conduite_et_cuve_beggs_et_capehart:

Audit - calorifuge, tube, conduite et cuve (Beggs et Capehart)
==============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_calorifuge_tube_conduite_et_cuve_beggs_et_capehart.svg
   :alt: Scène Audit - calorifuge, tube, conduite et cuve (Beggs et Capehart)
   :align: center
   :width: 689px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- C. Beggs, 2e éd. (2009), ex. 10.6 et 10.7, p. 209 à 212 du PDF. Capehart, Turner, Kennedy, 5e éd. (2008), p. 381 à 385.
- 10.6 : publié 56,64 W/m et 36,3 °C isolé. Erreur du livre au tube nu : 625 W/m, avec le diamètre isolé. Juste : 344.
- 10.7 : publié 32 mm, 36,99 W/m et 3,34 £/m par an. Retrouvé.
- 11-1 : publié 28,05 kW nue et 3,66 kW avec 2 cm (résistance arrondie de 0,513 à 0,52).
- 11-3 : publié 44,2 W/m² d'isolant. Erreur du livre : multiplié par la surface du tube nu, 29,9 W/m. Juste : 43,8 W/m.

**Nœuds employés** (21 nœuds, 10 liaisons) : Afficheur multi-signaux ×6, Libelle ×5, Paroi composite ×3, Source ×2, Ligne vapeur ×2, Sortie ×2, Épaisseur économique de calorifuge.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - calorifuge, tube, conduite et cuve (Beggs et Capehart)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_autres_livres.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Tube, 25 mm d'isolant
     - Déperdition linéique (W/m)
     - 56,64
     - 56,60
   * - Tube, 25 mm d'isolant
     - T de surface (°C)
     - 36,30
     - 36,30
   * - Tube nu
     - Déperdition linéique (W/m)
     - 343,7
     - 343,7
   * - Eau chaude, sept épaisseurs
     - Épaisseur économique (mm)
     - 32,00
     - 32,00
   * - Eau chaude, sept épaisseurs
     - Perte linéique à cette épaisseur (W/m)
     - 36,99
     - 36,99
   * - Eau chaude, sept épaisseurs
     - Coût total sur la durée (tabulation) (€/m)
     - 16,70
     - 16,68
   * - Conduite, 5 cm d'isolant
     - Déperdition (kW)
     - 4,380
     - 4,380
   * - Cuve nue
     - Déperdition (kW)
     - 28,05
     - 28,04
   * - Cuve, 2 cm d'isolant
     - Déperdition (kW)
     - 3,703
     - 3,700

**9 grandeurs sur 9** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
