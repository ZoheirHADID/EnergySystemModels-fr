.. _scene_cycle_combine_a_recompression_de_vapeur_gicquel_2021_fig_14_25:

Cycle combine a recompression de vapeur (Gicquel 2021 fig. 14.25)
=================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cycle_combine_a_recompression_de_vapeur_gicquel_2021_fig_14_25.svg
   :alt: Scène Cycle combine a recompression de vapeur (Gicquel 2021 fig. 14.25)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 14.25, p. 390 (modèle Thermoptim) : cycle combiné à recompression de vapeur, 94 kg/s d'eau dont 20 vaporisés à 39 bar puis comprimés à 70 bar, vapeur à 400 °C, condenseur à 0,03 bar. Publié : 228 279 kW utiles pour 466 080 kW, rendement 0,4898. Le schéma laisse sortir les fumées à 160,13 °C, mais elles n'y cèdent que 57 MW à l'économiseur, qui en reçoit 91,7 : le bilan ferme à 101 °C. L'évaporateur HP et le surchauffeur sont réunis : la vapeur sort à la température que permet l'écart de 27,24 K (313,07 - 285,83). Cet écart, celui de l'évaporateur BP et de l'économiseur (7,36 K) et les rendements isentropiques (0,878, 0,887 et 0,849) déduits. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (37 nœuds, 43 liaisons) : Capteur ×15, Évapocondenseur ×3, Source ×2, Compresseur ×2, Sortie ×2, Turbine ×2, Bouclage (recyclage) ×2, Pompe ×2, Afficheur multi-signaux ×2, Combusteur, Diviseur, Mélangeur fluides, Condenseur, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Cycle combine a recompression de vapeur (Gicquel 2021 fig. 14.25)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Pompe HP
     - Pompe
     - Débit de fonctionnement (m³/h) = 332.747 ; Puissance à l'arbre (kW) = 286.119 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Pompe alimentaire
     - Pompe
     - Débit de fonctionnement (m³/h) = 339.338 ; Puissance à l'arbre (kW) = 367.013 ; Puissance électrique absorbée (kW) = - (rendement moteur ou variateur non renseigné)
   * - Sortie : Compresseur
     - Capteur
     - 443.2 °C ; 16.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1166.8 °C ; 16.00 bar
   * - Sortie : Turbine à gaz
     - Capteur
     - 565.7 °C ; 1.30 bar
   * - Sortie : Évaporateur et surchauffeur HP
     - Capteur
     - 313.1 °C ; 1.10 bar
   * - Sortie : Évaporateur et surchauffeur HP
     - Capteur
     - 401.5 °C ; 70.00 bar
   * - Sortie : Évaporateur BP
     - Capteur
     - 256.2 °C ; 1.00 bar
   * - Sortie : Évaporateur BP
     - Capteur
     - 248.9 °C ; 39.00 bar
   * - Sortie : Économiseur
     - Capteur
     - 101.3 °C ; 1.00 bar
   * - Sortie : Économiseur
     - Capteur
     - 248.8 °C ; 39.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - 285.8 °C ; 70.00 bar
   * - Sortie : Compresseur de vapeur
     - Capteur
     - 325.5 °C ; 70.00 bar
   * - Sortie : Pompe HP
     - Capteur
     - 249.6 °C ; 70.00 bar
   * - …
     - 
     - 3 autres nœuds non reproduits

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_avances.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Turbine à gaz
     - Température (°C)
     - 565,1
     - 565,7
   * - Évaporateur et surchauffeur HP, sortie 1
     - Température (°C)
     - 313,1
     - 313,1
   * - Évaporateur et surchauffeur HP, sortie 2
     - Température (°C)
     - 400,0
     - 401,5
   * - Évaporateur et surchauffeur HP, sortie 1
     - Puissance (kW)
     - 158 122
     - 158 380
   * - Évaporateur BP, sortie 1
     - Température (°C)
     - 256,2
     - 256,2
   * - Évaporateur BP, sortie 2
     - Enthalpie (kJ/kg)
     - 2 803
     - 2 798
   * - Économiseur, sortie 2
     - Température (°C)
     - 248,8
     - 248,8
   * - Économiseur, sortie 1
     - Puissance (kW)
     - 91 667
     - 91 676
   * - Compresseur de vapeur
     - Enthalpie (kJ/kg)
     - 2 941
     - 2 937
   * - Turbine à vapeur
     - Titre
     - 0,8181
     - 0,8193
   * - Puissance utile
     - Bilan de la scène
     - 228 279
     - 228 705
   * - Puissance reçue
     - Bilan de la scène
     - 466 080
     - 466 375
   * - Rendement
     - Bilan de la scène
     - 0,4898
     - 0,4904

**13 grandeurs sur 13** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
