Séries chronologiques — ``TimeSeriesTable``
============================================

.. figure:: ../images/schema_timeseries_table.svg
   :alt: TimeSeriesTable — du fichier ou DataFrame brut aux séries qualifiées :
         détection de la colonne de temps, comptage des trous, méthode de
         remplissage par colonne, et refus d'une méthode inconnue
   :width: 100%
   :align: center

   Le trajet d'une année de données. Le fichier entre à gauche ; la table
   qualifie chaque colonne (trous, méthode déduite du **nom**) ; ``fill``
   propose cinq traitements. En bas, le rappel qui évite l'erreur courante :
   ``mean`` n'est pas une méthode de trou.

Une année de données horaires arrive rarement propre : une heure manquante, un
pas irrégulier, une colonne nommée ``prix (€/MWh)`` qu'aucun code ne peut lire
comme identifiant. ``ThermodynamicCycles.Signals.TimeSeries.TimeSeriesTable``
sert de **sas d'entrée** : elle qualifie chaque colonne, signale les trous, et
propose un traitement par défaut — sans jamais le décider en silence.

Ce qu'elle ne fait pas : aucun calcul énergétique. Elle prépare les données que
la suite consommera.

Charger un fichier ou un tableau
--------------------------------

Deux constructeurs, selon la provenance :

.. code-block:: python

   from ThermodynamicCycles.Signals.TimeSeries import TimeSeriesTable

   # depuis un fichier CSV / Excel
   t = TimeSeriesTable.from_file("releve.csv")

   # depuis un DataFrame déjà en mémoire
   t = TimeSeriesTable.from_dataframe(df)

La colonne de temps
-------------------

Le temps doit être une **colonne**, pas l'index du DataFrame. Si aucune colonne
ne se reconnaît, la construction échoue :

.. code-block:: text

   TimeSeriesError: Colonne de temps introuvable. Précisez-la
   (time_column=...). Colonnes : ['charge_kW', 'prix_EUR_MWh']

La détection suit trois essais, dans cet ordre : une colonne au **nom
évocateur** (``date``, ``heure``, ``horodatage``, ``timestamp``…), puis toute
colonne convertible en **datetime**, puis une colonne **numérique croissante**
(si elle est nommée de façon évocatrice, ou si c'est la première).
:meth:`time_column` permet de forcer le choix.


Ce que la table déduit de chaque colonne
----------------------------------------

``describe()`` rend un tableau qui dit, colonne par colonne : le nombre de
valeurs valides, les trous, les bornes, et surtout la **méthode de remplissage
par défaut** — avec la raison, en clair.

.. code-block:: python

   import pandas as pd
   from ThermodynamicCycles.Signals.TimeSeries import TimeSeriesTable

   df = pd.DataFrame({
       "horodatage": pd.date_range("2026-01-01", periods=6, freq="h"),
       "charge_kW": [100.0, 120.0, None, 150.0, 140.0, 130.0],
       "prix_EUR_MWh": [50.0, 55.0, 60.0, 58.0, 52.0, 49.0]})

   t = TimeSeriesTable.from_dataframe(df)
   print(t.describe().to_string())

Sortie réelle :

.. code-block:: text

             serie           cle  valides  manquants    min    max  moyenne methode_defaut
   0     charge_kW     charge_kW        5          1  100.0  150.0    128.0           mean
   1  prix_EUR_MWh  prix_EUR_MWh        6          0   49.0   60.0     54.0            sum

Lisez la dernière colonne : c'est le point délicat. ``charge_kW`` est une
**grandeur instantanée**, elle se moyenne. ``prix_EUR_MWh`` contient « mwh » dans
son nom, donc la table la traite comme une **grandeur cumulée sur le pas** et la
somme. La colonne ``raison`` explicite ce raisonnement :

.. code-block:: text

   grandeur instantanée : moyenne
   grandeur cumulée sur le pas (« mwh » dans le nom) : somme

**Conséquence pratique** : un nom de colonne mal choisi change la méthode
retenue. ``prix_EUR`` et ``prix_EUR_MWh`` ne se comportent pas pareil. Si le
défaut ne convient pas, ``resample(..., methods=...)`` le force colonne par
colonne.

Les trous
---------

``fill(how)`` remplace les valeurs manquantes. Cinq traitements existent —
``none``, ``ffill``, ``bfill``, ``interpolate``, ``zero`` — et **aucun autre** :

.. code-block:: python

   print(list(t.fill("interpolate").data["charge_kW"]))
   print(list(t.fill("zero").data["charge_kW"]))

Sortie réelle :

.. code-block:: text

   [100.0, 120.0, 135.0, 150.0, 140.0, 130.0]
   [100.0, 120.0, 0.0, 150.0, 140.0, 130.0]

Sur une heure manquante entre 120 et 150, l'interpolation place **135** — le
milieu. Une méthode inconnue est refusée, avec la liste des choix possibles :

.. code-block:: text

   TimeSeriesError: Traitement des trous inconnu « mean » :
   ('none', 'ffill', 'bfill', 'interpolate', 'zero')

.. warning::

   ``mean`` n'existe **pas** dans ``fill`` : le mot « moyenne » dans
   ``describe()`` désigne la méthode de **rééchantillonnage** d'une grandeur
   instantanée, pas un traitement de trou. Les deux listes sont distinctes, et
   c'est voulu : combler un trou par la moyenne de l'année déforme une pointe de
   charge, alors qu'un ``interpolate`` la respecte.

Le reste de l'API
-----------------

.. list-table::
   :header-rows: 1
   :widths: 36 64

   * - Membre
     - Rôle
   * - ``names``
     - noms des séries (propriété)
   * - ``step_seconds``
     - pas de temps en secondes (sur pas irrégulier : le pas **médian**)
   * - ``describe()``
     - tableau de qualification des colonnes
   * - ``fill(how, limit)``
     - traitement des trous
   * - ``resample(freq, methods)``
     - changement de pas, méthode imposable par colonne
   * - ``duration_curve(frame)``
     - courbe de durée (classée, décroissante)
   * - ``step_durations_s(frame)``
     - durée réelle de chaque pas, pour les pas irréguliers
   * - ``export(frame, path)``
     - écriture CSV (séparateur ``;``, décimale ``,``)
   * - ``plot`` / ``plot_frame``
     - tracés (facultatifs, hors du chemin de calcul)

.. note::

   ``TimeSeriesTable`` est une classe **headless** : importer le module ne
   charge ni matplotlib ni interface graphique. Les méthodes de tracé ne
   s'activent qu'à l'appel.

   Dans ``PyqtSimulator``, le nœud **980 « Séries chronologiques »**
   (``nodes/time_series.py``) s'appuie sur cette table et publie ses colonnes
   comme signaux.

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Séries chronologiques du noyau** : régularisation du pas, conservation de l'énergie sur le pas et comparaison à la solution discrète.

   Source : **Modèle de calcul temporel de la bibliothèque** (cf. docstring) ; **Moran & Shapiro** pour les bilans.
