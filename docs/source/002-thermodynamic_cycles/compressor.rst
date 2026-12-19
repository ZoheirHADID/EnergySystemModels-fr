.. _compressor:

Compresseur — Compressor
========================

.. figure:: ../images/schema_compressor.svg
   :alt: Schéma du compresseur
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

Le module ``Compressor`` modélise une compression polytropique. L'état d'entrée
n'est pas saisi directement sur le compresseur : il provient d'un composant amont
(``Source``, échangeur…) **connecté via** ``Fluid_connect(COMP.Inlet, amont.Outlet)``.
La consigne haute pression est donnée par ``HP_bar`` (ou ``Tcond_degC``).

Dans ce chapitre, les explications ``Source`` et ``Sink`` sont intégrées
directement avec les sections :

- **Source (entrée du compresseur)**
- **Puits (sortie du compresseur)**

Paramètres
----------

.. list-table::
   :header-rows: 1

   * - Attribut
     - Description
     - Unité
   * - ``Inlet``
     - Port d'entrée (rempli par ``Fluid_connect`` depuis l'amont)
     - —
   * - ``HP_bar``
     - Pression de refoulement imposée
     - bar
   * - ``Tcond_degC``
     - Alternative à ``HP_bar`` : température de condensation cible
     - °C
   * - ``eta_is``
     - Rendement isentropique (défaut 0,75)
     - —
   * - ``Tdischarge_target``
     - Température de refoulement cible (compresseur refroidi ; ignorée sinon)
     - °C
   * - ``allow_wet_discharge``
     - Accepte un refoulement humide (défaut ``False`` : refusé), voir
       :ref:`compresseur_fluide_sec`
     - —

Exemple
-------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Compressor import Compressor
    from ThermodynamicCycles.Connect import Fluid_connect

    # État d'entrée fourni par une Source
    SOURCE = Source.Object()
    SOURCE.Pi_bar = 1.01325
    SOURCE.Ti_degC = 25
    SOURCE.fluid = "air"
    SOURCE.F = 1                 # kg/s
    SOURCE.calculate()

    # Compresseur alimenté par la Source
    COMPRESSOR = Compressor.Object()
    Fluid_connect(COMPRESSOR.Inlet, SOURCE.Outlet)
    COMPRESSOR.HP_bar = 8              # pression de refoulement
    COMPRESSOR.Tdischarge_target = 80  # °C (compresseur refroidi)
    COMPRESSOR.calculate()

    print(COMPRESSOR.df)

Sortie réelle (``COMPRESSOR.df``) :

.. code-block:: text

                         Compressor
    Timestamp                  None
    comp_fluid                  air
    comp_F_kgs                    1
    Q_comp(KW)           321.109431
    Q_losses(KW)         266.775269
    HeatLossesRatio        0.830792
    Tis(°C)              261.805597
    To_is(°C)            261.805597
    H3is(kJ/kg)          665.268117
    T3ref(°C)            338.431681
    To(°C)                     80.0
    Ho(kJ/kg)            478.770206
    So(J/kg-K)             3.454806
    self.Outlet.P (bar)         8.0

Principaux résultats : puissance de compression ``Q_comp`` ≈ 321 kW, pertes
thermiques ``Q_losses`` ≈ 267 kW (compresseur refroidi, ``To`` ramenée à 80 °C),
et pression de refoulement ``Outlet.P`` = 8 bar.

.. note::
   Le compresseur ne définit pas ``Pi_bar``/``Ti_degC``/``F`` : ces grandeurs
   viennent du port ``Inlet`` connecté à l'amont. Sans ``Fluid_connect`` ni
   consigne ``HP_bar``/``Tcond_degC``, ``calculate()`` lève une erreur.

.. _compresseur_reutilise:

Étude de sensibilité : recalculer le même compresseur
-----------------------------------------------------

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Compressor import Compressor

    c = Compressor.Object()
    c.Inlet.fluid, c.Inlet.P, c.Inlet.F = "R134a", 3e5, 0.1
    c.Inlet.h = PropsSI("H", "P", 3e5, "T", 283.15, "R134a")         # 10 °C à l'aspiration

    for HP in (10, 15, 20, 10):
        c.HP_bar = HP
        c.calculate()
        print(f"{HP} bar : {c.F:.3f} kg/s   {c.Q_comp / 1000:.2f} kW")

    c.Q_comp = 5000                                                  # W : puissance saisie, le débit devient un résultat
    for HP in (10, 20):
        c.HP_bar = HP
        c.calculate()
        print(f"{HP} bar, puissance imposée : {c.F:.3f} kg/s   {c.Q_comp / 1000:.2f} kW")

    c.Q_comp, c.Inlet.F = None, 0.1                                  # retour au débit imposé
    c.calculate()
    print(f"{HP} bar, puissance libérée  : {c.F:.3f} kg/s   {c.Q_comp / 1000:.2f} kW")

Sortie réelle :

.. code-block:: text

    10 bar : 0.100 kg/s   3.51 kW
    15 bar : 0.100 kg/s   4.70 kW
    20 bar : 0.100 kg/s   5.53 kW
    10 bar : 0.100 kg/s   3.51 kW
    10 bar, puissance imposée : 0.143 kg/s   5.00 kW
    20 bar, puissance imposée : 0.090 kg/s   5.00 kW
    20 bar, puissance libérée  : 0.100 kg/s   5.53 kW

* **Ce que vous laissez vide est recalculé** à chaque fois : la puissance suit la pression, et 10 bar redonne 3,51 kW.
* **Ce que vous saisissez reste imposé** : avec ``Q_comp`` donné, c'est le débit qui change. Remettez ``Q_comp`` à ``None`` et
  redonnez le débit pour revenir en arrière.

**Version requise : 202612100013.** Avant, le premier résultat restait imposé au calcul suivant : 5,53 kW au lieu de 3,51 en
passant de 20 à 10 bar. Refaites les études de sensibilité antérieures menées sur un seul objet.

.. _compresseur_fluide_sec:

Pompe à chaleur haute température : quelle surchauffe à l'aspiration
--------------------------------------------------------------------

**À quoi ça sert.** Avec certains fluides (R245fa, R600a, isopentane), la vapeur peut
condenser **pendant** la compression. Les gouttes abîment la machine. Il faut surchauffer
assez à l'aspiration. Le bloc calcule la surchauffe minimale.

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from scipy.optimize import brentq
    from ThermodynamicCycles.Compressor import Compressor

    def compresseur(fluide, T_evap, T_cond, surchauffe, rendement, humide=False):
        """Compresseur d'une pompe à chaleur, 1 kg/s. Températures en °C, surchauffe en K."""
        P = PropsSI("P", "T", T_evap + 273.15, "Q", 1, fluide)
        c = Compressor.Object()
        c.Inlet.fluid, c.Inlet.F = fluide, 1.0
        c.Inlet.h = PropsSI("H", "P", P, "T", T_evap + surchauffe + 273.15, fluide)
        c.Inlet.P = P
        c.Tcond_degC, c.eta_is, c.allow_wet_discharge = T_cond, rendement, humide
        c.calculate()
        return c

    def surchauffe_minimale(fluide, T_evap, T_cond, rendement):
        """Surchauffe (K) qui amène le refoulement juste sur la courbe de rosée."""
        rosee = PropsSI("H", "T", T_cond + 273.15, "Q", 1, fluide)
        marge = lambda s: compresseur(fluide, T_evap, T_cond, s, rendement, humide=True).Ho - rosee
        return 0.0 if marge(0.01) > 0 else brentq(marge, 0.01, 60)

    print("évaporation 45 °C, condensation 95 °C")
    print("rendement isentropique                 0.65   0.75   0.85")
    for fluide in ("R134a", "R600a", "R245fa", "Isopentane"):
        valeurs = [surchauffe_minimale(fluide, 45, 95, r) for r in (0.65, 0.75, 0.85)]
        print(f"{fluide:10s} surchauffe minimale (K) : " + "   ".join(f"{v:4.1f}" for v in valeurs))

Sortie réelle :

.. code-block:: text

    évaporation 45 °C, condensation 95 °C
    rendement isentropique                 0.65   0.75   0.85
    R134a      surchauffe minimale (K) :  0.0    0.0    0.0
    R600a      surchauffe minimale (K) :  0.0    1.8    4.6
    R245fa     surchauffe minimale (K) :  0.0    2.2    5.5
    Isopentane surchauffe minimale (K) :  5.1    9.4   12.7

* **R134a** : aucun risque, quelle que soit la surchauffe.
* **Un meilleur compresseur demande plus de surchauffe** : il échauffe moins la vapeur.
* **Isopentane** : 9 K à 0,75. L'évaporateur seul les donne mal : prévoyez un échangeur entre
  le liquide et l'aspiration.
* C'est un minimum de calcul. Ajoutez une marge pour la régulation.

**Personnaliser** : fluide, températures d'évaporation et de condensation, rendement
isentropique du constructeur.

Variante : refus, ou accord explicite
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Par défaut, le compresseur refuse ce régime. ``allow_wet_discharge = True`` l'accepte, et
``discharge_quality`` donne le titre au refoulement (``None`` si la vapeur est sèche).

.. code-block:: python

    from ThermodynamicCycles.Compressor.Compressor import WetDischargeError

    # variante : R245fa, 45 / 105 °C, compresseur à 0,85
    for surchauffe in (5, 10):
        try:
            c = compresseur("R245fa", 45, 105, surchauffe, 0.85)
            print(f"surchauffe {surchauffe} K : refoulement à {c.To - 273.15:.1f} °C, {c.Q_comp / 1000:.1f} kW")
        except WetDischargeError as e:
            print(f"surchauffe {surchauffe} K, refusé :", e)

    c = compresseur("R245fa", 45, 105, 5, 0.85, humide=True)
    print(f"accepté : titre {c.discharge_quality:.3f}, soit {100 * (1 - c.discharge_quality):.1f} % de liquide, {c.Q_comp / 1000:.1f} kW")

