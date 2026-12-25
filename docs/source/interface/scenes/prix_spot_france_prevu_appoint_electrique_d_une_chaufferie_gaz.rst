.. _scene_prix_spot_france_prevu_appoint_electrique_d_une_chaufferie_gaz:

Prix spot France prevu - appoint electrique d'une chaufferie gaz
================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_prix_spot_france_prevu_appoint_electrique_d_une_chaufferie_gaz.svg
   :alt: Scène Prix spot France prevu - appoint electrique d'une chaufferie gaz
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** La même chaufferie gaz avec appoint électrique de 1 MW, mais le prix spot vient du nœud « Prix spot France (prévision) » (op 717) au lieu du fichier : prix de 2026 prévus heure par heure, transmis au dispatch par une liaison de signal. Un afficheur montre le prix de l'heure courante.

**Nœuds employés** (9 nœuds, 9 liaisons) : Prix spot France (prévision), Séries chronologiques, Source, Chaudière électrique, Sortie, Appoint électrique : dispatch (France), Afficheur, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Prix spot France prevu - appoint electrique d'une chaufferie gaz**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Le nœud de prévision construit les prix de 2026, heure par heure, en rejouant la météo de 2025 avec un prix moyen donné pour chaque mois : moyenne **61,1 €/MWh**, de -28,1 à 204,5 €/MWh, 309 heures à prix négatif. Le dispatch prend ces prix à la place de la colonne du fichier (« prévision France (nœud 717) ») : la chaudière électrique prend **21,7 %** de la chaleur, soit 2 163 MWh. Économie d'énergie 55 646 €, surcoût de puissance souscrite 14 330 € : **gain net 41 316 € par an**, sans réserve aFRR. L'afficheur montre le prix de l'heure courante de la scène, 115,59 €/MWh le 01/01/2026 12:00. Ce gain est probablement sous-estimé : la prévision annuelle compte trop peu d'heures très bon marché, voir :ref:`prix_spot_fiabilite`. Modèles : :doc:`../../010-achat-energie/prix_spot_prevision` et :doc:`../../010-achat-energie/appoint_electrique_spot`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Prix spot France 2026 prevu
     - Prix spot France (prévision)
     - Prix spot publié (€/MWh) = 115.59 ; Heure publiée = 01/01/2026 12:00 ; Prix moyen (€/MWh) = 61.07
   * - Charge thermique (synthetique)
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
     - Gaz marginal retenu (€/MWh PCS) = 63.37 (champ saisi) ; Prix spot retenu = prévision France (nœud 717) ; PS souscrite pour l'appoint = HPE+HCE
   * - Prix a 12 h
     - Afficheur
     - 115.59 EUR/MWh ; Source = Prix spot France (prévision).spot_EUR_MWh
   * - Sortie : Chaudiere electrique 1 MW
     - Capteur
     - 80.0 °C ; 3.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Appoint electrique : dispatch, économie d'énergie : 55646 € ; Appoint electrique : dispatch, gain net : 41316 €/an ; Chaudiere electrique 1 MW, taux de charge : 93.1 % ; Chaudiere electrique 1 MW, puissance électrique : 931.1 kW ; Chaudiere electrique 1 MW, chaleur utile : 921.8 kW ; Valeurs = 55646 ; 41316 ; 93.1 ; 931.1 ; 921.8 ; Source = Appoint électrique : dispatch (France), Chaudière électrique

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
