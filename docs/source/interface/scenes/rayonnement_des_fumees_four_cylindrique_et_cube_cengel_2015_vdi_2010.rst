.. _scene_rayonnement_des_fumees_four_cylindrique_et_cube_cengel_2015_vdi_2010:

Rayonnement des fumees - four cylindrique et cube (Cengel 2015, VDI 2010)
=========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_rayonnement_des_fumees_four_cylindrique_et_cube_cengel_2015_vdi_2010.svg
   :alt: Scène Rayonnement des fumees - four cylindrique et cube (Cengel 2015, VDI 2010)
   :align: center
   :width: 371px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (3 nœuds, 0 liaisons) : Rayonnement des fumées (CO2, H2O) ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Rayonnement des fumees - four cylindrique et cube (Cengel 2015, VDI 2010)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** voir les valeurs affichées ci-dessous.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Four cylindrique 5 x 5 m, 1 200 K, 2 atm
     - Rayonnement des fumées (CO2, H2O)
     - Longueur moyenne de faisceau (m) = 3 ; Émissivité du gaz = 0.42122 ; Absorptivité du gaz = 0.56139
   * - Cube de 1 m, 1 400 °C
     - Rayonnement des fumées (CO2, H2O)
     - Longueur moyenne de faisceau (m) = 0.6 ; Émissivité du gaz = 0.11336 ; Absorptivité du gaz = 0.21367
   * - Référence
     - Libelle
     - Texte = Cengel et Ghajar, Heat and Mass Transfer (2015), exemples 13-14 et 13-15 p. 807-809, abaques de Hottel : ; émissivité 0,45, absorptivité 0,64, 5,69 MW. Ici par les relations de Leckner (-6 % sur la puissance). ; VDI Heat Atlas (2010), K3 exemple 1 p. 986 : émissivité 0,108, absorptivité 0,22, 238 kW.

Validation
----------

**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le
fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à
aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent
l'être séparément : voir l'encadré *Validation* de leur page. Une scène de
validation par un cas publié reste **à construire** pour cette configuration
(demande du 08/12/2026, suivie dans la feuille de route du guide).

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