Sortie réelle :

.. code-block:: text

    surchauffe 5 K, refusé : Refoulement adiabatique diphasique (titre 0.9862) a 14.117 bar (R245fa, eta_is 0.850) : compression humide. Augmenter la surchauffe a l'aspiration, ou accepter explicitement ce regime (allow_wet_discharge = True).
    surchauffe 10 K : refoulement à 108.0 °C, 33.9 kW
    accepté : titre 0.986, soit 1.4 % de liquide, 33.0 kW

N'acceptez que pour chiffrer un écart. Le rendement d'un catalogue ne vaut pas pour une vapeur
qui condense en route. Dans l'interface, le même choix existe sur les nœuds du compresseur et
du groupe froid.

.. _pac_haute_temperature_fluide:

Choisir le fluide d'une pompe à chaleur haute température
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Deux chiffres décident : le **COP** (la facture) et la **chaleur par m³ aspiré** (la taille du
compresseur). À la suite du premier exemple :

.. code-block:: python

    from ThermodynamicCycles.Chiller import Object as Chiller

    def surchauffe_utile(fluide, T_evap, T_cond, rendement, marge=5):
        """Surchauffe (K) : au moins « marge » à l'aspiration, et « marge » au-dessus de la rosée au refoulement."""
        ecart = lambda s: compresseur(fluide, T_evap, T_cond, s, rendement, humide=True).To - 273.15 - T_cond - marge
        return marge if ecart(marge) > 0 else brentq(ecart, marge, 60)

    def pac(fluide, T_evap, T_cond, rendement=0.70, sous_refroidissement=5):
        """COP, chaleur par m³ aspiré (kJ/m³), pressions (bar), surchauffe (K), refoulement (°C)."""
        s = surchauffe_utile(fluide, T_evap, T_cond, rendement)
        c = Chiller(fluide, dict(Ti_degC=T_evap, surchauff=s, F=1.0),
                    dict(Tcond_degC=T_cond, eta_is=rendement, Tdischarge_target=None),
                    dict(subcooling=sous_refroidissement))
        c.calculate_cycle()
        entree, sortie = c.COMP.Inlet, c.COMP.Outlet
        return c.COP, c.Q_condTot * entree.rho / 1000, entree.P / 1e5, sortie.P / 1e5, s, sortie.T - 273.15

    def tableau(T_evap, T_cond, fluides):
        print(f"{T_evap} / {T_cond} °C     COP   kJ/m3   évap (bar)  cond (bar)  surchauffe (K)  refoulement (°C)")
        for f in fluides:
            cop, volumique, p1, p2, s, t2 = pac(f, T_evap, T_cond)
            print(f"{f:12s}   {cop:4.2f}   {volumique:5.0f}   {p1:6.1f}      {p2:6.1f}       {s:6.1f}         {t2:6.1f}")

    FLUIDES = ("R1233zd(E)", "R245fa", "R600", "R601", "R365mfc", "R1336mzz(Z)", "Novec649", "R1234ze(Z)")
    tableau(60, 130, FLUIDES)

Sortie réelle :

.. code-block:: text

    60 / 130 °C     COP   kJ/m3   évap (bar)  cond (bar)  surchauffe (K)  refoulement (°C)
    R1233zd(E)     3.07    2599      3.9        19.1          5.0          136.6
    R245fa         2.85    2850      4.6        23.5          6.6          135.0
    R600           2.80    3349      6.4        26.3          7.5          135.0
    R601           3.27    1605      2.1        11.0         18.3          135.0
    R365mfc        3.21    1536      2.0        11.4         21.1          135.0
    R1336mzz(Z)    3.07    1739      2.4        13.5         17.8          135.0
    Novec649       3.03    1064      1.5         8.8         40.9          135.0
    R1234ze(Z)     2.94    3183      5.2        24.5          5.0          141.4

* **Aucun fluide ne gagne sur les deux.** Le R601 (pentane) a le meilleur COP, mais demande un
  compresseur deux fois plus gros que le R600. Les deux sont inflammables.
* **R1233zd(E)** : meilleur COP que le R245fa, volume proche, peu de surchauffe.
* **Novec649** : 41 K de surchauffe, donc un échangeur interne entre le liquide et l'aspiration.

**Personnaliser** : températures de saturation, ``rendement``, ``sous_refroidissement``, ``marge``.
Ce sont les températures du fluide : comptez le pincement des échangeurs, par exemple 5 K.

.. code-block:: python

    # variante : source plus chaude, 80 °C au lieu de 60
    tableau(80, 130, ("R1233zd(E)", "R1336mzz(Z)"))

    # cas refusé : condensation au-dessus de la température critique du R245fa
    try:
        pac("R245fa", 90, 160)
    except ValueError as refus:
        print(f"refusé (critique à {PropsSI('Tcrit', 'R245fa') - 273.15:.0f} °C) :", str(refus)[:110])

Sortie réelle :

.. code-block:: text

    80 / 130 °C     COP   kJ/m3   évap (bar)  cond (bar)  surchauffe (K)  refoulement (°C)
    R1233zd(E)     4.54    4328      6.6        19.1          5.0          136.1
    R1336mzz(Z)    4.60    3054      4.3        13.5         14.4          135.0
    refusé (critique à 154 °C) : Temperature to QT_flash [433.15 K] may not be above the numerical critical point of 427.009989695593 K

* **20 K de moins à franchir : COP de 3,1 à 4,5.** Cherchez la source la plus chaude avant de
  comparer les fluides.
* **Certains fluides n'ont pas de conductivité ou de viscosité** dans CoolProp, dont le R1233zd(E).
  Le cycle se calcule ; une perte de charge ou un échangeur à calandre calculé par sa géométrie est refusé. Une version de la
  bibliothèque antérieure à décembre 2026 refuse aussi le cycle : mettez-la à jour.

.. admonition:: Validation : huit fluides à 60 / 130 °C, Arpagaus et al. 2018, table 9
   :class: validation

   **Source.** Même article que ci-dessous, table 9, p. 26 du manuscrit accepté, relue.

   **Montage.** Un étage, rendement isentropique 0,7, sous-refroidissement 5 K. La surchauffe est
   calculée par l'exemple, pas recopiée.

   .. list-table::
      :header-rows: 1

      * - Fluide
        - COP attendu
        - COP modèle
        - Écart
        - kJ/m³ attendu
        - kJ/m³ modèle
        - Écart
      * - R1233zd(E)
        - 3,07
        - 3,07
        - 0
        - 2 594
        - 2 599
        - +0,2 %
      * - R601
        - 3,27
        - 3,27
        - 0
        - 1 604
        - 1 605
        - +0,1 %
      * - R365mfc
        - 3,21
        - 3,21
        - 0
        - 1 536
        - 1 536
        - 0
      * - Novec649
        - 3,03
        - 3,03
        - 0
        - 1 064
        - 1 064
        - 0
      * - R245fa
        - 2,82
        - 2,85
        - +1,1 %
        - 2 808
        - 2 850
        - +1,5 %
      * - R600
        - 2,76
        - 2,80
        - +1,4 %
        - 3 284
        - 3 349
        - +2,0 %
      * - R1336mzz(Z)
        - 3,11
        - 3,07
        - −1,3 %
        - 1 779
        - 1 739
        - −2,2 %
      * - R1234ze(Z)
        - 3,06
        - 2,94
        - −3,9 %
        - 3 426
        - 3 183
        - −7,1 %

   **Ce que disent les chiffres.** Pour le R245fa et le R600, l'article garde 5 K à l'aspiration et
   accepte 3 K au refoulement ; l'exemple en demande 5. Pour le R1336mzz(Z), la surchauffe calculée est de
   17,8 K contre 20,9 publiés. Pour le R1234ze(Z), les pressions concordent mais le refoulement est à
   141 °C contre 151 : les propriétés du fluide diffèrent sans doute entre les deux calculs, et rien
   ne dit lesquelles sont justes.

   **Conclusion.** Le classement par COP est fiable, sauf pour le R1234ze(Z). Ce sont deux calculs, pas
   des essais : pertes de charge, échangeurs et compresseur réel ne sont pas contrôlés.

.. _validation_compresseur_fluide_sec:

Contrôle : surchauffes publiées pour le R600
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    # Arpagaus et al. 2018, section 4, p. 23 du manuscrit : R600, compression isentropique
    for T_evap, T_cond, publie in ((0, 50, 5), (0, 125, 18), (40, 125, 14)):
        print(f"R600, {T_evap} / {T_cond} °C : {surchauffe_minimale('R600', T_evap, T_cond, 1.0):.1f} K (publié {publie})")

Sortie réelle :

.. code-block:: text

    R600, 0 / 50 °C : 5.2 K (publié 5)
    R600, 0 / 125 °C : 17.4 K (publié 18)
    R600, 40 / 125 °C : 13.7 K (publié 14)

.. admonition:: Validation : surchauffe minimale, Arpagaus et al. 2018
   :class: validation

   **Source.** Arpagaus, Bless, Uhlmann, Schiffmann et Bertsch, *High temperature heat pumps*,
   Energy 152 (2018) 985-1010, section 4, p. 23 du manuscrit accepté.

   **Montage.** Butane (R600), compression isentropique, trois couples de températures.

   .. list-table::
      :header-rows: 1

      * - Évaporation / condensation
        - Attendu
        - Modèle
        - Écart
      * - 0 / 50 °C
        - 5 K
        - 5,2 K
        - +0,2 K
      * - 0 / 125 °C
        - 18 K
        - 17,4 K
        - −0,6 K
      * - 40 / 125 °C
        - 14 K
        - 13,7 K
        - −0,3 K

   **Ce que disent les chiffres.** L'article arrondit au kelvin ; l'écart reste sous 1 K.

   **Conclusion.** La limite de compression sèche est retrouvée. Ce sont des calculs, pas des
   essais : l'huile, les échanges dans la machine et le régime transitoire ne sont pas contrôlés.
   L'article ne précise pas le rendement des deux premiers cas ; il est supposé de 1, comme pour
   le troisième.

