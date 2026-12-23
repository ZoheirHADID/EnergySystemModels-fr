.. _pertes_cycle:

Pertes de cycle — balayages et démarrages
=========================================

Les trois modèles de rendement (:doc:`ng_boiler_efficiency`,
:doc:`chaudiere_fioul`, :doc:`chaudiere_biomasse`) calculent le rendement en
**régime établi**, par la méthode des pertes de EN 12952-15. Ce rendement ne dit
rien de ce qui se passe **quand la chaudière s'arrête et redémarre**.

Or une chaudière surdimensionnée s'arrête souvent. À chaque cycle, deux postes
de perte s'ajoutent :

1. le **balayage** (pré-purge et post-purge) : le ventilateur force de l'air
   froid à travers la chaudière encore chaude, qui cède sa chaleur à l'air
   partant par la cheminée ;
2. le **refroidissement** pendant l'arrêt, entre deux cycles.

Le module ``CyclingLosses`` les estime, et les trois classes de chaudière
peuvent les intégrer **en option**.

Les sources, et ce que chacune apporte
--------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 76

   * - Source
     - Ce qu'elle apporte
   * - **Gibbs 1987**
     - le **modèle de refroidissement** : la perte décroît exponentiellement
       depuis une valeur initiale ``q1`` vers une perte de tirage permanente
       ``qs`` (éq. 2 et 3, p. 155), avec un cas complet mesuré (p. 156).
   * - **NREL, Steam Tip Sheet #16**
     - la **structure du cycle** — allumage, post-purge, arrêt, pré-purge — et
       le mécanisme : « *during purging, heat is removed from the boiler as the
       purged air is heated* ». Confirme que les pertes fixes sont **majorées à
       charge partielle** (1 % → 2 % → 4 %).
   * - **Fabricius et al. 2015**
     - la **règle normative** du balayage, citant NFPA 85 (éd. 2011) : au moins
       **cinq renouvellements** du volume du foyer **et** une durée minimale de
       **5 minutes** ; en pratique 5 à 18 min.

Le modèle
---------

Le refroidissement suit Gibbs, éq. (2) puis (3) :

.. math::

   q(t) = q_1 e^{-t/\tau} + q_s
   \qquad\Longrightarrow\qquad
   Q(t) = q_1 \tau \left(1 - e^{-t/\tau}\right) + q_s\, t

