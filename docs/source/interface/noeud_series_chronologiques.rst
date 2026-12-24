Nœud « Séries chronologiques » (op. 980)
========================================

.. figure:: ../images/schema_noeud_series.svg
   :alt: Nœud Séries chronologiques — la table qualifiée entre, le nœud avance
         d'un pas par évaluation et publie instant, pas, indice et nombre de pas
   :width: 100%
   :align: center

   Le nœud ne calcule pas une année d'un coup : il **avance d'un pas** à chaque
   évaluation, et publie ce pas comme un jeu de signaux. C'est ce qui lui permet
   de piloter n'importe quel autre nœud dans une scène — une source, une
   consigne de régulateur, une charge de procédé.

Le nœud **Séries chronologiques** lit un fichier Excel ou CSV, le qualifie avec
:doc:`../013-simulation-temporelle/series_chronologiques`, puis publie ses
colonnes comme signaux au fil de la simulation.

Relier une colonne du fichier à un équipement
---------------------------------------------

1. Double-cliquez sur le nœud, choisissez le fichier, cliquez sur « Lire le fichier et détecter les séries », puis sur OK.
2. Tirez une liaison entre le raccord de signal du nœud et celui de l'équipement ou de l'afficheur.
3. Dans « Émettre (grandeur) », choisissez la colonne. Les colonnes du fichier sont en tête de liste, sous leur nom d'origine.
4. Rouvrez le nœud et cliquez sur **« Simuler la scène sur toute la série »**. Le bouton « Simuler » de la barre d'outils ne calcule
   que le pas courant.

**Dans « Recevoir dans »**, tout nœud propose ses champs numériques, sous la forme « Champ « … » », même s'il n'a jamais été
calculé (depuis la version 202612241500). Pendant le calcul, le champ vaut la valeur reçue ; votre saisie n'est pas modifiée.
Le nœud Séries chronologiques émet toujours, quel que soit le sens dans lequel vous tirez la liaison.

**Simuler une partie du fichier, ou avec un autre pas :** utilisez **Simuler ▾ > Simulation temporelle…**, avec la durée et le pas
voulus (:doc:`../013-simulation-temporelle/simulation_temporelle`).

**La liste est vide ?** Le message sous la liste en donne la raison. Si aucun fichier n'est choisi, le site propose de le choisir
dans cette même fenêtre.

**Déplacer ou envoyer la scène.** Les données du classeur sont enregistrées dans le ``.json`` (25 Mo au plus par fichier). Si le
fichier d'origine existe encore à son emplacement, c'est lui qui est lu : une mesure ajoutée est donc prise en compte. Une scène
enregistrée avant la version 202612241500 ne contient que le nom du fichier : choisissez-le une fois, puis enregistrez.

Classeurs Excel acceptés (depuis la version 202612232330) : tableau dès la première ligne ou sous des lignes de titre, dates vraies ou
écrites en texte (« 31/12/2026 14:00 »), nombres à virgule, date et heure dans deux colonnes.

.. warning::

   Dans une scène reliée avant cette version, vérifiez la grandeur émise : « Pas de temps » était proposée en premier, à la place de
   la mesure. L'afficheur montre alors 3600 pour un fichier horaire.

Les champs
----------

.. list-table::
   :header-rows: 1
   :widths: 24 56 20

   * - Champ
     - Rôle
     - Exemple
   * - ``path``
     - Fichier ``.xlsx`` ou ``.csv``
     - ``releve_2026.csv``
   * - ``sheet``
     - Feuille, pour un classeur Excel ; **vide = la première qui contient des séries**
     - ``Donnees``
   * - ``time_column``
     - Colonne de temps ; **vide = détection automatique**
     - ``horodatage``
   * - ``freq``
     - Pas d'agrégation, choisi dans la liste (1 min à 1 an) ou saisi : « 2 h », « 45 min », « 10 jours » ; **vide = données brutes**
     - ``h``
   * - ``rules``
     - Séries et méthodes, en JSON
     - voir plus bas

Deux choix complètent le paramétrage :

.. list-table::
   :header-rows: 1
   :widths: 34 30 36

   * - Choix
     - Valeurs
     - Effet
   * - ``fill``
     - ``none``, ``ffill``, ``bfill``, ``interpolate``, ``zero``
     - traitement des trous, celui de ``TimeSeriesTable.fill``
   * - ``origin``
     - ``start`` (défaut) ou ``epoch``
     - origine des bornes de pas

Le champ ``rules``
------------------

Il choisit les séries à publier et la méthode d'agrégation de chacune, sous
forme d'un petit JSON :

.. code-block:: json

   {"use": ["charge_kW", "prix_EUR_MWh"],
    "methods": {"charge_kW": ["mean"], "prix_EUR_MWh": ["sum"]}}

- ``use`` : les séries retenues ; ``null`` ou vide = **toutes** ;
- ``methods`` : pour chaque série, la ou les méthodes d'agrégation appliquées
  lors d'un changement de pas (``freq``).

Une série absente de ``use`` n'est pas publiée. Un nom mal orthographié ne
produit pas de signal — vérifiez les noms dans le rapport de la table avant de
câbler.

Ce que le nœud publie
---------------------

Quatre signaux décrivent l'avancement :

.. list-table::
   :header-rows: 1
   :widths: 30 44 26

   * - Signal
     - Libellé
     - Unité
   * - ``t_s``
     - Instant
     - s
   * - ``dt_s``
     - Pas de temps
     - s
   * - ``index``
     - Indice du pas
     - —
   * - ``n_steps``
     - Nombre de pas
     - —

S'y ajoutent les **colonnes du fichier**, publiées sous leur nom qualifié : ce
sont elles que l'on relie à une source, à une consigne ou à une charge.

Trois résultats sont aussi affichés sur le nœud : *Pas de temps*, *Instant
courant* et *Indice courant*.

.. note::

   **Le nœud ne calcule pas une année d'un coup.** Il avance d'un pas à chaque
   évaluation de la scène : ``t_s`` suit l'indice, et les valeurs publiées sont
   celles du pas courant. C'est ce qui le rend utilisable comme pilote dans une
   chaîne — mais cela signifie aussi qu'une valeur n'a de sens que dans une
   scène **qui avance** : ouverte seule, elle reste figée sur son premier pas.

