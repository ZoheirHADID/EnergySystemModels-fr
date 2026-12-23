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
     - Feuille, pour un classeur Excel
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

