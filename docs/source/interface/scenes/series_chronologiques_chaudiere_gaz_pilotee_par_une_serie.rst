.. _scene_series_chronologiques_chaudiere_gaz_pilotee_par_une_serie:

Series chronologiques - chaudiere gaz pilotee par une serie
===========================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_series_chronologiques_chaudiere_gaz_pilotee_par_une_serie.svg
   :alt: Scène Series chronologiques - chaudiere gaz pilotee par une serie
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une chaudière gaz de 1 MW chauffe l'eau d'un réseau de 60 à 80 °C. Un fichier donne le débit et la température de retour sur deux jours, au pas horaire. Ce profil est synthétique : nuit à 10 % de charge, pointe à 7 h, plateau l'après-midi.

**Nœuds employés** (7 nœuds, 7 liaisons) : Capteur ×2, Séries chronologiques, Source, Chaudière GN, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Series chronologiques - chaudiere gaz pilotee par une serie**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** **Simuler** ne calcule que la première heure : 100 kW utiles, rendement de 83,2 % sur PCI. Double-cliquez sur le nœud *Séries chronologiques*, puis **Simuler la scène sur toute la série**. Le menu « Simulation temporelle… » ne convient pas : il ne traite que les réseaux hydrauliques et répond « type de composant non traduit ». Déroulé du 10/12/2026 sur les 48 heures : la puissance va de 100 à 829 kW et le rendement de 83,2 à 91,3 %. Les pertes par rayonnement restent à 11,3 kW quelle que soit la charge : elles pèsent 11 % de la puissance utile la nuit et 1,4 % à la pointe. Sur les deux jours, le rendement est de 89,1 %. **Piège.** Les arrêts et redémarrages du brûleur ne sont pas comptés : à faible charge, une chaudière réelle peut faire moins bien.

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
   * - Sortie : Chaudiere gaz 1 MW
     - Capteur
     - 80.0 °C ; 3.00 bar
   * - Sortie : Chaudiere gaz 1 MW
     - Capteur
     - 181.4 °C ; 1.01 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Rendement sur PCI : 83.2 % ; Rendement sur le PCS du gaz seul : 75.1 % ; Rendement sur PCS : 74.4 % ; Puissance combustible PCS : 133.4 kW ; Puissance combustible PCI : 120.2 kW ; Puissance utile calculée, bilan PCS : 100.2 kW ; Pertes totales sur PCS : 34.4 kW ; Fumées récupérables totales vers ambiance : 20.7 kW ; Valeurs = 83.2 ; 75.1 ; 74.4 ; 133.4 ; 120.2 ; 100.2 ; 34.4 ; 20.7 ; Source = Chaudière GN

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
