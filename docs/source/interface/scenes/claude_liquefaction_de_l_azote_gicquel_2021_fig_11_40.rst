.. _scene_claude_liquefaction_de_l_azote_gicquel_2021_fig_11_40:

Claude - liquefaction de l'azote (Gicquel 2021 fig. 11.40)
==========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_claude_liquefaction_de_l_azote_gicquel_2021_fig_11_40.svg
   :alt: Scène Claude - liquefaction de l'azote (Gicquel 2021 fig. 11.40)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.40, p. 314 (modèle Thermoptim) : azote, 1 et 30 bar, écart de 23,11 K au bout chaud. Publié : 0,188 kg/s liquéfié pour 2 kg/s comprimés, -105 °C avant la turbine, titre 0,732 après la vanne. Le texte dit 15 % du débit à la turbine ; le schéma en porte 65 % (1,3 kg/s sur 2), valeur retenue. Rendement de la turbine (0,889) déduit du schéma ; compression en deux étages refroidis.

**Nœuds employés** (33 nœuds, 42 liaisons) : Capteur ×14, Bouclage (recyclage) ×3, Mélangeur fluides ×2, Compresseur ×2, Heater_Cooler ×2, Évapocondenseur ×2, Source_P_h, Diviseur, Turbine, Détendeur, Ballon de flash / séparateur, Sortie, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Claude - liquefaction de l'azote (Gicquel 2021 fig. 11.40)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Mélangeur
     - Capteur
     - 8.7 °C ; 1.00 bar
   * - Sortie : Compresseur 1
     - Capteur
     - 184.5 °C ; 5.48 bar
   * - Sortie : Refroidisseur 1
     - Capteur
     - 30.0 °C ; 5.48 bar
   * - Sortie : Compresseur 2
     - Capteur
     - 219.5 °C ; 30.00 bar
   * - Sortie : Refroidisseur final
     - Capteur
     - 30.0 °C ; 30.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - -105.0 °C ; 30.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - 6.9 °C ; 1.00 bar
   * - Sortie : Turbine
     - Capteur
     - -195.9 °C ; 1.00 bar
   * - Sortie : Régénérateur 2
     - Capteur
     - -149.5 °C ; 30.00 bar
   * - Sortie : Régénérateur 2
     - Capteur
     - -156.9 °C ; 1.00 bar
   * - Sortie : Vanne
     - Capteur
     - -195.9 °C ; 1.00 bar
   * - Sortie : Séparateur
     - Capteur
     - -195.9 °C ; 1.00 bar
   * - Sortie : Séparateur
     - Capteur
     - -195.9 °C ; 1.00 bar
   * - Sortie : Mélangeur
     - Capteur
     - -195.9 °C ; 1.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_cryogenie.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Azote liquide
     - Débit (kg/s)
     - 0,1880
     - 0,1880
   * - Compresseur 1
     - Débit (kg/s)
     - 2,000
     - 2,053
   * - Régénérateur
     - Température (°C)
     - −105,0
     - −105,0
   * - Régénérateur 2
     - Température (°C)
     - −158,2
     - −156,9
   * - Régénérateur 2
     - Température (°C)
     - −149,5
     - −149,5
   * - Vanne
     - Titre
     - 0,7317
     - 0,7383

**6 grandeurs sur 6** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
