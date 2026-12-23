.. _prix_spot_prevision:

Prévoir le prix spot de l'électricité en France
===============================================

.. admonition:: Périmètre : zone de prix France
   :class: note

   Prix de l'enchère de la veille pour le lendemain (EPEX Spot), en EUR/MWh, hors réseau,
   taxes et marge du fournisseur. Ce modèle ne s'applique à aucun autre pays.

À quoi ça sert
--------------

Le module ``Facture.SpotPriceFR`` répond à deux questions. Choisissez la classe selon la
vôtre.

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Question
     - Classe
     - Ce qu'il faut fournir
   * - À quelles heures faire tourner mes équipements **demain** ?
     - ``DayAheadPrice``
     - les prix d'un an et les prévisions de la veille (consommation, vent et solaire)
   * - Que vaudra un équipement flexible sur une **année future** ?
     - ``AnnualHourlyPrice``
     - une année type et le prix moyen attendu

Les données de 2021 à août 2026 sont livrées avec la bibliothèque.

Les prix de demain
------------------

Exemple : choisir les six heures de marche d'un équipement.

.. code-block:: python

   from Facture import SpotPriceFR

   donnees = SpotPriceFR.load_public_data()   # horaire, 2021 à août 2026, livré avec la bibliothèque

   m = SpotPriceFR.DayAheadPrice()
   m.spot_EUR_MWh = donnees["spot_EUR_MWh"]
   m.load_forecast_MW = donnees["load_forecast_MW"]             # prévisions faites la veille
   m.renewable_forecast_MW = donnees["renewable_forecast_MW"]
   m.day = "2026-06-10"                       # jour à prévoir
   m.calculate()
   print(m.df)

   prevu = m.price_EUR_MWh
   reel = donnees["spot_EUR_MWh"].loc["2026-06-10"]
   choix = prevu.nsmallest(6).index.sort_values()               # six heures de marche à placer
   print("heures choisies :", ", ".join(f"{h} h" for h in choix.hour))
   print(f"prix réel de ces heures {reel[choix].mean():.2f}, de la journée {reel.mean():.2f} EUR/MWh")

Sortie réelle :

.. code-block:: text

                        DayAheadPrice
   Jour                    2026-06-10
   Prix moyen (EUR/MWh)         43.45
   Prix min (EUR/MWh)            7.32
   Heure du min                    13
   Prix max (EUR/MWh)           86.85
   Heure du max                    22
   heures choisies : 10 h, 12 h, 13 h, 14 h, 15 h, 16 h
   prix réel de ces heures -0.04, de la journée 33.49 EUR/MWh

* La prévision place bien les heures creuses, de 10 h à 16 h. Elle se trompe de 10 EUR/MWh
  sur la moyenne du jour.
* Pour choisir des heures, l'**ordre** des prix compte plus que leur valeur.

.. figure:: ../images/010_prix_spot_prevision_jour.svg
   :alt: Prix prévu par DayAheadPrice et prix réel heure par heure le 10 juin 2026, six heures choisies en vert
   :align: center
   :width: 560px

   Même journée. De 10 h à 17 h, le prix réel reste entre −0,11 et 0,00 EUR/MWh ; la prévision y voit 7 à
   24 EUR/MWh, mais range ces heures parmi les moins chères. Les six heures retenues (10 h, 12 h à 16 h, en vert)
   coûtent en moyenne −0,04 EUR/MWh, contre 33,49 EUR/MWh pour la journée. 11 h et 17 h, aussi à prix nul,
   ne sont pas retenues : la prévision les place un peu plus haut.

Une seule journée ne prouve rien. Le même choix de six heures, répété sur 30 jours pris tous
les huit jours de janvier à août 2026, donne :

.. list-table:: Prix réel moyen des six heures choisies
   :header-rows: 1
   :widths: 60 40

   * - Choix des heures
     - EUR/MWh
   * - au hasard (moyenne de la journée)
     - 78,9
   * - en recopiant un jour passé (prévision naïve)
     - 39,2
   * - avec ``DayAheadPrice``
     - **37,3**
   * - parfait, prix connus d'avance
     - 34,8

