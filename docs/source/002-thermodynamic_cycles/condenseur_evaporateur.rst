.. _condenseur_evaporateur:

Condenseur, évaporateur et givrage
==================================

Cette page documente les composants d'échange thermique du package
``ThermodynamicCycles`` : le condenseur, l'évaporateur, le refroidisseur
évaporatif (stub) et la famille de modules de givrage ``Frost``. Tous ces
composants échangent avec le reste d'un cycle via des connecteurs
``FluidPort`` (``Inlet`` / ``Outlet``), à l'exception des modules ``Frost`` qui
reçoivent leurs conditions amont sous forme de paramètres scalaires (voir plus
bas).

Rappel sur le connecteur ``FluidPort`` : il porte le fluide (``fluid``), la
pression (``P`` en Pa), l'enthalpie massique (``h`` en J/kg) et le débit
massique (``F`` en kg/s). En mode CoolProp historique, dès que ``P`` et ``h``
sont connus, ``FluidPort`` recalcule automatiquement ``T``, ``S``, ``rho``,
``cp``, ``lamda`` et ``mu``. La connexion entre deux composants se fait par
``Fluid_connect(Aval.Inlet, Amont.Outlet)``.

.. _condenseur:

Condenser (Condenseur)
----------------------

.. figure:: ../images/schema_condenser.svg
   :alt: Schéma du condenseur
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

Rôle
~~~~

Le module ``Condenser`` rejette la chaleur du fluide frigorigène et le condense.
Il reçoit une vapeur (surchauffée ou saturée) à l'entrée et fournit un liquide
sous-refroidi en sortie, à pression constante (``Outlet.P = Inlet.P``). Le calcul
part de la pression d'entrée : les propriétés du liquide saturé sont évaluées à
``Q = 0`` sous cette pression, puis le sous-refroidissement est appliqué.

Connecteurs
~~~~~~~~~~~

* ``Inlet`` — ``FluidPort`` amont (vapeur frigorigène). Le fluide, ``P``, ``h``
  et ``F`` doivent être fournis (typiquement via ``Fluid_connect``).
* ``Outlet`` — ``FluidPort`` aval (liquide sous-refroidi), calculé par le module.

Équations réelles
~~~~~~~~~~~~~~~~~~

Toutes les propriétés sont obtenues par ``ThermoPropsSI`` (routeur type CoolProp).

* Point de liquide saturé à la pression d'entrée (``Q = 0``) :

  .. math::

     T_{l,sat} = T(P_{in}, Q{=}0), \quad
     H_{l,sat} = H(P_{in}, Q{=}0), \quad
     S_{l,sat} = S(P_{in}, Q{=}0)

* Température de sortie avec sous-refroidissement :

  .. math::

     T_o = T_{l,sat} - \text{subcooling}

* Enthalpie / entropie de sortie. Cas particulier fidèle au code : si le
  sous-refroidissement est nul (``subcooling <= 1e-6``), la sortie est le liquide
  saturé lui-même (``Ho = Hl_sat``, ``So = Sl_sat``) — au point de saturation le
  couple ``(P, T)`` est ambigu et ferait échouer CoolProp. Sinon :

  .. math::

     H_o = H(P_{in}, T_o), \quad S_o = S(P_{in}, T_o)

* Bilan enthalpique (chaleur rejetée, positive) :

  .. math::

     Q_{cond} = \dot{F} \, (h_{in} - h_o)

La sortie reprend le fluide, la pression et le débit de l'entrée
(``Outlet.h = Ho``).

Paramètres
~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Description
     - Unité / défaut
   * - ``subcooling``
     - Sous-refroidissement imposé en sortie (écart sous ``Tl_sat``)
     - K (défaut 2)
   * - ``Inlet``
     - Connecteur ``FluidPort`` amont (fluide, P, h, F)
     - FluidPort
   * - ``Outlet``
     - Connecteur ``FluidPort`` aval (calculé)
     - FluidPort

Sorties principales : ``Tl_sat``, ``Hl_sat``, ``Sl_sat``, ``To``, ``Ho``,
``So``, ``Q_cond`` et le DataFrame de synthèse ``df`` (index : ``fluid``,
``Outlet.F``, ``Tl_sat(°C)``, ``Hl_sat(kJ/kg)``, ``Sl_sat(kJ/kg-K)``,
``To(°C)``, ``Ho(kJ/kg)``, ``So(kJ/kg-K)``, ``Q_cond(kW)``).

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Condenser import Condenser
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    COND = Condenser.Object()

    # Vapeur surchauffée sortant du compresseur
    SOURCE.fluid = "R134a"
    SOURCE.Ti_degC = 65        # 65 °C
    SOURCE.Pi_bar = 10         # 10 bar (haute pression)
    SOURCE.F_m3h = 100         # débit volumique
    SOURCE.calculate()

    COND.subcooling = 3        # 3 K de sous-refroidissement

    Fluid_connect(COND.Inlet, SOURCE.Outlet)
    COND.calculate()

    print(COND.df)
    print("Chaleur rejetée :", COND.Q_cond / 1000, "kW")

Sortie réelle :

.. code-block:: text

                                     Condenser
   Timestamp        2026-09-28 11:58:42.048852
   fluid                                 R134a
   Outlet.F                           1.173403
   Tl_sat(°C)                        39.387631
   Hl_sat(kJ/kg)                    255.495856
   Sl_sat(kJ/kg-K)                    1.187603
   To(°C)                            36.387631
   Ho(kJ/kg)                        251.038846
   So(kJ/kg-K)                        1.173274
   Q_cond(kW)                       229.682179
   Chaleur rejetée : 229.6821787287314 kW

Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

Le condenseur n'a qu'un réglage propre ; tout le reste vient de l'amont.