Exemple graphique avec PyqtSimulator
------------------------------------

Le même modèle peut être utilisé dans l'interface graphique PyqtSimulator. Le
lancement du module se fait simplement avec l'import suivant :

.. code-block:: python

   from PyqtSimulator import main

En pratique, cet import lance l'application et ouvre l'éditeur de schéma où
vous pouvez placer une ``Source``, connecter un ``Compresseur`` puis visualiser
les résultats dans la fenêtre de configuration.

.. note::
  Insérez ici la capture de la simulation PyqtSimulator lorsque l'image sera
  fournie. La page sera mise à jour avec la figure correspondante.

Source (entrée du compresseur)
------------------------------

En pratique, l'entrée du compresseur est fournie par un composant amont. Le cas
le plus courant est une ``Source`` qui calcule un état thermodynamique cohérent
(pression, température, enthalpie, débit) avant de l'envoyer vers
``COMPRESSOR.Inlet`` via ``Fluid_connect``.

Exemple détaillé de préparation d'entrée :

.. code-block:: python

    from ThermodynamicCycles.Source import Source

    SOURCE = Source.Object()
    SOURCE.Pi_bar = 1.01325
    SOURCE.Ti_degC = 25          # température d'entrée obligatoire
    SOURCE.fluid = "air"
    SOURCE.F = 1                 # débit massique [kg/s]
    SOURCE.calculate()

    print(SOURCE.df)

Sortie réelle (``SOURCE.df``) :

.. code-block:: text

                                Source
    Timestamp      2026-07-04 23:33:33
    fluid                          air
    Ti_degC                       25.0
    Pi_bar                        1.01
    F_Sm3h                      2937.5
    F_Nm3h                 2784.081453
    F_m3h                       3039.7
    F_kgh                         3600
    F_kgs                            1
    F_m3s                        0.844
    F_Sm3s                       0.816
    self.Outlet.h        424436.043917

Le DataFrame de préparation contient : ``Ti_degC`` [°C], ``Pi_bar`` [bar], les
débits (Sm³/h, Nm³/h, m³/h, kg/h, kg/s, m³/s, Sm³/s) et ``Outlet.h`` [J/kg].

.. note::
   ``SOURCE.Ti_degC`` est obligatoire : sans elle, ``calculate()`` lève une
   ``TypeError`` (température à ``None``).

Paramètres de fluide et de débit utilisables en entrée
------------------------------------------------------

**Fluides disponibles dans CoolProp**

**Fluides purs courants :**

- ``'Water'`` - Eau
- ``'Air'`` - Air
- ``'Ammonia'`` (ou ``'NH3'``) - Ammoniac
- ``'CO2'`` (ou ``'CarbonDioxide'``) - Dioxyde de carbone
- ``'Nitrogen'`` (ou ``'N2'``) - Azote
- ``'Oxygen'`` (ou ``'O2'``) - Oxygène
- ``'Hydrogen'`` (ou ``'H2'``) - Hydrogène
- ``'Methane'`` - Méthane
- ``'Propane'`` - Propane
- ``'n-Butane'`` - n-Butane
- ``'IsoButane'`` - Isobutane

**Frigorigènes HFC :**

- ``'R134a'`` - 1,1,1,2-Tétrafluoroéthane
- ``'R32'`` - Difluorométhane
- ``'R125'`` - Pentafluoroéthane
- ``'R143a'`` - 1,1,1-Trifluoroéthane
- ``'R152a'`` - 1,1-Difluoroéthane
- ``'R404A'`` - Mélange (R125/143a/134a)
- ``'R407C'`` - Mélange (R32/125/134a)
- ``'R410A'`` - Mélange (R32/125)
- ``'R507A'`` - Mélange (R125/143a)

**Frigorigènes naturels et autres :**

- ``'R290'`` (ou ``'Propane'``) - Propane
- ``'R600a'`` (ou ``'IsoButane'``) - Isobutane
- ``'R717'`` (ou ``'Ammonia'``) - Ammoniac
- ``'R744'`` (ou ``'CO2'``) - Dioxyde de carbone
- ``'R1234yf'`` - 2,3,3,3-Tétrafluoropropène
- ``'R1234ze(E)'`` - trans-1,3,3,3-Tétrafluoropropène

**Fluides industriels :**

- ``'Toluene'`` - Toluène
- ``'Ethanol'`` - Éthanol
- ``'Acetone'`` - Acétone
- ``'Methanol'`` - Méthanol

.. note::
   Liste complète des fluides :
   http://www.coolprop.org/fluid_properties/PurePseudoPure.html

**Types de débits disponibles** :

- ``F`` : débit massique [kg/s]
- ``F_kgh`` : débit massique [kg/h]
- ``F_Sm3s`` / ``F_Sm3h`` : débit volumique standard [Sm³/s] / [Sm³/h]
- ``F_Nm3s`` / ``F_Nm3h`` : débit volumique normal [Nm³/s] / [Nm³/h]
- ``F_m3s`` / ``F_m3h`` : débit volumique aux conditions d'entrée [m³/s] / [m³/h]

Équations de préparation d'entrée
---------------------------------

Le calcul d'entrée (source amont) repose sur CoolProp et convertit les débits
vers un débit massique, puis calcule l'enthalpie de l'état transmis au
compresseur.

- Débit massique à partir de Sm³/h :

  .. math::
    \dot{m} = \frac{F_{Sm3h}}{3600} \cdot \rho(P_{std}, T_{std})

- Débit massique à partir de Nm³/h :

  .. math::
    \dot{m} = \frac{F_{Nm3h}}{3600} \cdot \rho(P_{std}, T_{norm})

- Débit massique à partir de m³/s :

  .. math::
    \dot{m} = F_{m3s} \cdot \rho(P_{in}, T_{in})

- Enthalpie de l'état transmis :

  .. math::
    h_{out} = \text{PropsSI}('H', 'P', P_{out}, 'T', T_{in}, \text{fluid})

- Qualité du fluide :

  .. math::
    Q = 1 - \frac{H_v - h_{out}}{H_v - H_l}

avec : :math:`\rho` densité, :math:`P_{std}/T_{std}` conditions standards,
:math:`P_{norm}/T_{norm}` conditions normales, et :math:`P_{in}/T_{in}`
conditions d'entrée.

Puits (sortie du compresseur)
-----------------------------

En aval du compresseur, un ``Sink`` termine la ligne de fluide. Il reçoit
l'état de sortie du compresseur via ``Fluid_connect`` et calcule les grandeurs
de bilan (débits, puissance enthalpique, état de phase, température).

Exemple :

.. code-block:: python

    from ThermodynamicCycles.Sink import Sink
    # from ThermodynamicCycles.Connect import Fluid_connect

    SINK = Sink.Object()

    # État d'entrée (normalement : Fluid_connect(SINK.Inlet, COMPRESSOR.Outlet))
    SINK.Inlet.fluid = "air"
    SINK.Inlet.F = 0.334        # kg/s
    SINK.Inlet.P = 101325       # Pa
    SINK.Inlet.h = 420000       # J/kg

    SINK.calculate()

    print(SINK.df)
    print(SINK.To_degC)

Sortie réelle :

.. code-block:: text

                                  Sink
    Timestamp      2026-07-04 23:50:41
    fluid                          air
    F_kgs                        0.334
    Inlet.P(Pa)                 101325
    Inlet.P(bar)                   1.0
    Inlet.h(J/kg)               420000
    H(W)                      140280.0
    fluid_quality                vapor
    Q                         2.050715
    D (kg/m3)                      1.2
    F_Sm3h                       981.0
    F_m3h                       1000.0
    F_kgh                       1202.0

    20.59143900300944

Le ``Sink`` calcule notamment :

- la puissance enthalpique : :math:`H = \dot{m} \times h`,
- la température de sortie ``To_degC``,
- les débits volumiques équivalents,
- l'indicateur d'état ``fluid_quality``.

Pour l'air, ``fluid_quality`` vaut généralement ``vapor`` (``Q > 1``), ce qui
est normal pour un gaz permanent.

Compresseur à cylindrée — Compressor_m
--------------------------------------

**À quoi ça sert.** ``ThermodynamicCycles.Compressor.Compressor_m`` décrit un
compresseur **à piston ou à vis dont on connaît la cylindrée**. Contrairement à
``Compressor``, le débit n'est pas celui de l'amont : il est **imposé par la
machine**, à partir de sa cylindrée, de sa vitesse et de la masse volumique
aspirée. Les deux rendements dépendent du taux de compression
:math:`\tau = HP / P_{asp}` :

.. math::

   \eta_{vol} = a_0 - a_1\,\tau, \qquad
   \eta_{is} = K_1 + \frac{K_2}{\tau} + \frac{K_3}{\tau^2}

.. math::

   N = 60\,\frac{f}{p}\ \text{(tr/min)}, \qquad
   \dot m = \eta_{vol}\cdot cyl\cdot\frac{N}{60}\cdot\rho_{asp}

Dans ``PyqtSimulator``, c'est le nœud « Compresseur volumetrique » (sans accent
— à ne pas confondre avec « Compresseur volumétrique », qui est
``VolumetricCompressor`` ci-dessous ; les deux portent la même icône).