Déplacer la consommation divise le prix par deux. Le modèle fait un peu mieux que la recopie
d'un jour passé, sans plus. Si vous pouvez attendre la publication des prix, la veille en
début d'après-midi, utilisez les prix publiés.

Pour rejouer cette comparaison, appelez ``m.backtest("2026-01-05", "2026-08-31", step_days=8)``.
Comptez 5 à 10 s par jour prévu.

Les prix d'une année future
---------------------------

Le modèle part d'une année réelle (consommation, vent, solaire, nucléaire), la transpose sur
l'année voulue, puis en déduit la forme des prix. **Vous donnez le niveau moyen** : il dépend
du gaz et du CO2, que le modèle ne connaît pas.

.. code-block:: python

   def annee(niveau, meteo=2025, cible=2027, **facteurs):
       a = SpotPriceFR.AnnualHourlyPrice()
       a.scenario = SpotPriceFR.weather_year_scenario(donnees, meteo, cible, **facteurs)
       a.price_level_EUR_MWh = niveau         # prix moyen attendu : à lire sur le marché à terme
       a.calculate()
       return a

   base = annee(60.0)                         # 60 EUR/MWh : valeur d'exemple
   print(base.df)

Sortie réelle :

.. code-block:: text

                                         AnnualHourlyPrice
   Début                                        2027-01-01
   Fin                                          2027-12-31
   Heures                                             8760
   Prix moyen (EUR/MWh)                               60.0
   Décile bas (EUR/MWh)                              10.55
   Décile haut (EUR/MWh)                            103.73
   Heures à prix négatif                               341
   Heures hors domaine appris (%)                      0.0
   Apprentissage                   2023-09-01 - 2026-08-31

La série ``base.price_EUR_MWh`` se donne telle quelle à ``spot_EUR_MWh`` dans
:doc:`appoint_electrique_spot`.

Personnaliser
-------------

.. list-table:: Réglages
   :header-rows: 1
   :widths: 34 30 36

   * - Réglage
     - Valeur
     - Effet
   * - ``price_level_EUR_MWh``
     - un nombre, ou ``{1: 85, …, 12: 70}``
     - moyenne respectée exactement ; préférez un prix par mois
   * - ``weather_year``
     - année complète du jeu, 2021 à 2025
     - fixe la météo, la consommation **et** les parcs de cette année
   * - ``load_factor``, ``nuclear_factor``
     - 1,0 par défaut
     - évolution de la consommation, du nucléaire disponible
   * - ``wind_factor``, ``solar_factor``
     - 1,0 par défaut
     - croissance des parcs : 1,3 pour 30 % de plus
   * - ``training_years``
     - 3 par défaut
     - années passées dont le modèle apprend
   * - ``distribution``
     - ``'median'`` par défaut, ou ``'quantiles'``
     - ``'quantiles'`` élargit l'écart entre heures chères et bon marché (voir plus bas)
   * - ``quantile_months``
     - 6 par défaut
     - mois appris, de prix moyen le plus proche, utilisés par ``'quantiles'``
   * - ``window_days`` (``DayAheadPrice``)
     - 364 par défaut
     - jours passés utilisés pour prévoir demain

À la suite du bloc précédent :

.. code-block:: python

   # variante : une hypothèse changée à la fois
   for nom, a in (("référence", base),
                  ("niveau 80 EUR/MWh", annee(80.0)),
                  ("météo de 2024", annee(60.0, meteo=2024)),
                  ("solaire + 30 %", annee(60.0, solar_factor=1.3)),
                  ("nucléaire - 10 %", annee(60.0, nuclear_factor=0.9))):
       p = a.price_EUR_MWh
       print(f"{nom:18s} moyenne {p.mean():3.0f} ; {(p < 20).sum():5d} h sous 20 ; "
             f"{(p < 0).sum():4d} h négatives ; {(p > 100).sum():5d} h au-dessus de 100")

Sortie réelle :

