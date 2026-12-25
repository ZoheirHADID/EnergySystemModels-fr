.. _scene_tuyau_calorifuge_et_reseau_thermique:

Tuyau calorifuge et reseau thermique
====================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_tuyau_calorifuge_et_reseau_thermique.svg
   :alt: Scène Tuyau calorifuge et reseau thermique
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un tuyau d'eau chaude calorifugé dont la déperdition passe par un réseau thermique extérieur : convection naturelle et rayonnement en parallèle vers une ambiance à 20 °C.

**Nœuds employés** (7 nœuds, 10 liaisons) : Élément thermique ×2, Source, Tuyau droit, Sortie, Limite thermique, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Tuyau calorifuge et reseau thermique**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** Le tuyau perd **0,588 kW** : sa surface est à 26,1 °C, et la chaleur part par convection naturelle (221 W, h = 3,20 W/m².K) et par rayonnement (367 W) vers l'ambiance à 20 °C. L'eau arrive à 79,9 °C. Le réseau thermique extérieur (deux éléments en parallèle et une limite) remplace le coefficient d'échange unique du tuyau.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Départ eau chaude
     - Source
     - Temp. effective (°C) = 80.000 ; Pression effective (bar) = 3.000
   * - Tuyau calorifugé
     - Tuyau droit
     - Vitesse (m/s) = 0.7130 ; Reynolds (-) = 102733 ; Perte de charge (Pa) = 2532.13
   * - Arrivée
     - Sortie
     - Température (°C) = 79.9 °C ; Pression (bar) = 2.975 bar ; Débit (kg/h) = 5400.000 kg/h
   * - Convection naturelle
     - Élément thermique
     - Flux a → b (W) = 221.07 ; T côté a (°C) = 26.100 ; T côté b (°C) = 20.000
   * - Rayonnement
     - Élément thermique
     - Flux a → b (W) = 366.94 ; T côté a (°C) = 26.100 ; T côté b (°C) = 20.000
   * - Ambiance 20 °C
     - Limite thermique
     - Flux fourni au réseau (W) = -588.01 ; Température (°C) = 20.000
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Ambiance 20 °C, flux fourni au réseau : -588.0 W ; Rayonnement, flux a → b : 366.9 W ; Convection naturelle, flux a → b : 221.1 W ; Tuyau calorifugé, déperdition : 0.588 kW ; Tuyau calorifugé, reynolds : 102733 ; Valeurs = -588.0 ; 366.9 ; 221.1 ; 0.588 ; 102733 ; Source = Limite thermique, Élément thermique, Élément thermique, Tuyau droit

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
