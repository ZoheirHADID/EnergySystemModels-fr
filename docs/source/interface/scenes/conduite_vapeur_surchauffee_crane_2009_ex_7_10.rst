.. _scene_conduite_vapeur_surchauffee_crane_2009_ex_7_10:

Conduite vapeur surchauffee (Crane 2009 ex. 7-10)
=================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_conduite_vapeur_surchauffee_crane_2009_ex_7_10.svg
   :alt: Scène Conduite vapeur surchauffee (Crane 2009 ex. 7-10)
   :align: center
   :width: 529px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** vapeur 600 psig / 850 °F, 90 000 lb/h, 400 ft de 6 in Sch 80

**Nœuds employés** (4 nœuds, 2 liaisons) : Source, Tuyau droit, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Conduite vapeur surchauffee (Crane 2009 ex. 7-10)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** Reynolds publié 3,65e6 : **3 688 326** (publié : 3 650 000) ; dP conduite, méthode Crane p. 6-4 avec K = 12,5 et v de la table A-18 : 220 617 (publié : 215 864).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Vapeur 600 psig, 850 °F, 90 000 lb/h
     - Source
     - Temp. effective (°C) = 454.444 ; Pression effective (bar) = 42.382
   * - 400 ft de 6 in Sch 80 (d = 5,761 in)
     - Tuyau droit
     - Vitesse (m/s) = 51.1751 ; Reynolds (-) = 3688326 ; Perte de charge (Pa) = 220616.90
   * - Référence
     - Libelle
     - Texte = Crane TP-410 (2009), ch. 7, Example 7-10 p. 7-6 ; table A-18 p. A-18 ; Publié : Re = 3,65e6 ; K conduite = 12,5 (f = 0,015). Le dP publié de 47,1 psi ; prend v = 1,430 ft3/lb, incohérent avec la table A-18 (1,217) : non confronté.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Reynolds : 3688326 ; Vitesse : 51.2 m/s ; Perte de charge : 220617 Pa ; Valeurs = 3688326 ; 51.2 ; 220617 ; Source = Tuyau droit

Validation : ch. 7, Example 7-10 p. 7-6 ; table A-18 p. A-18
------------------------------------------------------------

**Source.** Crane Co., *Flow of Fluids Through Valves, Fittings and Pipe*, Technical Paper No. 410, ed. 2009, 2009 — ch. 7, Example 7-10 p. 7-6 ; table A-18 p. A-18 (clé de registre ``crane_tp410``).

**L'exemple publié.** vapeur 600 psig / 850 °F, 90 000 lb/h, 400 ft de 6 in Sch 80

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - Reynolds publié 3,65e6
     - 3 650 000
     - **3 688 326**
     - **+1,05 %**
     - ± 2 %
   * - dP conduite, méthode Crane p. 6-4 avec K = 12,5 et v de la table A-18
     - 215 864
     - **220 617**
     - **+2,20 %**
     - ± 3 %

**Écart connu du modèle, déclaré.** Le dP publié (47,1 psi, accessoires compris) utilise v = 1,430 ft3/lb, incohérent avec la table A-18 de la même édition (1,217, que CoolProp retrouve à 0,1 %) : il est surestimé de 17,5 % et n'est pas confronté. Écart résiduel de la conduite seule : f Colebrook (rugosité 0,046 mm) contre f = 0,015 lu en A-26.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
