Appoint électrique d'une chaufferie gaz : spot, réserves RTE, puissance souscrite
==================================================================================

.. note::

   **France uniquement.** Ce calcul repose sur le TURPE (grilles de la CRE), les
   plages temporelles TURPE, l'accise française sur l'électricité, le prix spot de
   la zone France et les réserves de **RTE**. Il ne s'applique pas tel quel à un
   autre pays : la classe refuse tout ``country`` autre que « France ».

Une chaudière électrique (ou une PAC) installée **à côté** d'une chaudière gaz
prend la chaleur aux heures où l'électricité coûte moins que le gaz ; le gaz
reprend le reste du temps. ``Facture.HybridHeatDispatch`` répond à trois
questions sur une année de données :

1. **à quelles heures** l'électricité gagne-t-elle (prix spot d'équilibre) ;
2. **combien** cela rapporte-t-il, réserves de RTE comprises ;
3. **sur quelles plages** souscrire la puissance supplémentaire : la part
   puissance du TURPE se paie même quand l'appoint ne tourne pas.

.. figure:: ../images/schema_appoint_spot.svg
   :alt: Appoint électrique — coût marginal du gaz et de l'électricité
         comparés heure par heure, puis les trois questions auxquelles la
         classe répond
   :width: 100%
   :align: center

   L'arbitrage se fait **heure par heure**, sur des coûts **marginaux**
   seulement : côté gaz, molécule + ATRD variable + accise, divisés par le
   rendement PCS de la chaudière ; côté électricité, spot France + TURPE
   variable + accise. On prend le moins cher des deux.

   La troisième question est la seule qui piège : la part **fixe** de puissance
   se paie même quand l'appoint ne tourne pas, donc surdimensionner coûte toute
   l'année.


Seuls les coûts **marginaux** comptent : pour le gaz, la molécule, l'ATRD
variable et l'accise, divisés par le rendement PCS de la chaudière ; pour
l'électricité, le spot, la part variable TURPE de la plage et l'accise, divisés
par le rendement de l'appoint. Abonnement, ATRT et CTA sont payés de toute façon.

Exemple : 1 MW d'appoint sur une chaufferie de 2 MW
---------------------------------------------------

.. code-block:: python

   import numpy as np
   import pandas as pd
   from Facture.HybridHeatDispatch import Object

   def plages_hta(t, creuses_hiver, creuses_ete, pointe=(9, 10, 18, 19)):
       """Plage TURPE HTA à pointe fixe de chaque heure (CRE 2025-78, p. 151-152)."""
       dimanche = t.dayofweek == 6                          # entièrement en heures creuses
       hiver = t.month.isin([11, 12, 1, 2, 3])              # saison haute par défaut
       creuse = dimanche | np.where(hiver, t.hour.isin(creuses_hiver), t.hour.isin(creuses_ete))
       en_pointe = t.month.isin([12, 1, 2]) & t.hour.isin(pointe) & ~dimanche   # samedi compris
       return pd.Series(np.select([en_pointe, hiver & creuse, hiver, creuse],
                                  ["P", "HCH", "HPH", "HCE"], "HPE"), index=t)

   # Une année horaire SYNTHÉTIQUE (à remplacer par vos courbes) :
   t = pd.date_range("2026-01-01", "2026-12-31 23:00", freq="h")
   hiver = np.cos(2 * np.pi * (t.dayofyear - 15) / 365)
   poste = (t.dayofweek < 5) & (t.hour >= 6) & (t.hour < 22)
   charge = pd.Series((1600 + 700 * hiver) * np.where(poste, 1.0, 0.45), index=t)   # kW utiles
   soleil = np.clip(np.sin(np.pi * (t.hour - 7) / 12), 0, None) * (0.6 - 0.4 * hiver)
   spot = pd.Series(70 + 30 * hiver - 95 * soleil - np.where(t.dayofweek >= 5, 18, 0), index=t)

   D = Object()                                   # France uniquement (TURPE, accise, RTE)
   D.load_kW, D.spot_EUR_MWh = charge, spot
   nuit = [22, 23, 0, 1, 2, 3, 4, 5]              # heures creuses de VOTRE contrat
   D.periods = plages_hta(t, creuses_hiver=nuit, creuses_ete=nuit)
   D.P_max_kW, D.efficiency = 1000, 0.99          # chaudière électrique (constructeur)
   D.gas_marginal_EUR_MWh_PCS = 63.37             # molécule + ATRD variable + accise
   D.gas_efficiency_PCS = 0.8243                  # chaudière gaz (modèle EN 12952-15)
   D.excise_EUR_MWh = 26.58                       # accise, tarif normal 02-07/2026 (DGFiP)
   D.domaine_tension, D.version_utilisation = "HTA", "LU_pf"
   D.tariff_date = "2026-07-01"                   # grille TURPE en vigueur
   D.base_subscribed_kW = {"P": 250, "HPH": 250, "HCH": 250, "HPE": 250, "HCE": 250}
   D.calculate()

   print(f"MWh utile au gaz        : {D.gas_useful_EUR_MWh:.2f} €")
   print(f"Spot d'équilibre moyen  : {D.spot_breakeven_EUR_MWh:.2f} €/MWh")
   print(D.options[["MWh_switched", "savings_EUR", "subscribed_power_cost_EUR",
                    "net_gain_EUR_per_year"]].round(0).to_string())
   print(f"Retenue : {D.best_option} -> gain net {D.net_gain_EUR_per_year:.0f} €/an")

