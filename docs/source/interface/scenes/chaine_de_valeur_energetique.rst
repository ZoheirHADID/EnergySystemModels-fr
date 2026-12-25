.. _scene_chaine_de_valeur_energetique:

Chaine de valeur energetique
============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_chaine_de_valeur_energetique.svg
   :alt: Scène Chaine de valeur energetique
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** La chaîne complète d'une chaufferie au gaz : chaudière → 500 m de tuyauterie → usage, avec quatre **afficheurs** reliés par des liaisons de signal qui suivent l'énergie maillon par maillon.

**Nœuds employés** (16 nœuds, 17 liaisons) : Capteur ×6, Afficheur ×4, Source, Tuyau droit, Heater_Cooler, Sortie, Chaudière GN, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Chaine de valeur energetique**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** Le gaz entre avec 1 057 kW sur PCS ; la chaudière en rend 900 kW à l'eau (rendement 94,5 % sur PCI, 84,5 % sur PCS) ; les 500 m de tuyauterie DN100 non isolée en perdent 72 kW ; l'usage reçoit 829 kW. **Du gaz à l'usage, 78,4 % de l'énergie arrive.** Les quatre afficheurs, reliés par des liaisons de signal, montrent chaque maillon ; la chaudière indique aussi 134 kW récupérables dans ses fumées (point de rosée 55,7 °C).

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Source
     - Source
     - Temp. effective (°C) = 60.000 ; Pression effective (bar) = 5.000
   * - Afficheur
     - Afficheur
     - 1057 kW ; Source = Chaudière GN.Q_ng_HHV
   * - Tuyau droit
     - Tuyau droit
     - Vitesse (m/s) = 1.1291 ; Reynolds (-) = 328293 ; Perte de charge (Pa) = 44211.41
   * - Capteur
     - Capteur
     - 60.0 °C
   * - Afficheur
     - Afficheur
     - 900 kW ; Source = Chaudière GN.useful_heat_LHV
   * - Afficheur
     - Afficheur
     - 71.5 kW ; Source = Tuyau droit.heat_loss_W / / 1000
   * - Heater_Cooler
     - Heater_Cooler
     - Qth(kW) = -828.932 ; Temp. sortie (°C) = 60.00 ; Débit (kg/h) = 30926.992
   * - Sortie
     - Sortie
     - Température (°C) = 60.0 °C ; Pression (bar) = 4.557 bar ; Débit (kg/h) = 30926.992 kg/h
   * - Afficheur
     - Afficheur
     - 829 kW ; Source = Heater_Cooler.heat_duty_kW / x -1
   * - Chaudière GN
     - Chaudière GN
     - Rendement sur PCI (%) = 94.45 ; Puissance combustible PCS (kW) = 1057.02 ; Puissance utile calculée, bilan PCI (kW) = 900.13
   * - Capteur
     - Capteur
     - 83.0 °C
   * - Capteur
     - Capteur
     - 85.0 °C
   * - Capteur
     - Capteur
     - 110.2 °C
   * - Capteur
     - Capteur
     - 60.0 °C
   * - …
     - 
     - 2 autres nœuds non reproduits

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
