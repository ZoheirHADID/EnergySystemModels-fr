.. _scene_manutention_des_solides_couper_2010:

Manutention des solides (Couper 2010)
=====================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_manutention_des_solides_couper_2010.svg
   :alt: Scène Manutention des solides (Couper 2010)
   :align: center
   :width: 566px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** broyage, transport pneumatique, vis et bande

**Nœuds employés** (8 nœuds, 5 liaisons) : Afficheur multi-signaux ×2, Broyeur (énergie de fragmentation), Transport pneumatique (ligne existante), Convoyeur à vis (existant), Convoyeur à vis (dimensionnement), Convoyeur à bande (dimensionnement), Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Manutention des solides (Couper 2010)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** énergie (kWh/t métrique) : **13,33** (publié : 13,34) ; puissance (W) : 39 401 (publié : 39 448) ; arbre (W) : 2 213 (publié : 2 215). Sur les 7 grandeurs comparées ci-dessous, le plus grand écart est de 0,12 % (puissance (W)).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Broyeur à clinker (ex. 12.1)
     - Broyeur (énergie de fragmentation)
     - Énergie par tonne métrique (kWh/t) = 13.331 ; Puissance (W) = 47992 ; Rapport de réduction = 20
   * - Ligne pneumatique 0,336 ft (ex. 5.2)
     - Transport pneumatique (ligne existante)
     - Perte de charge de la ligne (Pa) = 42247 ; Puissance du surpresseur (W) = 39401 ; Débit d'air (kg/s) = 0.25078
   * - Vis 12 in à 40 tr/min (ex. 5.3)
     - Convoyeur à vis (existant)
     - Capacité à cette vitesse (m3/s) = 0.0041846 ; Part de la capacité utilisée = 0.93985 ; Puissance à l'arbre (W) = 2212.9
   * - Choix de la vis (ex. 5.3)
     - Convoyeur à vis (dimensionnement)
     - Diamètre retenu (m) = 0.3048 ; Vitesse nécessaire (tr/min) = 37.594 ; Vitesse retenue (tr/min) = 40
   * - Choix de la bande (ex. 5.4)
     - Convoyeur à bande (dimensionnement)
     - Largeur retenue (m) = 0.6096 ; Vitesse nécessaire (m/s) = 1.5394 ; Vitesse maximale conseillée (m/s) = 1.778
   * - Référence
     - Libelle
     - Texte = Couper et al., Chemical Process Equipment, 2010 : ex. 5.2 p. 66-68, 5.3 p. 72, 5.4 p. 76, 12.1 p. 365. ; Publié : broyage 12,1 kWh/tonne courte ; ligne 52,9 hp ; vis 2,97 hp à l'arbre, 3,99 hp au moteur, ; 12 in ; bande 24 in, 69,0 hp.
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Puissance : 48.0 kW ; Énergie par tonne métrique : 13.3 kWh/t ; Valeurs = 48.0 ; 13.3 ; Source = Broyeur (énergie de fragmentation)
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Choix de la bande (ex. 5.4), puissance au tambour : 51.5 kW ; Ligne pneumatique 0,336 ft (ex. 5.2), puissance du surpresseur : 39.4 kW ; Vis 12 in à 40 tr/min (ex. 5.3), puissance du moteur : 2974 W ; Vis 12 in à 40 tr/min (ex. 5.3), puissance à l'arbre : 2213 W ; Choix de la bande (ex. 5.4), largeur retenue : 0.610 m ; Choix de la vis (ex. 5.3), diamètre retenu : 0.305 m ; Valeurs = 51.5 ; 39.4 ; 2974 ; 2213 ; 0.610 ; 0.305 ; Source = Convoyeur à bande (dimensionnement), Transport pneumatique (ligne existante), Convoyeur à vis (existant), Convoyeur à vis (dimensionnement)

Validation : ex. 5.2, 5.3, 5.4 et 12.1
--------------------------------------

**Source.** J. R. Couper, W. R. Penney, J. R. Fair, S. M. Walas, *Chemical Process Equipment: Selection and Design*, 2e éd. révisée, Butterworth-Heinemann, 2010 — ex. 5.2, 5.3, 5.4 et 12.1 (clé de registre ``couper_2010``).

**L'exemple publié.** broyage, transport pneumatique, vis et bande

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - énergie (kWh/t métrique)
     - 13,34
     - **13,33**
     - **−0,05 %**
     - ± 0,0550
   * - puissance (W)
     - 39 448
     - **39 401**
     - **−0,12 %**
     - ± 149,1
   * - arbre (W)
     - 2 215
     - **2 213**
     - **−0,08 %**
     - ± 3,728
   * - moteur (W)
     - 2 975
     - **2 974**
     - **−0,03 %**
     - ± 3,728
   * - diamètre (m)
     - 0,3048
     - **0,3048**
     - **+0,00 %**
     - ± 0,0001
   * - largeur (m)
     - 0,6096
     - **0,6096**
     - **+0,00 %**
     - ± 0,0001
   * - puissance (W)
     - 51 453
     - **51 468**
     - **+0,03 %**
     - ± 74,57

**Conclusion.** Relevé du 2026-12-25 : les **7 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
