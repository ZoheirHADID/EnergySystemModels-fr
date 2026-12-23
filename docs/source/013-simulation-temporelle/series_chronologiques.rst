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

             serie           cle  valides  manquants    min    max  moyenne methode_defaut                                                  raison
   0     charge_kW     charge_kW        5          1  100.0  150.0    128.0           mean                          grandeur instantanée : moyenne
   1  prix_EUR_MWh  prix_EUR_MWh        6          0   49.0   60.0     54.0           mean  grandeur rapportée à une autre (« eur_mwh ») : moyenne

La méthode par défaut est déduite du **nom** de la colonne : une énergie ou un volume s'additionne, un
prix (€/MWh), une puissance, un débit ou un ratio se moyenne, un index de compteur garde sa dernière
valeur. Relisez la colonne ``raison`` : un nom peut tromper la règle.

Pour un script, lisez les mêmes informations sans passer par le tableau : ``t.series``
est une liste de ``SeriesInfo`` (``name``, ``key``, ``n_valid``, ``n_missing``,
``minimum``, ``maximum``, ``mean``, ``default_method``, ``reason``).

.. code-block:: python

   import pandas as pd
   from ThermodynamicCycles.Signals.TimeSeries import TimeSeriesTable

   df = pd.DataFrame({
       "horodatage": pd.date_range("2026-01-01", periods=6, freq="h"),
       "charge_kW": [100.0, 120.0, None, 150.0, 140.0, 130.0],
       "prix_EUR_MWh": [50.0, 55.0, 60.0, 58.0, 52.0, 49.0]})

   t = TimeSeriesTable.from_dataframe(df)
   for s in t.series:                       # des SeriesInfo
       print(type(s).__name__, s.key, s.n_missing, s.default_method)

Sortie réelle :

.. code-block:: text

   SeriesInfo charge_kW 1 mean
   SeriesInfo prix_EUR_MWh 0 mean

Changer de pas : ``resample``
-----------------------------

Vérifiez la méthode de chaque colonne, et choisissez-la dès que vous voulez autre chose qu'une moyenne :

.. code-block:: python

   heures = pd.date_range("2026-01-01", periods=48, freq="h")
   site = TimeSeriesTable.from_dataframe(pd.DataFrame({
       "horodatage": heures, "charge_kW": 100.0, "debit_m3h": 10.0, "prix_EUR_MWh": 50.0}))

   print(site.resample("1D").to_string())              # méthodes par défaut
   print(site.resample("1D", methods={                 # méthodes choisies
       "charge_kW": ["integral_h", "max"],             # kWh du jour et pointe
       "debit_m3h": "integral_h",                      # m³ du jour
       "prix_EUR_MWh": "mean"}).to_string())

Sortie réelle :

.. code-block:: text

               charge_kW  debit_m3h  prix_EUR_MWh
   horodatage
   2026-01-01      100.0       10.0          50.0
   2026-01-02      100.0       10.0          50.0
               charge_kW|integral_h  charge_kW|max  debit_m3h  prix_EUR_MWh
   horodatage
   2026-01-01                2400.0          100.0      240.0          50.0
   2026-01-02                2400.0          100.0      240.0          50.0

Le premier tableau donne les moyennes : 100 kW, 10 m³/h et 50 €/MWh. Le second donne les cumuls utiles à
un bilan : 2 400 kWh et 240 m³ par jour, avec la pointe de 100 kW.

.. list-table::
   :header-rows: 1
   :widths: 34 26 40

   * - Vous avez
     - Vous voulez
     - Méthode
   * - une puissance (kW), un débit (m³/h)
     - l'énergie (kWh), le volume (m³)
     - ``"integral_h"``
   * - une puissance, une température
     - la moyenne
     - ``"time_mean"`` ; ``"mean"`` seulement si le pas est régulier
   * - une énergie par pas (kWh)
     - le total
     - ``"sum"``
   * - un prix (€/MWh), un ratio
     - la moyenne simple
     - ``"mean"``
   * - une marche (> 0)
     - les heures de fonctionnement
     - ``"hours_on"``

