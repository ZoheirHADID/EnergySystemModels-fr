.. _scene_audit_recuperation_de_chaleur_beggs:

Audit - recuperation de chaleur (Beggs)
=======================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_recuperation_de_chaleur_beggs.svg
   :alt: Scène Audit - recuperation de chaleur (Beggs)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- C. Beggs, Energy: Management, Supply and Conservation, 2e éd. (2009), p. 222 à 236 du PDF.
- 11.1 : effluent à 70 °C, eau de 10 à 50 °C. Publié 335,2 kW, 27,69 K et 15,13 m². Calculé 334,8 kW et 15,1 m².
- 11.3 : publié 0,506, 890,46 kW et 40,4 °C. Retrouvé.
- 11.4 : deux batteries de 5 kW/K, soit 2,5 kW/K. Publié 28,79 kW et 8,48 °C : 32,7 % du chauffage de l'air.
- 11.5 : batteries de 5 et 18 kW/K. Publié 0,494, 569,1 kW et 77,9 °C. L'air tient lieu de fumées.
- 11.6 : efficacité 0,797 imposée, calculée par le livre avec la masse de la roue. Publié 176,46 kW et 23,6 °C.

**Nœuds employés** (54 nœuds, 43 liaisons) : Afficheur multi-signaux ×13, Source ×8, Sortie ×8, Capteur ×8, Libelle ×6, Échangeur ε-NUT ×3, Air Supply ×2, AirOutput ×2, Capteur air humide ×2, Échangeur DTLM, Roue enthalpique.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - recuperation de chaleur (Beggs)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : Effluent, surface à prévoir
     - Capteur
     - 47.1 °C ; 3.00 bar
   * - Sortie : Effluent, surface à prévoir
     - Capteur
     - 50.0 °C ; 3.00 bar
   * - Sortie : Eau chaude rejetée
     - Capteur
     - 44.5 °C ; 3.00 bar
   * - Sortie : Eau chaude rejetée
     - Capteur
     - 40.4 °C ; 3.00 bar
   * - Sortie : Boucle air extrait, air neuf
     - Capteur
     - 10.5 °C ; 3.00 bar
   * - Sortie : Boucle air extrait, air neuf
     - Capteur
     - 8.5 °C ; 3.00 bar
   * - Sortie : Boucle fumées, eau
     - Capteur
     - 130.3 °C ; 3.00 bar
   * - Sortie : Boucle fumées, eau
     - Capteur
     - 78.0 °C ; 3.00 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_autres_livres.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - Effluent, surface à prévoir
     - DTLM (K)
     - 27,69
     - 27,69
   * - Effluent, surface à prévoir
     - Puissance (kW)
     - −335,2
     - −334,8
   * - Effluent, surface à prévoir
     - Conductance UA (W/K)
     - 12 104
     - 12 090
   * - Eau chaude rejetée
     - NUT (-)
     - 0,9550
     - 0,9550
   * - Eau chaude rejetée
     - Efficacité ε (-)
     - 0,5060
     - 0,5060
   * - Eau chaude rejetée
     - Puissance (kW)
     - 890,5
     - 889,8
   * - Boucle air extrait, air neuf
     - Puissance (kW)
     - 28,79
     - 28,79
   * - Réchauffé (3)
     - Température (°C)
     - 8,480
     - 8,500
   * - Boucle fumées, eau
     - Efficacité ε (-)
     - 0,4940
     - 0,4940
   * - Boucle fumées, eau
     - Puissance (kW)
     - 569,1
     - 568,8
   * - Réchauffé (4)
     - Température (°C)
     - 77,90
     - 78,00
   * - Roue
     - T° sortie flux 1 (°C)
     - 23,60
     - 23,59
   * - Roue
     - Récupération flux 1 (kW)
     - 176,5
     - 176,9

**13 grandeurs sur 13** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