.. code-block:: python

    import contextlib, io
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Compressor import Compressor_m
    from ThermodynamicCycles.Connect import Fluid_connect

    # Aspiration : R134a à 2 bar et 0 °C (vapeur surchauffée d'environ 10 K)
    ASP = Source.Object()
    ASP.fluid = "R134a"
    ASP.Pi_bar = 2.0
    ASP.Ti_degC = 0
    ASP.F = 0.1                   # kg/s — remplacé par le débit de la cylindrée, voir plus bas
    with contextlib.redirect_stdout(io.StringIO()):
        ASP.calculate()

    CM = Compressor_m.Object()
    Fluid_connect(CM.Inlet, ASP.Outlet)
    CM.HP = 10e5                  # Pa, pression de refoulement
    CM.cyl = 0.0005               # m3 balayés par tour (0,5 L)
    CM.Tdischarge_target = None   # compresseur non refroidi (adiabatique)
    CM.calculate()                # n'imprime plus rien (depuis le 28/09/2026)

    print(CM.df.drop("Timestamp"))
    print(f"Débit imposé par la machine : {CM.F:.4f} kg/s (la source annonçait {ASP.F} kg/s)")
    print(f"Port d'entrée : {CM.Inlet.F:.4f} kg/s ; débit amont remplacé : {CM.F_upstream} kg/s")

Sortie réelle :

.. code-block:: text

                               Compressor_m
    Fluid                             R134a
    eta_is                           0.7943
    VolEff                             0.76
    Taux                                5.0
    F (kg/s)                         0.1813
    F_amont remplace (kg/s)             0.1
    VitesseDeRotation (tr/min)       3000.0
    Inlet.P (bar)                       2.0
    HP (bar)                           10.0
    To_ref (C)                        63.91
    Tdischarge_target (C)       adiabatique
    Pu (W)                           8056.8
    Q_losses (W)                        0.0
    Pth (W)                          6399.8
    Pel (W)                          8056.8
    Débit imposé par la machine : 0.1813 kg/s (la source annonçait 0.1 kg/s)
    Port d'entrée : 0.1813 kg/s ; débit amont remplacé : 0.1 kg/s

Au taux de 5, le rendement volumétrique tombe à 0,76 : sur 25 L/s balayés, seuls
19 L/s de vapeur sont réellement aspirés. ``Pth`` est la puissance isentropique,
``Pu = Pth / eta_is`` la puissance transmise au gaz ; avec ``MecEff = 1`` (défaut)
``Pel`` lui est égale.

Personnaliser Compressor_m
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 24 46 30

   * - Attribut
     - Effet
     - Défaut / plage
   * - ``HP``
     - Pression de refoulement, en **Pa** (pas en bar)
     - 15e5 Pa
   * - ``cyl``
     - Volume balayé par tour
     - 0,02 m³ ; 1e-4 à 1e-2 en froid
   * - ``f``, ``p``
     - Fréquence d'alimentation et nombre de paires de pôles : :math:`N = 60 f/p`
     - 50 Hz, 1 (3000 tr/min)
   * - ``a0``, ``a1``
     - Loi de rendement volumétrique :math:`a_0 - a_1\tau`
     - piston 0,95 / 0,038 ; vis 0,9 / 0,008
   * - ``K1``, ``K2``, ``K3``
     - Loi de rendement isentropique en :math:`1/\tau`
     - 0,8 / 0,0037 / −0,16
   * - ``eta_lim``, ``eta_max``, ``t_max``
     - Alternative aux ``K`` : rendement asymptotique, rendement maximal et taux
       où il est atteint ; les trois doivent être renseignés
     - ``None``
   * - ``MecEff``
     - Rendement mécanique : ``Pel = Pth / (eta_is · MecEff)``
     - 1 (le nœud IHM propose 0,7)
   * - ``Tdischarge_target``
     - Température de refoulement d'un compresseur **refroidi** ; ``None``, ou une
       valeur supérieure à ``To_ref``, donne un compresseur adiabatique
     - 80 °C

.. code-block:: python

    # variante : même machine, refoulement à 14 bar au lieu de 10
    CM14 = Compressor_m.Object()
    Fluid_connect(CM14.Inlet, ASP.Outlet)
    CM14.HP = 14e5
    CM14.cyl = 0.0005
    CM14.Tdischarge_target = None
    CM14.calculate()
    print(f"Taux {CM.Taux:.1f} -> {CM14.Taux:.1f}")
    print(f"Rendement volumétrique {CM.VolEff:.3f} -> {CM14.VolEff:.3f}")
    print(f"Débit {CM.F:.4f} -> {CM14.F:.4f} kg/s")
    print(f"Puissance {CM.Pel/1000:.2f} -> {CM14.Pel/1000:.2f} kW")

Sortie réelle :

.. code-block:: text

    Taux 5.0 -> 7.0
    Rendement volumétrique 0.760 -> 0.684
    Débit 0.1813 -> 0.1632 kg/s
    Puissance 8.06 -> 8.77 kW

.. warning::

   - **Le débit est imposé par la cylindrée**, pas par l'amont. Depuis le
     28/09/2026, ``calculate()`` aligne ``Inlet.F`` sur ce débit (le bilan de
     masse du composant est tenu) et garde le débit que portait le port
     d'entrée dans ``CM.F_upstream`` et dans la ligne ``F_amont remplace`` du
     ``df`` : l'écart se lit, il n'est plus silencieux. La source amont, elle,
     n'est pas modifiée ; c'est à vous de l'accorder.
   - ``calculate()`` n'imprime plus ses résultats intermédiaires (il en
     imprimait 9 lignes jusqu'au 28/09/2026).
   - Au-delà de :math:`	au = a_0/a_1` (25 avec les défauts), le rendement
     volumétrique deviendrait négatif : ``calculate()`` lève désormais
     ``ValueError`` au lieu de rendre un débit négatif.

Compresseur à rapport volumétrique — VolumetricCompressor
---------------------------------------------------------

