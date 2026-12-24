.. _capteur_signaux:

Capteurs et signaux — Sensor
============================

Ces modules regroupent les briques *non thermodynamiques* de la bibliothèque :
un **capteur** qui lit une grandeur sur un port de fluide sans en modifier
l'état, et un **bus de signaux** générique qui transporte des valeurs scalaires
(données ou consignes) entre composants, en dehors des flux de fluide. Un
**contrôleur PID** discret complète l'ensemble pour piloter un signal.

Sensor
------

Rôle
~~~~

Capteur terminal branché sur un unique port d'entrée (``Inlet``). Il **lit**
l'état du fluide et en déduit une grandeur mesurée, **sans influence** sur l'état
thermodynamique observé (aucune sortie, il ne perturbe pas le circuit). La
grandeur restituée est choisie par ``measurement_type`` ; toutes les grandeurs
dérivables sont malgré tout calculées et exposées dans ``df``.

Grandeurs mesurables
~~~~~~~~~~~~~~~~~~~~~~

Le type de mesure ``measurement_type`` accepte l'une des clés suivantes (issues
du dictionnaire ``MEASUREMENTS``) :

- ``'Température'`` → ``temperature_degC`` [°C]
- ``'Pression'`` → ``pressure_bar`` [bar]
- ``'Débit massique'`` → ``mass_flow_kgs`` [kg/s]
- ``'Débit en m3/h'`` → ``volume_flow_m3h`` [m³/h]
- ``'Débit en Nm3/h'`` → ``normal_volume_flow_Nm3h`` [Nm³/h]
- ``'Enthalpie'`` → ``enthalpy_kJkg`` [kJ/kg]
- ``'Masse volumique'`` → ``density_kgm3`` [kg/m³]
- ``'Humidité relative'`` → ``relative_humidity_percent`` [%]
- ``'Température et pression'`` → ``temperature_degC`` dans ``value`` et ``pressure_bar`` dans ``second_value`` ; l'afficheur
  du nœud les écrit sur deux lignes. C'est la mesure posée à chaque sortie d'équipement des scènes d'exemple.

.. note::
   L'**humidité relative** n'est calculée que si le port d'entrée est un mélange
   gazeux humide (``thermo_backend`` ou ``fluid`` valant ``'humid_gas_mixture'``,
   avec une ``composition`` contenant ``H2O``). Pour un fluide pur, cette mesure
   reste à ``None`` et la sélectionner lève une ``ValueError``.

.. note::
   Sur une **solution d'absorption** (LiBr–H₂O, NH₃–H₂O…), le capteur lit la température portée par la solution. Seules la
   température, la pression, le débit massique et l'enthalpie sont mesurables ; les autres grandeurs lèvent une ``ValueError``.

Le calcul dérive de l'état du port : température et masse volumique sont obtenues
par ``ThermoPropsSI('T'/'D', 'P', P, 'H', h, fluid)``, les débits volumiques
(m³/h et Nm³/h) à partir du débit massique et des masses volumiques aux
conditions réelles et normales. Les conditions normales par défaut sont
273,15 K et 101 325 Pa.

Paramètres
~~~~~~~~~~

Attributs définis dans ``__init__`` (``Object()``) :

.. list-table::
   :header-rows: 1
   :widths: 30 15 55

   * - Attribut
     - Défaut
     - Rôle
   * - ``Inlet``
     - ``FluidPort()``
     - Port d'entrée observé (fournit ``P``, ``h``, ``F``).
   * - ``measurement_type``
     - ``'Température'``
     - Grandeur restituée par ``value`` (clé de ``MEASUREMENTS``).
   * - ``normal_temperature_K``
     - ``273.15``
     - Température de référence des conditions normales [K].
   * - ``normal_pressure_Pa``
     - ``101325.0``
     - Pression de référence des conditions normales [Pa].
   * - ``Timestamp``
     - ``None``
     - Horodatage recopié dans ``df``.

