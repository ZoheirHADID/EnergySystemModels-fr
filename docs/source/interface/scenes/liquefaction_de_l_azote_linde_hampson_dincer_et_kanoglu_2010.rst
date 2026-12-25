.. _scene_liquefaction_de_l_azote_linde_hampson_dincer_et_kanoglu_2010:

Liquefaction de l'azote - Linde-Hampson (Dincer et Kanoglu 2010)
================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_liquefaction_de_l_azote_linde_hampson_dincer_et_kanoglu_2010.svg
   :alt: Scène Liquefaction de l'azote - Linde-Hampson (Dincer et Kanoglu 2010)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le cycle de Linde idéal à l'azote, de 1 atm à 200 bar et 25 °C (Dincer et Kanoglu 2010, p. 231), monté deux fois : en haut avec un échangeur, une vanne, un séparateur et un bouclage, en bas avec le seul nœud « Liquéfacteur de gaz ».

**Nœuds employés** (32 nœuds, 36 liaisons) : Capteur ×13, Compresseur ×3, Heater_Cooler ×3, Source_P_h ×2, Bouclage (recyclage) ×2, Afficheur multi-signaux ×2, Mélangeur fluides, Évapocondenseur, Détendeur, Ballon de flash / séparateur, Sortie, Liquéfacteur de gaz (Linde, Claude), Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Liquefaction de l'azote - Linde-Hampson (Dincer et Kanoglu 2010)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** **7,55 %** du gaz comprimé est liquéfié (publié : 7,56 %), pour 6 203 kJ/kg de liquide (publié : 6 193). Les deux montages, en composants et en un seul nœud, donnent la même fraction. Réglages et pièges : :doc:`../../002-thermodynamic_cycles/liquefaction_gaz`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Mélangeur
     - Capteur
     - 25.0 °C ; 1.01 bar
   * - Sortie : Compresseur 1
     - Capteur
     - 219.0 °C ; 5.90 bar
   * - Sortie : Refroidisseur 1
     - Capteur
     - 25.0 °C ; 5.90 bar
   * - Sortie : Compresseur 2
     - Capteur
     - 220.1 °C ; 34.35 bar
   * - Sortie : Refroidisseur 2
     - Capteur
     - 25.0 °C ; 34.35 bar
   * - Sortie : Compresseur 3
     - Capteur
     - 223.9 °C ; 200.00 bar
   * - Sortie : Refroidisseur final
     - Capteur
     - 25.0 °C ; 200.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - -108.8 °C ; 200.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - 25.0 °C ; 1.01 bar
   * - Sortie : Vanne
     - Capteur
     - -195.8 °C ; 1.01 bar
   * - Sortie : Séparateur
     - Capteur
     - -195.8 °C ; 1.01 bar
   * - Sortie : Séparateur
     - Capteur
     - -195.8 °C ; 1.01 bar
   * - Sortie : Liquéfacteur : Linde idéal
     - Capteur
     - -195.8 °C ; 1.01 bar

Validation
----------

**Exemples publiés rejoués : Dincer et Kanoglu 2010, tableaux 5.1 et 5.2, p. 231.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../002-thermodynamic_cycles/liquefaction_gaz`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_liquefaction_garnissage.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
