.. _scene_chaudiere_vapeur_a_tubes_d_eau_ganapathy_2003_table_3_4:

Chaudiere vapeur a tubes d'eau (Ganapathy 2003 table 3.4)
=========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_chaudiere_vapeur_a_tubes_d_eau_ganapathy_2003_table_3_4.svg
   :alt: Scène Chaudiere vapeur a tubes d'eau (Ganapathy 2003 table 3.4)
   :align: center
   :width: 657px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** 100 000 lb/h, 500 psig, 750 °F, gaz naturel

**Nœuds employés** (6 nœuds, 4 liaisons) : Capteur ×2, Source_P_h, Chaudière vapeur à tubes d'eau, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Chaudiere vapeur a tubes d'eau (Ganapathy 2003 table 3.4)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance utile (kW) : **34 797** (publié : 34 790).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Chaudière 100 000 lb/h
     - Chaudière vapeur à tubes d'eau
     - Mode de calcul (A vapeur, B combustible, C audit) = A ; Débit de vapeur (kg/s) = 12.6 ; Débit de purge (kg/s) = 0.126
   * - Référence
     - Libelle
     - Texte = Ganapathy, Industrial Boilers and Heat Recovery Steam Generators (2003), table 3.4, ; pleine charge : 500 psig, 750 °F, purge 1 %. Publié : 118,71 MMBtu/h utiles, ; rendement 83,66 % sur PCS et 92,73 % sur PCI.
   * - Sortie : Chaudière 100 000 lb/h
     - Capteur
     - 398.9 °C ; 35.49 bar
   * - Sortie : Chaudière 100 000 lb/h
     - Capteur
     - 243.4 °C ; 35.49 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement indirect (PCI) : 92.6 % ; Rendement indirect (PCS) : 82.6 % ; Rendement direct (PCS) : 82.5 % ; Énergie du combustible (PCS) : 41.7 MW ; Énergie du combustible (PCI) : 37.6 MW ; Puissance utile (vapeur + purge) : 34.8 MW ; Puissance de vaporisation : 25.2 MW ; Puissance surchauffeur : 5257 kW ; Valeurs = 92.6 ; 82.6 ; 82.5 ; 41.7 ; 37.6 ; 34.8 ; 25.2 ; 5257 ; Source = Chaudière vapeur à tubes d'eau

Validation : ch. 3, table 3.4
-----------------------------

**Source.** V. Ganapathy, *Industrial Boilers and Heat Recovery Steam Generators: Design, Applications, and Calculations*, Marcel Dekker, 2003 — ch. 3, table 3.4 (clé de registre ``ganapathy_2003``).

**L'exemple publié.** 100 000 lb/h, 500 psig, 750 °F, gaz naturel

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance utile (kW)
     - 34 790
     - **34 797**
     - **+0,02 %**
     - ± 0,1 %

**Conclusion.** Relevé du 2026-12-25 : les **1 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