Le pas est libre : ``"15min"``, ``"1h"``, ``"1D"``, ou en français ``"45 min"``, ``"0,5 h"``, ``"10 jours"``,
``"2 semaines"``, ``"3 mois"``, ``"1 an"``. Un nombre seul est un nombre de secondes.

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

.. _series_player:

Rejouer pas à pas : ``player``
------------------------------

Une simulation temporelle lit les séries pas à pas. ``player(freq, methods)`` agrège d'abord
comme ``resample``, puis rend un ``TimeSeriesPlayer`` :

* ``values(i)`` : valeurs du pas ``i``, sous leur **clé sûre** (nom sans accent, espace ni
  parenthèse) ; c'est le nom du signal publié par le nœud 980 ;
* ``at_time(t_s, interpolation)`` : valeurs à l'instant ``t_s``, en secondes depuis le premier
  point, en palier (``"step"``, défaut) ou linéaire (``"linear"``) ;
* ``dt_s``, ``time_s`` : durée et instant de chaque pas ; ``to_dict()`` : toutes les séries.

Une charge relevée au quart d'heure, avec un trou :

.. code-block:: python

   import pandas as pd
   from ThermodynamicCycles.Signals.TimeSeries import TimeSeriesTable

   df = pd.DataFrame({
       "horodatage": pd.date_range("2026-01-01", periods=8, freq="15min"),
       "Charge (kW)": [100.0, 110.0, 120.0, 130.0, None, 150.0, 160.0, 170.0]})
   t = TimeSeriesTable.from_dataframe(df)

   j = t.player()                       # pas d'origine, 15 min
   print(j.n_steps, "pas ; clés :", list(j.keys.values()))
   print("pas 4 :", j.values(4), "; durée du pas :", j.dt_s[4], "s")
   for t_s in (1000.0, 2000.0):
       print(f"t = {t_s:.0f} s : palier {j.at_time(t_s)}, linéaire {j.at_time(t_s, 'linear')}")

   h = t.player(freq="1h")              # agrégé à l'heure
   print("à l'heure :", h.to_dict())

Sortie réelle :

.. code-block:: text

   8 pas ; clés : ['Charge_kW']
   pas 4 : {'Charge_kW': nan} ; durée du pas : 900.0 s
   t = 1000 s : palier {'Charge_kW': 110.0}, linéaire {'Charge_kW': 111.1111111111111}
   t = 2000 s : palier {'Charge_kW': 120.0}, linéaire {'Charge_kW': 122.22222222222221}
   à l'heure : {'Charge_kW': [115.0, 160.0]}

**Lecture.** Le trou reste ``nan`` : le lecteur ne le remplace jamais par zéro. À l'heure, la
deuxième valeur, 160 kW, est la moyenne des **trois** quarts d'heure présents : le trou
disparaît sans signe. Comblez-le avant d'agréger (``fill``, section *Les trous*) si l'heure
doit compter quatre valeurs.

**Cas limites.** Une interpolation inconnue est refusée. Avant le premier point et après le
dernier, le lecteur rend la valeur du bord :

.. code-block:: python

   try:
       j.at_time(600.0, "spline")
   except ValueError as err:
       print(type(err).__name__, ":", err)
   print("avant le début :", j.at_time(-60.0), "; après la fin :", j.at_time(1e6))

Sortie réelle :

.. code-block:: text

   TimeSeriesError : Interpolation « spline » inconnue : « step » ou « linear ».
   avant le début : {'Charge_kW': 100.0} ; après la fin : {'Charge_kW': 170.0}

Pour une simulation plus longue que le fichier, vérifiez donc ``time_s[-1]`` : au-delà, la
dernière valeur est répétée.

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
   * - ``player(freq, methods)``
     - lecteur pas à pas (``values``, ``at_time``), voir :ref:`series_player`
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