.. code-block:: text

   référence          moyenne  60 ;  1418 h sous 20 ;  341 h négatives ;  1038 h au-dessus de 100
   niveau 80 EUR/MWh  moyenne  80 ;  1133 h sous 20 ;  341 h négatives ;  2996 h au-dessus de 100
   météo de 2024      moyenne  60 ;   937 h sous 20 ;  192 h négatives ;   740 h au-dessus de 100
   solaire + 30 %     moyenne  60 ;  1862 h sous 20 ;  687 h négatives ;  1319 h au-dessus de 100
   nucléaire - 10 %   moyenne  60 ;   905 h sous 20 ;  139 h négatives ;   685 h au-dessus de 100

* **Solaire** : 30 % de plus doublent les heures négatives, à prix moyen égal.
* **Météo de 2024** : moins d'heures bon marché, surtout parce que le parc solaire de 2024
  était plus petit. Corrigez-le avec ``solar_factor``.
* **Niveau** : il multiplie tous les prix. Les heures négatives restent donc 341.

.. _prix_spot_fiabilite:

Peut-on s'y fier pour un investissement ?
-----------------------------------------

Test : prévoir 2025 avec l'année 2024, puis comparer aux prix réels. Le gain compté est celui
d'un équipement de 1 MW qui ne marche que sous un prix seuil.

.. code-block:: python

   reel = donnees["spot_EUR_MWh"].loc["2025"]
   par_mois = reel.groupby(reel.index.month).mean().to_dict()   # {1: ..., 12: ...}

   for nom, niveau in (("un prix pour l'année", reel.mean()), ("un prix par mois", par_mois)):
       a = annee(niveau, meteo=2024, cible=2025)                # 2025 prévue avec la météo de 2024
       e = a.evaluate(reel)
       p = a.price_EUR_MWh
       print(f"{nom} : erreur horaire {e['MAE_EUR_MWh']:.1f} EUR/MWh, corrélation {e['correlation']:.2f}")
       for seuil in (20, 40):
           gain = lambda prix: (seuil - prix).clip(lower=0).sum() / 1000     # pour 1 MW, en kEUR
           print(f"   sous {seuil} EUR/MWh : {(p < seuil).sum()} h prévues, {(reel < seuil).sum()} h réelles ; "
                 f"gain par MW {gain(p):.0f} kEUR prévu, {gain(reel):.0f} kEUR réel")

Sortie réelle :

.. code-block:: text

   un prix pour l'année : erreur horaire 33.4 EUR/MWh, corrélation 0.44
      sous 20 EUR/MWh : 816 h prévues, 2116 h réelles ; gain par MW 12 kEUR prévu, 31 kEUR réel
      sous 40 EUR/MWh : 1696 h prévues, 3402 h réelles ; gain par MW 36 kEUR prévu, 87 kEUR réel
   un prix par mois : erreur horaire 25.9 EUR/MWh, corrélation 0.70
      sous 20 EUR/MWh : 1147 h prévues, 2116 h réelles ; gain par MW 14 kEUR prévu, 31 kEUR réel
      sous 40 EUR/MWh : 2647 h prévues, 3402 h réelles ; gain par MW 54 kEUR prévu, 87 kEUR réel

* **Donnez un prix par mois** : l'erreur horaire passe de 33 à 26 EUR/MWh.
* **Le gain est sous-estimé.** Le modèle prévoit trop peu d'heures très bon marché. Avec un
  prix par mois, il annonce 54 kEUR par MW au lieu de 87 sous 40 EUR/MWh, et 14 au lieu de 31
  sous 20 EUR/MWh. Même constat sur 2024 : 40 au lieu de 79, et 5 au lieu de 30.
* Ces prix moyens étaient les vrais. Dans une étude, l'erreur du marché à terme s'ajoute.

Variante : ``distribution='quantiles'``. L'ordre des heures reste celui du modèle ; leurs écarts
au prix moyen sont repris des mois appris de niveau le plus proche. Même test, un prix par mois :

