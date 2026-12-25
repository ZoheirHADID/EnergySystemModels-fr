.. _scene_linde_liquefaction_de_l_azote_gicquel_2021_fig_11_36:

Linde - liquefaction de l'azote (Gicquel 2021 fig. 11.36)
=========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_linde_liquefaction_de_l_azote_gicquel_2021_fig_11_36.svg
   :alt: Scène Linde - liquefaction de l'azote (Gicquel 2021 fig. 11.36)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 11.36, p. 312 (modèle Thermoptim) : azote, 1 et 200 bar, 6,85 °C avant le régénérateur, écart de 10,15 K au bout chaud. Publié : -107,95 °C et titre 0,927 après la vanne, 2,75 kg/s comprimés pour 0,2 kg/s liquéfié. Ici 2,95 : tout tient à l'écart d'enthalpie de l'azote entre 1 et 200 bar (27,2 kJ/kg par l'équation de référence, 29,2 dans le livre). Compression en trois étages refroidis : travail non comparable.

**Nœuds employés** (28 nœuds, 35 liaisons) : Capteur ×12, Compresseur ×3, Heater_Cooler ×3, Bouclage (recyclage) ×2, Source_P_h, Mélangeur fluides, Évapocondenseur, Détendeur, Ballon de flash / séparateur, Sortie, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Linde - liquefaction de l'azote (Gicquel 2021 fig. 11.36)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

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
     - -2.6 °C ; 1.00 bar
   * - Sortie : Compresseur 1
     - Capteur
     - 174.5 °C ; 5.85 bar
   * - Sortie : Refroidisseur 1
     - Capteur
     - 6.9 °C ; 5.85 bar
   * - Sortie : Compresseur 2
     - Capteur
     - 191.2 °C ; 34.20 bar
   * - Sortie : Refroidisseur 2
     - Capteur
     - 6.8 °C ; 34.20 bar
   * - Sortie : Compresseur 3
     - Capteur
     - 195.2 °C ; 200.00 bar
   * - Sortie : Refroidisseur final
     - Capteur
     - 6.9 °C ; 200.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - -108.1 °C ; 200.00 bar
   * - Sortie : Régénérateur
     - Capteur
     - -3.3 °C ; 1.00 bar
   * - Sortie : Vanne
     - Capteur
     - -195.9 °C ; 1.00 bar
   * - Sortie : Séparateur
     - Capteur
     - -195.9 °C ; 1.00 bar
   * - Sortie : Séparateur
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
     - 0,2000
     - 0,2000
   * - Compresseur 1
     - Débit (kg/s)
     - 2,750
     - 2,954
   * - Régénérateur
     - Température (°C)
     - −108,0
     - −108,1
   * - Vanne
     - Titre
     - 0,9274
     - 0,9323
   * - Vanne
     - Température (°C)
     - −196,0
     - −195,9
   * - Mélangeur d'appoint
     - Température (°C)
     - −2,560
     - −2,613

**6 grandeurs sur 6** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
