.. _scene_conduite_enterree_epaisseur_d_isolant_et_temperature_du_sol_ashrae_2024:

Conduite enterree - epaisseur d'isolant et temperature du sol (ASHRAE 2024)
===========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_conduite_enterree_epaisseur_d_isolant_et_temperature_du_sol_ashrae_2024.svg
   :alt: Scène Conduite enterree - epaisseur d'isolant et temperature du sol (ASHRAE 2024)
   :align: center
   :width: 388px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une conduite à 200 °C enterrée à 3 m, isolée par du silicate de calcium puis par de la mousse. La scène calcule la température du sol la plus chaude, la perte, puis l'épaisseur de silicate qui protège la mousse. Une seconde conduite à 175 °C est isolée pour une perte visée.

**Nœuds employés** (5 nœuds, 2 liaisons) : Isolant d'une conduite enterrée (dimensionnement) ×2, Température du sol, Conduite enterrée, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Conduite enterree - epaisseur d'isolant et temperature du sol (ASHRAE 2024)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** À 3 m, le sol monte à **23,2 °C** (publié : 23,2) ; un signal transmet cette valeur à la conduite et à son dimensionnement. Avec 40 mm de silicate, la perte vaut 49,5 W/m (publié : 49,5). Pour garder la mousse sous 120 °C, il faut **120 mm** de silicate (publié : environ 125 mm). Pour 48,6 W/m, il faut 80 mm de laine minérale (publié : 80 mm). Voir :doc:`../../001-heat_transfer/conduite_enterree`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sol du sud du Texas à 3 m
     - Température du sol
     - Température du sol à cette profondeur (°C) = 23.212 ; Amplitude annuelle à cette profondeur (K) = 1.1118 ; Diffusivité employée (m2/s) = 2.2187e-07
   * - Silicate 40 mm + mousse 25 mm
     - Conduite enterrée
     - Perte linéique à la température d'entrée (W/m) = 49.463 ; Perte sur la longueur (W) = 49.463 ; Résistance du sol (m.K/W) = 1.6421
   * - Silicate pour une mousse à 120 °C
     - Isolant d'une conduite enterrée (dimensionnement)
     - Épaisseur retenue (m) = 0.12 ; Perte linéique (W/m) = 43.011 ; Température de la face extérieure de la couche (°C) = 118.22
   * - Laine minérale pour 48,6 W/m
     - Isolant d'une conduite enterrée (dimensionnement)
     - Épaisseur retenue (m) = 0.08 ; Perte linéique (W/m) = 48.767 ; Perte linéique sans cette couche (W/m) = 345.19
   * - Référence
     - Libelle
     - Texte = ASHRAE HVAC Systems and Equipment 2024 (SI), ch. 12. Exemple 6 p. 12.20 : sol à 23,2 °C au plus chaud (transmis ; par signal) ; avec 40 mm de silicate, 49,5 W/m et une mousse à 160 °C, trop chaude ; environ 125 mm de ; silicate la ramènent à 120 °C (120 mm ici, pas de 5 mm). Exemple 13 p. 12.26 : 80 mm de laine minérale pour ; 48,6 W/m (cible saisie : 48,85 W/m, soit l'arrondi de 0,5 % du tableau).

Validation
----------

**Exemples publiés rejoués : ASHRAE 2024, ch. 12, exemples 6 et 13.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../001-heat_transfer/conduite_enterree`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_conduites_enterrees.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
