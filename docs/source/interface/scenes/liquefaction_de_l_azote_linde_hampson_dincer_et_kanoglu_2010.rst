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

**Nœuds employés** (10 nœuds, 8 liaisons) : Source_P_h ×2, Sortie ×2, Évapocondenseur, Détendeur, Ballon de flash, Bouclage (recyclage), Liquéfacteur de gaz (Linde, Claude), Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Liquefaction de l'azote - Linde-Hampson (Dincer et Kanoglu 2010)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** **7,6 %** du gaz comprimé est liquéfié (publié : 7,56 %), pour 6 202,7 kJ/kg de liquide (publié : 6 193). Les deux montages, en composants et en un seul nœud, donnent la même fraction. Réglages et pièges : :doc:`../../002-thermodynamic_cycles/liquefaction_gaz`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Échangeur
     - Évapocondenseur
     - Puissance (kW) = 214.580 ; T° sortie chaud (°C) = -108.82 ; T° sortie froid (°C) = 25.00
   * - Vanne
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -195.80
   * - Séparateur
     - Ballon de flash
     - Fraction vapeur (-) = 0.9245 ; T° flash (°C) = -195.80 ; Chaleur latente (kW) = 184.134
   * - Azote liquide (Linde)
     - Sortie
     - Température (°C) = -195.8 °C ; Pression (bar) = 1.013 bar ; Débit (kg/h) = 271.870 kg/h
   * - Azote rendu au compresseur
     - Sortie
     - Température (°C) = 25.0 °C ; Pression (bar) = 1.013 bar ; Débit (kg/h) = 3328.130 kg/h
   * - Vapeur froide
     - Bouclage (recyclage)
     - Résidu relatif (-) = 2.40e-16 ; Itérations = 4 ; Statut = convergé
   * - Liquéfacteur : Linde idéal
     - Liquéfacteur de gaz (Linde, Claude)
     - Fraction liquéfiée (kg/kg comprimé) = 0.07552 ; Débit comprimé (kg/s) = 1.0011 ; Travail net par kg comprimé (J/kg) = 4.6843e+05
   * - Référence
     - Libelle
     - Texte = I. Dincer et M. Kanoglu, Refrigeration Systems and Applications (2010), tableaux 5.1 et 5.2, p. 231 : ; azote, 25 °C, 1 atm, 200 bar, échangeur parfait. Publié : 0,0756 kg liquéfié par kg comprimé, soit ; 272,2 kg/h pour 1 kg/s ; 6 193 kJ/kg liquéfié ; 12,3 % du minimum réversible (762 kJ/kg). ; En haut, le cycle monté en composants ; en bas, le même en un seul nœud, avec le travail.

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