**À quoi ça sert.** ``ThermodynamicCycles.Compressor.VolumetricCompressor``
représente les machines à **lumières fixes** (vis, lobes, spiro-orbital,
palettes) : elles compriment toujours dans le même rapport de volume
``Rv = V1/V2``, quelle que soit la pression du réseau. Si ``Rv`` ne correspond
pas au taux demandé, la fin de compression interne ``P_i`` diffère de la pression
aval ``P_b`` et un transvasement irréversible coûte du travail (Destoop,
*Techniques de l'Ingénieur* B 4 220) :

.. math::

   w_{ind} = (h_i - h_a) + v_2\,(P_b - P_i), \qquad
   \eta_{th} = \frac{h_{is,b} - h_a}{w_{ind}}, \qquad
   P_{arbre} = \dot m\,\frac{w_{ind}}{\varepsilon_s}

avec :math:`\dot m = \varepsilon_v\,V_s\,f_{rotor}\,\rho_a`. Avec ``Rv = None``
(défaut), la machine est supposée **à clapets**, donc toujours adaptée
(:math:`\eta_{th} = 1`). Le modèle calcule aussi ``Rv_optimal``, le rapport qui
adapterait la machine au point demandé. Nœud IHM : « Compresseur volumétrique ».

.. code-block:: python

    from ThermodynamicCycles.Compressor import VolumetricCompressor

    # Air atmosphérique aspiré à 20 °C, refoulé à 8 bar abs
    AIR = Source.Object()
    AIR.fluid = "air"
    AIR.Pi_bar = 1.0
    AIR.Ti_degC = 20
    AIR.F = 0.1
    with contextlib.redirect_stdout(io.StringIO()):
        AIR.calculate()

    VIS = VolumetricCompressor.Object()
    Fluid_connect(VIS.Inlet, AIR.Outlet)
    VIS.Outlet.P = 8e5        # Pa : pression du réseau, à imposer
    VIS.V_s = 0.002           # m3 par tour du rotor
    VIS.f_rotor = 50.0        # Hz
    VIS.epsilon_v = 0.9       # rendement volumétrique (donnée constructeur)
    VIS.epsilon_s = 0.8       # autres pertes
    VIS.Rv = 3.0              # vis construite pour un taux plus faible
    VIS.calculate()

    print(VIS.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                   VolumetricCompressor
    fluid                           air
    f_rotor_Hz                     50.0
    V_s_m3                        0.002
    V_dot_m3h                     324.0
    m_flow_kgs                 0.106994
    F_upstream_kgs                  0.1
    Ti_degC                        20.0
    Tiso_degC                255.037315
    To_degC                  332.932629
    P_ext_kW                  34.273673
    Pa_bar                          1.0
    Pb_bar                          8.0
    Rv                              3.0
    Rv_optimal                 4.426114
    Pi_bar                     4.652844
    eta_th                     0.931948
    regime             sous-compression
    Q_losses_W                      0.0

La vis de ``Rv = 3`` n'atteint que ``Pi_bar`` ≈ 4,65 bar en fin de compression
interne ; l'air du réseau à 8 bar reflue dans la cellule à l'ouverture de la
lumière (**sous-compression**) et le rendement théorique tombe à 0,93. Le
rapport qui adapterait la machine est ``Rv_optimal`` ≈ 4,43.

Personnaliser VolumetricCompressor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 50 28

   * - Attribut
     - Effet
     - Défaut / plage
   * - ``Outlet.P``
     - Pression de refoulement (Pa) — obligatoire
     - —
   * - ``V_s``, ``f_rotor``
     - Volume par tour et fréquence : fixent le débit volumique aspiré
     - 1e-4 m³, 50 Hz
   * - ``epsilon_v``
     - Rendement volumétrique : **donnée d'entrée**, le modèle ne calcule pas les fuites
     - 1,0 ; 0,8 à 0,95 pour une vis
   * - ``epsilon_s``
     - Rendement couvrant les pertes autres que l'inadaptation de ``Rv``
     - 0,7
   * - ``Rv``
     - Rapport volumétrique interne ; ``None`` = machine à clapets, toujours adaptée
     - ``None`` ; 2 à 5 pour une vis d'air
   * - sorties
     - ``m_flow``, ``P_ext`` (W), ``P_i``, ``Rv_optimal``, ``eta_th``, ``regime``
       (``adapte`` / ``sous-compression`` / ``sur-compression``)
     - —

.. code-block:: python

    # variante : balayer Rv de part et d'autre du point d'adaptation
    for rv in (None, 3.0, 4.43, 6.0):
        V = VolumetricCompressor.Object()
        Fluid_connect(V.Inlet, AIR.Outlet)
        V.Outlet.P = 8e5
        V.V_s, V.f_rotor, V.epsilon_v, V.epsilon_s = 0.002, 50.0, 0.9, 0.8
        V.Rv = rv
        V.calculate()
        print(f"Rv = {str(rv):>5} : P_i = {V.P_i/1e5:5.2f} bar, eta_th = {V.eta_th:.3f}, "
              f"P_arbre = {V.P_ext/1000:.2f} kW, {V.regime}")

Sortie réelle :

.. code-block:: text

    Rv =  None : P_i =  8.00 bar, eta_th = 1.000, P_arbre = 31.94 kW, adapte
    Rv =   3.0 : P_i =  4.65 bar, eta_th = 0.932, P_arbre = 34.27 kW, sous-compression
    Rv =  4.43 : P_i =  8.01 bar, eta_th = 1.000, P_arbre = 31.94 kW, adapte
    Rv =   6.0 : P_i = 12.21 bar, eta_th = 0.963, P_arbre = 33.18 kW, sur-compression

L'optimum est plat : près de ``Rv_optimal`` la perte d'inadaptation disparaît ;
une vis trop longue (``Rv = 6``) sur-comprime et perd aussi (3,7 % de rendement
théorique, contre 6,8 % pour ``Rv = 3``). C'est le calcul à faire avant d'exploiter une vis conçue pour 8 bar
sur un réseau réglé à 6 bar.

.. warning::

   - Le modèle est **adiabatique** : toutes les pertes échauffent le gaz, et
     ``Q_losses`` vaut ``0.0`` après calcul (il était déclaré « si refroidi »
     mais jamais affecté, et restait ``None``, jusqu'au 28/09/2026). Pour un
     compresseur refroidi, voir ``Compressor_m`` (``Tdischarge_target``).
   - Le débit massique est imposé par la cylindrée et réécrit ``Inlet.F`` ; le
     débit que portait l'entrée reste lisible dans ``F_upstream`` (ligne
     ``F_upstream_kgs`` du ``df``).
   - ``Rv <= 0`` lève ``ValueError`` ; quand l'équation d'état ne sait pas
     s'inverser en (s, v) (mélanges), ``P_i`` est estimée par l'exposant
     isentropique local et ``regime`` le signale.

.. admonition:: Validation : PAC Carrier 61XWH-ZE 1501 (R1234ze, vis), Carrier 2016
   :class: validation

   **Source.** Carrier, *Pompes à chaleur haute température*, présentation pour Veolia, 2016
   (registre ``carrier_2016_61xwh``) : p. 36, table de puissance calorifique du modèle 1501
   (40 points, LWT évaporateur 5 à 35 °C, LWT condenseur 55 à 85 °C) ; p. 40, projet à un
   groupe, COP 3,8.

   **Montage.** Mode par défaut (``Rv = None``), approches 2 K, surchauffe et
   sous-refroidissement 5 K. Le débit balayé (0,5055 m³/s) et l'espace mort
   (:math:`\varepsilon_v = 1 - 0{,}0189\,(P_c/P_e - 1)`) sont ajustés sur la table p. 36 ;
   ``epsilon_s`` = 0,543 est calé sur le COP de la p. 40. La puissance seule ne suffit pas à
   fixer le rendement : laissé libre, l'ajustement part en butée.

   .. code-block:: python

      from CoolProp.CoolProp import PropsSI
      from ThermodynamicCycles.Compressor import VolumetricCompressor
      from ThermodynamicCycles.FluidPort.FluidPort import FluidPort
      from ThermodynamicCycles.Connect import Fluid_connect

      FL = "R1234ze(E)"

      def pac_61xwh(lwt_evap, lwt_cond):
          """Puissance calorifique et puissance arbre (kW) d'une 61XWH-ZE 1501."""
          Pe = PropsSI("P", "T", 273.15 + lwt_evap - 2, "Q", 1, FL)     # approche 2 K
          Pc = PropsSI("P", "T", 273.15 + lwt_cond + 2, "Q", 0, FL)
          asp = FluidPort()
          asp.fluid, asp.P, asp.F = FL, Pe, 1.0
          asp.h = PropsSI("H", "P", Pe, "T", PropsSI("T", "P", Pe, "Q", 1, FL) + 5, FL)
          V = VolumetricCompressor.Object()
          Fluid_connect(V.Inlet, asp)
          V.Outlet.P = Pc
          V.V_s, V.f_rotor = 0.5055, 1.0                       # débit balayé, m3/s
          V.epsilon_v = 1 - 0.0189 * (Pc / Pe - 1)             # espace mort
          V.epsilon_s = 0.543
          V.calculate()
          h_liq = PropsSI("H", "P", Pc, "T", PropsSI("T", "P", Pc, "Q", 0, FL) - 5, FL)
          return V.m_flow * (V.Outlet.h - h_liq) / 1e3, V.P_ext / 1e3

      for te, tc, publie in [(5, 55, 1069), (20, 70, 1514), (35, 75, 2267), (35, 85, 1992)]:
          q, w = pac_61xwh(te, tc)
          print(f"évap {te:2d} / cond {tc} °C : {q:6.0f} kW (Carrier {publie}, {100*(q/publie-1):+.1f} %)")
      q, w = pac_61xwh(40, 80)
      print(f"projet p. 40, évap 40 / cond 80 °C : COP = {q/w:.2f} (Carrier 3,8)")

   Sortie réelle :

   .. code-block:: text

      évap  5 / cond 55 °C :   1037 kW (Carrier 1069, -3.0 %)
      évap 20 / cond 70 °C :   1531 kW (Carrier 1514, +1.1 %)
      évap 35 / cond 75 °C :   2286 kW (Carrier 2267, +0.8 %)
      évap 35 / cond 85 °C :   2101 kW (Carrier 1992, +5.5 %)
      projet p. 40, évap 40 / cond 80 °C : COP = 3.80 (Carrier 3,8)

   **Résultat.** Sur les 40 points de la table : **2,7 % d'écart quadratique moyen, 5,8 % au
   pire** (évaporateur 35 °C, condenseur 85 °C). Verrouillé par
   ``test/ThermodynamicCycles/ChillerPerf/test_carrier_2016_61xwh_ze.py``.

   **Écarts déclarés.** L'économiseur à injection de liquide de la machine (p. 34) n'est pas
   modélisé ; ``epsilon_s`` = 0,543 absorbe aussi les pertes moteur. Le projet p. 38 (six
   groupes, deux cascades de trois en série) n'est pas rejoué.

Compresseur frigorigène à cartes constructeur — AHRI 540
--------------------------------------------------------

Rôle
~~~~

Un compresseur frigorigène de catalogue ne se décrit pas par une cylindrée et
un rendement : le fabricant publie ses **cartes**, c'est-à-dire le débit
massique et la puissance absorbée en fonction des températures de rosée à
l'aspiration et au refoulement. ``ThermodynamicCycles.Compressor.ahri540``
évalue ces cartes selon la norme qui les définit.

Source : **ANSI/AHRI Standard 540-2015**, *Performance Rating of Positive
Displacement Refrigerant Compressors and Compressor Units* — § 5.2 éq. 1
(polynôme à dix coefficients), § 5.2.1 (coefficients par moindres carrés),
tableau 2 p. 6 (enveloppe d'application), tableaux F1/F3/F4 p. 20-21
(critères d'acceptation), annexe D éq. D1 (correction de surchauffe).

Équation
~~~~~~~~

.. math::

   X = C_1 + C_2 t_S + C_3 t_D + C_4 t_S^2 + C_5 t_S t_D + C_6 t_D^2
     + C_7 t_S^3 + C_8 t_D t_S^2 + C_9 t_S t_D^2 + C_{10} t_D^3

où :math:`t_S` et :math:`t_D` sont les températures de **rosée** à
l'aspiration et au refoulement, dans l'unité des coefficients (°C ou °F).
``X`` vaut successivement le débit massique (``C_mass``) puis la puissance
absorbée (``C_power``).

.. note::
   **Hypothèse déclarée** : refoulement **adiabatique**,
   :math:`h_{out} = h_{in} + (1 - f_{loss})\,W/m`. ``f_loss`` est la part de
   puissance perdue vers l'ambiance ; elle vaut **0 par défaut**.

Fonctions
~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Fonction
     - Rôle
   * - ``polynomial(C, tS, tD)``
     - évalue l'équation 1 pour dix coefficients
   * - ``fit_coefficients(tS, tD, X)``
     - ajuste les dix coefficients par moindres carrés (§ 5.2.1)
   * - ``region(tS_C, tD_C)``
     - région d'enveloppe 1/2/3 (tableau 2) ; hors enveloppe lève
       ``AHRI540RangeError`` — **aucune extrapolation silencieuse**
   * - ``verify_rating(kind, rated, measured, …)``
     - vérifie les caractéristiques annoncées (annexe F) ; rend
       ``(accepté, ratio)``
   * - ``superheat_correction(m_rated, v_rated, v_actual, Fv=1.0)``
     - correction du débit pour une autre surchauffe (annexe D, éq. D1)

Paramètres de la classe ``Object``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``P_out`` (Pa), ``C_mass`` et ``C_power`` (10 coefficients chacun),
``rated_superheat_K`` (surchauffe des cartes, 11 K au tableau 1), ``Fv``
(1 par défaut), ``f_loss`` (0 par défaut), ``check_envelope`` (``True``).
``tS`` et ``tD`` sont lus **dans CoolProp** (rosée, :math:`Q = 1`) aux
pressions d'entrée et de refoulement — jamais supposés.

Exemple
~~~~~~~

Cartes simplifiées (débit et puissance constants) sur un R134a entre une
rosée d'aspiration de −5 °C et une rosée de refoulement de 45 °C :

.. code-block:: python

    import numpy as np
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Compressor import ahri540 as A

    C_m = np.zeros(10); C_m[0] = 0.05      # 0,05 kg/s
    C_w = np.zeros(10); C_w[0] = 5000.0    # 5 kW

    c = A.Object()
    P1 = PropsSI("P", "T", 268.15, "Q", 1, "R134a")            # rosée -5 °C
    c.Inlet.fluid, c.Inlet.P = "R134a", P1
    c.Inlet.h = PropsSI("H", "P", P1, "T", 268.15 + 11, "R134a")  # surchauffe 11 K
    c.P_out = PropsSI("P", "T", 318.15, "Q", 1, "R134a")       # rosée 45 °C
    c.C_mass, c.C_power, c.rated_superheat_K = C_m, C_w, 11.0
    c.calculate()

    print("région %d ; débit %.4f kg/s ; puissance %.0f W"
          % (c.region, c.mass_flow, c.W_elec))

Sortie réelle :

.. code-block:: text

    région 2 ; débit 0.0500 kg/s ; puissance 5000 W

Validation (ANSI/AHRI 540-2015, annexe F)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **F7.1** (p. 21) : puissance absorbée annoncée 3 000 W à −25/105 °F
  (région 1) → 3 225 W mesurés (**107,5 %**) : **validée** ; la moyenne de
  trois compresseurs (106,6 %) dépasse 105,5 % du tableau F4 : **non validée**.
* **F7.2** : puissance frigorifique annoncée 8 200 W à 10/46 °C (région 3) →
  7 878 W (**96,1 %**) : **validée** ; moyenne 8 028 W (97,9 % ≥ 97,0 %) :
  **validée**.
* L'équation 1 est vérifiée terme à terme ; dix points exacts redonnent les dix
  coefficients à 1e-9.

.. warning::
   **Hors de l'enveloppe du tableau 2**, le modèle lève ``AHRI540RangeError``
   au lieu d'extrapoler : une carte constructeur ne vaut que dans son domaine,
   et une extrapolation silencieuse donnerait un chiffre crédible mais faux.

.. note::
   ``Fv = 1`` est l'approximation que la norme autorise elle-même (« peut être
   utilisée aux fins d'approximation ») ; la valeur exacte relève du fabricant.
   Le paramètre existe pour l'accueillir, il n'est pas inventé.

     isentropique local et ``regime`` le signale.

.. _validation_compresseur:

Validation chiffrée : Moran et al., Example 7.12
------------------------------------------------

**Résultat.** Au rendement publié, le compresseur retrouve la puissance (3,109 kW
pour 3,11) et la température de refoulement (74,6 °C pour 75) d'un compresseur
de R22 résolu dans le livre.

**Source** (relue) : M. J. Moran *et al.*, *Introduction to Thermal Systems
Engineering*, Wiley, 2003, ch. 7, **Example 7.12** « Evaluating the Isentropic
Compressor Efficiency » (page non numérotée dans l'exemplaire, PDF p. 236-237).
R22, 3,5 bar et −5 °C à l'aspiration, 14 bar au refoulement, 0,07 kg/s ;
η_is = 0,81 par les tables, 80,58 % par le logiciel du livre.

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Compressor import Compressor
    from ThermodynamicCycles.Connect import Fluid_connect

    # Moran et al. (2003), Example 7.12 : R22 comprimé adiabatiquement de 3,5 bar, -5 °C à 14 bar,
    # 0,07 kg/s. Publié : h1 = 249,75, h2s = 285,58, h2 = 294,17 kJ/kg, T2 = 75 °C,
    # puissance 3,11 kW, rendement isentropique 0,81 (80,58 % avec le logiciel IT).
    SOURCE = Source.Object()
    SOURCE.fluid, SOURCE.Pi_bar, SOURCE.Ti_degC, SOURCE.F = "R22", 3.5, -5, 0.07
    SOURCE.calculate()

    C = Compressor.Object()
    Fluid_connect(C.Inlet, SOURCE.Outlet)
    C.HP_bar = 14
    C.eta_is = 0.8058                 # le rendement publié, imposé
    C.Tdischarge_target = 150         # au-dessus de 75 °C : compresseur non refroidi
    C.calculate()

    h1 = C.Inlet.h / 1e3
    print(f"Delta h isentropique : {C.df.loc['H3is(kJ/kg)'].iloc[0] - h1:.2f} kJ/kg (publié {285.58 - 249.75:.2f})")
    print(f"Delta h réel         : {C.Outlet.h / 1e3 - h1:.2f} kJ/kg (publié {294.17 - 249.75:.2f})")
    print(f"Refoulement          : {C.Outlet.T - 273.15:.1f} °C (publié 75)")
    print(f"Puissance            : {C.Q_comp / 1e3:.3f} kW (publié 3,11)")

Sortie réelle :

.. code-block:: text

    Delta h isentropique : 35.79 kJ/kg (publié 35.83)
    Delta h réel         : 44.41 kJ/kg (publié 44.42)
    Refoulement          : 74.6 °C (publié 75)
    Puissance            : 3.109 kW (publié 3,11)

**Pourquoi les écarts.** Les tables du livre (Table T-14) et CoolProp diffèrent
de 0,04 kJ/kg sur la compression isentropique ; le refoulement publié (75 °C) est
une donnée arrondie.

**Piège.** ``Tdischarge_target`` vaut 80 °C par défaut : au-delà, le modèle
refroidit le compresseur et la chaleur retirée sort du bilan (``Q_losses``).
Pour un compresseur adiabatique, le relever au-dessus du refoulement attendu.

.. admonition:: Validation : Moran et al. 2003, Example 7.12, relu
   :class: validation

   **Source** : Moran et al., *Introduction to Thermal Systems Engineering*, 2003.
   **Montage** : R22, 3,5 → 14 bar, 0,07 kg/s, η_is publié imposé (0,8058).

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Puissance (kW)
        - 3,11
        - 3,109
        - −0,03 %
      * - Refoulement (°C)
        - 75
        - 74,6
        - −0,4 K

   **Conclusion.** Validé (détail : :ref:`validation_compresseur`). L'ancien encadré
   citait Çengel & Boles, ouvrage non détenu.

Rendements d'un compresseur ouvert : Bitzer W2NA (Meunier et al. 2010)
-----------------------------------------------------------------------

**À quoi ça sert.** Un catalogue de compresseur ouvert donne la puissance
frigorifique, le volume balayé et la puissance sur l'arbre. On en tire les deux
rendements qui servent ensuite à dimensionner : le **rendement volumétrique**
(volume aspiré / volume balayé) et le **rendement effectif** (travail
isentropique / travail sur l'arbre). ``Compressor`` à η = 1 donne la compression
isentropique de référence.

**Source** (relue) : F. Meunier, P. Rivet *et al.*, *Froid industriel*, 2e éd.,
Dunod, 2010, § 6.2.1-6.2.2, **exemple du Bitzer W2NA p. 169** : ammoniac,
évaporation 0 °C, surchauffe 10 K, condensation 50 °C sans sous-refroidissement,
22,2 kW, 28 m³/h balayés, 6,50 kW sur l'arbre.

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Compressor import Compressor
    from ThermodynamicCycles.Connect import Fluid_connect
    from CoolProp.CoolProp import PropsSI

    # Meunier et al. (2010), p. 169 : Bitzer W2NA ouvert, NH3, 0 / 50 °C, surchauffe 10 K,
    # 22,2 kW frigorifiques, 28 m3/h balayés, 6,50 kW sur l'arbre (données constructeur).
    pe = PropsSI("P", "T", 273.15, "Q", 1, "Ammonia") / 1e5
    pc = PropsSI("P", "T", 323.15, "Q", 1, "Ammonia") / 1e5
    h_liq = PropsSI("H", "T", 323.15, "Q", 0, "Ammonia") / 1e3      # pas de sous-refroidissement

    SOURCE = Source.Object()
    SOURCE.fluid, SOURCE.Pi_bar, SOURCE.Ti_degC = "Ammonia", pe, 10.0
    SOURCE.F = 1.0
    SOURCE.calculate()
    h1 = SOURCE.Outlet.h / 1e3
    m = 22.2 / (h1 - h_liq)                                        # débit aspiré (kg/s)
    v1 = 1 / PropsSI("D", "P", pe * 1e5, "T", 283.15, "Ammonia")

    C = Compressor.Object()
    Fluid_connect(C.Inlet, SOURCE.Outlet)
    C.HP_bar, C.eta_is, C.Tdischarge_target = pc, 1.0, 200        # compression isentropique
    C.calculate()
    w_is = C.Outlet.h / 1e3 - h1

    print(f"débit aspiré        : {m:.5f} kg/s (publié 0,02109)")
    print(f"débit volumique     : {m * v1 * 3600:.1f} m3/h (publié 23)")
    print(f"rendement volum.    : {m * v1 * 3600 / 28:.3f} (publié 0,82)")
    print(f"travail isentropique: {w_is:.2f} kJ/kg (publié 241,63)")
    print(f"refoulement isentr. : {C.Outlet.T - 273.15:.2f} °C (publié 129,07)")
    print(f"rendement effectif  : {m * w_is / 6.50:.3f} (publié 0,784)")

Sortie réelle :

.. code-block:: text

    débit aspiré        : 0.02119 kg/s (publié 0,02109)
    débit volumique     : 23.1 m3/h (publié 23)
    rendement volum.    : 0.826 (publié 0,82)
    travail isentropique: 241.59 kJ/kg (publié 241,63)
    refoulement isentr. : 129.69 °C (publié 129,07)
    rendement effectif  : 0.788 (publié 0,784)

**Pourquoi les écarts.** L'effet frigorifique massique sort à 1 047,6 kJ/kg
contre 1 052,44 dans le livre (−0,46 %, enthalpie du liquide à 50 °C) : le débit
aspiré gagne 0,5 %, et les deux rendements avec lui. Le refoulement (0,6 K) vient
du logiciel de propriétés du livre (REFPROP).

**Piège.** Le rendement effectif d'un compresseur **hermétique** ne se calcule pas
ainsi : le constructeur ne donne que la puissance électrique, qui inclut le
moteur.

La même démarche, avec le cycle « constructeur » d'un compresseur R-134a
(tableaux 6.1 à 6.4), est rejouée par la scène
:doc:`../interface/scenes/froid_rendements_compresseur_cycle_constructeur_et_bitzer_w2na_meunier_2010_p_166_169`
(18 grandeurs contrôlées).

.. admonition:: Validation : Meunier et al. 2010, p. 166-169, relu
   :class: validation

   **Source** : Meunier, Rivet *et al.*, *Froid industriel*, 2e éd., 2010.
   **Montage** : NH3 0 / 50 °C, surchauffe 10 K, 22,2 kW, compression isentropique
   par ``Compressor`` (η = 1).

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Rendement volumétrique
        - 0,82
        - 0,826
        - +0,7 %
      * - Travail isentropique (kJ/kg)
        - 241,63
        - 241,59
        - −0,02 %
      * - Rendement effectif
        - 0,784
        - 0,788
        - +0,5 %

   **Conclusion.** Validé ; écart dû à l'enthalpie du liquide du livre.

.. _compresseur_scene:

La scène livrée : compresseur 15 bar, et sa chaleur récupérée
-------------------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Compresseur**. Onze nœuds, mais **deux circuits indépendants** : le compresseur
d'air (source → op 90 → sortie), et un **circuit d'eau** qui récupère sa chaleur
(source eau → ``Heater_Cooler`` op 160). C'est la démonstration du couplage
thermique d'un compresseur refroidi.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 22 22 18 38

   * - Nœud
     - Paramètre
     - Valeur
     - Sens
   * - Source air (10)
     - ``f`` / ``t`` / ``choice_fluid``
     - **0,2778 kg/s** / 20 °C / *Air*
     - 1 000 kg/h d'air à l'aspiration
   * - Compresseur (90)
     - ``hp`` / ``tref`` / ``eta``
     - **15,0 bar** / 80 °C / **0,70**
     - refoulement visé, refroidissement à 80 °C, η_is 0,7
   * - Compresseur (90)
     - ``choice_cooled``
     - *Oui*
     - **refroidi** (c'est ce qui rend la récupération possible)
   * - Source eau (10)
     - ``f`` / ``t``
     - 4 m³/h / 15 °C
     - le fluide de récupération
   * - Heater_Cooler (160)
     - ``qtarget`` / ``choice_mode``
     - **10,0** / *Puissance imposée*
     - demande de 10 kW à l'eau

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026) :

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   Compresseur (90)
      qcomp    = 135.299 kW     (puissance de compression)
      qloss    = 119.106 kW     (chaleur cédée au fluide de refroidissement)
      tonocool = 488.19 °C      (refoulement SANS refroidissement)
      tis      = 352.46 °C      (refoulement isentropique)
   Sortie (30)
      air à 15,000 bar, 80,0 °C, 1 000 kg/h
   Heater_Cooler (160)
      qth  = 119.106 kW         (ce qu'il reçoit réellement)
      tout = 40.66 °C           (l'eau passe de 15 à 40,66 °C)

**Ce que ça apprend — et c'est le résultat le plus parlant des scènes.** Le
compresseur évacue **119,106 kW** et le refroidisseur reçoit **119,106 kW** : le
couplage est **exact**, au chiffre près. Ce n'est pas une coïncidence de réglage :
la demande du ``Heater_Cooler`` était de **10 kW** et il en reçoit **119,106**,
parce que le modèle du compresseur **impose** sa chaleur à l'échangeur branché sur
lui. C'est le fonctionnement d'un vrai refroidisseur de compresseur.

**Pourquoi la valeur de ``tref`` compte tant** : sans refroidissement, l'air
sortirait à **488,19 °C** ; refroidi à 80 °C, il sort à 80 °C. Le rendement
isentropique affiche **352,46 °C** — la température qu'on aurait avec une
compression parfaite depuis l'aspiration. L'écart entre 352 et 488 °C est
**l'irréversibilité** ; l'écart entre 488 et 80 °C est la **chaleur récupérée**.

Autrement dit : **135,30 kW** consommés, dont **119,11 kW** récupérables en eau
chaude. Sur un site qui a besoin d'eau à 40 °C, **88 %** de l'énergie du
compresseur est récupérable — c'est le chiffre qui décide d'un projet.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La scène **montre** un compresseur refroidi et sa récupération de chaleur. Elle
   ne **valide** pas le rendement isentropique : la validation porte sur la courbe
   constructeur et sur le modèle de Winandy (sections suivantes).

.. _compresseur_winandy:

Compresseur à pistons de Winandy (rendement à charge partielle)
---------------------------------------------------------------

**Module documenté :** ``ThermodynamicCycles.Compressor.ReciprocatingCompressorWinandy``.
Justification de la source, vérifiée sur Crossref le 2026-12-06 /
``10.2172/1149225`` (Ruch, Ludwig & Maurer, *Balancing Hydronic Systems in
Multifamily Buildings*, NREL, 2014) : cet article porte la référence
``winandy_2002`` (E. Winandy, C. Saavedra O., J. Lebrun, *Simplified modelling of
an open-type reciprocating compressor*, Int. J. Therm. Sci. 41 (2002) 183-192),
qui est la source primaire du modèle.

**Rôle.** ``Compressor`` suppose un rendement isentropique **imposé**. Un
compresseur réel ne se comporte pas ainsi : son débit et sa puissance dépendent
de la pression de refoulement, de la vitesse et de l'échange thermique avec la
paroi. ``ReciprocatingCompressorWinandy`` modélise ces couplages, avec
**seulement des grandeurs physiques de la machine** — pas de courbe de
constructeur à saisir.

**Pourquoi ce modèle, et pas ``Compressor``.** Un cycle de réfrigération ou une
PAC doit pouvoir être évalué **à charge partielle** : c'est là que le rendement
réel se dégrade, et un rendement isentropique constant ne le voit pas. Le modèle
semi-empirique de Winandy est construit pour cela.

**Équations réelles** (Winandy, Saavedra O. & Lebrun 2002, § 4 p. 188-189) :

* **laminage à l'aspiration** (éq. 5-6) — perte de charge locale dans la lumière
  d'aspiration, :math:`M = \frac{\pi d^2}{4}\sqrt{2\,\Delta P\,\rho_{su}}`, avec
  :math:`d = \delta_{su}\,V_s^{1/3}` ;
* **réchauffement de l'aspiration** (éq. 8-10) — le gaz entre en contact avec une
  paroi fictive isotherme :math:`t_w`, d'où
  :math:`T_{su2} = T_{su1} + (1 - e^{-AU_{su}/(M c_p)})(t_w - T_{su1})` ;
* **ré-expansion de l'espace mort** (éq. 12-13) — le volume réellement aspiré est
  réduit par le gaz piégé ;
* **compression isentropique** (éq. 14) jusqu'à :math:`P_{out} + \Delta P_{ex}`,
  puis refroidissement vers la paroi et détente isenthalpique ;
* **bilan de paroi** (éq. 7, 11) — la puissance perdue chauffe la paroi, qui
  réchauffe l'aspiration et cède le reste à l'ambiance ;
* **puissance à l'arbre** (éq. 15-17) —
  :math:`W_{sh} = W_{in} + \alpha W_{in} + W_{loss,0}(N/N_0)^2`.

Deux inconnues sont résolues simultanément : le **débit** :math:`M` et la
**température de paroi** :math:`t_w`. Le statut de convergence est **mesuré** et
les résidus sont publiés — jamais un « convergé » en dur.

**Paramètres identifiés** par l'article (p. 189-190, compresseur ouvert
2 cylindres au R-12) : ``PARAMETRES_WINANDY_2002``. Ce sont des **données de
machine** : aucune valeur par défaut n'est posée hors de ce jeu.

.. list-table:: Les onze données de la machine
   :header-rows: 1
   :widths: 16 20 64

   * - Nom
     - Valeur (R-12)
     - Sens physique
   * - ``Vs``
     - 710 cm³
     - cylindrée balayée par tour
   * - ``Cf``
     - 4 %
     - volume mort relatif
   * - ``delta_su``
     - 0,14
     - rapport de la lumière d'aspiration à la racine cubique de la cylindrée
   * - ``dPex_a`` / ``dPex_b``
     - 1 bar / 0,3 bar
     - perte de charge au refoulement, fixe puis quadratique en débit
   * - ``AU_su`` / ``AU_ex``
     - 10 / 13 W/K
     - conductance aspiration ↔ paroi, refoulement ↔ paroi
   * - ``AU_amb``
     - 12 W/K
     - conductance paroi ↔ ambiance
   * - ``W_loss0``
     - 200 W
     - pertes mécaniques à :math:`N_0`
   * - ``alpha``
     - 0,4
     - part des pertes proportionnelles au travail indiqué
   * - ``N0``
     - 10 s⁻¹
     - vitesse de référence des pertes mécaniques
   * - ``M_ref``
     - 0,2 kg/s
     - débit de référence du terme quadratique de :math:`\Delta P_{ex}`

Exemple
~~~~~~~

Compresseur au **R-12**, aspiration à 1,5 bar et −5 °C, refoulement à 10 bar,
25 tr/s, ambiance à 25 °C :

.. code-block:: python

   from ThermodynamicCycles.Compressor import ReciprocatingCompressorWinandy as W
   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

   c = W.Object()
   c.set_parameters(**W.PARAMETRES_WINANDY_2002)   # jeu identifié par l'article

   c.Inlet.fluid = "R12"
   c.Inlet.P = 1.5e5                                 # 1,5 bar
   c.Inlet.h = ThermoPropsSI("H", "P", c.Inlet.P, "T", 268.15, "R12")
   c.P_out = 10e5                                    # 10 bar
   c.N = 25.0                                        # tr/s
   c.T_amb = 298.15                                  # 25 degC
   c.calculate()

   print(c.status, c.residual)
   print(round(c.M, 5), round(c.W_sh, 1), round(c.T_out - 273.15, 2))

Sortie réelle :

.. code-block:: text

   converged 8.516476881365816e-15
   0.08148 6771.6 110.86

**Lecture.** Le débit vaut **81,5 g/s** et la puissance à l'arbre **6 771,6 W**,
pour un refoulement à **110,86 °C**. Le résidu de **8,5 × 10⁻¹⁵** montre que le
système à deux inconnues est résolu à la précision machine. La température de
paroi monte à **131,9 °C** : c'est elle qui réchauffe l'aspiration et qui explique
pourquoi un compresseur réel rend moins qu'un compresseur isentropique — le gaz
n'entre pas à la température de la source froide.

Les autres grandeurs publiées : ``W_in`` (travail indiqué, 3 944,0 W),
``W_loss`` (pertes mécaniques, 2 827,6 W), ``dP_su`` (perte à l'aspiration,
26 082 Pa), ``dP_ex`` (perte au refoulement, 149 788 Pa) et ``Q_amb`` (chaleur
cédée à l'ambiance, 1 282,7 W).

**Refus nommés** (jamais un chiffre faux) : un paramètre non spécifié est nommé
dans le message, un état d'aspiration absent est refusé, et ``P_out`` inférieur à
la pression d'aspiration est refusé.

Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

Le jeu ``PARAMETRES_WINANDY_2002`` décrit **un** compresseur. Pour un autre
appareil, remplacer les valeurs par celles du constructeur ; les plages ci-dessous
sont celles d'un compresseur à pistons ouvert.

.. list-table:: Plages d'emploi
   :header-rows: 1
   :widths: 18 18 64

   * - Paramètre
     - Plage usuelle
     - Ce qu'il change
   * - ``Vs``
     - 0,1 à 2 L
     - proportionnel au débit ; doubler la cylindrée double le débit à même vitesse
   * - ``Cf``
     - 2 à 8 %
     - un volume mort plus grand réduit le débit utile et abaisse le taux de
       compression admissible
   * - ``alpha``
     - 0,2 à 0,6
     - part des pertes qui suit le travail indiqué ; c'est le levier principal du
       rendement à charge partielle
   * - ``AU_su`` / ``AU_ex``
     - 5 à 20 W/K
     - plus la conductance est faible, moins le gaz est réchauffé : le débit monte
       et la température de refoulement baisse
   * - ``N``
     - 10 à 38 tr/s
     - entre par les pertes : :math:`W_{loss,0}(N/N_0)^2` ; **la borne haute n'est
       pas arbitraire**, voir la variante ci-dessous

Variante : la charge partielle, et sa limite
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

C'est l'usage principal du modèle — comparer des vitesses à même pression de
refoulement, exécuté :

.. code-block:: python

   # variante : charge partielle, de 15 a 38 tr/s
   from ThermodynamicCycles.Compressor import ReciprocatingCompressorWinandy as W
   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

   for N in (15.0, 20.0, 25.0, 30.0, 35.0, 38.0):
       c = W.Object()
       c.set_parameters(**W.PARAMETRES_WINANDY_2002)
       c.Inlet.fluid = "R12"
       c.Inlet.P = 1.5e5
       c.Inlet.h = ThermoPropsSI("H", "P", c.Inlet.P, "T", 268.15, "R12")
       c.P_out = 10e5
       c.N = N
       c.T_amb = 298.15
       c.calculate()
       print(f"N={N:5.1f} tr/s  M={c.M*1000:7.2f} g/s  W_sh={c.W_sh:8.1f} W  "
             f"T_out={c.T_out-273.15:7.2f} degC  dP_su={c.dP_su:8.0f} Pa")

Sortie réelle :

.. code-block:: text

   N= 15.0 tr/s  M=  56.97 g/s  W_sh=  4043.7 W  T_out=  96.95 degC  dP_su=   12754 Pa
   N= 20.0 tr/s  M=  70.58 g/s  W_sh=  5406.5 W  T_out= 103.73 degC  dP_su=   19570 Pa
   N= 25.0 tr/s  M=  81.48 g/s  W_sh=  6771.6 W  T_out= 110.86 degC  dP_su=   26082 Pa
   N= 30.0 tr/s  M=  90.25 g/s  W_sh=  8150.9 W  T_out= 118.40 degC  dP_su=   32001 Pa
   N= 35.0 tr/s  M=  97.38 g/s  W_sh=  9557.5 W  T_out= 126.36 degC  dP_su=   37257 Pa
   N= 38.0 tr/s  M= 101.03 g/s  W_sh= 10419.9 W  T_out= 131.34 degC  dP_su=   40103 Pa

**Ce que la variante apprend, et qu'un rendement isentropique constant ne
donnerait pas.** La puissance massique :math:`W_{sh}/M` passe de **71,0** à
**103,1 J/g** entre 15 et 38 tr/s : le compresseur consomme **45 % de plus par
kilogramme** à pleine vitesse. Le débit ne suit pas linéairement la vitesse
(56,97 → 101,03 g/s, rapport **1,77** pour un rapport de vitesse 2,53) : la perte
à l'aspiration, qui croît en :math:`M^2`, rogne le débit. La température de
refoulement monte de 96,95 à 131,34 °C. C'est cette **pente** qui fait diverger le
rendement réel à charge partielle — et qu'un :math:`\eta_{is}` constant ne peut
pas représenter.

.. warning::

   **La borne haute de 38 tr/s est physique, pas choisie.** À **40 tr/s**,
   la perte à l'aspiration calculée par :math:`\Delta P = (M/A)^2/(2\rho)` atteint
   :math:`M^2` tel que la pression après laminage devient **négative**
   (mesuré : ``p = -34 520 Pa`` pour une aspiration à 150 000 Pa). Le modèle
   demande alors une détente impossible et **CoolProp lève une erreur** dont le
   message est celui de la bibliothèque de propriétés, pas celui du compresseur :

   .. code-block:: text

      ValueError: unable to solve 1phase PY flash with Tmin=116.099, Tmax=787.5
      due to error: solver_rho_Tp was unable to find a solution for
      T=116.099, p=-34520.1, ... The molar density of -35.760947 mol/m3 is below
      the minimum of 0.000000 mol/m3

   **C'est un défaut connu, écrit ici plutôt que masqué** : un compresseur ne
   peut pas aspirer au-delà du débit où la lumière d'aspiration le met en
   dépression. La classe devrait refuser ce point **avant** d'appeler CoolProp,
   avec un message qui dit « débit hors domaine de la lumière d'aspiration ». Le
   refus existe pour ``P_out ≤ P_inlet``, pas encore pour ce cas. En attendant,
   la plage utile de ce jeu de paramètres est **15 à 38 tr/s**.

Validation : 25 essais de l'article
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La classe est confrontée aux **25 essais de la Table 1 p. 187** de l'article, avec
les paramètres identifiés (aucun réajustement après comparaison) :

.. list-table:: Écarts mesurés sur les 25 essais, contre les bornes de l'article
   :header-rows: 1
   :widths: 30 26 44

   * - Grandeur
     - Écart mesuré
     - Ce que l'article annonce
   * - Débit :math:`M`
     - −13,4 % à +5,3 %
     - −6 % à +6 %, un point à 10 %
   * - Puissance à l'arbre
     - −3,3 % à +13,8 %
     - −7 % à +3 %, deux points basse charge jusqu'à 17 %
   * - Température de refoulement
     - −3,1 à +4,7 K
     - −3 à +6 K

**L'écart est écrit, pas masqué.** La puissance est décalée d'environ **+5 % en
moyenne**, et les points faibles sont **les mêmes que ceux de l'article** (C1 à
fort débit, A9-A10 à faible puissance). Cause probable déclarée : les auteurs
calculent avec **EES**, la classe avec **CoolProp** — les propriétés du R-12
diffèrent légèrement. Aucun paramètre n'a été réajusté pour faire coïncider les
courbes : le modèle est celui de l'article, pas un ajustement sur les données.

.. seealso::

   :doc:`refrigeration` — le cycle complet dans lequel ce compresseur s'insère.

   :doc:`chiller` — le groupe frigorifique et son rendement à charge partielle
   (``ChillerPerf``), qui appelle aussi un compresseur réel.