.. code-block:: python

   for distribution in ("median", "quantiles"):
       a = SpotPriceFR.AnnualHourlyPrice()
       a.scenario = SpotPriceFR.weather_year_scenario(donnees, 2024, 2025)
       a.price_level_EUR_MWh = par_mois
       a.distribution = distribution              # 'median' : défaut
       a.calculate()
       p, e = a.price_EUR_MWh, a.evaluate(reel)
       print(f"{distribution} : erreur horaire {e['MAE_EUR_MWh']:.1f} EUR/MWh")
       for seuil in (20, 40):
           gain = lambda prix: (seuil - prix).clip(lower=0).sum() / 1000
           print(f"   sous {seuil} EUR/MWh : {(p < seuil).sum()} h prévues, {(reel < seuil).sum()} h réelles ; "
                 f"gain par MW {gain(p):.0f} kEUR prévu, {gain(reel):.0f} kEUR réel")

Sortie réelle :

.. code-block:: text

   median : erreur horaire 25.9 EUR/MWh
      sous 20 EUR/MWh : 1147 h prévues, 2116 h réelles ; gain par MW 14 kEUR prévu, 31 kEUR réel
      sous 40 EUR/MWh : 2647 h prévues, 3402 h réelles ; gain par MW 54 kEUR prévu, 87 kEUR réel
   quantiles : erreur horaire 27.3 EUR/MWh
      sous 20 EUR/MWh : 1843 h prévues, 2116 h réelles ; gain par MW 28 kEUR prévu, 31 kEUR réel
      sous 40 EUR/MWh : 3039 h prévues, 3402 h réelles ; gain par MW 77 kEUR prévu, 87 kEUR réel

* Le gain prévu sous 40 EUR/MWh passe de 54 à 77 kEUR par MW, pour 87 réels ; sous 20 EUR/MWh,
  de 14 à 28 pour 31.
* L'erreur horaire augmente un peu, de 25,9 à 27,3 EUR/MWh : chaque heure est moins bien prévue,
  mais la répartition des prix est plus proche de la réalité.
* Ce n'est pas un gain assuré. La documentation de la classe chiffre le cas inverse sur les huit
  premiers mois de 2026 (scénario réel) : 38,9 kEUR prévus avec ``'quantiles'``, 46,5 avec le
  défaut, pour 65,6 réels sous 40 EUR/MWh. Calculez les deux et présentez l'écart.

Pour décider d'un investissement, calculez aussi le gain sur les prix réels des dernières
années (``donnees["spot_EUR_MWh"]``) et présentez les deux résultats.

Pièges et refus
---------------

.. code-block:: python

   sans_fuseau = base.scenario.tz_localize(None)

   def essai_fuseau():
       a = SpotPriceFR.AnnualHourlyPrice()
       a.scenario, a.price_level_EUR_MWh = sans_fuseau, 60.0
       a.calculate()

   def essai_jour():
       m.day = "2026-09-15"                   # après la fin du jeu livré
       m.calculate()

   for nom, essai in (("niveau oublié", lambda: annee(None)),
                      ("niveau nul", lambda: annee(0.0)),
                      ("niveau infini", lambda: annee(float("inf"))),
                      ("un seul mois", lambda: annee({1: 80.0})),
                      ("météo de 2026, incomplète", lambda: annee(60.0, meteo=2026)),
                      ("dates sans fuseau", essai_fuseau),
                      ("jour trop récent", essai_jour)):
       try:
           essai()
       except SpotPriceFR.SpotPriceError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   niveau oublié : price_level_EUR_MWh requis : prix moyen par mois {1: ..., 12: ...} ou moyenne de la période (marché à terme, budget). Aucun défaut : il dépend du gaz et du CO2
   niveau nul : price_level_EUR_MWh : niveaux finis et strictement positifs requis
   niveau infini : price_level_EUR_MWh : niveaux finis et strictement positifs requis
   un seul mois : price_level_EUR_MWh : mois 2027-02 manquant
   météo de 2026, incomplète : history : 2953 heures manquantes autour de 2026
   dates sans fuseau : scenario : index de dates AVEC fuseau horaire requis (sinon l'heure légale et les changements d'heure sont ambigus)
   jour trop récent : spot_EUR_MWh : 14 jour(s) manquant(s) pour prévoir le 2026-09-15, dont le 2026-09-01

