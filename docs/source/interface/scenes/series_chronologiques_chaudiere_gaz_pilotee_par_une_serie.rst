.. _scene_series_chronologiques_chaudiere_gaz_pilotee_par_une_serie:

Series chronologiques - chaudiere gaz pilotee par une serie
===========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_series_chronologiques_chaudiere_gaz_pilotee_par_une_serie.svg
   :alt: Scène Series chronologiques - chaudiere gaz pilotee par une serie
   :align: center
   :width: 675px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (4 nœuds, 4 liaisons) : Séries chronologiques, Source, Chaudière GN, Sortie.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Series chronologiques - chaudiere gaz pilotee par une serie**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** voir les valeurs affichées ci-dessous.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Series chronologiques
     - Séries chronologiques
     - Pas de temps = 48 ; Instant courant (s) = 0 ; Indice courant = 0
   * - Retour reseau (pilote par le fichier)
     - Source
     - Temp. effective (°C) = 60.000 ; Pression effective (bar) = 3.000
   * - Chaudiere gaz 1 MW
     - Chaudière GN
     - Rendement sur PCI (%) = 83.16 ; Puissance combustible PCS (kW) = 133.37 ; Puissance utile calculée, bilan PCI (kW) = 100.00
   * - Depart reseau
     - Sortie
     - Température (°C) = 80.0 °C ; Pression (bar) = 3.000 bar ; Débit (kg/h) = 4295.880 kg/h

Validation
----------

**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le
fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à
aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent
l'être séparément : voir l'encadré *Validation* de leur page. Une scène de
validation par un cas publié reste **à construire** pour cette configuration
(demande du 08/12/2026, suivie dans la feuille de route du guide).

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
