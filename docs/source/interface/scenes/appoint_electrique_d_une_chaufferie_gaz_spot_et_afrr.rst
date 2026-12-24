.. _scene_appoint_electrique_d_une_chaufferie_gaz_spot_et_afrr:

Appoint electrique d'une chaufferie gaz - spot et aFRR
======================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_appoint_electrique_d_une_chaufferie_gaz_spot_et_afrr.svg
   :alt: Scène Appoint electrique d'une chaufferie gaz - spot et aFRR
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Une chaudière électrique de 1 MW en appoint d'une chaufferie gaz, pilotée sur une année de prix spot et de charge thermique synthétiques, avec participation à la réserve aFRR de RTE ; un afficheur multi-signaux résume le bilan.

**Nœuds employés** (7 nœuds, 6 liaisons) : Séries chronologiques, Source, Chaudière électrique, Sortie, Appoint électrique : dispatch (France), Afficheur multi-signaux, Capteur.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Appoint electrique d'une chaufferie gaz - spot et aFRR**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Sur une année synthétique de 8 760 pas horaires, la chaudière électrique prend **28,9 %** de la chaleur (2 889 MWh basculés du gaz vers l'électricité, aux heures où le spot est sous le coût marginal du gaz). Économie d'énergie 103 272 €, revenus de réserve aFRR 86 104 €, surcoût de puissance souscrite 32 300 € : **gain net 157 076 € par an**, affiché par l'afficheur multi-signaux. Modèle : :doc:`../../010-achat-energie/appoint_electrique_spot`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Charge thermique et prix (synthetiques)
     - Séries chronologiques
     - Pas de temps = 8760 ; Instant courant (s) = 0 ; Indice courant = 0
   * - Retour chaufferie
     - Source
     - Temp. effective (°C) = 60.000 ; Pression effective (bar) = 3.000
   * - Chaudiere electrique 1 MW
     - Chaudière électrique
     - Chaleur utile (kW) = 921.8 ; Puissance électrique (kW) = 931.1 ; Taux de charge (%) = 93.1
   * - Depart chaufferie
     - Sortie
     - Température (°C) = 80.0 °C ; Pression (bar) = 3.000 bar ; Débit (kg/h) = 39600.000 kg/h
   * - Appoint electrique : dispatch
     - Appoint électrique : dispatch (France)
     - Gaz marginal retenu (€/MWh PCS) = 63.37 (champ saisi) ; Prix spot retenu = colonne du fichier ; PS souscrite pour l'appoint = à partir de HPH
   * - Resultats
     - Afficheur multi-signaux
     - Gain net : 157076 EUR/an ; PS souscrite : à partir de HPH ; Part electrique : 28.9 % ; Economie energie : 103272 EUR ; Revenus aFRR : 86104 EUR ; Surcout PS : 32300 EUR ; Valeurs = 157076 ; à partir de HPH ; 28.9 ; 103272 ; 86104 ; 32300 ; Source = Appoint électrique : dispatch (France)
   * - Sortie : Chaudiere electrique 1 MW
     - Capteur
     - 80.0 °C ; 3.00 bar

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
