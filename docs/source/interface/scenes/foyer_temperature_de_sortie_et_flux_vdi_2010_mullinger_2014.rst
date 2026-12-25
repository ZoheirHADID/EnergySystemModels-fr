.. _scene_foyer_temperature_de_sortie_et_flux_vdi_2010_mullinger_2014:

Foyer - temperature de sortie et flux (VDI 2010, Mullinger 2014)
================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_foyer_temperature_de_sortie_et_flux_vdi_2010_mullinger_2014.svg
   :alt: Scène Foyer - temperature de sortie et flux (VDI 2010, Mullinger 2014)
   :align: center
   :width: 634px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le foyer au méthane de 117 MW du VDI Heat Atlas (K5 § 3.2), le dimensionnement qui retrouve sa chambre, et le four à ciment au gaz naturel de Mullinger et Jenkins (exemple 6.1).

**Nœuds employés** (8 nœuds, 5 liaisons) : Foyer de four ou de chaudière (existant) ×2, Capteur ×2, Afficheur multi-signaux ×2, Foyer de four ou de chaudière (dimensionnement), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Foyer - temperature de sortie et flux (VDI 2010, Mullinger 2014)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Les fumées sortent du foyer à **1 294 °C** (publié : 1 294) et les parois reçoivent 28,38 MW par rayonnement (publié : 28,38). Le dimensionnement retrouve une largeur de 5,00 m (publié : 5). Le four à ciment transmet 21,42 MW à la charge (publié : 21,42). Voir :doc:`../../002-thermodynamic_cycles/foyer_rayonnant`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Foyer 5 x 5 x 15 m, méthane 117 MW
     - Foyer de four ou de chaudière (existant)
     - Fumées en sortie de foyer (°C) = 1293.8 ; Gaz rayonnant (°C) = 1293.8 ; Flamme adiabatique (°C) = 1734.1
   * - Taille pour sortir à 1 567 K
     - Foyer de four ou de chaudière (dimensionnement)
     - Largeur de la chambre (m) = 4.9996 ; Hauteur de la chambre (m) = 14.999 ; Surface totale des parois (m2) = 349.95
   * - Four à ciment 4 x 60 m, gaz naturel
     - Foyer de four ou de chaudière (existant)
     - Fumées en sortie de foyer (°C) = 1201.8 ; Gaz rayonnant (°C) = 1471.1 ; Flamme adiabatique (°C) = 2279.1
   * - Référence
     - Libelle
     - Texte = VDI Heat Atlas (2010), K5 § 3.2 p. 1010-1011 : sortie 1 567 K (1 293,85 °C), 28,378 MW rayonnés, rendement 0,2576 ; ; le dimensionnement retrouve la chambre de 5 x 5 x 15 m, 350 m². ; Mullinger et Jenkins, Industrial and Process Furnaces (2014), exemple 6.1 p. 225-226 : gaz à 1 744 K, ; pertes 3,96 MW, 21,42 MW à la charge.
   * - Sortie : Foyer 5 x 5 x 15 m, méthane 117 MW
     - Capteur
     - 1293.8 °C ; 1.00 bar
   * - Sortie : Taille pour sortir à 1 567 K
     - Capteur
     - 1293.9 °C ; 1.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement du foyer : 25.8 % ; Reçu par la surface refroidie : 30.1 MW ; Dont rayonné par le gaz : 28.4 MW ; Dont convecté : 1760 kW ; Flux moyen sur la surface refroidie : 86111 W/m² ; Valeurs = 25.8 ; 30.1 ; 28.4 ; 1760 ; 86111 ; Source = Foyer de four ou de chaudière (existant)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Four à ciment 4 x 60 m, gaz naturel, rendement du foyer : 40.2 % ; Taille pour sortir à 1 567 K, rendement du foyer : 25.8 % ; Four à ciment 4 x 60 m, gaz naturel, reçu par la surface refroidie : 21.4 MW ; Four à ciment 4 x 60 m, gaz naturel, pertes du réfractaire : 3962 kW ; Taille pour sortir à 1 567 K, surface totale des parois : 349.9 m² ; Taille pour sortir à 1 567 K, largeur de la chambre : 5.00 m ; Valeurs = 40.2 ; 25.8 ; 21.4 ; 3962 ; 349.9 ; 5.00 ; Source = Foyer de four ou de chaudière (existant), Foyer de four ou de chaudière (dimensionnement)

Validation
----------

**Exemples publiés rejoués : VDI Heat Atlas 2010, K5 § 3.2 ; Mullinger et Jenkins 2014, ex. 6.1.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../002-thermodynamic_cycles/foyer_rayonnant`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_foyers.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