où :math:`q_1` et :math:`q_s` s'expriment en fraction de la puissance nominale,
et :math:`\tau` est la constante de temps de refroidissement. Au-delà de dix
constantes de temps, le terme exponentiel disparaît et la perte se réduit aux
pertes de tirage :math:`q_s t` (éq. 4 de l'article).

Un cycle comporte **un pré-purge et un post-purge** (NREL).

Les trois types de brûleur
--------------------------

La fréquence d'arrêt/démarrage dépend d'abord du **brûleur** : sous sa puissance
minimale tenable, il ne peut pas moduler, donc il s'arrête.

.. list-table::
   :header-rows: 1
   :widths: 24 28 48

   * - ``type_bruteur``
     - Puissance minimale
     - Comportement
   * - ``'2_allures'``
     - la 1re allure (``p_min_fraction``, ex. 0,60)
     - ne tient rien en dessous : cycle dès que la charge passe sous la 1re allure
   * - ``'modulant'``
     - 0,20
     - module de 20 à 100 % ; cycle sous 20 %
   * - ``'micromodulant'``
     - 0,05
     - module de 5 à 100 % ; cycle sous 5 %

Si vous connaissez la **fréquence réelle** (``cycles_par_heure``), elle fait
toujours foi : c'est la mesure de terrain, qui prime sur toute déduction —
y compris quand elle vaut zéro.

Exemple — chaudière deux allures surdimensionnée
------------------------------------------------

Une chaudière de **1 000 kW** appelée à **300 kW** seulement (30 % de charge),
première allure à 60 %, rendement établi 80 %. La fréquence est balayée.

.. code-block:: python

    from ThermodynamicCycles.Combustion.CyclingLosses import Object as Cycle

    for n in (0.0, 2.0, 4.0, 8.0):
        c = Cycle()
        c.puissance_nominale_kW = 1000.0
        c.charge_moyenne_kW = 300.0          # chaudiere surdimensionnee
        c.rendement_etabli = 0.80
        c.type_bruteur = '2_allures'
        c.p_min_fraction = 0.60
        c.cycles_par_heure = n
        c.duree_cycle_s = 3600.0 / n if n else 3600.0
        r = c.calculate()
        bal = r.loc['perte balayages (kWh/j)', 'Pertes de cycle']
        ref = r.loc['perte refroidissement (kWh/j)', 'Pertes de cycle']
        eta = r.loc['rendement corrige (%)', 'Pertes de cycle']
        print(f"{n:4.1f}  {bal:8.1f}  {ref:7.1f}  {eta:5.2f}")

Sortie réelle :

.. code-block:: text

     0.0       0.0      0.0  80.00
     2.0     191.5    216.0  76.53
     4.0     383.0    252.0  74.73
     8.0     766.1    320.6  71.38

Lecture : sans cycle, la chaudière garde ses 80 %. À deux démarrages par heure,
elle perd déjà 3,5 points ; à huit, elle tombe à 71,4 %, soit **8,6 points de
rendement** — pour la même chaleur utile. C'est le prix du surdimensionnement.

.. figure:: ../images/002_pertes_cycle_charge.svg
   :alt: Rendement corrigé et pertes de cycle de la chaudière de 1 000 kW selon la charge moyenne, à 2, 4 et 8 cycles par heure
   :align: center
   :width: 652px

   La même chaudière, charge moyenne balayée de 5 à 59 % du nominal (sous la 1re allure), fréquence imposée. À
   30 %, les points redonnent la sortie ci-dessus : 76,53, 74,73 et 71,38 %. À 5 % de charge et 4 cycles/h, le
   rendement tombe à 52,5 %. À droite, à 4 cycles/h, les balayages restent fixes (383 kWh/j) : seul le
   refroidissement à l'arrêt varie, de 402 kWh/j à 5 % à 22 kWh/j à 59 %, car l'arrêt raccourcit quand la charge
   approche la 1re allure.

Activer l'option sur une chaudière
----------------------------------

Les trois classes acceptent les mêmes options, **désactivées par défaut** :

.. code-block:: python

    from ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X import (
        NG_Boiler_Efficiency)

    kw = dict(gas_composition={'CH4': 1.0}, ng_flow_Nm3h=1000,
              flue_gas_temperature_C=180, O2_measured=0.03,
              design_useful_heat_kW=11000)

    sans = NG_Boiler_Efficiency(**kw)
    sans.calculate()
    avec = NG_Boiler_Efficiency(**kw, pertes_cycle=True, cycles_par_heure=4.0,
                                duree_balayage_s=300)
    avec.calculate()

    print('regime etabli, sans option :',
          sans.df.loc['Efficiency LHV (%)', 'Value'])
    print('regime etabli, avec option :',
          avec.df.loc['Efficiency LHV (%)', 'Value'])
    print('rendement corrige cycle    :',
          round(avec.pertes_cycle_resume['rendement_corrige'] * 100, 2))

Sortie réelle :

.. code-block:: text

    regime etabli, sans option : 92.13
    regime etabli, avec option : 92.13
    rendement corrige cycle    : 90.69

Le rendement de **régime établi est inchangé** : l'option ajoute huit lignes
``--- CYCLE (option) ---`` en fin de tableau, sans toucher au bilan de la norme.

Mode simulation : un profil de demande
--------------------------------------

Une charge **moyenne** ne dit pas quand la chaudière s'arrête : 30 % toute la journée et une alternance de 90 % et de
10 % ne donnent pas les mêmes cycles. ``simuler_profil()`` déroule un **profil** de demande et compte les arrêts et les
redémarrages.

Donnez aussi ``energie_differentiel_kWh`` : la chaleur stockée entre la pression de démarrage et la pression d'arrêt, soit la
capacité thermique (eau et métal) multipliée par l'écart de température. Sous la première allure, c'est elle qui fixe la durée
des cycles. Elle n'a pas de valeur par défaut.

.. code-block:: python

    import warnings
    from ThermodynamicCycles.Combustion.CyclingLosses import Object as Cycle

    # 40 min à 90 % du nominal, 40 min à 10 % (sous la 1re allure), 40 min à 90 %
    profil = [0.9] * 40 + [0.1] * 40 + [0.9] * 40

    def simulation(**reglages):
        c = Cycle()
        c.puissance_nominale_kW, c.rendement_etabli, c.p_min_fraction = 1000.0, 0.80, 0.60
        c.profil_demande, c.pas_profil_s = profil, 60.0
        for nom, valeur in reglages.items():
            setattr(c, nom, valeur)
        return c.simuler_profil()

    for energie in (5.0, 10.0, 20.0, 40.0):
        r = simulation(energie_differentiel_kWh=energie)
        print(f"{energie:2.0f} kWh : {r['demarrages']:2d} démarrages, {r['temps_arret_s'] / 60:2.0f} min d'arrêt, "
              f"balayages {r['perte_balayages_kWh']:4.1f} kWh, refroidissement {r['perte_refroidissement_kWh']:4.1f} kWh, "
              f"rendement {100 * r['rendement_corrige']:.2f} %")

    # variante : sans cette donnée, les cycles sous la 1re allure ne sont pas comptés
    for regulation in (True, False):
        with warnings.catch_warnings(record=True) as messages:
            warnings.simplefilter("always")
            r = simulation(regulation_pid=regulation)
        print(f"sans donnée, PID={regulation!s:5} : {r['demarrages']} démarrage, {r['temps_arret_s'] / 60:.0f} min d'arrêt, "
              f"non fourni {r['non_fournie_kWh']:.1f} kWh, rendement {100 * r['rendement_corrige']:.2f} %")
    print(messages[0].category.__name__, ":", str(messages[0].message)[:74])

Sortie réelle :

.. code-block:: text

     5 kWh : 11 démarrages, 33 min d'arrêt, balayages 43.9 kWh, refroidissement 16.1 kWh, rendement 77.08 %
    10 kWh :  6 démarrages, 33 min d'arrêt, balayages 23.9 kWh, refroidissement 12.7 kWh, rendement 78.19 %
    20 kWh :  3 démarrages, 33 min d'arrêt, balayages 12.0 kWh, refroidissement 10.5 kWh, rendement 78.88 %
    40 kWh :  2 démarrages, 32 min d'arrêt, balayages  8.0 kWh, refroidissement  9.6 kWh, rendement 79.12 %
    sans donnée, PID=True  : 1 démarrage, 42 min d'arrêt, non fourni 81.7 kWh, rendement 79.16 %
    sans donnée, PID=False : 1 démarrage, 41 min d'arrêt, non fourni 66.7 kWh, rendement 79.18 %
    DemandeNonFournieWarning : profil de demande : 66.7 kWh sur 1266.7 ne sont pas fournis, la chaudiere

**Plus le stock est petit, plus la chaudière démarre.** De 40 à 5 kWh, on passe de 2 à 11 démarrages et le rendement perd
2 points. Le même calcul sert aux deux régulations.

**Sans** ``energie_differentiel_kWh``, la chaudière simulée reste arrêtée pendant la demande à 10 %. La chaleur manquante est
retirée de la chaleur utile, publiée dans ``non_fournie_kWh`` et signalée par un avertissement. Le rendement affiché paraît
meilleur, mais il oublie les cycles : ne le retenez pas.

.. admonition:: Ne comparez pas le PID et le tout-ou-rien avec ce modèle
   :class: warning

   L'écart entre les deux lignes « sans donnée » ne vient que de la minute de réponse du brûleur (``inertie_s``). Tognoli et al.
   (2018) ne simulent que des chaudières sous PID : l'article ne chiffre pas de gain par rapport au tout-ou-rien.

**Ce qui a changé.** Jusqu'à la version 202612230300, le tout-ou-rien ne redémarrait pas ou redémarrait en retard, et la chaleur
non fournie comptait comme utile. ``methode_profil = "historique"`` redonne cet ancien calcul.

``calculate()`` reprend maintenant la charge, les pertes et le rendement du profil, ramenés à la journée. ``charge_moyenne_kW``
n'intervient plus dès qu'un profil est donné, sauf si vous imposez ``cycles_par_heure``.

Les paramètres de la simulation :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Paramètre
     - Défaut
     - Rôle
   * - ``profil_demande``
     - ``None``
     - liste de fractions du nominal, à pas constant
   * - ``pas_profil_s``
     - 60 s
     - durée d'un point du profil
   * - ``regulation_pid``
     - ``True``
     - PID sur la demande ; ``False`` = tout-ou-rien. Sans effet si ``energie_differentiel_kWh`` est donnée
   * - ``energie_differentiel_kWh``
     - ``None``
     - chaleur stockée entre démarrage et arrêt (kWh). À donner dès que le profil passe sous la première allure
   * - ``methode_profil``
     - ``'corrigee'``
     - ``'historique'`` : calcul des versions jusqu'à 202612230300
   * - ``Kp_pid`` / ``Ki_pid`` / ``Kd_pid``
     - 1,5 / 2e-3 / 0
     - réglage du PID (sortie en fraction du nominal)
   * - ``inertie_s``
     - 120 s
     - réponse du premier ordre de la puissance délivrée, en régulation PID seulement
   * - ``temporisation_min_s``
     - 0
     - durée minimale d'une marche (protection du brûleur)

Le PID du dépôt (``Signals/PIDController``) fonctionne en **sortie incrémentale**
autour de son dernier ``output`` ; la mesure qu'on lui présente est la puissance
**réellement délivrée**, pas la consigne. Sans cela, le régulateur garderait une
mémoire qu'aucune chaleur ne justifie.

Si le pas du profil est trop long devant l'inertie, la boucle PID oscille et crée de faux démarrages. Le modèle découpe alors le
pas (``sous_pas`` du résultat). Au-delà de 200 sous-pas, il refuse le calcul avec une ``ValueError``.

.. admonition:: Les constantes du PID sont à ajuster
   :class: warning

   Les valeurs par défaut sont des valeurs de départ. Un cycle de chaudière a un
   comportement non linéaire qu'aucun PID linéaire ne décrit exactement. Réglez ``Kp_pid`` et
   ``Ki_pid`` sur vos relevés avant de conclure sur un rendement.

.. _pertes_cycle_nuit:

Une équipe par jour : compter aussi la nuit
-------------------------------------------

``heures_service_par_jour`` réduit les kWh perdus, **pas le rendement** : pertes et chaleur utile baissent ensemble. La nuit à
l'arrêt n'est pas comptée. Ajoutez-la avec un profil :

.. code-block:: python

    from ThermodynamicCycles.Combustion.CyclingLosses import Object as Cycle

    def une_equipe(**reglages):
        """1 000 kW nominal, 300 kW demandés, quatre cycles par heure, service de 8 h par jour."""
        c = Cycle()
        c.puissance_nominale_kW, c.charge_moyenne_kW, c.rendement_etabli = 1000.0, 300.0, 0.80
        c.cycles_par_heure, c.heures_service_par_jour = 4.0, 8.0
        for nom, valeur in reglages.items():
            setattr(c, nom, valeur)
        return c

    for heures in (24.0, 8.0):
        r = une_equipe(heures_service_par_jour=heures).calculate()["Pertes de cycle"]
        print(f"{heures:2.0f} h/j : pertes {r['perte totale cycle (kWh/j)']:5.1f} kWh/j, "
              f"utile {r['chaleur utile (kWh/j)']:4.0f} kWh/j, rendement {r['rendement corrige (%)']:.2f} %")

    # les 16 h de nuit : un arrêt continu et un redémarrage
    nuit = une_equipe(cycles_par_heure=None, profil_demande=[0.0] * 16 * 60 + [1.0] * 8 * 60).simuler_profil()
    perte_nuit = nuit["perte_refroidissement_kWh"] + nuit["perte_balayages_kWh"]
    print(f"nuit : {nuit['temps_arret_s'] / 3600:.1f} h d'arrêt, {nuit['demarrages']} démarrage, {perte_nuit:.0f} kWh")

    r = une_equipe().calculate()["Pertes de cycle"]
    utile = r["chaleur utile (kWh/j)"]
    rendement = utile / (utile / 0.80 + r["perte totale cycle (kWh/j)"] + perte_nuit)
    print(f"rendement de la journée, nuit comprise : {100 * rendement:.2f} %")

Sortie réelle :

.. code-block:: text

    24 h/j : pertes 635.0 kWh/j, utile 7200 kWh/j, rendement 74.73 %
     8 h/j : pertes 211.7 kWh/j, utile 2400 kWh/j, rendement 74.73 %
    nuit : 16.0 h d'arrêt, 1 démarrage, 246 kWh
    rendement de la journée, nuit comprise : 69.42 %

Le calcul de la nuit signale 16,7 kWh non fournis : c'est la minute de redémarrage du matin, sans effet sur ces pertes.

La nuit coûte plus que les 32 cycles de la journée : 246 kWh contre 212. Le rendement passe de 74,7 à 69,4 %.

**Hypothèse à vérifier.** Les 1,5 % de perte de veille (``qs_fraction``) sont appliqués pendant 16 h, comme si la chaudière
restait chaude. C'est le cas d'une chaudière maintenue en pression. Si elle refroidit, la perte baisse au fil des heures et ce
calcul la surestime ; il faut alors ajouter la remise en température du matin.

Exemple d'école : chaudière deux allures surdimensionnée
--------------------------------------------------------

Tant que les mesures d'une installation réelle ne sont pas disponibles, voici
un cas **d'école** — il n'est pas validé sur site, et chacun de ses chiffres est
une hypothèse qu'il faut remplacer.

.. list-table::
   :header-rows: 1
   :widths: 34 56

   * - Grandeur
     - Valeur (hypothèse)
   * - Puissance nominale
     - 1 000 kW
   * - Chaleur utile appelée
     - 300 kW en moyenne (30 %)
   * - Brûleur
     - deux allures, 1re allure à 60 % (600 kW)
   * - Rendement établi
     - 80 % (EN 12952-15)
   * - Balayage
     - 5 min (NFPA 85), un pré- et un post-purge par cycle
   * - Constante de temps
     - τ = 1 min, q₁ = 4,5 %, q_s = 1,5 % (cas publié de Gibbs)

Le résultat est celui de l'exemple précédent : **71,4 % contre 80 %** à huit
cycles par heure, soit un surdimensionnement qui coûte **8,6 points** de
rendement. Mais l'important n'est pas le chiffre : c'est **la démarche**.

Les mesures à relever sur votre installation
--------------------------------------------

Pour que ce modèle serve à quelque chose, il faut remplacer les hypothèses.
Cinq relevés suffisent :

1. **la puissance nominale** de la plaque (kW) ;
2. **le seuil de la première allure** — la plus basse puissance que le brûleur
   tient sans couper. À défaut, le rapport de modulation ;
3. **le nombre d'arrêts par jour**, comptés au compteur horaire ou aux cycles du
   brûleur (c'est ``cycles_par_heure`` : la mesure fait foi) ;
4. **la durée du balayage** réel (chronométrée sur un arrêt), ou le volume du
   foyer et le débit du ventilateur ;
5. **la chaleur utile** et **le combustible** consommés sur la même période
   (pour le rendement établi).

Avec ces cinq nombres, ``CyclingLosses`` ne donne plus un cas d'école mais
l'estimation de **votre** perte de cycle. Aucune base de données ne peut les
donner à votre place.

Ce que le modèle ne fait pas
----------------------------

- **Il ne résout pas la dynamique de pression.** Le profil est déroulé et les
  pertes de Gibbs sont appliquées aux durées d'arrêt **réelles**, mais la
  température instantanée de l'eau n'est pas calculée.
- **Le nombre de cycles sous la première allure n'est comparé à aucune mesure publiée.** Le cycle suit la description
  de Heselton (*Boiler Operator's Handbook*, 2005, p. 104 et 309) ; seul son bilan d'énergie est vérifié.
- **Il ne donne pas la durée de balayage d'une installation particulière.** La
  règle « ≥ 5 renouvellements et ≥ 5 min » vient de NFPA 85 citée par
  Fabricius ; votre bureau de contrôle peut imposer autre chose. Renseignez
  ``duree_balayage_s``, ``volume_foyer_m3`` et ``debit_air_balayage_m3s``.
- **Il ne modélise pas la mise en pression au redémarrage** : la chaleur
  accumulée pour remonter le corps de chaudière en température s'ajoute aux
  pertes ci-dessus et n'est pas comptée.
- **Les constantes par défaut sont celles du cas publié de Gibbs**
  (``q1`` = 4,5 %, ``qs`` = 1,5 %, τ = 60 s), pas celles de votre chaudière.

.. _validation_pertes_cycle_gibbs:

Validation chiffrée : équation (3) de Gibbs 1987
------------------------------------------------

**Résultat.** Validation **partielle** : la perte pendant l'arrêt suit
exactement l'éq. (3) de Gibbs avec son jeu de paramètres. Aucun résultat chiffré
de l'article n'est reproduit : ses économies (Fig. 5 et 6) portent sur un
registre de fumées que le module ne modélise pas.

**Source** (relue) : B. M. Gibbs, *Heat Recovery Systems* 7(2) (1987) 151-157,
**éq. (2) et (3), p. 155** ; jeu de paramètres **p. 156** (80 %, τ = 1 min,
purge 0,5 min, qs = 1,5 %, q1 = 4,5 % du nominal).

.. code-block:: python

    import math
    from ThermodynamicCycles.Combustion.CyclingLosses import Object as Cycle

    # Gibbs (1987), Heat Recovery Systems 7(2), p. 155-156 : refroidissement à l'arrêt
    # q(t) = q1 e^(-t/tau) + qs (éq. 2), Q1(t) = q1 tau (1 - e^(-t/tau)) + qs t (éq. 3).
    # Jeu publié p. 156 : rendement 80 %, tau = 1 min, purge 0,5 min,
    # qs = 1,5 % et q1 = 4,5 % de la puissance nominale.
    c = Cycle()
    c.puissance_nominale_kW, c.rendement_etabli = 1000.0, 0.80
    c.tau_refroidissement_s, c.q1_fraction, c.qs_fraction = 60.0, 0.045, 0.015
    c.t_purge_s = 30.0
    c.appliquer_regle_nfpa = False          # la règle NFPA 85 (5 min) est postérieure à l'article

    eq3 = 45.0 * 60.0 * (1 - math.exp(-30.0 / 60.0)) + 15.0 * 30.0   # kJ, éq. (3) à t = 0,5 min
    print(f"purge_0.5min = {c.chaleur_emportee_balayage_kJ():.2f} kJ (éq. 3 : {eq3:.2f})")
    c.appliquer_regle_nfpa = True
    print(f"purge_NFPA = {c.chaleur_emportee_balayage_kJ():.2f} kJ ({c.duree_balayage_s():.0f} s)")

Sortie réelle :

.. code-block:: text

    purge_0.5min = 1512.37 kJ (éq. 3 : 1512.37)
    purge_NFPA = 7181.81 kJ (300 s)

**Consigne.** Pour rejouer un cas antérieur à NFPA 85 (2011), poser
``appliquer_regle_nfpa = False`` : sinon la purge est portée à 5 min et la perte
par balayage est multipliée par 4,7 sur ce cas.

**Ce que l'article publie et que le module ne calcule pas.** Avec registre de
fumées (qs ramené à 0,5 %), Gibbs trouve 5,5 % d'économie pour 12 h de marche
par jour et 1,7 % pour 24 h, à 15 cycles/h (p. 156). Le module n'a pas de
registre : ces chiffres ne sont pas comparables.

**À propos des 56 700 kJ.** Une heure d'arrêt d'une chaudière de 1 000 kW avec
ce jeu coûte 2 700 + 54 000 = 56 700 kJ par l'éq. (3). C'est un **calcul** à
partir des paramètres de Gibbs, pas une valeur publiée par l'article.

**NREL Steam Tip #16.** La fiche donne des pertes fixes de 1 → 2 → 4 % entre
pleine charge, demi-charge et quart de charge. La classe reproduit le
**doublement** (0,57 → 1,14 → 2,27 %), pas les valeurs absolues, qui dépendent
de la chaudière.

.. admonition:: Validation : Gibbs 1987, éq. (3) p. 155 et jeu p. 156, relu
   :class: validation

   **Montage** : ``CyclingLosses``, chaudière de 1 000 kW, purge de 0,5 min,
   règle NFPA désactivée.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié (éq. 3)
        - Modèle
        - Écart
      * - purge_0.5min
        - 1 512,37 kJ
        - 1512.37
        - 0

   **Conclusion.** Équation de refroidissement validée (détail :
   :ref:`validation_pertes_cycle_gibbs`). Aucun résultat d'économie de l'article
   n'est reproduit (registre de fumées non modélisé). Sources de la règle de
   balayage : Fabricius *et al.* 2015 (NFPA 85) ; NREL Steam Tip #16 (2006).

Les trois règles de balayage, chiffrées
----------------------------------------

La section précédente rejoue l'équation de Gibbs. Le module applique **trois règles**
de plus, chacune sourcée, et le test les asservit séparément.

**Règle 1 — durée minimale de balayage (NFPA 85)** : au moins **300 s**.

**Règle 2 — cinq renouvellements du foyer** : la durée doit suffire à renouveler
**cinq fois** le volume du foyer au débit d'air de balayage.

**Règle 3 — la plus longue l'emporte**. Les deux règles précédentes ne
s'additionnent pas : on prend le **maximum**.

.. list-table:: Les deux règles de durée, sur deux foyers
   :header-rows: 1
   :widths: 22 16 18 20 24

   * - Foyer
     - Débit d'air
     - Cinq volumes
     - Durée retenue
     - Règle qui l'emporte
   * - **100 m³**
     - 0,5 m³/s
     - 5 × 100 / 0,5 = **1 000 s**
     - **1 000 s**
     - les cinq renouvellements
   * - **1 m³**
     - 0,5 m³/s
     - 5 × 1 / 0,5 = **10 s**
     - **300 s**
     - la durée minimale NFPA

**Ce que ce petit tableau montre.** Sur un **grand foyer**, c'est le
**renouvellement** qui commande : 1 000 s, soit **16 min 40** — bien plus que les
5 min réglementaires. Sur un **petit foyer**, les cinq volumes se font en 10 s et
c'est le **plancher** de 300 s qui protège. Une implémentation qui aurait pris
seulement la règle des 5 min aurait sous-balayé le grand foyer d'un facteur 3,3 —
et c'est précisément le cas où une explosion de foyer est possible.

**Le rendement corrigé baisse de façon monotone avec la fréquence de cycle.** À
fréquence nulle, il ne reste que les pertes de tirage permanentes (q_s de Gibbs),
qui servent de référence ; chaque cycle ajoute **du balayage ET un arrêt refroidi**.
C'est pourquoi une chaudière qui cycle perd plus que la somme de ses pertes à
l'arrêt : elle paie aussi l'air de balayage, qu'elle réchauffe sans rien produire.

**Ce qui est garanti par le test, et qui compte pour l'utilisateur** : au réglage
par défaut, **aucune ligne de cycle n'apparaît** dans le ``df`` et le rendement est
**identique au bit près** à celui d'avant l'option. Les trois classes de chaudière
(gaz, fioul, solide) sont vérifiées sur ce point : ajouter une option ne doit pas
déplacer un résultat existant.

**Conclusion.** Les pertes de cycle sont validées sur **trois règles sourcées**
(NFPA 85 pour la durée minimale, cinq renouvellements pour le volume, Gibbs éq. 3
pour la perte de veille) et sur des tests qui couvrent aussi l'invariance du cas
permanent. La règle du maximum entre durée minimale et renouvellements est celle qui
a le plus de conséquence pratique : elle triple le balayage d'un grand foyer.




Ce qu'on personnalise
---------------------

.. list-table:: Les réglages du calcul de cycle
   :header-rows: 1
   :widths: 30 16 54

   * - Attribut
     - Défaut
     - Ce qu'il change, et à quoi le reconnaître
   * - ``charge_moyenne_kW``
     - 300
     - La charge **réellement demandée**, contre ``puissance_nominale_kW`` = 1 000.
       C'est elle qui décide du nombre de démarrages : à 30 % du nominal, une
       chaudière à deux allures cycle beaucoup plus qu'à 80 %.
   * - ``type_bruteur``
     - ``2_allures``
     - Deux allures, tout-ou-rien ou modulant. Avec ``2_allures``, la **première
       allure** (``p_min_fraction`` = 0,60) fixe le seuil sous lequel un arrêt
       survient.
   * - ``t_purge_s``
     - **300 s**
     - La durée de balayage. Le **plancher NFPA 85** s'applique si
       ``appliquer_regle_nfpa`` est vrai ; les cinq renouvellements du foyer
       peuvent l'allonger, jamais le raccourcir.
   * - ``tau_refroidissement_s``
     - **60 s**
     - La constante de temps du refroidissement à l'arrêt (Gibbs). C'est le τ de
       l'équation (3) : plus elle est grande, plus la chaudière met à refroidir et
       moins l'arrêt coûte en transitoire.
   * - ``qs_fraction``
     - **1,5 %**
     - La perte de **veille** (tirage), en fraction du nominal. C'est le terme
       dominant d'une heure d'arrêt : 54 000 kJ sur 56 700.
   * - ``heures_service_par_jour``
     - 24
     - Durée de service. Change les kWh par jour, pas le rendement : la nuit se compte à part
       (:ref:`pertes_cycle_nuit`).
   * - ``cycles_par_heure``
     - ``None``
     - Si on l'impose, il **fait foi** et le profil simulé est ignoré.
   * - ``profil_demande`` / ``pas_profil_s``
     - ``None`` / 60 s
     - Un profil de charge pas à pas, qui fait **simuler** le cycle au lieu de le
       postuler. Il remplace alors ``charge_moyenne_kW``.
   * - ``energie_differentiel_kWh``
     - ``None``
     - La chaleur stockée entre démarrage et arrêt. Plus elle est grande, moins la chaudière démarre sous la première
       allure.

Variante exécutée : la règle du maximum entre NFPA et renouvellements
----------------------------------------------------------------------

Deux foyers, même débit d'air de balayage, et la durée retenue :

.. code-block:: python

   # variante : la duree de balayage est le MAXIMUM des deux regles
   from ThermodynamicCycles.Combustion.CyclingLosses import (
       Object as Cycle, DUREE_MIN_S, RENOUVELLEMENTS_MIN)

   for volume in (100.0, 1.0):
       c = Cycle()
       c.volume_foyer_m3 = volume
       c.debit_air_balayage_m3s = 0.5
       cinq_volumes = RENOUVELLEMENTS_MIN * volume / 0.5
       print(f"foyer {volume:6.1f} m3 : cinq volumes {cinq_volumes:7.1f} s "
             f"-> retenu {c.duree_balayage_s():7.1f} s")

Sortie réelle :

.. code-block:: text

   foyer  100.0 m3 : cinq volumes  1000.0 s -> retenu  1000.0 s
   foyer    1.0 m3 : cinq volumes    10.0 s -> retenu   300.0 s

**Ce que la variante montre.** Sur le **grand foyer**, c'est le renouvellement qui
commande : 1 000 s, soit **16 min 40**, quand le plancher NFPA n'en demande que
300. Sur le **petit foyer**, les cinq volumes se font en 10 s et c'est le
**plancher** qui protège. Une implémentation qui n'aurait retenu que la règle des
5 minutes aurait **sous-balayé le grand foyer d'un facteur 3,33** — et c'est
précisément le cas où une explosion de foyer reste possible.