Les choix qui changent réellement le résultat, et ce qu'ils coûtent.

.. list-table:: Les réglages qui comptent
   :header-rows: 1
   :widths: 22 20 58

   * - Réglage
     - Valeur par défaut
     - Ce qu'il change, et à quoi le reconnaître
   * - Nom des colonnes
     - libre
     - Il **décide de la méthode par défaut** : somme pour une énergie, un volume ou une pluie
       (``energie_kWh``, ``volume_m3``), dernière valeur pour un index, moyenne sinon.
       ``regle_methodes="historique"`` rend l'ancienne règle, qui additionnait aussi les prix et les débits.
   * - ``doublons``
     - ``"garder"``
     - Lignes au même horodatage. ``"garder"`` retient la première et avertit ; ``"cumuler"``
       additionne ou moyenne selon la série ; ``"refuser"`` arrête la lecture ; ``"changement_heure"`` lit une
       heure locale et rend un jour de 25 h.
   * - ``fuseau``
     - ``"Europe/Paris"``
     - Fuseau de ``"changement_heure"`` et des dates texte à décalages mélangés.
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

Pièges et contrôle
------------------

Le bloc compare l'agrégation à des calculs faits à la main, puis montre deux pièges.

.. code-block:: python

   import warnings
   from ThermodynamicCycles.Signals.TimeSeries import TimeSeriesWarning

   # pas irrégulier : 600 kW pendant 10 min, 0 jusqu'à 2 h, 120 kW pendant 1 h 30, puis 60 kW
   mesure = TimeSeriesTable.from_dataframe(pd.DataFrame({
       "horodatage": pd.to_datetime(["2026-01-01 00:00", "2026-01-01 00:10",
                                     "2026-01-01 02:00", "2026-01-01 03:30"]),
       "P_kW": [600.0, 0.0, 120.0, 60.0]}))
   a_la_main = 600 * 10 / 60 + 0 + 120 * 1.5 + 60 * 0.5           # kWh, de 0 h à 4 h
   r = mesure.resample("4h", methods={"P_kW": ["integral_h", "time_mean", "mean", "hours_on"]}).iloc[0]
   print(f"énergie : à la main {a_la_main:.1f} kWh, modèle {r['P_kW|integral_h']:.1f} kWh")
   print(f"puissance moyenne : à la main {a_la_main / 4:.1f} kW, time_mean {r['P_kW|time_mean']:.1f}, "
         f"mean {r['P_kW|mean']:.1f}")
   print(f"marche : à la main {10 / 60 + 2:.3f} h, modèle {r['P_kW|hours_on']:.3f} h")
   par_heure = mesure.resample("1h", methods={"P_kW": "integral_h"})["P_kW"]
   print("par heure :", [float(x) for x in par_heure], "-> total", float(par_heure.sum()))

   # année horaire : total des 12 mois contre somme directe
   annee = pd.date_range("2026-01-01", periods=8760, freq="h")
   P = [100.0 + (k * 37 % 101) for k in range(8760)]
   mois = TimeSeriesTable.from_dataframe(pd.DataFrame({"horodatage": annee, "P_kW": P})).resample(
       "mois", methods={"P_kW": "integral_h"})
   print(f"année : somme directe {sum(P):.0f} kWh, {len(mois)} mois {mois['P_kW'].sum():.0f} kWh")

   # passage à l'heure d'hiver : 25 heures d'1 kWh le 25 octobre 2026
   jour = pd.date_range("2026-10-25", periods=25, freq="h", tz="Europe/Paris")
   locale = jour.tz_localize(None)
   for nom, temps, doublons in (("heure locale, garder", locale, "garder"), ("heure locale, cumuler", locale, "cumuler"),
                                ("heure locale, changement_heure", locale, "changement_heure"),
                                ("avec fuseau", jour, "garder"),
                                ("texte +02:00 et +01:00", [str(x) for x in jour], "garder")):
       with warnings.catch_warnings(record=True) as avertis:
           warnings.simplefilter("always", TimeSeriesWarning)
           t25 = TimeSeriesTable.from_dataframe(pd.DataFrame({"horodatage": temps, "energie_kWh": 1.0}),
                                                doublons=doublons)
       print(f"heure d'hiver, {nom} : {t25.resample('1D')['energie_kWh'].sum():.0f} kWh pour 25"
             + (", averti" if avertis else ""))
   print("notes :", t25.notes[0])

   # doublon refusé
   double = pd.DataFrame({"horodatage": pd.to_datetime(["2026-01-01 00:00", "2026-01-01 01:00", "2026-01-01 01:00"]),
                          "energie_kWh": 1.0})
   for doublons in ("refuser", "changement_heure"):
       try:
           TimeSeriesTable.from_dataframe(double, doublons=doublons)
       except ValueError as e:
           print("refusé :", e)

   # deux heures manquantes sur 24
   trou = pd.DataFrame({"horodatage": heures[:24], "energie_kWh": [1.0] * 5 + [None] * 2 + [1.0] * 17})
   t24 = TimeSeriesTable.from_dataframe(trou)
   print("trou de 2 h :", float(t24.resample("1D")["energie_kWh"].iloc[0]), "kWh ; interpolé :",
         float(t24.resample("1D", fill="interpolate")["energie_kWh"].iloc[0]), "kWh")