* **Données à jour.** Pour un jour après août 2026, complétez avec
  ``SpotPriceFR.download_public_data(debut, fin)``. Il faut Internet. Cette fonction n'a pas
  été exécutée pour cette page.
* **Le prix spot n'est pas votre prix.** Ajoutez le réseau, l'accise et la marge du
  fournisseur : :doc:`contrat_electricite`.

Un facteur négatif est refusé. Un facteur positif mais éloigné de 1 passe : lisez alors
``out_of_range_share``, la part des heures hors de ce que le modèle a appris :

.. code-block:: python

   try:
       annee(60.0, load_factor=-1.0)          # signe faux
   except SpotPriceFR.SpotPriceError as e:
       print(f"signe faux : {e}")
   for f in (1.5, 2.0):
       a = annee(60.0, load_factor=f)
       print(f"consommation x {f} : {100 * a.out_of_range_share:.0f} % des heures hors domaine")

Sortie réelle :

.. code-block:: text

   signe faux : load_factor = -1.0 : facteur positif ou nul requis (1 = inchangé)
   consommation x 1.5 : 20 % des heures hors domaine
   consommation x 2.0 : 83 % des heures hors domaine

Au-delà de quelques pour cent, ne gardez pas le résultat.

.. admonition:: Validation : Koechlin, Bovera et Secchi 2025, table 7 p. 25, marché français, 2024
   :class: validation

   **Prix de demain.** Erreurs sur les 366 jours de 2024. Les valeurs du modèle viennent du
   rejeu complet fait par la bibliothèque (environ une heure), non refait pour cette page.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Erreur moyenne, prévision naïve
        - 21,48 EUR/MWh
        - 21,75
        - +1,3 %
      * - Erreur moyenne, modèle LEAR
        - 14,62 EUR/MWh
        - 14,91
        - +2,0 %
      * - Erreur quadratique, modèle LEAR
        - 19,23 EUR/MWh
        - 19,75
        - +2,7 %
      * - Rapport à la prévision naïve
        - 0,681
        - 0,686
        - +0,7 %

   **Prix d'une année.** Aucune référence publiée. La seule preuve est la comparaison aux prix
   réels, section :ref:`prix_spot_fiabilite`.

   **Conclusion.** La prévision du lendemain est au niveau de la littérature. La prévision
   annuelle donne la forme des prix ; elle sous-estime le gain d'un équipement flexible.

Dans l'IHM : le nœud « Prix spot France (prévision) »
-----------------------------------------------------

Le nœud 717 fait le même calcul sans code. Choisissez l'horizon :

* **Année heure par heure (hors ligne)** : champs ``Année : …``, mêmes réglages que
  ``AnnualHourlyPrice``. Les prix moyens se saisissent par mois, séparés par « ; ». La répartition
  « Quantiles (monotone restituée) » se choisit dans la même liste que le défaut.
* **Demain par LEAR** : champ ``Demain : jour à prévoir`` (vide = demain). Le calcul tourne
  en tâche de fond.

Le nœud publie deux signaux : la série horaire complète et le prix de l'heure courante de
la scène. Relié au nœud « Appoint électrique : dispatch (France) », il remplace la colonne
de prix du fichier.

Scène livrée : :doc:`../interface/scenes/prix_spot_france_prevu_appoint_electrique_d_une_chaufferie_gaz`. Avec les prix mensuels de 2025 et la
météo de 2025, l'appoint rapporte nettement moins que dans la scène aux prix synthétiques.
Ce gain est sans doute sous-estimé, pour la raison donnée plus haut.

Voir aussi
----------

* :doc:`appoint_electrique_spot` : quand l'électricité bat le gaz, heure par heure ;
* :doc:`../011-cee/rentabilite_projet` : du gain annuel au temps de retour.

Sources des données : prix, Bundesnetzagentur | SMARD.de par Energy-Charts (CC BY 4.0) ;
production et consommation, RTE éCO2mix (Licence Ouverte 2.0).