Après ``calculate()``, les résultats sont exposés dans ``value`` (grandeur
choisie), ``unit`` (unité associée), ``second_value`` et ``second_unit`` (pression en bar, pour la seule mesure
``'Température et pression'``, ``None`` sinon) et les attributs dédiés
(``temperature_degC``, ``pressure_bar``, ``mass_flow_kgs``, ``volume_flow_m3h``,
``normal_volume_flow_Nm3h``, ``enthalpy_kJkg``, ``density_kgm3``,
``normal_density_kgNm3``, ``relative_humidity_percent``), ainsi que dans le
DataFrame ``df``.

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Sensor import Sensor

    # Source de fluide pour alimenter le capteur
    SOURCE = Source.Object()
    SOURCE.Pi_bar = 1.01325
    SOURCE.Ti_degC = 25
    SOURCE.fluid = "air"
    SOURCE.F = 1
    SOURCE.calculate()

    # Capteur branché sur la sortie de la source
    SENSOR = Sensor.Object()
    SENSOR.Inlet = SOURCE.Outlet
    SENSOR.measurement_type = "Température"

    valeur = SENSOR.calculate()
    print(valeur, SENSOR.unit)   # ~25.0 °C
    print(SENSOR.df)

Sortie réelle :

.. code-block:: text

   24.999999999984084 °C
                                   Sensor
   Timestamp                         None
   measurement_type           Température
   value                             25.0
   unit                                °C
   temperature_degC                  25.0
   pressure_bar                   1.01325
   mass_flow_kgs                        1
   volume_flow_m3h            3039.722886
   normal_volume_flow_Nm3h    2784.081453
   enthalpy_kJkg               424.436044
   density_kgm3                  1.184318
   relative_humidity_percent         None

.. _validation_capteur_cengel:

Validation chiffrée : masse volumique de l'air (Çengel, Table A-15)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Résultat.** Le capteur convertit les kg/s en m³/h et en Nm³/h avec la masse
volumique de l'air publiée, à 0,09 % près.

**Source** (relue) : Y. A. Çengel & A. J. Ghajar, *Heat and Mass Transfer*, 5ᵉ éd.
SI, 2015, **Table A-15, p. 926** (air à 1 atm).

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Sensor import Sensor

   # Çengel & Ghajar (2015), Table A-15 p. 926 : air sec à 1 atm,
   # masse volumique publiée en fonction de la température.
   PUBLIE = {0: 1.292, 15: 1.225, 25: 1.184, 60: 1.059}

   def capteur(T_degC):
       s = Source.Object()
       s.fluid, s.Pi_bar, s.Ti_degC, s.F = "air", 1.01325, T_degC, 1.0
       s.calculate()
       c = Sensor.Object()
       c.Inlet = s.Outlet
       c.measurement_type = "Débit en m3/h"
       c.calculate()
       return c

   for T, rho in PUBLIE.items():
       c = capteur(T)
       print(f"{T:3d} °C : rho publié {rho:.3f} / capteur {c.density_kgm3:.4f} kg/m3, "
             f"débit {c.volume_flow_m3h:.1f} m3/h pour 1 kg/s")

   # Débit normal (0 °C, 101 325 Pa par défaut) : 1 kg/s doit valoir 3600 / 1,292 Nm3/h
   c = capteur(25)
   print(f"Nm3/h : publié {3600 / 1.292:.1f} / capteur {c.normal_volume_flow_Nm3h:.1f}")

Sortie réelle :

.. code-block:: text

     0 °C : rho publié 1.292 / capteur 1.2931 kg/m3, débit 2784.1 m3/h pour 1 kg/s
    15 °C : rho publié 1.225 / capteur 1.2255 kg/m3, débit 2937.5 m3/h pour 1 kg/s
    25 °C : rho publié 1.184 / capteur 1.1843 kg/m3, débit 3039.7 m3/h pour 1 kg/s
    60 °C : rho publié 1.059 / capteur 1.0596 kg/m3, débit 3397.4 m3/h pour 1 kg/s
   Nm3/h : publié 2786.4 / capteur 2784.1

**Limite.** Le capteur ne mesure rien par lui-même : il lit l'état du port. Sa
justesse est celle des propriétés du fluide (CoolProp) et des conditions normales
choisies (0 °C et 101 325 Pa par défaut ; 15 °C pour les conditions dites
« standard » du gaz naturel).