Sortie réelle :

.. code-block:: text

   énergie : à la main 310.0 kWh, modèle 310.0 kWh
   puissance moyenne : à la main 77.5 kW, time_mean 77.5, mean 195.0
   marche : à la main 2.167 h, modèle 2.167 h
   par heure : [100.0, 0.0, 120.0, 90.0] -> total 310.0
   année : somme directe 1313984 kWh, 12 mois 1313984 kWh
   heure d'hiver, heure locale, garder : 24 kWh pour 25, averti
   heure d'hiver, heure locale, cumuler : 25 kWh pour 25, averti
   heure d'hiver, heure locale, changement_heure : 25 kWh pour 25
   heure d'hiver, avec fuseau : 25 kWh pour 25
   heure d'hiver, texte +02:00 et +01:00 : 25 kWh pour 25, averti
   notes : Colonne de temps « horodatage » : décalages horaires différents, instants convertis en heure de Europe/Paris.
   refusé : Colonne de temps « horodatage » : 1 ligne(s) au même horodatage qu'une autre (1re : 2026-01-01 01:00:00).
   refusé : Doublon hors changement d'heure (Europe/Paris) : 2026-01-01 01:00:00 apparaît 2 fois.
   trou de 2 h : 22.0 kWh ; interpolé : 24.0 kWh

* **Pas irrégulier** : ``mean`` fait la moyenne des lignes, pas du temps. Elle donne ici
  195 kW au lieu de 77,5. Prenez ``time_mean`` ou ``integral_h``.
* **Passage à l'heure d'hiver** : en heure locale, 2 h apparaît deux fois. Lisez le fichier avec
  ``doublons="changement_heure"`` : le jour compte bien 25 heures. Par défaut, la seconde ligne est écartée
  avec un avertissement (``TimeSeriesWarning``, repris dans ``notes``), et une heure de consommation avec elle.
* **Dates à décalages mélangés** (``+02:00`` et ``+01:00``) : elles sont converties en heure de Paris, instants
  conservés, et ``notes`` le dit. Un mélange de dates avec et sans décalage est refusé.
* **Trous** : la somme ignore les valeurs manquantes sans avertir. Regardez la colonne
  ``manquants`` de ``describe()``, puis choisissez ``fill``.