Sortie réelle :

.. code-block:: text

   MWh utile au gaz        : 76.88 €
   Spot d'équilibre moyen  : 36.97 €/MWh
                      MWh_switched  savings_EUR  subscribed_power_cost_EUR  net_gain_EUR_per_year
   option
   aucune                      0.0          0.0                        0.0                    0.0
   HCE                       511.0      13101.0                    11560.0                 1541.0
   HPE+HCE                  2264.0      89242.0                    14330.0                74912.0
   à partir de HCH          2293.0      89507.0                    20390.0                69117.0
   à partir de HPH          2305.0      89573.0                    32300.0                57273.0
   toutes les plages        2305.0      89573.0                    35330.0                54243.0
   Retenue : HPE+HCE -> gain net 74912 €/an

Lecture : l'électricité ne gagne que sous environ 37 €/MWh de spot, soit surtout
aux midis de printemps et d'été et le dimanche. Souscrire le mégawatt partout ne
bascule presque rien de plus (2 305 MWh contre 2 264) mais coûte 21 000 €/an de part
puissance en plus : la souscription d'**été** (HPE + HCE) l'emporte. La part puissance
de chaque option vient de ``Facture.TURPE`` (somme télescopique : on ne paie que la
dernière tranche).

Ces prix sont synthétiques. Avec les prix réels de 2025, le gain net tombe à
43 713 € (section « Sur une année réelle »).

Comment l'optimiseur décide
---------------------------

