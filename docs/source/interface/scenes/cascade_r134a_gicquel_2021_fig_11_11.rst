.. _scene_cascade_r134a_gicquel_2021_fig_11_11:

Cascade R134a (Gicquel 2021 fig. 11.11)
=======================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_cascade_r134a_gicquel_2021_fig_11_11.svg
   :alt: Scène Cascade R134a (Gicquel 2021 fig. 11.11)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.11, p. 296 (modèle Thermoptim) : deux cycles au R134a en cascade, 1 / 4 bar et 3,2 / 12 bar, 0,756 et 1 kg/s. Publié : 132 kW de froid pour 57 kW, COP 2,327, évapocondenseur 154 kW. Déduits : rendements 0,8 (étage haut) et 1 (étage bas, refoulement publié isentropique), pincement 6,4 K.

**Nœuds employés** (21 nœuds, 26 liaisons) : Capteur ×9, Bouclage (recyclage) ×2, Compresseur ×2, Détendeur ×2, Désurchauffeur, Condenseur, Évapocondenseur, Evaporateur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Cascade R134a (Gicquel 2021 fig. 11.11)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Compresseur étage haut
     - Capteur
     - 62.1 °C ; 12.00 bar
   * - Sortie : Désurchauffeur
     - Capteur
     - 46.3 °C ; 12.00 bar
   * - Sortie : Condenseur
     - Capteur
     - 36.3 °C ; 12.00 bar
   * - Sortie : Détendeur étage haut
     - Capteur
     - 2.5 °C ; 3.20 bar
   * - Sortie : Évapocondenseur
     - Capteur
     - 8.9 °C ; 4.00 bar
   * - Sortie : Évapocondenseur
     - Capteur
     - 7.6 °C ; 3.20 bar
   * - Sortie : Compresseur étage bas
     - Capteur
     - 21.6 °C ; 4.00 bar
   * - Sortie : Détendeur étage bas
     - Capteur
     - -26.4 °C ; 1.00 bar
   * - Sortie : Évaporateur
     - Capteur
     - -21.4 °C ; 1.00 bar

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
   * - Évapocondenseur
     - Température (°C)
     - 8,940
     - 8,877
   * - Évapocondenseur
     - Température (°C)
     - 7,480
     - 7,647
   * - Compresseur étage haut
     - Température (°C)
     - 61,40
     - 62,06
   * - Compresseur étage bas
     - Température (°C)
     - 20,97
     - 21,61
   * - Détendeur étage haut
     - Titre
     - 0,2424
     - 0,2418
   * - Détendeur étage bas
     - Titre
     - 0,2152
     - 0,2146
   * - Évapocondenseur
     - Puissance (kW)
     - 153,6
     - 153,8
   * - Évaporateur
     - Q_evap (kW)
     - 132,0
     - 131,9

**8 grandeurs sur 8** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