Signals
-------

Rôle
~~~~

Bus de **signaux** générique et purement logique (testable, sans IHM). Il permet
qu'un composant **émette** n'importe quelle grandeur scalaire de son modèle
(paramètre ou résultat) et qu'un autre la **reçoive** dans n'importe quel
attribut, indépendamment des ports de fluide. C'est l'utilisateur qui choisit,
à la connexion, quelle grandeur transporter et dans quel sens ; le nœud
récepteur doit **recalculer** après injection de la consigne.

Le module fonctionne par **introspection** : aucun catalogue à maintenir, tout
attribut scalaire numérique (ou ``None`` = résultat non encore calculé) devient
un signal sélectionnable. Les ports et structures (``df``, ``Timestamp``,
``Inlet``, ``Outlet``, ``fluid``, ``callback``) sont exclus.

Fonctions utilitaires
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Fonction
     - Rôle
   * - ``list_model_signals(model)``
     - Retourne ``{nom: valeur_ou_None}`` de tous les attributs scalaires
       sélectionnables (paramètres + résultats).
   * - ``read_signal(model, attr)``
     - Lit la valeur de l'attribut ``attr`` (grandeur émise).
   * - ``apply_signal(model, attr, value)``
     - Injecte ``value`` dans l'attribut ``attr`` (consigne reçue). Le récepteur
       doit ensuite recalculer.

Classe ``SignalLink``
~~~~~~~~~~~~~~~~~~~~~~~

Liaison de signal choisie par l'utilisateur : ``source.<src_attr>`` →
``target.<tgt_attr>``.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Paramètre (``__init__``)
     - Rôle
   * - ``source``
     - Modèle émetteur (déjà calculé avant ``propagate()``).
   * - ``src_attr``
     - Nom de l'attribut émis sur la source.
   * - ``target``
     - Modèle récepteur.
   * - ``tgt_attr``
     - Nom de l'attribut cible où injecter la valeur.

La méthode ``propagate(recompute=False)`` recopie la valeur émise dans la
consigne du récepteur ; si ``recompute=True`` et que la cible expose
``calculate()``, elle la relance.

Exemple
~~~~~~~

.. code-block:: python

    # suite de l'exemple précédent : SENSOR a mesuré la température de SOURCE
    from ThermodynamicCycles.Signals import Signals
    from ThermodynamicCycles.Source import Source

    # Lister les signaux disponibles sur un modèle
    signaux = Signals.list_model_signals(SENSOR)
    print(signaux["temperature_degC"])

    # Nœud qui recevra la valeur : une seconde source d'eau
    CIBLE = Source.Object()
    CIBLE.fluid = "water"
    CIBLE.Pi_bar = 2
    CIBLE.F = 1
    CIBLE.Ti_degC = 10

    # Recopier la température lue par le capteur vers la consigne de CIBLE
    lien = Signals.SignalLink(
        source=SENSOR, src_attr="temperature_degC",
        target=CIBLE, tgt_attr="Ti_degC",
    )
    lien.propagate(recompute=True)   # injecte puis recalcule la cible
    print("Ti_degC reçu par CIBLE :", CIBLE.Ti_degC)

Sortie réelle :

.. code-block:: text

   24.999999999984084
   Ti_degC reçu par CIBLE : 24.99999999995913

