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

**Ce que ces trois scènes apprennent, et qu'aucune page ne disait.**

**1. Le fichier ne fournit qu'une colonne, et c'est ``index`` qui compte.** Les
trois séries publient ``n`` (48 ou 72), ``t = 0`` et ``index = 0`` : à l'instant
initial, la valeur lue est la première ligne du CSV. C'est ce couple
``index``/``t`` que la simulation temporelle fait avancer, pas ``n``.

**2. La chaudière gaz est la seule à publier un rendement sur les deux bases.**
83,16 % sur PCI et 74,43 % sur PCS : le rapport **74,43 / 83,16 = 0,895** est
celui des deux pouvoirs calorifiques (9,8600 / 10,9362 = 0,9016), aux arrondis
près. Une chaudière qui annonce « 83 % » sans dire sur quelle base surestime sa
consommation de gaz de **11,5 %** si l'acheteur lit le chiffre comme un rendement
sur PCS.

**3. La scène PV ne converge pas, et c'est le cas le plus instructif.** À 0 h le
soleil ne produit rien (``s_out = 0,000 kW``), les charges demandent 1,500 kW, et
la batterie est déjà à son plancher (``soc = 0,1000``, ``soc_min = 0,100``) :
elle est **saturée sur la plage de SOC** et ne peut pas fournir les 1,5 kW. Le
nœud électrique affiche donc un **déficit de 1,500 kW** — et le solveur, qui
cherche un point fixe, ne peut pas en trouver un puisque le système est
physiquement infaisable à cet instant.

**À retenir** : une série chronologique qui commence par un pas impossible fait
échouer tout le calcul. Sur une étude d'autoconsommation réelle, il faut soit
démarrer avec un SOC suffisant, soit accepter un déficit et le traiter comme un
soutirage réseau — ce que la scène ne fait pas, puisqu'il n'y a pas de réseau.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   Les deux scènes qui convergent **rejouent** ce que la validation ci-dessus
   couvre déjà. La troisième est livrée **telle quelle, non convergente** : c'est
   un exemple pédagogique de déficit, pas un cas validé. Aucune des trois ne
   valide la régularisation du pas ni la conservation de l'énergie sur le pas —
   cela reste le rôle du test.

   Source : **Modèle de calcul temporel de la bibliothèque** (cf. docstring) ; **Moran & Shapiro** pour les bilans.