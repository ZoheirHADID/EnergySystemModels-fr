.. _scene_audit_conduites_de_vapeur_et_calorifuge_desai:

Audit - conduites de vapeur et calorifuge (Desai)
=================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_conduites_de_vapeur_et_calorifuge_desai.svg
   :alt: Scène Audit - conduites de vapeur et calorifuge (Desai)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Desai, Handbook of Energy Audit, ex. 7.2, 7.3, 15.1, 15.2 (p. 153, 157, 347, 349 du PDF).
- 15.1 : publié 422,6 W/m nu, 87,58 isolé, retour sous 1,5 mois. Retrouvé.
- 15.2 : publié 25,4 mm (air oublié, 1 000 h). Avec l'air et 8 760 h : 63,5 mm.
- 7.3 : publié 312 W/m ; calculé 330. Isolant à 500 000 ₹, pas 15 000 : retour 14,7 mois.
- 7.2 : publié 138 mm à 25 m/s. VAN à 10 %, 10 ans : exemple.

**Nœuds employés** (29 nœuds, 16 liaisons) : Afficheur multi-signaux ×8, Libelle ×5, Source ×4, Sortie ×4, Ligne vapeur ×3, Épaisseur économique de calorifuge ×2, Rentabilité (retour, VAN, TRI) ×2, Tuyau droit.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - conduites de vapeur et calorifuge (Desai)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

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
   * - Tube nu 114,3 mm (ex. 15.1)
     - Déperdition linéique (W/m)
     - 422,6
     - 422,4
   * - Même tube, isolant 32 mm (ex. 15.1)
     - Déperdition linéique (W/m)
     - 87,58
     - 87,40
   * - Tube nu 1 pouce (ex. 7.3)
     - Déperdition linéique (W/m)
     - 330,2
     - 330,2
   * - Tube de 138 mm (ex. 7.2)
     - Vitesse (m/s)
     - 25,00
     - 25,13
   * - Épaisseur, calcul du livre (tab. 15.13)
     - Épaisseur économique (mm)
     - 25,40
     - 25,40
   * - Épaisseur, calcul du livre (tab. 15.13)
     - Perte linéique à cette épaisseur (W/m)
     - 121,0
     - 122,0
   * - Épaisseur, calcul du livre (tab. 15.13)
     - Coût total sur la durée (tabulation) (€/m)
     - 645,2
     - 646,4
   * - Épaisseur, un an de marche
     - Épaisseur économique (mm)
     - 63,50
     - 63,50
   * - Épaisseur, un an de marche
     - Perte linéique à cette épaisseur (W/m)
     - 56,29
     - 56,29
   * - Retour de l'isolant 32 mm
     - Temps de retour simple (ans)
     - 0,1136
     - 0,1136
   * - Retour, tube de 1 pouce
     - Temps de retour simple (ans)
     - 1,221
     - 1,221

**11 grandeurs sur 11** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
