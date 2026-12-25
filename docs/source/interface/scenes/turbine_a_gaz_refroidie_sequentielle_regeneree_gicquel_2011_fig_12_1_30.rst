.. _scene_turbine_a_gaz_refroidie_sequentielle_regeneree_gicquel_2011_fig_12_1_30:

Turbine a gaz refroidie sequentielle regeneree (Gicquel 2011 fig. 12.1.30)
==========================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_turbine_a_gaz_refroidie_sequentielle_regeneree_gicquel_2011_fig_12_1_30.svg
   :alt: Scène Turbine a gaz refroidie sequentielle regeneree (Gicquel 2011 fig. 12.1.30)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (1re éd., 2011), fig. 12.1.30, p. 404 (modèle Thermoptim) : compression refroidie à 4 bar, combustion séquentielle et régénération, 1 kg/s d'air à 15 °C, 16 bar, 1 150 °C. Publié : 500 kW utiles pour 1 104 kW, rendement 0,4533. Rendements isentropiques (0,85, 0,852, 0,851, 0,852) et écarts des échangeurs (32,77 et 146,62 K) déduits. Le débit du premier gaz est masqué sur le schéma : 0,0127 kg/s vient du bilan de la chambre ; d'où 2 % d'écart sur la puissance reçue. Le nœud Combusteur calcule la composition des fumées mais garde les propriétés de l'air (sa température de sortie n'est pas comparée) : les fumées repartent d'une source qui a cette composition et la température publiée.

**Nœuds employés** (29 nœuds, 31 liaisons) : Capteur ×10, Source ×4, Sortie ×4, Évapocondenseur ×2, Compresseur ×2, Combusteur ×2, Turbine ×2, Afficheur multi-signaux ×2, Libelle.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > Turbine a gaz refroidie sequentielle regeneree (Gicquel 2011 fig. 12.1.30)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Refroidisseur à air
     - Capteur
     - 47.8 °C ; 4.00 bar
   * - Sortie : Refroidisseur à air
     - Capteur
     - 28.2 °C ; 1.00 bar
   * - Sortie : Compresseur BP
     - Capteur
     - 178.8 °C ; 4.00 bar
   * - Sortie : Compresseur HP
     - Capteur
     - 229.0 °C ; 16.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - 419.3 °C ; 1.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - 668.8 °C ; 16.00 bar
   * - Sortie : Chambre de combustion
     - Capteur
     - 1189.5 °C ; 16.00 bar
   * - Sortie : Turbine BP
     - Capteur
     - 815.4 °C ; 1.00 bar
   * - Sortie : Turbine HP
     - Capteur
     - 810.9 °C ; 4.00 bar
   * - Sortie : Seconde combustion
     - Capteur
     - 1180.4 °C ; 4.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_moteurs.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Compresseur BP
     - Température (°C)
     - 178,8
     - 178,8
   * - Refroidisseur à air, sortie 1
     - Température (°C)
     - 47,77
     - 47,77
   * - Refroidisseur à air, sortie 2
     - Température (°C)
     - 28,24
     - 28,23
   * - Compresseur HP
     - Température (°C)
     - 229,0
     - 229,0
   * - Régénérateur, sortie 2
     - Température (°C)
     - 668,8
     - 668,8
   * - Turbine HP
     - Température (°C)
     - 810,8
     - 810,9
   * - Turbine BP
     - Température (°C)
     - 815,5
     - 815,4
   * - Régénérateur, sortie 1
     - Température (°C)
     - 421,2
     - 419,3
   * - Puissance utile
     - Bilan de la scène
     - 500,0
     - 499,6
   * - Puissance reçue
     - Bilan de la scène
     - 1 104
     - 1 081
   * - Rendement
     - Bilan de la scène
     - 0,4533
     - 0,4620

**11 grandeurs sur 11** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
