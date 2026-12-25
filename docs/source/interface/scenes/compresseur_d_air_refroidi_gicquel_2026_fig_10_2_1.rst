.. _scene_compresseur_d_air_refroidi_gicquel_2026_fig_10_2_1:

Compresseur d'air refroidi (Gicquel 2026 fig. 10.2.1)
=====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_compresseur_d_air_refroidi_gicquel_2026_fig_10_2_1.svg
   :alt: Scène Compresseur d'air refroidi (Gicquel 2026 fig. 10.2.1)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- R. Gicquel, Advanced Modeling of Thermodynamic Energy Components and Systems (2026), fig. 10.2.1 à 10.2.10, p. PDF 348-359 : compresseur d'air refroidi à la sortie, qui remplit un stockage ; état à 5 bar, début du remplissage. Réglages de la fig. 10.2.9 : rendement isentropique 0,6954, 0,0118 kg/s, UA 23,9 W/K. Publié : 275 °C au refoulement, air à 60,66 °C, eau de 19,85 à 50,63 °C, 2,96 kW. Aspiration à 25 °C et 1 bar déduite. Le remplissage (graphes de la fig. 10.2.10) n'est pas rejoué.

**Nœuds employés** (11 nœuds, 10 liaisons) : Capteur ×3, Source ×2, Sortie ×2, Échangeur ε-NUT, Compresseur, Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Compresseur d'air refroidi (Gicquel 2026 fig. 10.2.1)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Échangeur air-eau
     - Échangeur ε-NUT
     - Puissance (kW) = 2.578 ; Efficacité ε (-) = 0.833 ; Efficacité sur les enthalpies (-) = 0.848
   * - Air aspiré
     - Source
     - Temp. effective (°C) = 25.000 ; Pression effective (bar) = 1.000
   * - Compresseur d'air
     - Compresseur
     - Q_comp(kW) = 2.966 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 271.87
   * - Air vers le stockage
     - Sortie
     - Température (°C) = 58.4 °C ; Pression (bar) = 5.000 bar ; Débit (kg/h) = 42.480 kg/h
   * - Eau de refroidissement
     - Source
     - Temp. effective (°C) = 19.850 ; Pression effective (bar) = 15.000
   * - Eau réchauffée
     - Sortie
     - Température (°C) = 50.7 °C ; Pression (bar) = 15.000 bar ; Débit (kg/h) = 72.000 kg/h
   * - Référence
     - Libelle
     - Texte = R. Gicquel, Advanced Modeling of ; Thermodynamic Energy Components and ; Systems (2026), fig. 10.2.1 à 10.2.10, p. ; PDF 348-359 : compresseur d'air refroidi à ; la sortie, qui remplit un stockage ; état ; à 5 bar, début du remplissage. Réglages de ; la fig. 10.2.9 : rendement isentropique ; 0,6954, 0,0118 kg/s, UA 23,9 W/K. Publié : ; 275 °C au refoulement, air à 60,66 °C, eau ; de 19,85 à 50,63 °C, 2,96 kW. Aspiration à ; 25 °C et 1 bar déduite. Le remplissage ; (graphes de la fig. 10.2.10) n'est pas ; rejoué.
   * - Sortie : Échangeur air-eau
     - Capteur
     - 58.4 °C ; 5.00 bar
   * - Sortie : Échangeur air-eau
     - Capteur
     - 50.7 °C ; 15.00 bar
   * - Sortie : Compresseur d'air
     - Capteur
     - 271.9 °C ; 5.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Échangeur air-eau, efficacité ε : 83.3 % ; Compresseur d'air : 2.97 kW ; Échangeur air-eau, puissance : 2.58 kW ; Échangeur air-eau, NUT : 1.95 ; Valeurs = 83.3 ; 2.97 ; 2.58 ; 1.95 ; Source = Échangeur ε-NUT, Compresseur

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_gicquel_procedes.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Compresseur d'air
     - Température (°C)
     - 275,0
     - 271,9
   * - Compresseur d'air
     - Q_comp(kW)
     - 2,960
     - 2,966
   * - Échangeur air-eau, sortie 1
     - Température (°C)
     - 60,66
     - 58,38
   * - Échangeur air-eau, sortie 2
     - Température (°C)
     - 50,63
     - 50,71
   * - Échangeur air-eau, sortie 1
     - Efficacité ε (-)
     - 0,8400
     - 0,8330

**5 grandeurs sur 5** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
