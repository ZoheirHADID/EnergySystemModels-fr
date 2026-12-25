.. _scene_co2_supercritique_a_precompression_gicquel_2021_fig_14_10:

CO2 supercritique a precompression (Gicquel 2021 fig. 14.10)
============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_co2_supercritique_a_precompression_gicquel_2021_fig_14_10.svg
   :alt: Scène CO2 supercritique a precompression (Gicquel 2021 fig. 14.10)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 14.10, p. 381 (modèle Thermoptim) : CO2 supercritique à précompression, 3 000 kg/s, 200 / 100 / 77 bar, 650 °C au réacteur, 32,5 °C au refroidisseur. Publié : 307 MW utiles pour 776 MW, rendement 0,396. Rendements polytropiques 0,9 et efficacité 0,9 des régénérateurs donnés par le livre (p. 380-384) ; l'efficacité devient un écart minimal entre les fluides : 39,38 K (HT) et 15,12 K (BT). Écart connu : à l'aspiration du compresseur principal, tout près du point critique, l'équation de Span et Wagner (CoolProp) donne 14,4 kJ/kg de travail contre 17,6 sur le schéma ; le rendement calculé est de 0,407.

**Nœuds employés** (21 nœuds, 28 liaisons) : Capteur ×9, Bouclage (recyclage) ×3, Évapocondenseur ×2, Compresseur ×2, Heater_Cooler ×2, Turbine, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 1 - Cycles thermodynamiques > CO2 supercritique a precompression (Gicquel 2021 fig. 14.10)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - 171.1 °C ; 77.00 bar
   * - Sortie : Régénérateur HT
     - Capteur
     - 441.3 °C ; 200.00 bar
   * - Sortie : Régénérateur BT
     - Capteur
     - 63.0 °C ; 100.00 bar
   * - Sortie : Régénérateur BT
     - Capteur
     - 131.7 °C ; 200.00 bar
   * - Sortie : Précompresseur
     - Capteur
     - 198.7 °C ; 100.00 bar
   * - Sortie : Compresseur principal
     - Capteur
     - 47.6 °C ; 200.00 bar
   * - Sortie : Prérefroidisseur
     - Capteur
     - 32.5 °C ; 100.00 bar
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
     - 172,2
     - 171,1
   * - Précompresseur
     - Température (°C)
     - 200,0
     - 198,7
   * - Régénérateur BT, sortie 1
     - Température (°C)
     - 63,96
     - 63,01
   * - Compresseur principal
     - Température (°C)
     - 48,85
     - 47,60
   * - Régénérateur BT, sortie 2
     - Température (°C)
     - 132,9
     - 131,7
   * - Régénérateur HT, sortie 2
     - Température (°C)
     - 441,6
     - 441,3
   * - Régénérateur HT, sortie 1
     - Puissance (kW)
     - 1 223 365
     - 1 228 304
   * - Régénérateur BT, sortie 1
     - Puissance (kW)
     - 588 741
     - 591 594
   * - Précompresseur
     - Q_comp(kW)
     - 69 690
     - 68 783
   * - Puissance utile
     - Bilan de la scène
     - 307 055
     - 316 481
   * - Puissance reçue
     - Bilan de la scène
     - 775 794
     - 776 958
   * - Rendement
     - Bilan de la scène
     - 0,3958
     - 0,4073

**13 grandeurs sur 13** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