.. list-table::
   :header-rows: 1
   :widths: 22 18 60

   * - Grandeur
     - Défaut / plage utile
     - Effet sur le résultat
   * - ``COND.subcooling``
     - 2 K ; 0 à 10 K en pratique
     - Abaisse ``To`` d'autant sous ``Tl_sat`` et augmente ``Q_cond`` d'environ
       1,5 kJ/kg par kelvin (R134a vers 40 °C). 0 = sortie en liquide saturé.
   * - ``SOURCE.Pi_bar`` (pression d'entrée)
     - sous la pression critique du fluide (40,6 bar pour le R134a)
     - Fixe la température de condensation ``Tl_sat`` ; le condenseur ne
       modifie pas la pression (``Outlet.P = Inlet.P``).
   * - ``SOURCE.Ti_degC`` (température d'entrée)
     - au-dessus de ``Tl_sat`` (vapeur)
     - Plus la vapeur arrive chaude (surchauffe de refoulement), plus
       ``Q_cond`` est élevé.
   * - Débit (``SOURCE.F`` en kg/s, ou ``F_m3h``…)
     - —
     - ``Q_cond`` lui est proportionnel.
   * - ``SOURCE.fluid``
     - nom CoolProp (``"R134a"``, ``"R410A"``, ``"R717"``…)
     - Change toutes les propriétés de saturation.

Variante exécutée : sous-refroidissement et pression de condensation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On fixe le débit à 1 kg/s : ``Q_cond`` en kW se lit alors directement en kJ/kg.

.. code-block:: python

    # variante : sous-refroidissement et pression de condensation
    from ThermodynamicCycles.Condenser import Condenser
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    def condenseur(Pi_bar, subcooling, Ti_degC=70, fluid="R134a", F=1.0):
        """Vapeur surchauffée à Ti_degC / Pi_bar, 1 kg/s -> condenseur."""
        SOURCE = Source.Object()
        SOURCE.fluid = fluid
        SOURCE.Ti_degC = Ti_degC
        SOURCE.Pi_bar = Pi_bar
        SOURCE.F = F              # kg/s
        SOURCE.calculate()
        COND = Condenser.Object()
        COND.subcooling = subcooling
        Fluid_connect(COND.Inlet, SOURCE.Outlet)
        COND.calculate()
        return COND

    print("sous-refroidissement à 10 bar")
    for sr in [0, 3, 6, 10]:
        c = condenseur(10, sr)
        print(f"  {sr:>2} K : Tsat {c.Tl_sat - 273.15:5.2f} °C, "
              f"sortie {c.To - 273.15:5.2f} °C, Q_cond {c.Q_cond / 1000:6.2f} kW")

    print("pression de condensation, 3 K de sous-refroidissement")
    for p in [8, 10, 14]:
        c = condenseur(p, 3)
        print(f"  {p:>2} bar : Tsat {c.Tl_sat - 273.15:5.2f} °C, "
              f"Q_cond {c.Q_cond / 1000:6.2f} kW")

Sortie réelle :

.. code-block:: text

   sous-refroidissement à 10 bar
      0 K : Tsat 39.39 °C, sortie 39.39 °C, Q_cond 196.50 kW
      3 K : Tsat 39.39 °C, sortie 36.39 °C, Q_cond 200.96 kW
      6 K : Tsat 39.39 °C, sortie 33.39 °C, Q_cond 205.37 kW
     10 K : Tsat 39.39 °C, sortie 29.39 °C, Q_cond 211.17 kW
   pression de condensation, 3 K de sous-refroidissement
      8 bar : Tsat 31.33 °C, Q_cond 215.72 kW
     10 bar : Tsat 39.39 °C, Q_cond 200.96 kW
     14 bar : Tsat 52.42 °C, Q_cond 174.56 kW

Lecture : chaque kelvin de sous-refroidissement ajoute environ 1,5 kW par kg/s.
La baisse de ``Q_cond`` quand la pression monte n'est pas un effet du
condenseur : la vapeur entre toujours à 70 °C, donc moins surchauffée à 14 bar
(Tsat 52 °C) qu'à 8 bar (Tsat 31 °C). Dans un cycle réel, c'est le compresseur
qui fixe la température de refoulement.

Cas limite refusé : au-dessus du point critique
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Au-delà de la pression critique, il n'y a plus de condensation : le calcul du
liquide saturé échoue.

.. code-block:: python

    from ThermodynamicCycles.Condenser import Condenser
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    # R134a à 45 bar : au-dessus de la pression critique (40,6 bar)
    SOURCE = Source.Object()
    SOURCE.fluid = "R134a"
    SOURCE.Ti_degC = 120
    SOURCE.Pi_bar = 45
    SOURCE.F = 1.0
    SOURCE.calculate()

    COND = Condenser.Object()
    Fluid_connect(COND.Inlet, SOURCE.Outlet)
    try:
        COND.calculate()
    except ValueError as erreur:
        print("Refusé :", str(erreur)[:95])

Sortie réelle :

.. code-block:: text

   Refusé : Pressure to PQ_flash [4500000 Pa] may not be above the numerical critical point of 4059276.3737

C'est le cas du CO₂ (R744) en été : au-dessus de 73,8 bar, il faut un
refroidisseur de gaz, pas un ``Condenser`` (voir :doc:`chiller`).

Pièges
~~~~~~

* **Une entrée déjà liquide n'est pas refusée.** Avec du R134a à 20 °C sous
  10 bar, ``Q_cond`` vaut **−23,5 kW** par kg/s, sans message. Vérifiez que
  ``SOURCE.Ti_degC`` est au-dessus de ``COND.Tl_sat``.
* **Un sous-refroidissement négatif n'est pas refusé** et donne un état
  incohérent : avec ``subcooling = -5``, ``To`` affiche 44,39 °C (au-dessus de
  la saturation) mais l'enthalpie de sortie reste celle du liquide saturé.
* **Q_cond est en W** sur l'objet ; ``df`` l'affiche en kW.
* La pression de sortie est celle d'entrée : aucune perte de charge côté
  frigorigène.

.. _evaporateur:

Evaporator (Évaporateur)
------------------------

.. figure:: ../images/schema_evaporator.svg
   :alt: Schéma de l'évaporateur
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

Rôle
~~~~

Le module ``Evaporator`` évapore le fluide frigorigène à basse pression et
fournit une vapeur surchauffée en sortie, à pression constante. La pression
d'évaporation peut être imposée soit par la température d'évaporation
(``Ti_degC``), soit directement par la basse pression (``LP_bar``). Le module
calcule aussi une discrétisation de la puissance et du profil de température du
fluide le long de l'évaporateur.

Connecteurs
~~~~~~~~~~~

* ``Inlet`` — ``FluidPort`` amont (fluide diphasique en provenance du détendeur).
* ``Outlet`` — ``FluidPort`` aval (vapeur surchauffée), calculé par le module.

Équations réelles
~~~~~~~~~~~~~~~~~~

* Pression d'évaporation (une des deux entrées suffit) :

  .. math::

     P_{evap} = P(T{=}T_{i}, Q{=}0) \ \text{si } T_{i}\ \text{fourni}, \qquad
     P_{evap} = 10^5 \cdot \text{LP\_bar} \ \text{si LP\_bar fourni}

* Points de saturation sous ``P_evap`` :

  .. math::

     T_{sv} = T(P, Q{=}1), \quad T_{l,sat} = T(P, Q{=}0), \quad
     H_{sv} = H(P, Q{=}1), \quad S_{sv} = S(P, Q{=}1)

* Sortie avec surchauffe :

  .. math::

     T_o = T_{sv} + \text{surchauff}, \quad
     H_o = H(P, T_o), \quad S_o = S(P, T_o)

* Bilan enthalpique (chaleur absorbée, positive) :

  .. math::

     Q_{evap} = -\dot{F} \, (h_{in} - h_o) = \dot{F} \, (h_o - h_{in})

* Discrétisation (si ``Q_evap`` non nul) : la puissance est découpée en 20 pas
  ``Qevap_i`` de 0 à ``Q_evap``, et le profil de température du fluide est reconstruit
  point par point :

  .. math::

     T_{fluid,i} = T\!\left(H{=}h_{in} + \frac{Q_{evap,i}}{\dot{F}},\ P\right)

.. note::

   Le bilan côté eau (``Tw_inlet``, ``m_water_flow``, ``Twater_i``, pincement) et
   les attributs ``T1`` / ``T2`` présents dans d'anciens scripts de test sont
   **commentés dans le code actuel** (non actifs). Seul le profil côté fluide
   frigorigène (``Qevap_i``, ``Tfluid_i``) est calculé.

Paramètres
~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Description
     - Unité / défaut
   * - ``Ti_degC``
     - Température d'évaporation (impose ``P_evap`` via ``Q=0``)
     - °C (défaut ``None``)
   * - ``LP_bar``
     - Basse pression imposée (alternative à ``Ti_degC``)
     - bar (défaut ``None``)
   * - ``fluid``
     - Fluide frigorigène ; si ``None``, repris de ``Inlet.fluid``
     - str (défaut ``None``)
   * - ``surchauff``
     - Surchauffe imposée en sortie (au-dessus de ``Tsv``)
     - K (défaut 2)
   * - ``Inlet`` / ``Outlet``
     - Connecteurs ``FluidPort``
     - FluidPort

Sorties principales : ``Tsv``, ``Tl_sat``, ``Hsv``, ``Ssv``, ``To``, ``Ho``,
``So``, ``Q_evap``, ``Qevap_i``, ``Tfluid_i`` et le DataFrame ``df`` (index :
``fluid``, ``Outlet.F``, ``Pevap(bar)``, ``Tsv(°C)``, ``Hsv(kJ/kg)``,
``Ssv(kJ/kg-K)``, ``To(°C)``, ``Ho(kJ/kg)``, ``So(kJ/kg-K)``, ``Q_evap(kW)``).

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Evaporator import Evaporator
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    EVAP = Evaporator.Object()

    SOURCE.fluid = "R134a"
    SOURCE.Ti_degC = 0
    SOURCE.Pi_bar = 3
    SOURCE.F = 1               # kg/s
    SOURCE.calculate()

    EVAP.surchauff = 5         # 5 K de surchauffe
    Fluid_connect(EVAP.Inlet, SOURCE.Outlet)
    EVAP.calculate()

    print(EVAP.df)
    print("Puissance frigorifique :", EVAP.Q_evap / 1000, "kW")

    # Profil de température du fluide le long de l'évaporateur
    import matplotlib.pyplot as plt
    plt.plot(EVAP.Qevap_i, EVAP.Tfluid_i)
    plt.show()

Sortie réelle :

.. code-block:: text

                                 Evaporator
   Timestamp     2026-09-28 11:58:52.996101
   fluid                              R134a
   Outlet.F                               1
   Pevap(bar)                           3.0
   Tsv(°C)                         0.672064
   Hsv(kJ/kg)                     398.99515
   Ssv(kJ/kg-K)                    1.726715
   To(°C)                          5.672064
   Ho(kJ/kg)                     403.476789
   So(kJ/kg-K)                     1.742935
   Q_evap(kW)                    203.475164
   Puissance frigorifique : 203.47516440325376 kW

Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 18 60

   * - Grandeur
     - Défaut / plage utile
     - Effet sur le résultat
   * - ``EVAP.Ti_degC``
     - ``None`` ; −40 à +10 °C en froid
     - Impose la basse pression (pression de saturation à cette température)
       et **remplace** ``Inlet.P`` reçue de l'amont.
   * - ``EVAP.LP_bar``
     - ``None``
     - Autre façon d'imposer la basse pression. Si ``Ti_degC`` et ``LP_bar``
       sont saisis tous les deux, ``LP_bar`` l'emporte.
   * - ``EVAP.surchauff``
     - 2 K ; 3 à 8 K avec un détendeur thermostatique
     - Relève ``To`` d'autant au-dessus de ``Tsv`` ; ``Q_evap`` gagne environ
       0,9 kJ/kg par kelvin (R134a à −5 °C).
   * - ``EVAP.fluid``
     - ``None`` = repris de ``Inlet.fluid``
     - Si on le saisit, il écrase le fluide de l'entrée.
   * - Enthalpie d'entrée (``Inlet.h``, venue du détendeur)
     - celle du liquide en sortie de condenseur
     - Plus le liquide arrive froid (sous-refroidi), plus ``Q_evap`` est grand.
   * - Débit (``Inlet.F``)
     - —
     - ``Q_evap`` lui est proportionnel.

Variante exécutée : température d'évaporation et surchauffe
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

L'entrée est cette fois réaliste : un liquide à 39,5 °C, comme en sortie de
condenseur. ``Fluid_connect`` transmet son enthalpie, et ``Ti_degC`` impose la
basse pression : c'est exactement une détente isenthalpe.

.. code-block:: python

    # variante : température d'évaporation et surchauffe
    from ThermodynamicCycles.Evaporator import Evaporator
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    def evaporateur(Ti_degC, surchauff, T_liquide=40, fluid="R134a", F=1.0):
        """Liquide saturé à T_liquide détendu (h constant) -> évaporateur."""
        SOURCE = Source.Object()
        SOURCE.fluid = fluid
        SOURCE.Ti_degC = T_liquide - 0.5   # liquide juste sous la saturation
        SOURCE.Pi_bar = 15                 # pression du liquide (sans effet sur h)
        SOURCE.F = F                       # kg/s
        SOURCE.calculate()
        EVAP = Evaporator.Object()
        EVAP.Ti_degC = Ti_degC             # impose la basse pression
        EVAP.surchauff = surchauff
        Fluid_connect(EVAP.Inlet, SOURCE.Outlet)   # h conservée = détente isenthalpe
        EVAP.calculate()
        return EVAP

    print("température d'évaporation, 5 K de surchauffe")
    for t in [-10, -5, 0, 5]:
        e = evaporateur(t, 5)
        print(f"  {t:>3} °C : BP {e.Inlet.P / 1e5:5.3f} bar, "
              f"Q_evap {e.Q_evap / 1000:6.2f} kW")

    print("surchauffe à -5 °C")
    for sh in [0, 2, 5, 10]:
        e = evaporateur(-5, sh)
        print(f"  {sh:>2} K : sortie {e.To - 273.15:5.2f} °C, "
              f"Q_evap {e.Q_evap / 1000:6.2f} kW")

Sortie réelle :

.. code-block:: text

   température d'évaporation, 5 K de surchauffe
     -10 °C : BP 2.006 bar, Q_evap 141.35 kW
      -5 °C : BP 2.433 bar, Q_evap 144.44 kW
       0 °C : BP 2.928 bar, Q_evap 147.49 kW
       5 °C : BP 3.497 bar, Q_evap 150.49 kW
   surchauffe à -5 °C
      0 K : sortie -5.00 °C, Q_evap 140.08 kW
      2 K : sortie -3.00 °C, Q_evap 141.83 kW
      5 K : sortie  0.00 °C, Q_evap 144.44 kW
     10 K : sortie  5.00 °C, Q_evap 148.79 kW

Lecture : à 1 kg/s, ``Q_evap`` est l'effet frigorifique en kJ/kg. Remonter
l'évaporation de −10 à +5 °C ne le fait gagner que de 6 % ; le vrai gain d'une
évaporation plus haute est côté compresseur (moins de taux de compression),
qu'on voit dans :doc:`chiller`.

Cas limite refusé : évaporation au-dessus du point critique
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Evaporator import Evaporator
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "R134a"
    SOURCE.Ti_degC = 39.5
    SOURCE.Pi_bar = 15
    SOURCE.F = 1.0
    SOURCE.calculate()

    EVAP = Evaporator.Object()
    EVAP.Ti_degC = 120     # au-dessus de la température critique du R134a (101 °C)
    Fluid_connect(EVAP.Inlet, SOURCE.Outlet)
    try:
        EVAP.calculate()
    except ValueError as erreur:
        print("Refusé :", str(erreur)[:90])

Sortie réelle :

.. code-block:: text

   Refusé : Temperature to QT_flash [393.15 K] may not be above the numerical critical point of 374.21

Seul ce cas est refusé : une température d'évaporation **plus haute que celle
du liquide d'entrée** (60 °C pour un liquide à 40 °C) passe sans message et
donne un ``Q_evap`` positif physiquement impossible.

Pièges
~~~~~~

Deux comportements mesurés sur un même objet :

.. code-block:: python

    from ThermodynamicCycles.Evaporator import Evaporator
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "R134a"
    SOURCE.Ti_degC = 39.5
    SOURCE.Pi_bar = 15
    SOURCE.F = 1.0
    SOURCE.calculate()

    EVAP = Evaporator.Object()
    EVAP.Ti_degC = 0
    EVAP.LP_bar = 2.0       # les deux saisis : LP_bar l'emporte
    Fluid_connect(EVAP.Inlet, SOURCE.Outlet)
    EVAP.calculate()
    print("Pevap :", EVAP.Inlet.P / 1e5, "bar ; Tsv :", round(EVAP.Tsv - 273.15, 2), "°C")
    print("profil :", len(EVAP.Qevap_i), "puissances,", len(EVAP.Tfluid_i), "températures")
    EVAP.calculate()        # second appel sur le même objet
    print("profil :", len(EVAP.Qevap_i), "puissances,", len(EVAP.Tfluid_i), "températures")

Sortie réelle :

.. code-block:: text

   Pevap : 2.0 bar ; Tsv : -10.08 °C
   profil : 20 puissances, 20 températures
   profil : 20 puissances, 40 températures

* **LP_bar l'emporte sur Ti_degC** : ici l'évaporation se fait à
  −10,08 °C, pas à 0 °C. Ne saisissez qu'un des deux.
* **Le profil Tfluid_i s'allonge à chaque appel** de ``calculate()`` :
  après deux appels il a 40 points pour 20 puissances, et
  ``plt.plot(EVAP.Qevap_i, EVAP.Tfluid_i)`` échoue. Dans une boucle, créez un
  nouvel ``Evaporator.Object()`` à chaque calcul.
* **Ti_degC remplace la pression reçue** de l'amont mais garde son
  enthalpie : c'est voulu (détente isenthalpe), mais l'entrée doit être un
  liquide ou un diphasique, pas une vapeur déjà surchauffée.
* **Q_evap est en W** sur l'objet ; ``df`` l'affiche en kW.

.. _validation_condenseur_evaporateur:

Validation chiffrée : condenseur et évaporateur, Moran et al., Example 8.5
--------------------------------------------------------------------------

**Résultat.** Sur le cycle idéal de Moran, le condenseur et l'évaporateur
rendent les puissances publiées à +0,7 % près.

**Source** (relue) : M. J. Moran *et al.*, *Introduction to Thermal Systems
Engineering*, Wiley, 2003, **Example 8.5, p. 211-213** : R-134a, 0,08 kg/s,
vapeur saturée à 0 °C en sortie d'évaporateur, liquide saturé à 26 °C en sortie
de condenseur, compression isentropique. Le même exemple valide le cycle
complet dans :ref:`la page du groupe froid <chiller>`.

**Montage.** Chaque échangeur est alimenté par une ``Source`` qui reproduit son
état d'entrée publié : vapeur au refoulement isentropique (6,85 bar) pour le
condenseur, liquide saturé à 26 °C pour l'évaporateur (détente isenthalpe).

.. code-block:: python

    import contextlib, io
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Condenser import Condenser
    from ThermodynamicCycles.Evaporator import Evaporator
    from ThermodynamicCycles.Connect import Fluid_connect

    # Moran et al. (2003), Example 8.5 p. 211-213 : R-134a, 0,08 kg/s,
    # évaporation à 0 °C (vapeur saturée en sortie), condensation à 26 °C (liquide saturé).
    # Publié : h1 = 247,23 ; h2s = 264,7 ; h3 = h4 = 85,75 kJ/kg.
    F, fl = 0.08, "R134a"
    P_cond = PropsSI("P", "T", 299.15, "Q", 0, fl)
    s1 = PropsSI("S", "T", 273.15, "Q", 1, fl)
    T2s = PropsSI("T", "P", P_cond, "S", s1, fl)       # refoulement isentropique

    def source(T_degC, P_bar):
        s = Source.Object()
        s.fluid, s.Ti_degC, s.Pi_bar, s.F = fl, T_degC, P_bar, F
        with contextlib.redirect_stdout(io.StringIO()):
            s.calculate()
        return s

    COND = Condenser.Object()
    Fluid_connect(COND.Inlet, source(T2s - 273.15, P_cond / 1e5).Outlet)
    COND.subcooling = 0                               # liquide saturé en sortie
    COND.calculate()

    EVAP = Evaporator.Object()
    Fluid_connect(EVAP.Inlet, source(25.999, P_cond / 1e5 + 0.01).Outlet)  # liquide à 26 °C
    EVAP.Ti_degC = 0
    EVAP.surchauff = 0                                # vapeur saturée en sortie
    EVAP.calculate()

    print(f"Condenseur  : {COND.Q_cond / 1e3:.3f} kW (publié 0,08 x (264,7 - 85,75) = 14.316)")
    print(f"Évaporateur : {EVAP.Q_evap / 1e3:.3f} kW (publié 0,08 x (247,23 - 85,75) = 12.918)")

Sortie réelle :

.. code-block:: text

    Condenseur  : 14.419 kW (publié 0,08 x (264,7 - 85,75) = 14.316)
    Évaporateur : 13.011 kW (publié 0,08 x (247,23 - 85,75) = 12.918)

**Pourquoi +0,7 %.** Les tables du livre (Table T-6) et CoolProp ne donnent pas
la même différence d'enthalpie : 162,6 kJ/kg à l'évaporateur avec CoolProp
contre 161,5 dans la table. L'écart est le même sur les deux échangeurs.

**Consigne.** ``subcooling = 0`` et ``surchauff = 0`` pour retrouver un cycle de
manuel ; les défauts (0 et 2 K) ne sont pas ceux des exemples publiés.

.. admonition:: Validation : Moran et al. 2003, Example 8.5 p. 211-213, relu
   :class: validation

   **Source** : Moran et al., *Introduction to Thermal Systems Engineering*, 2003.
   **Montage** : R-134a, 0,08 kg/s, évaporation 0 °C, condensation 26 °C.

   .. list-table::
      :header-rows: 1

      * - Échangeur (kW)
        - Publié
        - Modèle
        - Écart
      * - Condenseur
        - 14.316
        - 14.419
        - +0,7 %
      * - Évaporateur
        - 12.918
        - 13.011
        - +0,7 %

   **Conclusion.** Validé à +0,7 % ; l'écart vient des tables de propriétés
   (détail : :ref:`validation_condenseur_evaporateur`).

.. _evaporative_cooler:

EvaporativeCooler (Refroidisseur évaporatif)
--------------------------------------------

.. warning::

   **Module non implémenté (stub).** Le package
   ``ThermodynamicCycles/EvaporativeCooler/`` ne contient qu'un fichier
   ``__init__.py`` **vide** : aucune classe, aucune équation, aucun paramètre.
   Aucun modèle de refroidissement évaporatif n'est disponible à ce jour dans le
   code. Cette section est un emplacement réservé.

   Pour un traitement de l'air humide (flux sensible / latent, humidité
   absolue, déshumidification), voir les modules ``Frost`` ci-dessous, qui
   contiennent la physique d'air humide effectivement implémentée.

.. _frost:

Frost (Givrage des échangeurs)
------------------------------

Rôle
~~~~

Le package ``Frost`` modélise le **givrage d'un échangeur tube-ailettes** en
fonctionnement à basse température (évaporateurs / batteries froides sous 0 °C).
Il reprend les corrélations de la thèse Hadid (2012,
``pastel.hal.science/tel-01674498v1``, chapitre 2 §6), recalées sur 60 essais
(maquettes M01–M04). Le composant intégré
principal est ``FrostedFinnedTubeHEX`` ; les autres modules sont ses briques ou
des variantes autonomes portées depuis un modèle Modelica.

Modules du package
~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Module
     - Rôle
   * - ``FrostedFinnedTubeHEX``
     - Échangeur tube-ailettes givrant complet (air humide + réfrigérant +
       croissance du givre + pertes de charge). Composant de haut niveau.
   * - ``CroissanceDuGivre``
     - Modèle dynamique 1D autonome de croissance du givre (Nx nœuds, port
       Modelica ``Croissance_Du_Givre.CroissanceDuGivre``).
   * - ``TubeFinGeometry``
     - Géométrie tube à ailettes rondes ; calcule surfaces, sections et
       épaisseur d'ailette effective ``Y_eff = Y0 + 2·delta_f``.
   * - ``Air``
     - Conditions amont air humide : flux sensible / latent, ``h_a``, ``h_m``
       (port Modelica ``Air``).
   * - ``Fin``
     - Ailette froide : fournit ``Tp`` (paroi) et ``A_T`` (port Modelica ``Fin``).
   * - ``correlations``
     - Corrélations de base : ``Kff`` (conductivité givre, Yonko-Sepsy),
       ``rho_ff`` (densité givre, Hayashi 1977), ``ECKERT_DRAKE`` (diffusion
       vapeur-air), ``Pvsat`` (ASHRAE 2005), ``Humid_absolue``, ``Nu_Plaque``,
       ``Colburn_Factor``…
   * - ``correlations_thesis``
     - Corrélations recalées de la thèse : Briggs-Young (nu / givrée),
       fonction de Lewis Hadid, coefficient de transfert de masse,
       Sieder-Tate / Dittus-Boelter (interne), Vampola (pertes de charge givrées).

FrostedFinnedTubeHEX
~~~~~~~~~~~~~~~~~~~~~

.. note::

   **Modèle refait le 10/12/2026** (bibliothèque 202612100012). L'ancien calcul ignorait le frigoporteur et dépendait du
   pas de temps : refaites les études antérieures. Il reste accessible par ``couplage = 'historique'``, pour comparaison seulement.

**Connecteurs.** Contrairement au condenseur / évaporateur, ce module
**n'utilise pas de** ``FluidPort`` (le ``FluidPort`` ne porte pas l'humidité).
Les conditions amont sont passées en **paramètres scalaires** de la classe :
côté air (``T_in_air``, ``P_air``, ``HR_in``, ``m_a``) et côté réfrigérant /
frigoporteur (``fluid_ref``, ``T_in_ref``, ``P_ref``, ``m_ref``). Les grandeurs
aval (``T_out_air``, ``HR_out``, ``T_out_ref``) sont des attributs de sortie.
La géométrie est fournie par l'instance ``self.geom = TubeFinGeometry()``.

