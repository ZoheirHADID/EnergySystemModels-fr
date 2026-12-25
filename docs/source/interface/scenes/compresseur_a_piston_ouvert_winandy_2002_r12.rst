.. _scene_compresseur_a_piston_ouvert_winandy_2002_r12:

Compresseur a piston ouvert (Winandy 2002 R12)
==============================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_compresseur_a_piston_ouvert_winandy_2002_r12.svg
   :alt: Scène Compresseur a piston ouvert (Winandy 2002 R12)
   :align: center
   :width: 581px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** compresseur ouvert 680 cm3, R12, 495 et 366 tr/min

**Nœuds employés** (9 nœuds, 6 liaisons) : Source ×2, Compresseur volumetrique ×2, Capteur ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Compresseur a piston ouvert (Winandy 2002 R12)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** puissance sur l'arbre (kW), essai B2 : **3,350** (publié : 3,331) ; puissance sur l'arbre (kW), essai A6 : 1,550 (publié : 1,542).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - R12 2.7 bar, 31.2 °C (essai B2)
     - Source
     - Temp. effective (°C) = 31.200 ; Pression effective (bar) = 2.700
   * - Compresseur essai B2
     - Compresseur volumetrique
     - Puissance utile (kW) = 3.35 ; Puissance électrique (kW) = 3.35 ; Rendement isentropique = 0.6225
   * - R12 1.5 bar, 27.5 °C (essai A6)
     - Source
     - Temp. effective (°C) = 27.500 ; Pression effective (bar) = 1.500
   * - Compresseur essai A6
     - Compresseur volumetrique
     - Puissance utile (kW) = 1.55 ; Puissance électrique (kW) = 1.55 ; Rendement isentropique = 0.6356
   * - Référence
     - Libelle
     - Texte = Winandy, Saavedra & Lebrun, Int. J. Therm. Sci. 41 (2002) 183, Table 1 p. 187 ; Compresseur ouvert 2 cylindres, 680 cm3, R12 ; coefficients identifiés sur les 25 essais ; (option coefficients='winandy_2002_r12'). Mesuré : W_sh 3 331 W (B2), 1 542 W (A6).
   * - Sortie : Compresseur essai B2
     - Capteur
     - 121.0 °C ; 12.60 bar
   * - Sortie : Compresseur essai A6
     - Capteur
     - 136.3 °C ; 10.20 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement volumétrique : 84.1 % ; Rendement isentropique : 62.3 % ; Puissance électrique : 3.35 kW ; Valeurs = 84.1 ; 62.3 ; 3.35 ; Source = Compresseur volumetrique
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement volumétrique : 76.1 % ; Rendement isentropique : 63.6 % ; Puissance électrique : 1.55 kW ; Valeurs = 76.1 ; 63.6 ; 1.55 ; Source = Compresseur volumetrique

Validation : Table 1 p. 187 (essais mesurés B2 et A6)
-----------------------------------------------------

**Source.** E. Winandy, C. Saavedra O., J. Lebrun, *Simplified modelling of an open-type reciprocating compressor*, Int. J. Therm. Sci. 41(2) 183-192, 2002 — Table 1 p. 187 (essais mesurés B2 et A6) (clé de registre ``winandy_2002``).

**L'exemple publié.** compresseur ouvert 680 cm3, R12, 495 et 366 tr/min

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - puissance sur l'arbre (kW), essai B2
     - 3,331
     - **3,350**
     - **+0,57 %**
     - ± 2 %
   * - puissance sur l'arbre (kW), essai A6
     - 1,542
     - **1,550**
     - **+0,52 %**
     - ± 2 %

**Écart connu du modèle, déclaré.** Coefficients identifiés sur les 25 essais (pas publiés) : +0,7 % (B2) et +0,8 % (A6) ; sur les 25 essais 5,2 % rms (-11 à +7,4 %).

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
