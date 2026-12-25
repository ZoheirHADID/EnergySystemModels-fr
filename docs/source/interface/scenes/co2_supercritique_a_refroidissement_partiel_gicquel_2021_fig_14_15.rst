.. _scene_co2_supercritique_a_refroidissement_partiel_gicquel_2021_fig_14_15:

CO2 supercritique a refroidissement partiel (Gicquel 2021 fig. 14.15)
=====================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_co2_supercritique_a_refroidissement_partiel_gicquel_2021_fig_14_15.svg
   :alt: Scène CO2 supercritique a refroidissement partiel (Gicquel 2021 fig. 14.15)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 14.15, p. 383 (modèle Thermoptim) : CO2 supercritique à refroidissement partiel, 3 000 kg/s dont 71,07 % vers le compresseur principal, 200 / 77 / 30 bar, 650 et 32 °C. Publié : 497 MW utiles pour 1 144 MW, rendement 0,4343. Rendements polytropiques 0,9 et efficacité 0,9 des régénérateurs donnés par le livre (p. 380-384) ; l'efficacité devient un écart minimal entre les fluides : 27,97 K (HT) et 11,16 K (BT). Écart connu : à l'aspiration du compresseur principal, tout près du point critique, l'équation de Span et Wagner (CoolProp) donne 20,4 kJ/kg de travail contre 23,6 sur le schéma ; d'où 4 à 5 K de plus autour du régénérateur BT et un rendement de 0,447.

**Nœuds employés** (28 nœuds, 36 liaisons) : Capteur ×12, Bouclage (recyclage) ×3, Compresseur ×3, Heater_Cooler ×3, Évapocondenseur ×2, Diviseur, Mélangeur fluides, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > CO2 supercritique a refroidissement partiel (Gicquel 2021 fig. 14.15)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Régénérateur HT
     - Capteur
     - 171.3 °C ; 30.00 bar
   * - Sortie : Régénérateur HT
     - Capteur
     - 343.8 °C ; 200.00 bar
   * - Sortie : Régénérateur BT
     - Capteur
     - 72.0 °C ; 30.00 bar
   * - Sortie : Régénérateur BT
     - Capteur
     - 120.6 °C ; 200.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - 143.3 °C ; 200.00 bar
   * - Sortie : Compresseur principal
     - Capteur
     - 60.8 °C ; 200.00 bar
   * - Sortie : Compresseur 2
     - Capteur
     - 211.9 °C ; 200.00 bar
   * - Sortie : Prérefroidisseur
     - Capteur
     - 32.0 °C ; 30.00 bar
   * - Sortie : Compresseur 1
     - Capteur
     - 113.8 °C ; 77.00 bar
   * - Sortie : Refroidisseur
     - Capteur
     - 32.0 °C ; 77.00 bar
   * - Sortie : Réacteur
     - Capteur
     - 650.0 °C ; 200.00 bar
   * - Sortie : Turbine
     - Capteur
     - 419.7 °C ; 30.00 bar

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
   * - Turbine
     - Température (°C)
     - 419,3
     - 419,7
   * - Régénérateur HT, sortie 1
     - Température (°C)
     - 167,6
     - 171,3
   * - Régénérateur BT, sortie 1
     - Température (°C)
     - 67,14
     - 72,00
   * - Compresseur 1
     - Température (°C)
     - 114,8
     - 113,8
   * - Compresseur principal
     - Température (°C)
     - 55,99
     - 60,84
   * - Compresseur 2
     - Température (°C)
     - 214,1
     - 211,9
   * - Régénérateur BT, sortie 2
     - Température (°C)
     - 115,5
     - 120,6
   * - Réunion des débits
     - Température (°C)
     - 139,6
     - 143,3
   * - Régénérateur HT, sortie 2
     - Température (°C)
     - 341,4
     - 343,8
   * - Régénérateur HT, sortie 1
     - Puissance (kW)
     - 818 974
     - 808 701
   * - Régénérateur BT, sortie 1
     - Puissance (kW)
     - 310 504
     - 306 842
   * - Puissance utile
     - Bilan de la scène
     - 497 005
     - 507 774
   * - Puissance reçue
     - Bilan de la scène
     - 1 144 431
     - 1 135 459
   * - Rendement
     - Bilan de la scène
     - 0,4343
     - 0,4472

**14 grandeurs sur 14** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
