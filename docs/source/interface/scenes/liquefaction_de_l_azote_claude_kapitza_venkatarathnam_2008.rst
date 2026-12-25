.. _scene_liquefaction_de_l_azote_claude_kapitza_venkatarathnam_2008:

Liquefaction de l'azote - Claude-Kapitza (Venkatarathnam 2008)
==============================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_liquefaction_de_l_azote_claude_kapitza_venkatarathnam_2008.svg
   :alt: Scène Liquefaction de l'azote - Claude-Kapitza (Venkatarathnam 2008)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Le cycle de Claude, variante de Kapitza : 79,5 % de l'azote à 40 bar passe par une turbine (Venkatarathnam 2008, tableau 1.4, p. 42). Le cycle est monté en composants, puis en un seul nœud.

**Nœuds employés** (41 nœuds, 47 liaisons) : Capteur ×17, Bouclage (recyclage) ×3, Compresseur ×3, Heater_Cooler ×3, Source_P_h ×2, Mélangeur fluides ×2, Évapocondenseur ×2, Afficheur multi-signaux ×2, Diviseur, Turbine, Détendeur, Ballon de flash / séparateur, Sortie, Liquéfacteur de gaz (Linde, Claude), Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Liquefaction de l'azote - Claude-Kapitza (Venkatarathnam 2008)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** **16,09 %** du gaz comprimé est liquéfié (publié : 16,1 %). Le cycle atteint 48,1 % du minimum réversible (publié : 48,0 %). Voir :doc:`../../002-thermodynamic_cycles/liquefaction_gaz`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Mélangeur
     - Capteur
     - 18.5 °C ; 1.00 bar
   * - Sortie : Compresseur 1
     - Capteur
     - 141.0 °C ; 3.42 bar
   * - Sortie : Refroidisseur 1
     - Capteur
     - 26.9 °C ; 3.42 bar
   * - Sortie : Compresseur 2
     - Capteur
     - 153.1 °C ; 11.70 bar
   * - Sortie : Refroidisseur 2
     - Capteur
     - 26.9 °C ; 11.70 bar
   * - Sortie : Compresseur 3
     - Capteur
     - 154.1 °C ; 40.00 bar
   * - Sortie : Refroidisseur final
     - Capteur
     - 26.9 °C ; 40.00 bar
   * - Sortie : Échangeur chaud
     - Capteur
     - -89.0 °C ; 40.00 bar
   * - Sortie : Échangeur chaud
     - Capteur
     - 16.9 °C ; 1.00 bar
   * - Sortie : Turbine
     - Capteur
     - -194.3 °C ; 1.00 bar
   * - Sortie : Échangeur froid
     - Capteur
     - -176.3 °C ; 40.00 bar
   * - Sortie : Échangeur froid
     - Capteur
     - -138.1 °C ; 1.00 bar
   * - Sortie : Vanne
     - Capteur
     - -195.9 °C ; 1.00 bar
   * - Sortie : Séparateur (Kapitza)
     - Capteur
     - -195.9 °C ; 1.00 bar
   * - …
     - 
     - 3 autres nœuds non reproduits

Validation
----------

**Exemples publiés rejoués : Venkatarathnam 2008, tableau 1.4, p. 42.** Les valeurs publiées et celles de la scène sont
données dans *Ce qu'on observe* ; tous les cas et leurs écarts sont dans
:doc:`../../002-thermodynamic_cycles/liquefaction_gaz`. Vérifié à chaque exécution de la suite de la bibliothèque par
``test/PyqtSimulator/test_scenes_liquefaction_garnissage.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
