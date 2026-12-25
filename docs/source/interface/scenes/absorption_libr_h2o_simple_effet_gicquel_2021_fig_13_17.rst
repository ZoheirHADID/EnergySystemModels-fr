.. _scene_absorption_libr_h2o_simple_effet_gicquel_2021_fig_13_17:

Absorption LiBr-H2O simple effet (Gicquel 2021 fig. 13.17)
==========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_absorption_libr_h2o_simple_effet_gicquel_2021_fig_13_17.svg
   :alt: Scène Absorption LiBr-H2O simple effet (Gicquel 2021 fig. 13.17)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Energy Systems (2021), fig. 13.17, p. 366-368 (modèle Thermoptim) : LiBr-H2O, absorbeur 40 °C et 0,00697 bar, générateur 100 °C et 0,102 bar, échangeur de solution 0,8, 50 kg/s d'eau à 26,85 °C. Publié : 935 kW de froid pour 1 295 kW, COP 0,722, eau à 32,89 puis 37,52 °C. Ici 1 352 kW et COP 0,690 : le livre fait sortir la vapeur du générateur saturée à 46,22 °C, le modèle la fait sortir à 100 °C, soit 42 kW de plus au générateur et au condenseur. Le débit de solution (8,26 kg/s pour 7,39) suit l'écart de 0,4 point sur la solution pauvre en eau. Eau glacée et vapeur de chauffe non représentées.

**Nœuds employés** (28 nœuds, 34 liaisons) : Capteur ×12, Bouclage solution ×2, Heater_Cooler ×2, Absorbeur, Pompe de solution, Échangeur de solution (SHE), Générateur (désorbeur), Détendeur de solution, Condenseur, Détendeur, Evaporateur, Source_P_h, Sortie, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Absorption LiBr-H2O simple effet (Gicquel 2021 fig. 13.17)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Générateur
     - Capteur
     - 100.8 °C ; 0.10 bar
   * - Sortie : Condenseur
     - Capteur
     - 46.2 °C ; 0.10 bar
   * - Sortie : Détendeur
     - Capteur
     - 1.8 °C ; 0.01 bar
   * - Sortie : Évaporateur
     - Capteur
     - 1.8 °C ; 0.01 bar
   * - Sortie : Eau dans l'absorbeur
     - Capteur
     - 33.0 °C ; 1.00 bar
   * - Sortie : Eau dans le condenseur
     - Capteur
     - 37.8 °C ; 1.00 bar
   * - Sortie : Absorbeur
     - Capteur
     - 40.0 °C ; 0.01 bar
   * - Sortie : Pompe de solution
     - Capteur
     - 40.0 °C ; 0.10 bar
   * - Sortie : Échangeur de solution
     - Capteur
     - 83.5 °C ; 0.10 bar
   * - Sortie : Échangeur de solution
     - Capteur
     - 52.0 °C ; 0.10 bar
   * - Sortie : Générateur
     - Capteur
     - 100.0 °C ; 0.10 bar
   * - Sortie : Détendeur de solution
     - Capteur
     - 52.0 °C ; 0.01 bar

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
   * - Absorbeur
     - Fraction réfrigérant riche (-)
     - 0,3984
     - 0,3985
   * - Générateur
     - Fraction réfrigérant pauvre (-)
     - 0,3636
     - 0,3676
   * - Évaporateur
     - Débit (kg/s)
     - 0,4040
     - 0,4040
   * - Condenseur
     - Température (°C)
     - 46,22
     - 46,19
   * - Détendeur
     - Température (°C)
     - 1,840
     - 1,821
   * - Détendeur
     - Titre
     - 0,0744
     - 0,0744
   * - Évaporateur
     - Q_evap (kW)
     - 935,0
     - 933,6
   * - Condenseur
     - Q_cond (kW)
     - 967,0
     - 1 008
   * - Absorbeur
     - Chaleur absorbeur (kW)
     - 1 263
     - 1 278
   * - Générateur
     - Chaleur générateur (kW)
     - 1 295
     - 1 352
   * - Eau dans l'absorbeur
     - Température (°C)
     - 32,89
     - 32,96
   * - Eau dans le condenseur
     - Température (°C)
     - 37,52
     - 37,79

**12 grandeurs sur 12** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
