.. _scene_audit_echangeurs_et_tour_de_refroidissement_desai:

Audit - echangeurs et tour de refroidissement (Desai)
=====================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_audit_echangeurs_et_tour_de_refroidissement_desai.svg
   :alt: Scène Audit - echangeurs et tour de refroidissement (Desai)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** des calculs d'audit énergétique, refaits avec les données de leur source. D'après les notes de la scène :

- S. Desai, Handbook of Energy Audit, ex. 12.C.1 et 16.1 à 16.3 (p. 292, 363 à 367 du PDF).
- 16.1 : publié 37,44 K et 14,24 m². Juste : 42,45 K et 14,4 m².
- 16.2 : publié F = 0,8 (abaque) et 17,8 m². Exact : 0,853 et 16,8 m².
- 16.3 : publié 0,452 et 0,501. Retrouvé. Huile réelle 2 à 3 K plus froide (cp variable).
- 12.C.1 : 150 m³/h de 37 à 32 °C, air humide à 29 °C. Publié 870,83 kW ; calculé 870,7 kW.

**Nœuds employés** (50 nœuds, 40 liaisons) : Afficheur multi-signaux ×13, Source ×9, Sortie ×9, Capteur ×9, Libelle ×5, Échangeur ε-NUT ×3, Échangeur DTLM, Tour de refroidissement.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Audit - echangeurs et tour de refroidissement (Desai)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** les valeurs affichées sous chaque nœud se comparent aux valeurs publiées citées dans les notes.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Sortie : DTLM (ex. 16.1)
     - Capteur
     - 75.0 °C ; 3.00 bar
   * - Sortie : DTLM (ex. 16.1)
     - Capteur
     - 70.0 °C ; 3.00 bar
   * - Sortie : Calandre 1-2 (ex. 16.2)
     - Capteur
     - 74.8 °C ; 3.00 bar
   * - Sortie : Calandre 1-2 (ex. 16.2)
     - Capteur
     - 70.2 °C ; 3.00 bar
   * - Sortie : Co-courant (ex. 16.3)
     - Capteur
     - 107.5 °C ; 3.00 bar
   * - Sortie : Co-courant (ex. 16.3)
     - Capteur
     - 78.0 °C ; 3.00 bar
   * - Sortie : Contre-courant (ex. 16.3)
     - Capteur
     - 99.3 °C ; 3.00 bar
   * - Sortie : Contre-courant (ex. 16.3)
     - Capteur
     - 83.8 °C ; 3.00 bar
   * - Sortie : Tour de refroidissement (ex. 12.C.1)
     - Capteur
     - 32.0 °C ; 1.01 bar

Validation
----------

Les notes de la scène, reprises plus haut, donnent l'ouvrage, la page et la valeur publiée de chaque cas. Le test
``test/PyqtSimulator/test_scenes_audit_desai_thermique.py`` contrôle les grandeurs ci-dessous à chaque exécution de la suite de la
bibliothèque. Une valeur corrigée d'une erreur du livre, ou issue d'une hypothèse, est signalée dans les notes.

.. list-table:: Valeurs attendues et valeurs de la scène après **Simuler**
   :header-rows: 1
   :widths: 30 34 18 18

   * - Nœud
     - Grandeur
     - Attendu
     - Scène
   * - DTLM (ex. 16.1)
     - DTLM (K)
     - 42,45
     - 42,45
   * - DTLM (ex. 16.1)
     - Conductance UA (W/K)
     - 4 597
     - 4 597
   * - Calandre 1-2 (ex. 16.2)
     - Efficacité ε (-)
     - 0,5030
     - 0,5030
   * - Co-courant (ex. 16.3)
     - NUT (-)
     - 0,9000
     - 0,9000
   * - Co-courant (ex. 16.3)
     - Efficacité ε (-)
     - 0,4520
     - 0,4520
   * - Contre-courant (ex. 16.3)
     - Efficacité ε (-)
     - 0,5010
     - 0,5010
   * - Eau chaude (2)
     - Température (°C)
     - 70,00
     - 70,20
   * - Eau chaude (3)
     - Température (°C)
     - 78,20
     - 78,00
   * - Eau chaude (4)
     - Température (°C)
     - 83,81
     - 83,80
   * - Tour de refroidissement (ex. 12.C.1)
     - Puissance rejetée (kW)
     - 870,8
     - 870,7
   * - Tour de refroidissement (ex. 12.C.1)
     - Range (K)
     - 5,000
     - 5,000
   * - Tour de refroidissement (ex. 12.C.1)
     - Approche (K)
     - 3,000
     - 3,000

**12 grandeurs sur 12** dans la tolérance du test.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
