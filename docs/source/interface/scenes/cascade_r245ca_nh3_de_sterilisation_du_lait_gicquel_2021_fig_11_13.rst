.. _scene_cascade_r245ca_nh3_de_sterilisation_du_lait_gicquel_2021_fig_11_13:

Cascade R245ca-NH3 de sterilisation du lait (Gicquel 2021 fig. 11.13)
=====================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cascade_r245ca_nh3_de_sterilisation_du_lait_gicquel_2021_fig_11_13.svg
   :alt: Scène Cascade R245ca-NH3 de sterilisation du lait (Gicquel 2021 fig. 11.13)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.13, p. 295-298 (modèle Thermoptim) : stérilisation du lait à 72 °C et refroidissement à 5 °C, R245ca à deux étages (0,7, 3 et 8 bar, injection de vapeur) sur NH3 (3,5 et 10 bar). Publié : 1 174 kW à l'évapocondenseur, 1 013 kW de froid pour 660 kW, COP 1,536. Déduits du schéma : rendements isentropiques 0,76 (BP), 0,8 (HP) et 0,8 (NH3), écart de l'évapocondenseur 4,07 K. Le refoulement HP est légèrement humide (titre publié 0,9865).

**Nœuds employés** (29 nœuds, 36 liaisons) : Capteur ×13, Bouclage (recyclage) ×3, Compresseur ×3, Détendeur ×3, Condenseur, Ballon de flash / séparateur, Mélangeur fluides, Évapocondenseur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cascade R245ca-NH3 de sterilisation du lait (Gicquel 2021 fig. 11.13)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur HP
     - Capteur
     - 93.5 °C ; 8.00 bar
   * - Sortie : Condenseur (stérilisateur du lait)
     - Capteur
     - 88.5 °C ; 8.00 bar
   * - Sortie : Détendeur HP
     - Capteur
     - 57.0 °C ; 3.00 bar
   * - Sortie : Séparateur
     - Capteur
     - 57.0 °C ; 3.00 bar
   * - Sortie : Séparateur
     - Capteur
     - 57.0 °C ; 3.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - 61.7 °C ; 3.00 bar
   * - Sortie : Détendeur BP
     - Capteur
     - 16.0 °C ; 0.70 bar
   * - Sortie : Évapocondenseur
     - Capteur
     - 20.1 °C ; 10.00 bar
   * - Sortie : Évapocondenseur
     - Capteur
     - 21.2 °C ; 0.70 bar
   * - Sortie : Compresseur BP
     - Capteur
     - 63.2 °C ; 3.00 bar
   * - Sortie : Compresseur NH3
     - Capteur
     - 88.4 °C ; 10.00 bar
   * - Sortie : Détendeur NH3
     - Capteur
     - -5.3 °C ; 3.50 bar
   * - Sortie : Évaporateur NH3 (froid)
     - Capteur
     - -0.3 °C ; 3.50 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_froid.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Compresseur HP
     - Débit (kg/s)
     - 9,980
     - 9,980
   * - Séparateur
     - Débit (kg/s)
     - 2,460
     - 2,505
   * - Compresseur BP
     - Débit (kg/s)
     - 7,520
     - 7,475
   * - Compresseur BP
     - Température (°C)
     - 62,81
     - 63,23
   * - Mélangeur
     - Température (°C)
     - 61,44
     - 61,67
   * - Compresseur HP
     - Température (°C)
     - 93,68
     - 93,54
   * - Compresseur HP
     - Titre
     - 0,9865
     - 0,9950
   * - Détendeur HP
     - Titre
     - 0,2465
     - 0,2510
   * - Détendeur BP
     - Titre
     - 0,2649
     - 0,2740
   * - Évapocondenseur
     - Température (°C)
     - 19,92
     - 20,12
   * - Évapocondenseur
     - Température (°C)
     - 20,85
     - 21,16
   * - Compresseur NH3
     - Température (°C)
     - 88,76
     - 88,41
   * - Détendeur NH3
     - Titre
     - 0,0922
     - 0,0928
   * - Évapocondenseur
     - Puissance (kW)
     - 1 174
     - 1 170
   * - Évaporateur NH3 (froid)
     - Q_evap (kW)
     - 1 013
     - 1 010

**15 grandeurs sur 15** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