.. admonition:: Validation : agrégation comparée au calcul à la main
   :class: validation

   **Source** : aucun cas publié ; ce sont des additions, refaites à la main.
   **Montage** : section ci-dessus (code exécuté). Chaque valeur est tenue jusqu'au point
   suivant.

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Grandeur
        - Attendu
        - Modèle
        - Écart
      * - Énergie, pas irrégulier (``integral_h``)
        - 310,0 kWh
        - 310,0 kWh
        - 0
      * - Puissance moyenne (``time_mean``)
        - 77,5 kW
        - 77,5 kW
        - 0
      * - Puissance moyenne (``mean``, méthode par défaut)
        - 77,5 kW
        - 195,0 kW
        - +152 %
      * - Année horaire, total des 12 mois
        - 1 313 984 kWh
        - 1 313 984 kWh
        - 0
      * - Jour de 25 h, ``doublons="changement_heure"``
        - 25 kWh
        - 25 kWh
        - 0
      * - Jour de 25 h, ``doublons="garder"`` (défaut)
        - 25 kWh
        - 24 kWh, avec avertissement
        - −1 kWh

   **Conclusion.** Les méthodes pondérées par la durée conservent l'énergie. La moyenne par défaut
   ne convient pas à un pas irrégulier. Les scènes ci-dessous ne sont comparées à aucune référence.


Les trois scènes livrées : une série pilote un composant
---------------------------------------------------------

Les trois scènes du menu **Fichier > Exemples > 4 - Composants et utilités >
Series chronologiques - …** répondent à la même question : *comment faire piloter
un composant par un fichier CSV ?* Elles diffèrent par ce qui est piloté.

**Paramètres et valeurs des trois scènes livrées** (relevé du 07/12/2026,
exécution hors IHM) :

.. code-block:: text

   --- Chaudiere gaz pilotee par une serie ---
   Etat : converged, point fixe constate
   Serie (980)    n = 48 pas, origine = start, freq 1 h
   Chaudiere (510)  eta_lhv 83,16 %   eta_hhv 74,43 %
                    q_demand 100,00 kW   q_useful_hhv 100,15 kW
                    q_input_lhv 120,25 kW  ng_used 12,196
                    LHV 9,8600  HHV 10,9362 kWh/Nm3
                    fumees 150,46 kg/h (124,52 a sec)  air/combustible 11,312
   Sortie (30)      4 295,880 kg/h a 80,0 degC sous 3,000 bar

   --- Ballon pilote par fichier ---
   Etat : converged, point fixe constate
   Serie (980)    n = 72 pas, freq 1 h
   Ballon (490)   t 60,00 degC   qstr -8,550 kW   pertes non calculees
   Sortie (30)    180,000 kg/h a 60,0 degC sous 2,000 bar
   Capteurs (670) 60,019 degC et 20,000 degC

   --- Autoconsommation PV avec batterie ---
   Etat : NON CONVERGE (pas de point fixe apres 6 passes)
   Serie (980)    n = 48 pas
   PV (989)       22 modules (11 series x 2 paralleles), U 440,00 V
                  s_out 0,000 kW   i 0,00 A   limite = oui
   Onduleur (990) s_entree 0,000 kW   pertes 0,000 kW
   Charges (993)  s 1,500 kW
   Noeud (992)    reste -1,500 kW   sens deficit
   Batterie (991) SOC 0,1000   energie 1,000 kWh
                  sature = plage de SOC   consigne -1,500

**À retenir :**

* **Simuler** ne calcule que la première ligne du fichier (``index = 0``). Pour parcourir les
  48 ou 72 pas, lancez la simulation dans le temps.
* **Rendement de la chaudière** : 83,16 % sur PCI, 74,43 % sur PCS. Si vous appliquez 83 % à une
  consommation de gaz en PCS, vous la sous-estimez d'environ 10 %.
* **La scène PV affiche « non convergé »**. À 0 h, le soleil ne produit rien, les charges
  demandent 1,5 kW et la batterie atteint son minimum (10 %). N'utilisez pas ses valeurs telles
  quelles ; la cause de la non-convergence n'a pas été recherchée ici.