**Chaîne de couplage physique :**

::

   Air humide --[h_a, h_m]--> [givre] --[Kff/delta_f]--> ailette --[Tube]--> réfrigérant

**Équations réelles (air humide).** À chaque appel de ``calculate()`` :

* Coefficient convectif air ``h_a`` via Briggs-Young (givrée ou sèche selon
  ``use_frosted_correlation``) : ``Nu_air`` puis ``h_a = Nu_air · k_a / d_r``.
  Le nombre de Reynolds utilise la vitesse à section minimale
  ``V_max = V_face · (S_face / S_min)`` (effet venturi inter-ailettes).
* Coefficient de transfert de masse ``h_m`` via la fonction de Lewis recalée
  Hadid : ``S_super`` (sursaturation, rapportée à la vapeur saturante à la surface du givre) → ``Le_f`` → ``h_m``.
* Flux sensible et givre déposé, avec l'air pris à sa **moyenne entrée-sortie** :

  .. math::

     Q_{sens} = \dot m_a C_{p,a} (T_{in} - T_{out}) = h_a A \left(\frac{T_{in} + T_{out}}{2} - T_s\right)

  .. math::

     \dot m_f = \dot m_a (w_{in} - w_{out}) = h_m A \left(\frac{w_{in} + w_{out}}{2} - w_s\right), \qquad
     Q_{total} = Q_{sens} + L_{sv} \dot m_f

