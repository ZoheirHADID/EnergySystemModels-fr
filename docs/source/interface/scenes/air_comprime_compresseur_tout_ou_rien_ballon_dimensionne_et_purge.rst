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

**Ce qu'elle montre.** scène livrée dont la description reste à rédiger.

**Nœuds employés** (7 nœuds, 10 liaisons) : Sortie ×2, Séries chronologiques, Régulateur tout-ou-rien, Source, Compresseur, Ballon tampon (dynamique).

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Air comprime - compresseur tout-ou-rien, ballon dimensionne et purge**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **échec**.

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
     - Pas de temps = 61 ; Instant courant (s) = 0 ; Indice courant = 0
   * - Regulateur tout-ou-rien
     - Régulateur tout-ou-rien
     - Commande = 0.05 ; État = charge ; Démarrages = 1
   * - Air aspire (marche/arret)
     - Source
     - Temp. effective (°C) = 30.000 ; Pression effective (bar) = 1.000
   * - Compresseur + refroidisseur final
     - Compresseur
     - Q_comp(kW) = 0.000 ; Energie dissipée (kW) = 0.000 ; Temp. sortie sans refroid. (°C) = 349.75
   * - Ballon tampon dimensionne
     - Ballon tampon (dynamique)
     - Pression (bar abs) = 7.9468 ; Température (°C) = 39.98 ; dP/dt (bar/min) = -0.4993
   * - Purge condensat
     - Sortie
     - Température (°C) = 39.8 °C ; Pression (bar) = 7.947 bar ; Débit (kg/h) = 3600.000 kg/h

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