À chaque pas, **à chaleur livrée inchangée**, il compare deux situations (sans
stockage, le gain est linéaire en la puissance de l'appoint : l'optimum est à
l'une des deux bornes) :

* **appoint à fond** : marge énergie (coût gaz − coût électricité) + capacité
  aFRR **à la hausse** (RTE peut demander l'arrêt, le gaz reprend) ;
* **appoint arrêté** : capacité aFRR **à la baisse** (RTE peut demander le
  démarrage, le gaz recule).

Il refait le calcul pour chacune des six souscriptions (aucune, HCE, HPE + HCE,
à partir de HCH, à partir de HPH, partout) : l'appoint ne tourne et n'offre de
réserve que dans les plages souscrites, donc sans dépassement. L'option retenue
maximise économie + revenus de capacité − surcoût de part puissance.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 40 30

   * - Attribut
     - Rôle
     - Remarque
   * - ``load_kW``
     - besoin thermique **utile** servi aujourd'hui par le gaz
     - série, pas quelconque (horaire, quart-horaire, irrégulier)
   * - ``spot_EUR_MWh``
     - prix spot France
     - série alignée sur la charge
   * - ``periods``
     - plage TURPE de chaque pas
     - heures creuses et pointe **du contrat** ; ``plages_hta`` ci-dessus en HTA,
       ``classify_periods`` en HTB (voir les pièges)
   * - ``P_max_kW``, ``efficiency``, ``P_min_kW``
     - appoint (chaudière : rendement ; PAC : COP)
     - données constructeur
   * - ``gas_marginal_EUR_MWh_PCS``, ``gas_efficiency_PCS``
     - coût marginal du gaz, rendement PCS
     - ``Facture.ATR_Transport_Distribution`` et modèle EN 12952-15
   * - ``gas_bill``
     - facture de gaz dont le coût marginal est lu
     - lue seulement si ``gas_marginal_EUR_MWh_PCS`` vaut ``None``
   * - ``subscription_options``
     - souscriptions à comparer
     - liste de groupes de plages ; gardez ``()``, « ne rien souscrire »
   * - ``excise_EUR_MWh``
     - accise électricité
     - taux de la période : ``Facture.TURPE.ACCISE_TARIFS_NORMAUX``, tableau dans
       :doc:`contrat_electricite`
   * - ``domaine_tension``, ``version_utilisation``, ``tariff_date``
     - grille TURPE lue
     - ou ``turpe_variable`` donné directement
   * - ``base_subscribed_kW``
     - puissances souscrites actuelles
     - croissantes de P à HCE (exigence TURPE)
   * - ``afrr_up_EUR_MW_h``, ``afrr_down_EUR_MW_h``
     - prix de capacité aFRR de RTE
     - facultatif ; exige ``response_time_s`` et ``reserve_max_response_time_s``
   * - ``co2_price_EUR_t``, ``co2_gas_t_per_MWh_PCS``, ``co2_elec_t_per_MWh``
     - CO₂ payé (EU ETS) et facteurs d'émission
     - aucun facteur par défaut : CO₂ évité calculé seulement s'ils sont donnés
   * - ``connection_cost_EUR``
     - raccordement (PTF Enedis) + poste client
     - donne ``payback_years``

Variante : offrir aussi la réserve aFRR de RTE
----------------------------------------------

.. code-block:: python

   # variante : offrir aussi la réserve aFRR de RTE (prix de capacité, €/MW/h)
   D.afrr_up_EUR_MW_h = pd.Series(16 + 4 * hiver, index=t)
   D.afrr_down_EUR_MW_h = pd.Series(12 - 3 * hiver, index=t)
   D.response_time_s = 30                         # appoint : 0 -> P_max en 30 s
   D.reserve_max_response_time_s = 300            # exigence du produit (à vérifier)
   D.calculate()
   print(f"Retenue : {D.best_option} ; aFRR hausse {D.afrr_up_MW_mean:.2f} MW, "
         f"baisse {D.afrr_down_MW_mean:.2f} MW en moyenne")
   print(f"Énergie {D.savings_EUR:.0f} € + aFRR {D.afrr_revenue_EUR:.0f} € "
         f"- PS {D.subscribed_power_cost_EUR:.0f} € = {D.net_gain_EUR_per_year:.0f} €/an")

.. code-block:: text

   Retenue : à partir de HPH ; aFRR hausse 0.26 MW, baisse 0.56 MW en moyenne
   Énergie 89034 € + aFRR 84988 € - PS 32300 € = 141722 €/an

Avec une rémunération de capacité, souscrire l'hiver devient rentable : l'appoint
arrêté offre sa puissance **à la baisse**, même quand l'électricité est chère.
Ces prix de capacité sont synthétiques ; ceux de RTE baissent depuis 2024 avec
l'arrivée des batteries : chiffrer sur la dernière année d'enchères.

Sur une année réelle : les prix spot de 2025
--------------------------------------------

Le bloc télécharge les prix spot français de 2025 (Energy-Charts, licence CC BY 4.0 ;
il faut Internet), les ramène à l'heure et garde la chaufferie de l'exemple. Les prix
sont au quart d'heure depuis octobre 2025.

Il calcule aussi l'optimum d'une autre façon : un programme linéaire (``scipy``) choisit
librement la puissance de chaque heure **et** les cinq puissances souscrites, avec la
grille de la CRE recopiée à la main.

.. code-block:: python

   import json
   from urllib.request import urlopen
   from scipy.optimize import linprog
   from scipy.sparse import lil_matrix
   from Facture.HybridHeatDispatch import PERIODS

   url = "https://api.energy-charts.info/price?bzn=FR&start=2025-01-01&end=2025-12-31"
   brut = json.load(urlopen(url, timeout=60))
   heure = pd.to_datetime(brut["unix_seconds"], unit="s", utc=True).tz_convert("Europe/Paris")
   spot = pd.Series(brut["price"], index=heure).resample("h").mean()
   t = spot.index
   print(f"{len(spot)} h ; moyenne {spot.mean():.1f} EUR/MWh ; {(spot < 0).sum()} h négatives ; "
         f"{(spot > 100).sum()} h au-dessus de 100")

   hiver = np.cos(2 * np.pi * (t.dayofyear - 15) / 365)
   poste = (t.dayofweek < 5) & (t.hour >= 6) & (t.hour < 22)
   D.load_kW = pd.Series((1600 + 700 * hiver) * np.where(poste, 1.0, 0.45), index=t)
   D.spot_EUR_MWh = spot
   D.afrr_up_EUR_MW_h = D.afrr_down_EUR_MW_h = None         # énergie seule

   # Grille HTA longue utilisation au 1er août 2025 : CRE 2025-78, p. 151
   b = np.array([35.33, 32.30, 20.39, 14.33, 11.56])        # EUR/kW/an, de P à HCE
   c = np.array([26.5, 21.0, 14.7, 9.2, 6.8])               # EUR/MWh

   def optimum_lineaire(plages):
       rang = plages.map(PERIODS.index).to_numpy()
       marge = 63.37 / 0.8243 - (spot.to_numpy() + c[rang] + 26.58) / 0.99   # EUR/MWh utile
       h = np.flatnonzero(marge > 0)
       n = len(h)
       A = lil_matrix((n + 4, n + 5))
       for k, i in enumerate(h):                            # puissance de l'heure <= souscrite
           A[k, k], A[k, n + rang[i]] = 1, -1
       for j in range(4):                                   # souscriptions croissantes
           A[n + j, n + j], A[n + j, n + j + 1] = 1, -1
       cout = np.r_[-marge[h] * 0.99 / 1000, b - np.r_[b[1:], 0]]
       bornes = [(0, min(1000, q / 0.99)) for q in D.load_kW.to_numpy()[h]] + [(0, 1000)] * 5
       lp = linprog(cout, A_ub=A.tocsr(), b_ub=np.zeros(n + 4), bounds=bornes)
       return -lp.fun, lp.x[n:]

   apres_midi = [2, 3, 4, 5, 12, 13, 14, 15]                # heures creuses d'été déplacées
   for nom, ete in (("creuses la nuit", nuit), ("creuses 2h-6h et 12h-16h l'été", apres_midi)):
       D.periods = plages_hta(t, creuses_hiver=nuit, creuses_ete=ete)
       D.calculate()
       gain, souscrit = optimum_lineaire(D.periods)
       print(f"{nom} : {D.best_option}, {D.hours_running:.0f} h, {D.MWh_switched:.0f} MWh, "
             f"gain net {D.net_gain_EUR:.0f} EUR")
       print(f"   programme linéaire {gain:.0f} EUR, kW ajoutés {souscrit.round().astype(int).tolist()}")
       print("   HCE seules :", round(D.options.loc["HCE", "net_gain_EUR"]), "EUR")

Sortie réelle :

.. code-block:: text

   8760 h ; moyenne 61.1 EUR/MWh ; 513 h négatives ; 1797 h au-dessus de 100
   creuses la nuit : HPE+HCE, 2769 h, 2076 MWh, gain net 43713 EUR
      programme linéaire 43713 EUR, kW ajoutés [0, 0, 0, 1000, 1000]
      HCE seules : 7488 EUR
   creuses 2h-6h et 12h-16h l'été : HPE+HCE, 2767 h, 2079 MWh, gain net 44735 EUR
      programme linéaire 44735 EUR, kW ajoutés [0, 0, 0, 1000, 1000]
      HCE seules : 25087 EUR

* **Le choix du modèle est optimal** : le programme linéaire, libre de souscrire
  n'importe quelle puissance, retient aussi 1 000 kW en été et rien l'hiver, pour le
  même gain.
* **Les prix réels rapportent moins que l'exemple synthétique** : 43 713 € contre
  74 912 €. Ne concluez jamais sur une courbe de prix inventée.
* **Déplacer les heures creuses l'après-midi change peu le total** (+1 022 €), mais
  rend la souscription des seules heures creuses d'été bien plus intéressante :
  25 087 € contre 7 488 €.

C'est un calcul sur des prix connus après coup, avec l'accise et le TURPE de juillet
2026 : un ordre de grandeur, pas une prévision. Pour une année future, voir
:doc:`prix_spot_prevision`.

.. _appoint_prix_gaz:

Variante : à partir de quel prix du gaz est-ce rentable ?
---------------------------------------------------------

Donnez la facture de gaz au lieu d'un coût marginal : la classe y lit la molécule, la part variable du
réseau et l'accise.

.. code-block:: python

   # variante : à la suite du bloc précédent (prix de 2025, heures creuses d'été l'après-midi)
   import copy
   from Facture.EnergyBill import Object as Facture

   def facture_gaz(molecule_EUR_MWh):
       """Contrat T4 de la chaufferie ; seul le prix de la molécule change."""
       g = Facture()
       g.family, g.gas_access_tariff = "ATR_gaz", "T4"
       g.start, g.end = "2026-01-01", "2026-01-31"
       g.CAR_MWh, g.CJA_MWh_j = 11_000, 60               # consommation annuelle, débit journalier souscrit
       g.gas_kWh = 1_500_000
       g.gas_price_EUR_kWh = molecule_EUR_MWh / 1000
       g.calculate()
       return g

   essai = copy.copy(D)
   essai.gas_marginal_EUR_MWh_PCS = None                 # sinon la valeur saisie l'emporte sur la facture
   essai.connection_cost_EUR = 250_000                   # devis de raccordement (hypothèse)
   for molecule in (25, 35, 45):
       essai.gas_bill = g = facture_gaz(molecule)
       essai.calculate()
       temps = f"{essai.payback_years:.1f} ans" if essai.payback_years else "jamais"
       print(f"molécule {molecule} : gaz marginal {g.marginal_price_excl_vat_EUR_MWh:.1f} (moyen "
             f"{g.average_price_excl_vat:.1f}) EUR/MWh PCS ; {essai.best_option}, {essai.net_gain_EUR:.0f} EUR/an, "
             f"raccordement remboursé : {temps}")

Sortie réelle :

.. code-block:: text

   molécule 25 : gaz marginal 41.6 (moyen 46.1) EUR/MWh PCS ; HPE+HCE, 1778 EUR/an, raccordement remboursé : 140.6 ans
   molécule 35 : gaz marginal 51.6 (moyen 56.1) EUR/MWh PCS ; HPE+HCE, 18633 EUR/an, raccordement remboursé : 13.4 ans
   molécule 45 : gaz marginal 61.6 (moyen 66.1) EUR/MWh PCS ; HPE+HCE, 40376 EUR/an, raccordement remboursé : 6.2 ans

* **Le prix du gaz décide de tout.** Entre 25 et 45 EUR/MWh de molécule, le gain passe de 1 800 à
  40 400 EUR/an. Testez plusieurs prix avant de conclure.
* **Le coût moyen du gaz surestime le gain** : il dépasse ici le coût marginal de 4,5 EUR/MWh, car il
  contient l'abonnement et la capacité, payés de toute façon.
* **Le temps de retour ne porte que sur** ``connection_cost_EUR``. Ajoutez-y le prix de la chaudière
  électrique.

Trois erreurs à éviter :

.. code-block:: python

   g.gas_price_EUR_kWh = 0.025                           # prix changé sans recalculer la facture
   essai.calculate()
   print(f"facture non recalculée : {essai.net_gain_EUR:.0f} EUR/an")
   g.calculate()
   essai.calculate()
   print(f"facture recalculée     : {essai.net_gain_EUR:.0f} EUR/an")

   essai.subscription_options = [PERIODS]                # une seule option : souscrire partout
   essai.calculate()
   print(f"souscription imposée   : {essai.best_option}, {essai.net_gain_EUR:.0f} EUR/an")
   essai.subscription_options = [(), ("HPE",)]           # heures pleines d'été sans les heures creuses
   try:
       essai.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   facture non recalculée : 40376 EUR/an
   facture recalculée     : 1778 EUR/an
   souscription imposée   : P+HPH+HCH+HPE+HCE, -18942 EUR/an
   refusé : Puissances souscrites non croissantes (P ≤ HPH ≤ HCH ≤ HPE ≤ HCE exigé par le TURPE) : {'P': 250.0, 'HPH': 250.0, 'HCH': 250.0, 'HPE': 1250.0, 'HCE': 250.0}.

* **Facture modifiée : relancez son** ``calculate()``. Sinon l'ancien prix est gardé, sans message.
* **Gardez l'option** ``()`` dans ``subscription_options``. Sans elle, la classe retient la moins
  mauvaise, même perdante.
* **Les puissances doivent croître** de la pointe aux heures creuses d'été : ajouter de la puissance en
  ``HPE`` oblige ici à en ajouter en ``HCE``.

Pièges et limites
-----------------

* **Accise** : elle change deux fois par an. Prenez le taux de la période étudiée ;
  4 EUR/MWh d'écart déplacent d'autant le spot d'équilibre.
* **Samedi en HTA** : seul le dimanche est entièrement en heures creuses, et la pointe
  existe aussi le samedi (CRE 2025-78, p. 117 et 152). ``classify_periods`` suit la règle
  de la **HTB** : samedi et dimanche traités ensemble, jamais de pointe le samedi.
  En HTA, utilisez ``plages_hta``.
* **Souscription tout ou rien** : la classe ajoute ``P_max_kW`` en entier sur les plages
  retenues. Si deux options sont proches, essayez aussi un appoint plus petit.

* **France uniquement** (TURPE, accise, RTE) : un autre ``country`` est refusé.
* **Plages TURPE** : elles dépendent du point de livraison ; aucune valeur par
  défaut. Les heures creuses sont en cours de déplacement vers 2 h-6 h et 11 h-17 h
  l'été (CRE 2025-78, p. 119) : vérifiez celles de votre contrat.
* **Non compté** : l'énergie réellement **activée** par RTE (rémunération et coût
  de la bascule), le stockage de chaleur, et les dépassements d'un site déjà
  au-dessus de sa puissance souscrite actuelle.
* **Trous** dans les séries : refusés ; les combler avant
  (``TimeSeriesTable.fill``).
* **Unité de la puissance** : ``P_max_kW`` est **électrique**. 1 MW électrique à
  99 % ne rend que 0,99 MW utile : à spot nul en heures pleines d'été, il faut
  355 h de marche pour payer les 14 330 €/an de la souscription d'été.

Dans PyqtSimulator
------------------

Nœud **« Appoint électrique : dispatch (France) »** (op 986). Il lit, par une
arête de signal (ou le seul nœud de ce type dans la scène) : la charge et les
prix dans le nœud **Séries chronologiques**, l'appoint dans le nœud
**Chaudière électrique** (:doc:`../002-thermodynamic_cycles/chaudiere_electrique`),
et le rendement PCS dans le nœud **Chaudière GN** s'il est relié. Exemple
livré : *4 - Composants et utilites / Appoint electrique d'une chaufferie gaz -
spot et aFRR* (données synthétiques).

.. admonition:: Validation : grille de la CRE, prix publiés par RTE, optimum indépendant
   :class: validation

   **Source** : CRE, délibération n° 2025-78 du 13 mars 2025, p. 151 (grille) et p. 117
   et 152 (plages) ; RTE, *Bilan électrique 2025*, p. 58, 64 et 68 (prix). Documents relus.
   **Montage** : section « Sur une année réelle » (code exécuté), 8 760 heures de 2025.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Référence
        - Page
      * - Part puissance de 1 MW : partout / dès HPH / dès HCH / été / HCE
        - CRE : 35 330 / 32 300 / 20 390 / 14 330 / 11 560 €/an
        - identique
      * - Prix spot moyen 2025
        - RTE : 61,1 €/MWh
        - 61,1
      * - Heures à prix négatif
        - RTE : 513
        - 513
      * - Heures au-dessus de 100 €/MWh
        - RTE : 1 807
        - 1 797 (-0,6 %)
      * - Gain net, heures creuses la nuit
        - programme linéaire : 43 713 €
        - 43 713
      * - Gain net, heures creuses l'après-midi en été
        - programme linéaire : 44 735 €
        - 44 735

   **Ce que disent les chiffres.** La grille est celle de la CRE, les prix sont ceux que
   RTE décrit, et l'option retenue est la meilleure possible dans les deux cas. L'écart de
   10 heures au-dessus de 100 €/MWh n'est pas expliqué ; il est sans effet ici, car
   l'appoint est arrêté à ces prix.

   **Conclusion.** Arbitrage horaire et choix de la souscription validés par le calcul.
   Aucune installation réelle n'a été comparée. Les revenus de réserve aFRR ne sont pas
   contrôlés : leurs prix sont synthétiques.
