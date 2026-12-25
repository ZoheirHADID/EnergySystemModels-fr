.. _scene_cogeneration_par_microturbine_gicquel_2021_fig_10_14:

Cogeneration par microturbine (Gicquel 2021 fig. 10.14)
=======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cogeneration_par_microturbine_gicquel_2021_fig_10_14.svg
   :alt: Scène Cogeneration par microturbine (Gicquel 2021 fig. 10.14)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 10.14, p. PDF 320 (modèle Thermoptim) : cogénération par microturbine à régénération, 0,78 kg/s d'air à 15 °C, 5,4 bar, 950 °C, 6,87 g/s de gaz naturel comprimé à 9 bar. Publié : 152,7 kW de chaleur (1,82 kg/s d'eau de 70 à 90 °C), 277,2 kW utiles pour 337,6 kW, rendement 0,8211. La puissance reçue compte la compression du gaz (3 kW). Les échangeurs calculent les débits d'air et d'eau à partir des températures publiées. Rendements isentropiques (0,929, 0,801, 0,889) déduits. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (23 nœuds, 26 liaisons) : Capteur ×8, Source ×4, Sortie ×3, Échangeur DTLM ×2, Compresseur ×2, Combusteur, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Cogeneration par microturbine (Gicquel 2021 fig. 10.14)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Régénérateur
     - Capteur
     - 273.0 °C ; 1.10 bar
   * - Sortie : Régénérateur
     - Capteur
     - 598.2 °C ; 4.50 bar
   * - Sortie : Compresseur d'air
     - Capteur
     - 205.6 °C ; 5.40 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 965.7 °C ; 4.50 bar
   * - Sortie : Compresseur de gaz naturel
     - Capteur
     - 204.6 °C ; 9.00 bar
   * - Sortie : Turbine
     - Capteur
     - 650.0 °C ; 1.20 bar
   * - Sortie : Échangeur de fumées
     - Capteur
     - 86.6 °C ; 1.10 bar
   * - Sortie : Échangeur de fumées
     - Capteur
     - 90.0 °C ; 5.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_procedes.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Compresseur d'air
     - Température (°C)
     - 205,6
     - 205,6
   * - Compresseur de gaz naturel
     - Température (°C)
     - 204,6
     - 204,6
   * - Turbine
     - Température (°C)
     - 650,0
     - 650,0
   * - Régénérateur, sortie 2
     - Débit (kg/s)
     - 0,7800
     - 0,7852
   * - Régénérateur, sortie 1
     - Puissance (kW)
     - 328,0
     - 330,0
   * - Échangeur de fumées, sortie 1
     - Puissance (kW)
     - 152,7
     - 153,6
   * - Échangeur de fumées, sortie 2
     - Débit (kg/s)
     - 1,820
     - 1,831
   * - Puissance utile
     - Bilan de la scène
     - 277,2
     - 280,7
   * - Puissance reçue
     - Bilan de la scène
     - 337,6
     - 337,9
   * - Rendement
     - Bilan de la scène
     - 0,8211
     - 0,8308

**10 grandeurs sur 10** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
