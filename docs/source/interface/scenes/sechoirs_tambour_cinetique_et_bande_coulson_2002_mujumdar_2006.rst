.. _scene_sechoirs_tambour_cinetique_et_bande_coulson_2002_mujumdar_2006:

Sechoirs - tambour, cinetique et bande (Coulson 2002, Mujumdar 2006)
====================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_sechoirs_tambour_cinetique_et_bande_coulson_2002_mujumdar_2006.svg
   :alt: Scène Sechoirs - tambour, cinetique et bande (Coulson 2002, Mujumdar 2006)
   :align: center
   :width: 587px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** deux tambours, une cinétique, une bande

**Nœuds employés** (7 nœuds, 4 liaisons) : Afficheur multi-signaux ×2, Séchoir à tambour (existant), Séchoir à tambour (dimensionnement), Durée de séchage (cinétique), Séchoir à bande (dimensionnement), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Sechoirs - tambour, cinetique et bande (Coulson 2002, Mujumdar 2006)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** temps de séjour (s) : **5 996** (publié : 5 967) ; chaleur (W) : 1 498 900 (publié : 1 507 000) ; diamètre (m) : 1,685 (publié : 1,670). Sur les 6 grandeurs comparées ci-dessous, le plus grand écart est de 0,9 % (diamètre (m)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Tambour existant (AIChE § 802)
     - Séchoir à tambour (existant)
     - Temps de séjour (s) = 5996.4 ; Charge de produit (kg) = 17533 ; Taux de remplissage = 0.16985
   * - Tambour à dimensionner (Coulson 16.5)
     - Séchoir à tambour (dimensionnement)
     - Diamètre du tambour (m) = 1.6851 ; Longueur du tambour (m) = 10.084 ; Rapport longueur / diamètre (4 à 10 conseillé) = 5.9846
   * - Durée de séchage (Couper 9.2)
     - Durée de séchage (cinétique)
     - Durée à vitesse constante (s) = 13997 ; Durée à vitesse décroissante (s) = 9095.5 ; Durée de séchage (s) = 23092
   * - Séchoir à bande (Mujumdar fig. 5.5)
     - Séchoir à bande (dimensionnement)
     - Durée de séchage (s) = 10290 ; Charge de produit sur la bande (kg) = 3144.2 ; Volume de la couche (m3) = 5.0362
   * - Référence
     - Libelle
     - Texte = AIChE, Rotary Dryers, 3e éd. (2006), § 802 p. 35-37 : séjour 5967 s, 1507 kW mesurés. ; Coulson et Richardson vol. 2 (2002), ex. 16.5 p. 930 : 1,67 m sur 10,1 m, 146 kW. ; Couper (2010), ex. 9.2 p. 225 : 6,42 h. Mujumdar (2006), fig. 5.5 : 25 m², 12,6 m.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Chaleur échangeable : 1499 kW ; Charge de produit : 17533 kg ; Coefficient d'échange volumique : 182.2 W/m³/K ; Taux de remplissage : 0.170 ; Valeurs = 1499 ; 17533 ; 182.2 ; 0.170 ; Source = Séchoir à tambour (existant)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Tambour à dimensionner (Coulson 16.5), puissance du réchauffeur : 229.6 kW ; Séchoir à bande (Mujumdar fig. 5.5), débit d'air traversant la bande : 37.8 m³/s ; Durée de séchage (Couper 9.2) : 23092 s ; Séchoir à bande (Mujumdar fig. 5.5), longueur de bande : 12.6 m ; Tambour à dimensionner (Coulson 16.5), longueur du tambour : 10.1 m ; Tambour à dimensionner (Coulson 16.5), diamètre du tambour : 1.69 m ; Valeurs = 229.6 ; 37.8 ; 23092 ; 12.6 ; 10.1 ; 1.69 ; Source = Séchoir à tambour (dimensionnement), Séchoir à bande (dimensionnement), Durée de séchage (cinétique)

Validation : ex. 16.5 p. 930 ; AIChE 2006 § 802 ; Couper 2010 ex. 9.2 ; Mujumdar 2006 fig. 5.5
----------------------------------------------------------------------------------------------

**Source.** J. F. Richardson, J. H. Harker, J. R. Backhurst, *Coulson and Richardson's Chemical Engineering, Volume 2: Particle Technology and Separation Processes*, 5e éd., Butterworth-Heinemann, 2002 — ex. 16.5 p. 930 ; AIChE 2006 § 802 ; Couper 2010 ex. 9.2 ; Mujumdar 2006 fig. 5.5 (clé de registre ``coulson_richardson_vol2_2002``).

**L'exemple publié.** deux tambours, une cinétique, une bande

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - temps de séjour (s)
     - 5 967
     - **5 996**
     - **+0,49 %**
     - ± 0,6 %
   * - chaleur (W)
     - 1 507 000
     - **1 498 900**
     - **−0,54 %**
     - ± 0,6 %
   * - diamètre (m)
     - 1,670
     - **1,685**
     - **+0,90 %**
     - ± 1 %
   * - longueur (m)
     - 10,10
     - **10,08**
     - **−0,16 %**
     - ± 0,3 %
   * - durée (s)
     - 23 112
     - **23 092**
     - **−0,09 %**
     - ± 36,00
   * - longueur (m)
     - 12,60
     - **12,59**
     - **−0,07 %**
     - ± 0,0500

**Conclusion.** Relevé du 2026-12-25 : les **6 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
