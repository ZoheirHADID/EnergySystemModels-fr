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

   # extrait : signature des deux constructeurs
   from ThermodynamicCycles.Signals.TimeSeries import TimeSeriesTable

   # TimeSeriesTable.from_file("releve.csv")   # CSV / Excel
   # TimeSeriesTable.from_dataframe(df)        # DataFrame en mémoire

L'appel attend un chemin existant ; sinon le refus est nommé
(``TimeSeriesError: Fichier introuvable : releve.csv``).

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

             serie           cle  valides  manquants    min    max  moyenne methode_defaut                                                     raison
   0     charge_kW     charge_kW        5          1  100.0  150.0    128.0           mean                             grandeur instantanée : moyenne
   1  prix_EUR_MWh  prix_EUR_MWh        6          0   49.0   60.0     54.0            sum  grandeur cumulée sur le pas (« mwh » dans le nom) : somme

Lisez la dernière colonne : c'est le point délicat. ``charge_kW`` est une
**grandeur instantanée**, elle se moyenne. ``prix_EUR_MWh`` contient « mwh » dans
son nom, donc la table la traite comme une **grandeur cumulée sur le pas** et la
somme. La colonne ``raison`` explicite ce raisonnement en clair, ligne à ligne —
c'est la dernière colonne de ``describe()``.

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

Paramètres à personnaliser
--------------------------

Les trois choix qui changent réellement le résultat, et ce qu'ils coûtent.

.. list-table:: Les trois réglages qui comptent
   :header-rows: 1
   :widths: 22 20 58

   * - Réglage
     - Valeur par défaut
     - Ce qu'il change, et à quoi le reconnaître
   * - Nom des colonnes
     - libre
     - Il **décide de la méthode de rééchantillonnage** : « mwh », « kwh »,
       « wh » dans le nom → grandeur cumulée, donc **somme** ; tout le reste →
       grandeur instantanée, donc **moyenne**. Renommer ``prix_EUR`` en
       ``prix_EUR_MWh`` change le résultat du rééchantillonnage sans prévenir.
   * - ``fill(how)``
     - ``none``
     - Cinq traitements seulement. Sur un trou isolé, ``interpolate`` place le
       milieu ; ``ffill`` et ``bfill`` recopient un voisin ; ``zero`` crée une
       chute artificielle. Aucun n'est neutre sur une pointe de charge.
   * - ``time_column``
     - détectée
     - Forçage utile quand deux colonnes ressemblent à un temps. Sans forçage,
       l'ordre des essais est : nom évocateur, puis datetime convertible, puis
       numérique croissante.

Variante : pas irrégulier, trou et cumul
----------------------------------------

Trois situations que le cas horaire régulier ne montre pas — exécutées :

.. code-block:: python

   # variante : pas irrégulier, trou comblé, grandeur cumulée
   import pandas as pd
   from ThermodynamicCycles.Signals.TimeSeries import TimeSeriesTable

   serie = pd.DataFrame({
       "horodatage": pd.to_datetime(["2026-01-01 00:00", "2026-01-01 00:30",
                                     "2026-01-01 02:00", "2026-01-01 03:00"]),
       "charge_kW": [100.0, 110.0, None, 150.0],
       "energie_kWh": [50.0, 55.0, 60.0, 75.0]})

   v = TimeSeriesTable.from_dataframe(serie)
   print("pas median (s) :", v.step_seconds)
   print("durees (s)     :", [float(x) for x in TimeSeriesTable.step_durations_s(v.data)])
   print("methode charge :", v.describe().set_index("serie").loc["charge_kW", "methode_defaut"])
   print("methode energie:", v.describe().set_index("serie").loc["energie_kWh", "methode_defaut"])
   print("trou comble    :", list(v.fill("interpolate").data["charge_kW"]))

Sortie réelle :

.. code-block:: text

   pas median (s) : 3600.0
   durees (s)     : [1800.0, 5400.0, 3600.0, 3600.0]
   methode charge : mean
   methode energie: sum
   trou comble    : [100.0, 110.0, 134.0, 150.0]

**Ce que la variante apprend.** Le pas « médian » vaut **3 600 s** alors que la
série contient un pas de **1 800 s** et un de **5 400 s** : lire ``step_seconds``
comme « le pas » est l'erreur classique, et c'est pour cela que
``step_durations_s()`` existe — il rend les quatre durées réelles, la dernière
valant le pas médian par convention. Le nom ``energie_kWh`` suffit à faire basculer
la colonne en **somme**, quand ``charge_kW`` reste en **moyenne** : deux colonnes
du même tableau, deux conventions, décidées par le seul nom. Enfin le trou est
comblé à **134** et non 130 : l'interpolation tient compte de l'**instant** (2 h)
et non du nombre de lignes, ce qui est juste — mais qui surprend quand on lit le
tableau ligne à ligne.

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Séries chronologiques du noyau** : régularisation du pas, conservation de l'énergie sur le pas et comparaison à la solution discrète.

   Source : **Modèle de calcul temporel de la bibliothèque** (cf. docstring) ; **Moran & Shapiro** pour les bilans.