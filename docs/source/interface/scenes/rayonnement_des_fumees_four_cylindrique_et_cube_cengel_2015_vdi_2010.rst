.. _scene_rayonnement_des_fumees_four_cylindrique_et_cube_cengel_2015_vdi_2010:

Rayonnement des fumees - four cylindrique et cube (Cengel 2015, VDI 2010)
=========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_rayonnement_des_fumees_four_cylindrique_et_cube_cengel_2015_vdi_2010.svg
   :alt: Scène Rayonnement des fumees - four cylindrique et cube (Cengel 2015, VDI 2010)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le rayonnement du CO₂ et de la vapeur d'eau vers les parois, dans un four cylindrique (Çengel et Ghajar 2015, exemples 13-14 et 13-15) et dans un cube (VDI Heat Atlas 2010, K3, exemple 1).

**Nœuds employés** (5 nœuds, 2 liaisons) : Rayonnement des fumées (CO2, H2O) ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Rayonnement des fumees - four cylindrique et cube (Cengel 2015, VDI 2010)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le four cylindrique reçoit **5,36 MW** par la relation de Leckner (publié : 5,69, lu sur abaque) et le cube 242 kW par trois gaz gris (publié : 238). Voir :doc:`../../001-heat_transfer/rayonnement_fumees`.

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
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance rayonnée nette : 5357 kW ; Flux net vers la paroi : 45402 W/m² ; Coefficient d'échange équivalent (W/(m2.K)) : 75.7 ; Absorptivité du gaz : 0.561 ; Émissivité du gaz : 0.421 ; Valeurs = 5357 ; 45402 ; 75.7 ; 0.561 ; 0.421 ; Source = Rayonnement des fumées (CO2, H2O)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance rayonnée nette : 241.9 kW ; Flux net vers la paroi : 40310 W/m² ; Coefficient d'échange équivalent (W/(m2.K)) : 50.4 ; Absorptivité du gaz : 0.214 ; Émissivité du gaz : 0.113 ; Valeurs = 241.9 ; 40310 ; 50.4 ; 0.214 ; 0.113 ; Source = Rayonnement des fumées (CO2, H2O)

Validation
----------

**Exemples publiés rejoués : Çengel et Ghajar 2015, ex. 13-14 et 13-15 ; VDI Heat Atlas 2010, K3 ex. 1.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../001-heat_transfer/rayonnement_fumees`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_foyers.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