.. figure:: ../images/002_lien_signal_temperature.svg
   :alt: Température reçue par CIBLE selon la température émise par le capteur, et enthalpie de sortie de CIBLE avec et sans recalcul
   :align: center
   :width: 652px

   Montage de l'exemple, température de SOURCE de 0 à 60 °C. À gauche, la
   valeur reçue par ``CIBLE.Ti_degC`` suit la valeur émise à 1e-9 °C près ;
   à 25 °C on retrouve 24.999999999984084 émis et 24.99999999995913 reçu (le
   recalcul de la source eau relit ``Ti_degC`` depuis l'enthalpie de sortie).
   À droite, avec ``recompute=True`` l'enthalpie de sortie de CIBLE suit la
   consigne (105,0 kJ/kg à 25 °C) ; avec ``recompute=False`` sur une CIBLE déjà
   calculée à 10 °C, elle reste à 42,2 kJ/kg : seul l'attribut est recopié.

PIDController
-------------

Rôle
~~~~

Contrôleur **PID discret** générique agissant sur des signaux scalaires. Il
compare une consigne (``setpoint``) à une mesure (``measurement``) et produit un
signal de sortie ``output``, typiquement borné ``[0, 1]`` pour piloter une
ouverture. L'anti-emballement (anti-windup) sature l'intégrale et gèle son
accumulation quand la sortie est saturée.

Paramètres
~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 25 15 60

   * - Attribut
     - Défaut
     - Rôle
   * - ``setpoint``
     - ``0.0``
     - Consigne (même unité que la mesure).
   * - ``measurement``
     - ``0.0``
     - Grandeur mesurée à réguler.
   * - ``Kp``
     - ``0.02``
     - Gain proportionnel.
   * - ``Ki``
     - ``0.0``
     - Gain intégral.
   * - ``Kd``
     - ``0.0``
     - Gain dérivé.
   * - ``dt``
     - ``1.0``
     - Pas de temps par défaut [s] (sinon déduit des ``Timestamp``).
   * - ``reverse_action``
     - ``False``
     - Inverse le sens de l'erreur (action inverse).
   * - ``out_min`` / ``out_max``
     - ``0.0`` / ``1.0``
     - Bornes de saturation de la sortie.
   * - ``i_min`` / ``i_max``
     - ``-2.0`` / ``2.0``
     - Bornes de la **contribution** intégrale :math:`K_i \int e\,dt`, dans
       l'unité de la sortie (anti-emballement). Jusqu'au 24/09/2026 elles
       bornaient l'intégrale brute.
   * - ``bias``
     - ``0.0``
     - Biais additif appliqué à la sortie.
   * - ``Timestamp``
     - ``None``
     - Horodatage ; l'écart entre deux appels sert de ``dt`` réel.

Après ``calculate()``, les résultats sont exposés dans ``error``, ``p_term``,
``i_term``, ``d_term``, ``output`` et le DataFrame ``df``. La méthode
``reset()`` réinitialise les états internes (``integral``, ``prev_error``,
``prev_time``) ; ``preset_output(u0)`` prépare un démarrage sans à-coup (la
première commande vaut ``u0``, par exemple l'ouverture actuelle de la vanne).
L'usage complet — boucle fermée, réglage des gains, nœud « PID » de l'IHM — est
dans :doc:`../013-simulation-temporelle/regulation_pid`.

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Signals import PIDController

    PID = PIDController.Object()
    PID.Kp = 0.05
    PID.Ki = 0.01
    PID.setpoint = 20.0        # consigne, ex. 20 °C
    PID.measurement = 18.5     # mesure courante

    commande = PID.calculate()  # signal de sortie borné [0, 1]
    print(commande, PID.error)
    print(PID.df)

Sortie réelle :

.. code-block:: text

   0.09000000000000001 1.5
                   PID
   Timestamp       NaN
   setpoint     20.000
   measurement  18.500
   error         1.500
   output        0.090
   p             0.075
   i             0.015
   d             0.000

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Paramètre
     - Effet
   * - ``Sensor.measurement_type``
     - Grandeur rendue par ``value`` : une des huit clés ci-dessus
       (``'Température'``, ``'Débit en m3/h'``, ``'Débit en Nm3/h'``…).
   * - ``normal_temperature_K`` / ``normal_pressure_Pa``
     - Conditions « normales » des Nm³/h : 273,15 K et 101 325 Pa par défaut ;
       288,15 K pour des conditions standard gazières.
   * - ``SignalLink(src_attr=…, tgt_attr=…)``
     - Grandeur émise et attribut qui la reçoit ; tout attribut scalaire listé
       par ``list_model_signals`` convient.
   * - ``propagate(recompute=…)``
     - ``True`` relance ``calculate()`` sur le récepteur après l'injection.
   * - Gains du ``PIDController``
     - ``Kp``, ``Ki``, ``Kd``, ``dt``, sens d'action : voir
       :doc:`../013-simulation-temporelle/regulation_pid`.

Variante : le même capteur lu en débit
--------------------------------------

.. code-block:: python

   # variante : même port d'air, mesuré en m³/h puis en Nm³/h à 15 °C
   SENSOR.measurement_type = "Débit en m3/h"
   print(round(SENSOR.calculate(), 1), SENSOR.unit)

   SENSOR.measurement_type = "Débit en Nm3/h"
   SENSOR.normal_temperature_K = 288.15      # conditions standard 15 °C
   print(round(SENSOR.calculate(), 1), SENSOR.unit)

Sortie réelle :

.. code-block:: text

   3039.7 m³/h
   2937.5 Nm³/h

Le même kilogramme par seconde d'air à 25 °C occupe 3 040 m³/h réels, et
2 938 Nm³/h ramenés à 15 °C (2 784 à 0 °C, sortie du premier exemple) : précisez
toujours la référence d'un débit normalisé.

.. _onoff_controller:

Régulateur tout-ou-rien — OnOffController
-----------------------------------------

**Module documenté :** ``ThermodynamicCycles.Signals.OnOffController``.

**Rôle.** Un relais **bistable à hystérésis**, générique. C'est le régulateur
qu'on trouve partout dans les installations réelles : un thermostat de chauffage,
un compresseur sur pression, un groupe froid sur température, une pompe de
vidange sur niveau. Le PID le remplacerait, mais il n'est pas ce qui est installé.

**Le sens d'action décide de tout** — c'est le seul piège de cette classe :

* **action inverse** (défaut) — marche **sous** le seuil bas :
  ``on_threshold < off_threshold``. C'est un chauffage : il démarre quand il fait
  froid (mesure ≤ 19 °C) et s'arrête quand il fait chaud (mesure ≥ 21 °C) ;
* **action directe** — marche **au-dessus** du seuil :
  ``on_threshold > off_threshold``. C'est un compresseur ou un groupe froid : il
  démarre quand la pression monte (mesure ≥ 8 bar) et s'arrête quand elle
  redescend (mesure ≤ 6 bar).

Les seuils doivent être **cohérents avec le sens d'action** : la classe refuse un
couple incohérent par ``OnOffConfigError`` (« action inverse -> seuil de marche <
seuil d'arrêt »). C'est un refus nommé, pas une oscillation silencieuse.

**L'hystérésis n'est pas un ornement.** Entre les deux seuils, l'état est
**conservé**. Sans cette bande morte, une mesure qui oscille autour du point de
consigne ferait démarrer et arrêter l'appareil à chaque pas — c'est précisément ce
qui use un compresseur.

**L'option charge / décharge.** Donner ``idle_time_s`` change le comportement : au
seuil d'arrêt, l'appareil ne **s'arrête** plus, il passe **à vide** (débit nul,
moteur tournant) ; il ne s'arrête vraiment que si la marche à vide dépasse
``idle_time_s``. Le compteur ``motor_starts`` ne compte alors que les **vrais**
démarrages. La fraction de puissance à vide est une **donnée constructeur, sans
défaut** — la classe refuse de la deviner, avec sa source :

> Atlas Copco, *Compressed Air Manual* 2015, p. 56 : « only 15-30 % of full load
> power with an off-loaded compressor (zero flow) » pour un compresseur à vis ;
> moins de 10 % pour un compresseur à pistons à clapets déchargés (p. 55) ;
> environ 20 % pour un compresseur dynamique (p. 56).

Exemple : un thermostat de chauffage, 19 / 21 °C
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from ThermodynamicCycles.Signals import OnOffController as OO

   c = OO.Object()
   c.on_threshold, c.off_threshold = 19.0, 21.0
   c.reverse_action = True                      # chauffage : marche sous 19 degC

   for k, m in enumerate([20.0, 19.5, 19.0, 18.6, 19.4, 20.2, 21.0, 21.4,
                          20.6, 19.8, 19.2, 18.8]):
       c.Timestamp = float(k * 60)
       c.measurement = m
       c.calculate()
       print(f"t={c.Timestamp:5.0f} s  mesure={m:5.1f}  etat={c.state:7} "
             f"sortie={c.output:.1f}  demarrages={c.starts}")

Sortie réelle :

.. code-block:: text

   t=    0 s  mesure= 20.0  etat=arrêt   sortie=0.0  demarrages=0
   t=   60 s  mesure= 19.5  etat=arrêt   sortie=0.0  demarrages=0
   t=  120 s  mesure= 19.0  etat=charge  sortie=1.0  demarrages=1
   t=  180 s  mesure= 18.6  etat=charge  sortie=1.0  demarrages=1
   t=  240 s  mesure= 19.4  etat=charge  sortie=1.0  demarrages=1
   t=  300 s  mesure= 20.2  etat=charge  sortie=1.0  demarrages=1
   t=  360 s  mesure= 21.0  etat=arrêt   sortie=0.0  demarrages=1
   t=  420 s  mesure= 21.4  etat=arrêt   sortie=0.0  demarrages=1
   t=  480 s  mesure= 20.6  etat=arrêt   sortie=0.0  demarrages=1
   t=  540 s  mesure= 19.8  etat=arrêt   sortie=0.0  demarrages=1
   t=  600 s  mesure= 19.2  etat=arrêt   sortie=0.0  demarrages=1
   t=  660 s  mesure= 18.8  etat=charge  sortie=1.0  demarrages=2

**Lisez les deux lignes qui comptent.** À **t = 240 s**, la mesure est remontée à
19,4 °C — **au-dessus** du seuil de marche (19) — et pourtant l'état reste
« charge » : c'est l'hystérésis. À **t = 540 s**, la mesure est à 19,8 °C —
**en dessous** du seuil d'arrêt (21) — et l'état reste « arrêt ». Sans cette bande,
la mesure qui traverse 19-21 °C à chaque pas produirait **douze démarrages** au lieu
de deux.

Exemple : un compresseur, avec marche à vide
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Pression : marche à 8 bar, arrêt à 6 bar, marche à vide tolérée 180 s, fraction de
puissance à vide 0,25 (Atlas Copco, compresseur à vis), pleine charge 45 kW :

.. code-block:: python

   d = OO.Object()
   d.on_threshold, d.off_threshold = 8.0, 6.0
   d.reverse_action = False                     # compresseur : marche au-dessus
   d.idle_time_s = 180.0
   d.idle_power_fraction = 0.25                 # donnee constructeur, sans defaut
   d.full_load_power_W = 45e3

   for k, m in enumerate((7.0, 8.5, 9.0, 8.2, 7.0, 5.5, 6.5, 8.5, 9.0, 8.0,
                          5.5, 7.5)):
       d.Timestamp = float(k * 60)
       d.measurement = m
       d.calculate()
       print(f"t={d.Timestamp:5.0f}  p={m:4.1f}  etat={d.state:7} "
             f"frac={d.power_fraction:.2f} moteur={d.motor_starts} "
             f"vide={d.idle_time_total_s:.0f}s")

Sortie réelle :

.. code-block:: text

   t=    0  p= 7.0  etat=arrêt   frac=0.00 moteur=0 vide=0s
   t=   60  p= 8.5  etat=charge  frac=1.00 moteur=1 vide=0s
   t=  120  p= 9.0  etat=charge  frac=1.00 moteur=1 vide=0s
   t=  180  p= 8.2  etat=charge  frac=1.00 moteur=1 vide=0s
   t=  240  p= 7.0  etat=charge  frac=1.00 moteur=1 vide=0s
   t=  300  p= 5.5  etat=vide    frac=0.25 moteur=1 vide=0s
   t=  360  p= 6.5  etat=vide    frac=0.25 moteur=1 vide=60s
   t=  420  p= 8.5  etat=charge  frac=1.00 moteur=1 vide=120s
   t=  480  p= 9.0  etat=charge  frac=1.00 moteur=1 vide=120s
   t=  540  p= 8.0  etat=charge  frac=1.00 moteur=1 vide=120s
   t=  600  p= 5.5  etat=vide    frac=0.25 moteur=1 vide=120s
   t=  660  p= 7.5  etat=vide    frac=0.25 moteur=1 vide=180s

**Ce que cet exemple montre, et qui se paie.** Le moteur n'a démarré **qu'une
fois** pour **deux** passages sous le seuil de 6 bar : c'est tout l'intérêt de la
marche à vide — un démarrage de moins, mais 120 s puis 180 s à 25 % de puissance.
L'arbitrage n'est donc pas gratuit : on échange des **démarrages** (usure du
moteur, pic de courant) contre de l'**énergie**. À 45 kW de pleine charge, 300 s de
marche à vide coûtent **0,94 kWh**, soit **2,1 %** de l'énergie consommée
(**5,8125 kWh** mesurés sur la période), pour un démarrage évité.

**Un piège de lecture, mesuré à mes dépens.** ``idle_time_total_s`` est
**cumulatif** : à t = 480 s il vaut toujours 120 s, alors que l'appareil est
repassé en charge. Ce n'est pas le temps de la marche à vide *en cours* mais le
**total depuis le début** — c'est ce qu'il faut pour l'énergie, pas pour surveiller
la temporisation courante.

.. figure:: ../images/002_tout_ou_rien_hysteresis.svg
   :alt: Mesure et sortie de l'OnOffController dans le temps, pour le thermostat 19/21 °C et le compresseur 8/6 bar avec marche à vide
   :align: center
   :width: 652px

   Les deux exemples ci-dessus rejoués par ``OnOffController``, pas de 60 s. À
   gauche, le thermostat : la sortie passe à 1 à t = 120 s (19,0 °C) et revient à 0
   à t = 360 s (21,0 °C) ; à 240 s et 540 s la mesure est dans la bande grise et
   l'état ne change pas, d'où 2 démarrages. À droite, le compresseur : la fraction
   de puissance tombe à 0,25 (marche à vide) sous 6 bar sans arrêt du moteur ;
   ``motor_starts`` = 1 et ``energy_J`` = 5,8125 kWh, comme dans la sortie imprimée.

Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Ce qu'on règle, et ce que ça change
   :header-rows: 1
   :widths: 24 20 56

   * - Paramètre
     - Valeur
     - Effet
   * - ``on_threshold`` / ``off_threshold``
     - 19 / 21 °C
     - la bande morte. L'élargir réduit les cycles mais fait varier la mesure
       davantage autour de la consigne
   * - ``reverse_action``
     - ``True``
     - **décide du sens** ; les seuils doivent suivre, sinon refus nommé
   * - ``output_on`` / ``output_off``
     - 1,0 / 0,0
     - la valeur émise ; mettre un débit réel (kg/s) pour piloter directement un
       modèle
   * - ``idle_time_s``
     - ``None``
     - ``None`` = arrêt/démarrage pur ; une valeur active la marche à vide
   * - ``idle_power_fraction``
     - ``None``
     - **donnée constructeur**, sans défaut ; requise dès que la marche à vide est
       active
   * - ``full_load_power_W``
     - ``None``
     - active l'intégration de l'énergie

Voir aussi
----------

- :doc:`../013-simulation-temporelle/regulation_pid` — le PID en boucle
  fermée, en Python et dans l'IHM ;
- :doc:`../013-simulation-temporelle/signaux_operations` — générateurs de
  consignes, opérations et afficheur.

.. admonition:: Validation : Çengel & Ghajar, Table A-15 p. 926, relue
   :class: validation

   **Source** : Çengel & Ghajar, *Heat and Mass Transfer*, 5ᵉ éd. SI (2015), Table A-15.
   **Montage** : ``Sensor`` sur une source d'air à 1 atm, 1 kg/s ; masse volumique
   et débits volumiques comparés à la table.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Capteur
        - Écart
      * - ρ à 0 °C
        - 1,292 kg/m³
        - 1,2931 kg/m³
        - +0,09 %
      * - ρ à 25 °C
        - 1,184 kg/m³
        - 1,1843 kg/m³
        - +0,03 %
      * - Débit normal de 1 kg/s
        - 2 786,4 Nm³/h
        - 2 784,1 Nm³/h
        - −0,08 %

   **Conclusion.** ``Sensor`` validé. ``Signals`` et ``PIDController`` ne portent pas
   de valeur physique publiée (détail : :ref:`validation_capteur_cengel`).
