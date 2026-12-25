.. _scene_volume_de_batiment_cta_et_echangeur_ec:

Volume de batiment - CTA et echangeur EC
========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_volume_de_batiment_cta_et_echangeur_ec.svg
   :alt: Scène Volume de batiment - CTA et echangeur EC
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un bureau de 300 m³ en hiver, par −5 °C. Une CTA récupère la chaleur de l'air repris pour préchauffer 600 m³/h d'air neuf, puis une batterie à eau chaude à 70 °C termine le chauffage. Le nœud *Volume de bâtiment* donne ce qu'il reste à fournir dans la pièce.

**Nœuds employés** (14 nœuds, 16 liaisons) : Capteur air humide ×3, Air Supply ×2, CTA récupération air, Batterie chaude à eau, Volume de bâtiment, Afficheur, Source, Vanne générique (Kv), Sortie, Capteur, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Volume de batiment - CTA et echangeur EC**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** La récupération porte l'air neuf de −5 à 9,8 °C, sans consommer d'eau chaude. La batterie ajoute 2,02 kW et souffle à 19,0 °C. Il reste **0,85 kW** à fournir dans la pièce : 1,125 kW d'enveloppe, plus 0,225 kW pour chauffer l'air soufflé jusqu'à 20 °C, moins 0,5 kW d'apports.

**À essayer.** Eau à 50 °C au lieu de 70 : soufflage à 15,9 °C, besoin de 1,5 kW. Efficacité de récupération à 80 % au lieu de 65 : besoin de 0,2 kW. Surface de batterie de 2 m² au lieu de 1 : −0,6 kW. Un besoin négatif veut dire que l'air soufflé suffit et que la pièce dépasserait sa consigne.

**Piège.** La vanne ne règle pas la puissance : la source impose le débit d'eau, l'ouverture ne change que la perte de charge. Pour agir sur la batterie, changez le débit ou la température de la source. À 10 % d'ouverture, la vanne est refusée : la batterie et le volume passent en erreur, sans besoin affiché.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Air neuf -5 degC
     - Air Supply
     - Teneur en eau (g/kg as) = 1.9790 ; Enthalpie (kJ/kg as) = -0.0990 ; Débit d'air sec (kg/s) = 0.21871
   * - Air repris 20 degC
     - Air Supply
     - Teneur en eau (g/kg as) = 5.0660 ; Enthalpie (kJ/kg as) = 32.9790 ; Débit d'air sec (kg/s) = 0.19907
   * - CTA recuperation
     - CTA récupération air
     - Température soufflage (°C) = 9.79 ; Humidité soufflage (%) = 26.54 ; Température rejet (°C) = 3.96
   * - Batterie chaude a eau
     - Batterie chaude à eau
     - Puissance (kW) = 2.021 ; Efficacité ε (-) = 0.160 ; NUT (-) = 0.191
   * - Volume bureau 300 m3
     - Volume de bâtiment
     - Besoin de chauffage (kW) = 0.850 ; Température de zone (°C) = 20.00 ; Pertes par l'enveloppe (kW) = 1.125
   * - Besoin de chauffage
     - Afficheur
     - 0.85 kW ; Source = Volume de bâtiment.besoin_chauffage_W / x 0.001
   * - Depart EC 70 degC
     - Source
     - Temp. effective (°C) = 70.000 ; Pression effective (bar) = 4.000
   * - Vanne reglante EC
     - Vanne générique (Kv)
     - Débit (m³/h) = 0.184 ; Kv effectif (m³/h) = 0.39 ; ζ (-) = 1.08743
   * - Retour EC
     - Sortie
     - Température (°C) = 60.3 °C ; Pression (bar) = 3.787 bar ; Débit (kg/h) = 180.000 kg/h
   * - Sortie : CTA recuperation
     - Capteur air humide
     - 9.8 °C ; 27 % HR
   * - Sortie : CTA recuperation
     - Capteur air humide
     - 4.0 °C ; 100 % HR
   * - Sortie : Batterie chaude a eau
     - Capteur air humide
     - 19.0 °C ; 15 % HR
   * - Sortie : Batterie chaude a eau
     - Capteur
     - 60.3 °C ; 3.79 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Batterie chaude a eau, efficacité ε : 16.0 % ; CTA recuperation, puissance récupérée : 3.29 kW ; Batterie chaude a eau, puissance : 2.02 kW ; Volume bureau 300 m3, pertes par l'enveloppe : 1.12 kW ; Volume bureau 300 m3, besoin de chauffage : 0.850 kW ; Volume bureau 300 m3, pertes par renouvellement : 0.225 kW ; Vanne reglante EC, kv effectif : 0.390 m³/h ; CTA recuperation, débit soufflage : 0.219 kg/s ; Valeurs = 16.0 ; 3.29 ; 2.02 ; 1.12 ; 0.850 ; 0.225 ; 0.390 ; 0.219 ; Source = Batterie chaude à eau, CTA récupération air, Volume de bâtiment, Vanne générique (Kv)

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
