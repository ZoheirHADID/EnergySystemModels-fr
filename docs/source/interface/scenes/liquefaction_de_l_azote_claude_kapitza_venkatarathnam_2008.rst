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

**Nœuds employés** (15 nœuds, 15 liaisons) : Source_P_h ×2, Évapocondenseur ×2, Sortie ×2, Bouclage (recyclage) ×2, Diviseur, Turbine, Détendeur, Ballon de flash, Mélangeur fluides, Liquéfacteur de gaz (Linde, Claude), Libelle.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Liquefaction de l'azote - Claude-Kapitza (Venkatarathnam 2008)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** **16,09 %** du gaz comprimé est liquéfié (publié : 16,1 %). Le cycle atteint 48,1 % du minimum réversible (publié : 48,0 %). Voir :doc:`../../002-thermodynamic_cycles/liquefaction_gaz`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Échangeur chaud
     - Évapocondenseur
     - Puissance (kW) = 135.766 ; T° sortie chaud (°C) = -88.95 ; T° sortie froid (°C) = 16.85
   * - 79,5 % à la turbine
     - Diviseur
     - Débit sortie 1 (kg/s) = 0.7950 ; Débit sortie 2 (kg/s) = 0.2050
   * - Turbine
     - Turbine
     - Q_turb(kW) = 70.207 ; Temp. isentrop. (°C) = -195.91
   * - Échangeur froid
     - Évapocondenseur
     - Puissance (kW) = 50.534 ; T° sortie chaud (°C) = -176.34 ; T° sortie froid (°C) = -138.14
   * - Vanne
     - Détendeur
     - Q_exp (kW) = 0.000 ; Tcond(°C) = -195.91
   * - Séparateur (Kapitza)
     - Ballon de flash
     - Fraction vapeur (-) = 0.2153 ; T° flash (°C) = -195.91 ; Chaleur latente (kW) = 8.798
   * - Mélangeur - vapeur et sortie turbine
     - Mélangeur fluides
     - T° sortie (°C) = -194.39 ; Débit mélangé (kg/s) = 0.8391 ; Enthalpie sortie (kJ/kg) = 78.770
   * - Azote liquide (Kapitza)
     - Sortie
     - Température (°C) = -195.9 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 579.097 kg/h
   * - Azote rendu au compresseur
     - Sortie
     - Température (°C) = 16.8 °C ; Pression (bar) = 1.000 bar ; Débit (kg/h) = 3020.904 kg/h
   * - Gaz froid
     - Bouclage (recyclage)
     - Résidu relatif (-) = 4.96e-07 ; Itérations = 1 ; Statut = convergé
   * - Gaz entre les échangeurs
     - Bouclage (recyclage)
     - Résidu relatif (-) = 4.96e-07 ; Itérations = 1 ; Statut = convergé
   * - Liquéfacteur : Kapitza
     - Liquéfacteur de gaz (Linde, Claude)
     - Fraction liquéfiée (kg/kg comprimé) = 0.16086 ; Débit comprimé (kg/s) = 1.0009 ; Travail net par kg comprimé (J/kg) = 2.5778e+05
   * - Référence
     - Libelle
     - Texte = G. Venkatarathnam, Cryogenic Mixed Refrigerant Processes (2008), tableau 1.4, p. 42 : azote, 40 et 1 bar, ; écart de 10 K au bout chaud, 79,5 % à la turbine (80 %, entrée à 184,2 K). Publié : 0,161 kg liquéfié par ; kg comprimé (579,6 kg/h pour 1 kg/s), titre 0,213 après la vanne, 48,0 % du minimum réversible. ; En composants, la température de la turbine est un résultat : l'écart de l'échangeur froid est donc imposé ; à 18,05 K, valeur trouvée par le nœud du bas pour 184,2 K (la source annonce 20 K).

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
