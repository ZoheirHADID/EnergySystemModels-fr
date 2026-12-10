.. _scene_series_chronologiques_ballon_pilote_par_fichier:

Series chronologiques - ballon pilote par fichier
=================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_series_chronologiques_ballon_pilote_par_fichier.svg
   :alt: Scène Series chronologiques - ballon pilote par fichier
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une source pilotée par un fichier de séries chronologiques alimente un ballon de stockage ; capteurs en entrée et en sortie, afficheur multi-signaux sur le ballon.

**Nœuds employés** (7 nœuds, 7 liaisons) : Capteur ×2, Séries chronologiques, Source, Ballon de stockage, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Series chronologiques - ballon pilote par fichier**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le fichier fournit 72 pas de temps qui pilotent la source ; au premier pas, l'eau entre à 20,0 °C dans un ballon à 60,0 °C, qui cède 8,55 kW (puissance de stockage négative = décharge). L'afficheur multi-signaux regroupe les trois grandeurs du ballon. La scène est faite pour la **simulation dans le temps**, où le ballon suit le fichier pas à pas.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Series chronologiques
     - Séries chronologiques
     - Pas de temps = 72 ; Instant courant (s) = 0 ; Indice courant = 0
   * - Source (pilotee par le fichier)
     - Source
     - Temp. effective (°C) = 20.000 ; Pression effective (bar) = 2.000
   * - Ballon de stockage
     - Ballon de stockage
     - T° ballon (°C) = 60.00 ; Puissance stockage (kW) = -8.550 ; Déperdition par le port (W) = -
   * - Sortie
     - Sortie
     - Température (°C) = 60.0 °C ; Pression (bar) = 2.000 bar ; Débit (kg/h) = 180.000 kg/h
   * - Afficheur multi-signaux
     - Afficheur multi-signaux
     - T ballon : 60.0 °C ; T entrée : 20.0 °C ; Puissance stockée : -8.5 kW ; Valeurs = 60.0 ; 20.0 ; -8.5 ; Source = Ballon de stockage
   * - Capteur
     - Capteur
     - 60.0 °C
   * - Capteur
     - Capteur
     - 20.0 °C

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