* Le même flux total traverse le givre, le tube, puis rejoint le frigoporteur pris à sa température moyenne :

  .. math::

     Q_{total} = h_i A_i \left(T_i - \frac{T_{ref,in} + T_{ref,out}}{2}\right)
     = \dot m_{ref} C_{p,ref} (T_{ref,out} - T_{ref,in})

Une seule inconnue ferme l'ensemble : la température de surface du givre ``T_s_givre``. L'écart de fermeture est publié dans
``residual`` (K). Équations 2.53 à 2.68 de la thèse, p. 93-97.

**Croissance du givre.** Une partie du givre épaissit la couche, l'autre la densifie. Le pas ``t`` est découpé en
``n_substeps_frost`` sous-pas. L'épaisseur, la densité et la masse restent en mémoire d'un appel à l'autre.

**Perte de charge côté air** : corrélation de Vampola modifiée par Hadid (éq. 2.92).

Paramètres principaux (``__init__``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Description
     - Unité / défaut
   * - ``T_in_air``
     - Température d'air amont
     - K (286.0)
   * - ``P_air``
     - Pression de l'air : à baisser en altitude
     - Pa (101325)
   * - ``HR_in``
     - Humidité relative amont
     - – (0.50)
   * - ``m_a``
     - Débit d'air total (peut chuter avec ``dP``)
     - kg/s (0.22)
   * - ``use_frosted_correlation``
     - Corrélation air givrée (eq 2.91) vs sèche (eq 2.83)
     - bool (True)
   * - ``fluid_ref``
     - Frigoporteur, nom CoolProp. Par défaut le Temper -55 des essais. Fluide inconnu ou gelé : refusé
     - str ('INCOMP::AS55')
   * - ``T_in_ref``
     - Température réfrigérant amont
     - K (233.15 = −40 °C)
   * - ``P_ref``
     - Pression réfrigérant
     - Pa (2e5)
   * - ``m_ref``
     - Débit réfrigérant
     - kg/s (0.5)
   * - ``Cp_a`` / ``rho_a`` / ``mu_a`` / ``k_a`` / ``Lsv``
     - Constantes air sec / chaleur latente de sublimation
     - SI (1006 / 1.198 / 1.82e-5 / 0.02581 / 2834.5e3)
   * - ``t``
     - Pas de temps d'intégration
     - s (60.0)
   * - ``n_substeps_frost``
     - Nombre de sous-pas dans ``t``
     - – (30)
   * - ``couplage``
     - ``'hadid_2012'``, ou ``'historique'`` (ancien calcul, faux)
     - str ('hadid_2012')
   * - ``delta_f``
     - Épaisseur initiale de givre (état dynamique)
     - m (1e-5)
   * - ``rho_f``
     - Densité initiale de givre (état dynamique)
     - kg/m³ (25.0)
   * - ``Frost``
     - Masse cumulée de givre (état dynamique)
     - kg (0.0)
   * - ``Nx_frost``
     - Nombre de nœuds dans la couche de givre
     - – (4)

Le DataFrame ``df`` restitue notamment : ``delta_f_mm``, ``rho_f``, ``Frost_g``,
``Tair_in/out_degC``, ``Tref_in/out_degC``, ``Ts_givre_degC``, ``Tp_paroi_degC``,
``HR_in``, ``HR_out``, ``S_super``, ``Le_f``, ``V_face``, ``V_max``,
``Re_d_air``, ``Re_ref``, ``h_a_W_m2K``, ``h_m_kg_m2s``, ``h_i_W_m2K``,
``Q_sens_W``, ``Q_lat_W``, ``Q_total_W``, ``dP_air_Pa``, ``m_f_mg_s``, etc.

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Frost.FrostedFinnedTubeHEX import Object as FrostedHEX

    hx = FrostedHEX()

    # Conditions air humide amont
    hx.T_in_air = 278.15       # K (5 °C)
    hx.HR_in = 0.80            # 80 % HR
    hx.m_a = 0.60              # kg/s

    # Côté frigoporteur : Temper -55, entrée à -25 °C
    hx.fluid_ref = 'INCOMP::AS55'
    hx.T_in_ref = 248.15       # K
    hx.m_ref = 0.5             # kg/s

    hx.t = 60.0                # pas de temps : 60 s

    # 30 pas de 60 s = 30 min de givrage (état dynamique persistant)
    for _ in range(30):
        hx.calculate()

    print(hx.df)
    print(f"Épaisseur de givre     : {hx.delta_f * 1000:.2f} mm")
    print(f"Masse de givre cumulée : {hx.Frost * 1000:.0f} g")
    print(f"Perte de charge air    : {hx.dP_air:.2f} Pa")

Sortie réelle :

.. code-block:: text

                  FrostedFinnedTubeHEX
   Timestamp                       NaN
   delta_f_mm                 0.102020
   rho_f                    245.443736
   Frost_g                  640.408703
   Tair_in_degC               5.000000
   Tair_out_degC              0.590918
   Tref_in_degC             -25.000000
   Tref_out_degC            -22.347426
   Ts_givre_degC             -6.066777
   Tp_paroi_degC             -6.117772
   HR_in                      0.800000
   HR_out                     0.944602
   S_super                    0.903871
   Le_f                       1.465080
   V_face                     0.485185
   V_max                      0.959281
   Re_d_air                1603.853972
   Re_ref                    86.731893
   h_a_W_m2K                 11.624548
   h_m_kg_m2s                 0.007830
   h_i_W_m2K                194.562205
   Q_sens_W                2661.321638
   Q_lat_W                 1008.595526
   Q_total_W               3669.917164
   dP_air_Pa                  1.090925
   m_f_mg_s                 355.828374
   A_T_m2                     1.614574
   s_mm                       2.035960
   Y_eff_mm                   0.504040
   Épaisseur de givre     : 0.10 mm
   Masse de givre cumulée : 640 g
   Perte de charge air    : 1.09 Pa

La batterie reçoit 3,7 kW : 2,7 kW refroidissent l'air, 1,0 kW vient du givre qui se dépose. En 30 min, 640 g se déposent.

.. figure:: ../images/002_echangeur_givrant_temps.svg
   :alt: Épaisseur et masse de givre, puis puissances totale, sensible et latente, sur une heure de givrage de la batterie de l'exemple
   :align: center
   :width: 652px

   La batterie de l'exemple, prolongée à 60 min par pas de 60 s. À 30 min (trait gris), on retrouve la sortie : 0,10 mm
   de givre, 640 g et 3,67 kW. En une heure, le givre atteint 0,18 mm et 1 280 g. La puissance latente reste à 1,0 kW ;
   la puissance totale baisse de 3,78 à 3,60 kW, par la seule part sensible. Le débit d'air est fixé : la baisse due au
   ventilateur n'est pas comptée.

.. _echangeur_givrant_reglages:

Variante : frigoporteur, altitude, pas de temps
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    # à la suite : le même givrage de 30 min, un seul réglage changé à chaque fois
    def givrage(pas=60.0, T_ref_mi_parcours=None, **reglages):
        hx = FrostedHEX()
        hx.T_in_air, hx.HR_in, hx.m_a, hx.T_in_ref, hx.t = 278.15, 0.80, 0.60, 248.15, pas
        for nom, valeur in reglages.items():
            setattr(hx, nom, valeur)
        n = round(1800 / pas)
        for i in range(n):
            if T_ref_mi_parcours and i == n // 2:
                hx.T_in_ref = T_ref_mi_parcours
            hx.calculate()
        return f"{hx.Q_total:5.0f} W   {1000 * hx.Frost:4.0f} g   surface {hx.T_s_givre - 273.15:5.1f} °C"

    print("exemple ci-dessus                :", givrage())
    print("frigoporteur : 0,2 kg/s          :", givrage(m_ref=0.2))
    print("frigoporteur : 2 kg/s            :", givrage(m_ref=2.0))
    print("frigoporteur à -15 °C dès 15 min :", givrage(T_ref_mi_parcours=258.15))
    print("site à 1 500 m (84 556 Pa)       :", givrage(P_air=84556.0))
    print("pas de 10 s                      :", givrage(pas=10.0))
    for nom, reglages in (("frigoporteur à -5 °C", dict(T_in_ref=268.15)), ("eau à -25 °C", dict(fluid_ref="water"))):
        try:
            givrage(**reglages)
        except ValueError as erreur:
            print(nom, "refusé :", str(erreur)[23:95])

Sortie réelle :

.. code-block:: text

    exemple ci-dessus                :  3670 W    640 g   surface  -6.1 °C
    frigoporteur : 0,2 kg/s          :  2814 W    389 g   surface  -3.7 °C
    frigoporteur : 2 kg/s            :  4924 W   1016 g   surface -10.2 °C
    frigoporteur à -15 °C dès 15 min :  2392 W    463 g   surface  -2.9 °C
    site à 1 500 m (84 556 Pa)       :  3710 W    725 g   surface  -5.8 °C
    pas de 10 s                      :  3670 W    640 g   surface  -6.1 °C
    frigoporteur à -5 °C refusé : surface a 0.72 degC, au-dessus de 0 degC. Le modele ne decrit ni la cond
    eau à -25 °C refusé : proprietes de 'water' introuvables a -25.00 degC et 2e+05 Pa (For now, w

* **Le débit de frigoporteur compte** : de 0,2 à 2 kg/s, la puissance passe de 2,8 à 4,9 kW et le givre fait plus que doubler.
* **L'altitude augmente le givre** : 13 % de plus à 1 500 m, à même humidité relative et même débit d'air.
* **Le pas de temps ne change plus le résultat.**
* **Surface au-dessus de 0 °C : refus.** Le modèle ne décrit ni la condensation ni le dégivrage.

**Pièges.**

* **Lisez les avertissements.** Le modèle en émet un si la sursaturation ``S_super`` dépasse 3, limite des essais de la thèse,
  et un autre si l'air sort sursaturé. C'est le cas avec de l'air à 13 °C et un frigoporteur à −40 °C : ``S_super`` y
  atteint 6,9.
* **Batterie à plusieurs rangs.** Le modèle met tous les tubes côte à côte face à l'air. Avec trois rangs, la vitesse d'air
  calculée est trois fois trop faible. Décrivez un rang à la fois, l'air sortant de l'un entrant dans le suivant.
* **Débit d'air constant.** Le givre augmente la perte de charge ``dP_air``, mais ``m_a`` ne baisse pas tout seul. Sur une
  installation réelle, réduisez-le d'après la courbe du ventilateur.

.. _validation_echangeur_givrant:

Contrôle : une heure de givrage de la thèse
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Frost.correlations import Pvsat
    from ThermodynamicCycles.Frost.FrostedFinnedTubeHEX import Object as FrostedHEX

    # Hadid (2012), figure 2.41 p. 114, débit d'air constant : un tube de la maquette M03P3
    hx = FrostedHEX()
    hx.geom.FPI, hx.geom.L_T, hx.geom.N_T = 6, 0.254, 1         # 6 ailettes par pouce, 0,254 m, un tube
    hx.T_in_air, hx.HR_in = 278.15, 722.0 / Pvsat(278.15)       # vapeur d'eau déduite de la figure : 722 Pa
    hx.rho_a, hx.mu_a, hx.k_a = 1.265, 1.74e-5, 0.0246          # air à 5 °C
    hx.m_a, hx.m_ref, hx.T_in_ref = 0.0383 * 1.265, 0.5 / 4, 248.15

    LU = {0: (59.5, -4.85, 0.775), 3600: (38.5, -5.87, 0.945)}  # h_a, surface du givre, sursaturation
    for instant, lu in LU.items():
        hx.t = 0.001 if instant == 0 else 60.0
        for _ in range(1 if instant == 0 else 60):
            hx.calculate()
        print(f"{instant:4d} s   h_a {hx.h_a:5.1f} (lu {lu[0]})   surface {hx.T_s_givre - 273.15:6.2f} °C (lu {lu[1]})"
              f"   S {hx.S_super:.3f} (lu {lu[2]})")

Sortie réelle :

.. code-block:: text

       0 s   h_a  58.3 (lu 59.5)   surface  -4.95 °C (lu -4.85)   S 0.789 (lu 0.775)
    3600 s   h_a  37.9 (lu 38.5)   surface  -6.98 °C (lu -5.87)   S 1.130 (lu 0.945)

.. admonition:: Validation partielle : Hadid 2012, figure 2.41 p. 114
   :class: validation

   **Source.** Z. Hadid, thèse MINES ParisTech, 2012 (HAL tel-01674498), figure 2.41 p. 114, courbes à débit d'air constant,
   lues sur l'image. **Ces courbes sont la simulation de la thèse, pas des mesures.**

   **Montage.** Un tube à ailettes, 0,0383 m³/s d'air à 5 °C, frigoporteur à −25 °C. La thèse ne nomme pas l'essai : la
   maquette, l'humidité et le frigoporteur sont déduits de la figure.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Thèse
        - Modèle
        - Écart
      * - Échange côté air au départ (W/m².K)
        - 59,5
        - 58,3
        - −2,0 %
      * - Échange côté air après 1 h
        - 38,5
        - 37,9
        - −1,6 %
      * - Surface du givre au départ (°C)
        - −4,85
        - −4,95
        - −0,1 K
      * - Surface du givre après 1 h
        - −5,87
        - −6,98
        - **−1,1 K**

   **Ce que disent les chiffres.** L'échange côté air est suivi à 2 % près. La surface du givre refroidit deux fois trop vite :
   2,0 K en une heure, contre 1,0 K. Cet écart n'est pas expliqué.

   **Conclusion.** Le départ est retrouvé, l'évolution seulement en partie. La masse de givre n'est comparée à aucune mesure :
   gardez une marge.

CroissanceDuGivre (modèle 1D autonome)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Modèle de croissance du givre discrétisé en ``Nx`` nœuds (défaut 10), utilisable
seul. Entrées : température de paroi ``Tp``, surface ``A_T``, flux sensible
``Qsens_in`` et latent ``Qlat_in`` (fournis par les modules ``Fin`` et ``Air``).
À chaque pas :

* résolution du profil ``T[1..Nx]`` par ``fsolve`` (conduction ``Kff(rho_f)`` +
  diffusion de vapeur avec terme latent ``Lsv·Mu·f[i]·(T[i+1]−T[i])``, conditions
  limites paroi ``T[0]=Tp`` et surface ``Q_sens``) ;
* répartition du flux massique ``m_f = Qlat_in / Lsv`` en ``m_rho``
  (densification) et ``m_delta`` (croissance) ;
* intégration Euler explicite de ``delta_f``, ``rho_f`` et ``Frost`` (mêmes
  équations que ci-dessus).

État persistant entre appels : ``T`` (profil), ``delta_f``, ``rho_f``, ``Frost``.
Le DataFrame ``df`` fournit ``Tp_degC``, ``Ts_degC``, ``A_T_m2``, ``delta_f_mm``,
``rho_f_kgm3``, ``Frost_kg``, ``m_f_mgs``, ``m_delta_mgs``, ``m_rho_mgs``,
``Mu``, ``Kff_W_mK``, ``Q_fin_W``.

.. admonition:: Validation : Hadid 2012 (thèse), relue, non rejouée ici
   :class: validation

   **Hadid (2012), thèse détenue et lue.** Deux validations y sont publiées :
   (1) **plaque plane**, ch.2 §5.2.4 p.86-87, figures 2.18 à 2.21 : l'épaisseur
   de givre calculée est confrontée aux mesures expérimentales de **Sahin
   (1994)** (plaque d'aluminium 50,6 × 30,4 cm) et aux modèles de Cheng & Cheng
   (2001), Jones & Parker (1975) et Sherif et al. (1993) ; (2) **échangeur avec
   givrage**, maquettes M01P3 à M04P3, **60 essais** (Tableau 2.2) : flux
   sensible ±8 %, masse de givre ±15 %, flux total ±12 %. Les corrélations
   utilisées ici sortent de ces essais (Briggs-Young recalée éq. 2.91, fonction
   de Lewis éq. 2.90, facteur de sursaturation éq. 2.89, Vampola éq. 2.92).

   Source : **Z. Hadid, *Gazéification du GNL par cycle de Brayton associé à une
   boucle caloportrice et une pompe à chaleur*, thèse de doctorat, MINES
   ParisTech, 2012** (HAL tel-01674498), ch.2 §5.2.4 p.86-87 et Tableau 2.2.

   **Conclusion.** Écarts publiés par la thèse (±8 à ±15 %) pour son propre modèle ; aucun essai n'est
   rejoué ici. Pour ``FrostedFinnedTubeHEX``, voir :ref:`validation_echangeur_givrant`.

