.. _scene_co2_supercritique_a_recompression_gicquel_2021_fig_14_14:

CO2 supercritique a recompression (Gicquel 2021 fig. 14.14)
===========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_co2_supercritique_a_recompression_gicquel_2021_fig_14_14.svg
   :alt: Scène CO2 supercritique a recompression (Gicquel 2021 fig. 14.14)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 14.14, p. 383 (modèle Thermoptim ; même cycle : fig. 15.29, p. 421, avec une autre équation d'état) : CO2 supercritique à recompression, 3 000 kg/s dont 58,76 % refroidis, 200 et 77 bar, 650 et 32 °C. Publié : 308 MW utiles pour 672 MW, rendement 0,4575 (0,4551 fig. 15.29). Rendements polytropiques 0,9 et efficacité 0,9 des régénérateurs donnés par le livre (p. 380-384) ; l'efficacité devient un écart minimal entre les fluides : 32,98 K (HT) et 17,39 K (BT). Écart connu : à l'aspiration du compresseur principal, tout près du point critique, l'équation de Span et Wagner (CoolProp) donne 20,4 kJ/kg de travail contre 23,6 sur le schéma ; le CO2 en sort à 60,8 °C au lieu de 56, d'où 5 à 7 K de plus autour du régénérateur BT et un rendement de 0,468.

**Nœuds employés** (24 nœuds, 32 liaisons) : Capteur ×10, Bouclage (recyclage) ×3, Évapocondenseur ×2, Compresseur ×2, Heater_Cooler ×2, Diviseur, Mélangeur fluides, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > CO2 supercritique a recompression (Gicquel 2021 fig. 14.14)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - 236.8 °C ; 77.00 bar
   * - Sortie : Régénérateur HT
     - Capteur
     - 471.4 °C ; 200.00 bar
   * - Sortie : Régénérateur BT
     - Capteur
     - 89.0 °C ; 77.00 bar
   * - Sortie : Régénérateur BT
     - Capteur
     - 219.4 °C ; 200.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - 203.8 °C ; 200.00 bar
   * - Sortie : Compresseur principal
     - Capteur
     - 60.8 °C ; 200.00 bar
   * - Sortie : Recompresseur
     - Capteur
     - 182.4 °C ; 200.00 bar
   * - Sortie : Prérefroidisseur
     - Capteur
     - 32.0 °C ; 77.00 bar
   * - Sortie : Réacteur
     - Capteur
     - 650.0 °C ; 200.00 bar
   * - Sortie : Turbine
     - Capteur
     - 527.0 °C ; 77.00 bar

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
     - 526,7
     - 527,0
   * - Régénérateur HT, sortie 1
     - Température (°C)
     - 229,9
     - 236,8
   * - Régénérateur BT, sortie 1
     - Température (°C)
     - 82,35
     - 88,98
   * - Compresseur principal
     - Température (°C)
     - 55,99
     - 60,84
   * - Recompresseur
     - Température (°C)
     - 175,6
     - 182,4
   * - Régénérateur BT, sortie 2
     - Température (°C)
     - 212,5
     - 219,4
   * - Réunion des débits
     - Température (°C)
     - 196,9
     - 203,8
   * - Régénérateur HT, sortie 2
     - Température (°C)
     - 469,7
     - 471,4
   * - Régénérateur HT, sortie 1
     - Puissance (kW)
     - 1 027 584
     - 1 005 402
   * - Régénérateur BT, sortie 1
     - Puissance (kW)
     - 529 253
     - 524 490
   * - Recompresseur
     - Q_comp(kW)
     - 80 307
     - 81 058
   * - Puissance utile
     - Bilan de la scène
     - 307 592
     - 311 379
   * - Puissance reçue
     - Bilan de la scène
     - 672 385
     - 665 902
   * - Rendement
     - Bilan de la scène
     - 0,4575
     - 0,4676

**14 grandeurs sur 14** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
