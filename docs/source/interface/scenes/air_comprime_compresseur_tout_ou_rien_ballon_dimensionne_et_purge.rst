.. _scene_air_comprime_compresseur_tout_ou_rien_ballon_dimensionne_et_purge:

Air comprime - compresseur tout-ou-rien, ballon dimensionne et purge
====================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_air_comprime_compresseur_tout_ou_rien_ballon_dimensionne_et_purge.svg
   :alt: Scène Air comprime - compresseur tout-ou-rien, ballon dimensionne et purge
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un compresseur d'air de 0,05 kg/s en marche/arrêt entre 8,0 et 8,5 bar absolus, son refroidisseur final à 40 °C et un ballon de 2,72 m³ dont le condensat est purgé. Le ballon est dimensionné pour un démarrage toutes les 120 s au plus (Atlas Copco, *Compressed Air Manual*, 2015, § 5.3.3 p. 116), avec un appel d'air égal à la moitié du débit du compresseur, le cas le plus défavorable. L'appel est synthétique.

**Nœuds employés** (11 nœuds, 15 liaisons) : Capteur ×3, Sortie ×2, Séries chronologiques, Régulateur tout-ou-rien, Source, Compresseur, Ballon tampon (dynamique), Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Air comprime - compresseur tout-ou-rien, ballon dimensionne et purge**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** **Simuler** ne calcule que le premier pas. Double-cliquez sur le nœud *Séries chronologiques*, puis **Simuler la scène sur toute la série**. Le menu « Simulation temporelle… » ne convient pas : il ne traite que les réseaux hydrauliques et répond « type de composant non traduit ». Déroulé du 10/12/2026 (61 pas de 10 s) : la pression oscille entre 7,9 et 8,6 bar et le compresseur démarre 5 fois, toutes les 140 à 150 s. La formule donne 120 s pour une bande de 0,5 bar. Les deux derniers cycles parcourent 0,57 bar, car le régulateur ne lit la pression que toutes les 10 s : la formule donne alors 136 s, pour 140 s relevées.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Series chronologiques
     - Séries chronologiques
     - Pas de temps = 61 ; Instant courant (s) = 0 ; Indice courant = 0
   * - Regulateur tout-ou-rien
     - Régulateur tout-ou-rien
     - Commande = 0.05 ; État = charge ; Démarrages = 1
   * - Air aspire (marche/arret)
     - Source
     - Temp. effective (°C) = 30.000 ; Pression effective (bar) = 1.000
   * - Compresseur + refroidisseur final
     - Compresseur
     - Q_comp(kW) = 16.746 ; Energie dissipée (kW) = 17.550 ; Temp. sortie sans refroid. (°C) = 351.73
   * - Ballon tampon dimensionne
     - Ballon tampon (dynamique)
     - Pression (bar abs) = 8.1109 ; Température (°C) = 40.02 ; dP/dt (bar/min) = 0.4856
   * - Reseau d'air
     - Sortie
     - Température (°C) = 40.1 °C ; Pression (bar) = 8.111 bar ; Débit (kg/h) = 90.000 kg/h
   * - Purge condensat
     - Sortie
     - Température (°C) = 39.9 °C ; Pression (bar) = 8.111 bar ; Débit (kg/h) = 0.000 kg/h
   * - Sortie : Compresseur + refroidisseur final
     - Capteur
     - 39.1 °C ; 8.11 bar
   * - Sortie : Ballon tampon dimensionne
     - Capteur
     - 40.1 °C ; 8.11 bar
   * - Sortie : Ballon tampon dimensionne
     - Capteur
     - 39.9 °C ; 8.11 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Compresseur + refroidisseur final, energie dissipée : 17.6 kW ; Compresseur + refroidisseur final, puissance : 16.7 kW ; Ballon tampon dimensionne, dP/dt : 0.486 bar/min ; Ballon tampon dimensionne, condensat au fond : 0.0060 kg ; Valeurs = 17.6 ; 16.7 ; 0.486 ; 0.0060 ; Source = Compresseur, Ballon tampon (dynamique)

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
