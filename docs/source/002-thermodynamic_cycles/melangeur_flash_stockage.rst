.. _melangeur_flash_stockage:

Mélangeur, bouteille flash et stockage mélangé
==============================================

Quatre primitives de flowsheet du paquet ``ThermodynamicCycles`` :

.. figure:: ../images/schema_flowsheet_primitives.svg
   :alt: Quatre primitives de flowsheet — Mélangeur (N flux vers un),
         FlashTank (détente et séparation L/V), MulticomponentFlash
         (Rachford-Rice), MixedStorage (réponse exponentielle)
   :width: 100%
   :align: center

   Quatre opérations, quatre questions. Le **mélangeur** réunit ; la
   **bouteille flash** détente et sépare ; le **flash multiconstituants**
   partage un mélange entre vapeur et liquide à l'équilibre ; le **stockage
   mélangé** répond dans le temps avec une constante de temps.

   Toutes échangent par ``FluidPort`` (``fluid``, ``F`` en kg/s, ``P`` en Pa,
   ``h`` en J/kg) : elles se chaînent donc entre elles et avec le reste de la
   bibliothèque sans adaptation.


- **Mélangeur** (``Mixer``) : réunit :math:`N` flux d'un même fluide (bilan
  masse + énergie) ;
- **Bouteille flash** (``FlashTank``) : détente à pression imposée et séparation
  liquide/vapeur saturés ;
- **Ballon dynamique physique** (``FlashTankDynamique``) : volume fermé suivi en
  masse et énergie interne — le ballon tel qu'il se comporte dans le temps ;
- **Flash multi-constituants** (``MulticomponentFlash``) : partage d'un mélange
  entre vapeur et liquide en équilibre (Rachford-Rice) ;
- **Stockage mélangé** (``Tank.MixedStorage``) : ballon monocouche parfaitement
  mélangé, réponse thermique exponentielle.


Toutes échangent l'information par des ``FluidPort`` (attributs ``fluid``, ``F``
en kg/s, ``P`` en Pa, ``h`` en J/kg).

.. _melangeur:

Mélangeur (``ThermodynamicCycles.Mixer``)
-----------------------------------------

Rôle
~~~~

Le modèle ``ThermodynamicCycles.Mixer.Mixer`` réunit **plusieurs flux d'un même
fluide** en un seul flux de sortie, par **mélange adiabatique sans perte**.
Primitive nécessaire aux réchauffeurs d'eau alimentaire à mélange (cycle de
Rankine régénératif), aux collecteurs, à la cogénération, etc.

Connecteurs
~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 26 18 56

   * - Port
     - Type
     - Rôle
   * - ``Inlets``
     - liste de ``FluidPort``
     - flux entrants (2 par défaut via ``n_inlets``, extensible)
   * - ``Inlet1`` / ``Inlet2``
     - ``FluidPort``
     - alias pratiques de ``Inlets[0]`` / ``Inlets[1]``
   * - ``Outlet``
     - ``FluidPort``
     - flux sortant (mélange)

Un port supplémentaire s'ajoute par ``add_inlet()`` (crée le port, l'ajoute à
``Inlets`` et le renvoie). Seuls les flux **actifs** (``F`` non nul et
:math:`F > 0`) participent au calcul ; l'absence de flux actif lève une
``ValueError``.

Équations
~~~~~~~~~

Sur les seuls flux actifs (bilans de masse et enthalpique) :

.. math::

   F_{out} = \sum_i F_i
   \qquad
   h_{out} = \frac{\sum_i F_i\,h_i}{F_{out}}

Le fluide de sortie est celui du premier flux actif. La pression de sortie vaut
la **pression imposée** si ``Po_bar`` est défini, sinon la **pression la plus
faible** des entrées :

.. math::

   P_{out} =
   \begin{cases}
   10^5 \cdot P_{o,bar} & \text{si } P_{o,bar} \text{ défini} \\
   \min_i P_i & \text{sinon}
   \end{cases}

La température de sortie est déduite par CoolProp :
:math:`T_{o} = T(P_{out}, h_{out}) - 273{,}15` (°C).

Mélange multi-constituants
~~~~~~~~~~~~~~~~~~~~~~~~~~

Quand les courants portent une **composition**, le mélangeur en fait le bilan
**constituant par constituant** au lieu de reconduire la composition du premier
courant. C'est la conservation de la masse de chaque espèce ; le bilan global
n'en est que la somme :

.. math::

   w_{o,i} = \frac{\sum_k F_k\, w_{k,i}}{\sum_k F_k}

La base (molaire ou massique) doit être la même sur tous les courants d'entrée ;
une incohérence lève une erreur explicite plutôt que de produire un mélange
silencieusement faux.

.. note::
   Le **défaut historique est inchangé** : sans composition renseignée, le
   mélangeur se comporte exactement comme décrit ci-dessus. L'option
   multi-constituants ne s'active que si les courants la portent, si bien
   qu'aucune scène existante ne change de résultat.



Paramètres
~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 16 62

   * - Attribut
     - Défaut
     - Description
   * - ``n_inlets``
     - 2
     - nombre de ports d'entrée créés à l'instanciation
   * - ``Po_bar``
     - ``None``
     - pression de sortie imposée (bar) ; sinon min des entrées
   * - ``pressure_rule``
     - ``"min"``
     - ``"min"`` : pression la plus faible des entrées ; ``"inlet_a"`` :
       pression de la première entrée. Sans effet si ``Po_bar`` est donné
   * - ``Timestamp``
     - ``None``
     - horodatage reporté dans ``df``

Sorties : ``Outlet`` (mélange), ``To`` (température de sortie, °C) et ``df``
(récapitulatif : fluide, nombre de flux, ``F_totale_kgs``, ``P_sortie_bar``,
``T_sortie_degC``).

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Mixer import Mixer
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    mix = Mixer.Object(n_inlets=2)

    P = 3e5
    mix.Inlet1.fluid = "water"
    mix.Inlet1.P = P
    mix.Inlet1.F = 1.0
    mix.Inlet1.h = ThermoPropsSI("H", "P", P, "T", 20 + 273.15, "water")

    mix.Inlet2.fluid = "water"
    mix.Inlet2.P = P
    mix.Inlet2.F = 0.5
    mix.Inlet2.h = ThermoPropsSI("H", "P", P, "T", 80 + 273.15, "water")

    mix.calculate()
    print("Débit total :", round(mix.Outlet.F, 3), "kg/s")
    print("T mélange   :", round(mix.To, 2), "°C")

Sortie réelle :

.. code-block:: text

   Débit total : 1.5 kg/s
   T mélange   : 40.02 °C

.. _injection_est_un_melangeur:

Injection, port d'économiseur, aspiration commune : le même mélangeur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Dans un cycle frigorifique, une injection est un mélangeur.** Le bilan ne
change pas : débits additionnés, enthalpies pondérées. La librairie n'a donc
qu'un seul calcul, et PyqtSimulator un seul nœud, « Mélangeur fluides » (2 ou
3 entrées).

.. list-table::
   :header-rows: 1
   :widths: 34 33 33

   * - Rôle dans le cycle
     - Entrée 1
     - Entrée 2
   * - Injection de désurchauffe
     - refoulement de l'étage BP
     - liquide détendu à la pression intermédiaire
   * - Port d'économiseur
     - vapeur en cours de compression
     - vapeur de l'économiseur
   * - Barbotage dans la bouteille
     - refoulement de l'étage BP
     - liquide et vapeur détendus
   * - Aspiration commune
     - sortie du premier évaporateur
     - sortie du second

Exemple : désurchauffe entre deux étages au R134a, à 4 bar.

.. code-block:: python

   from ThermodynamicCycles.Mixer import Mixer
   from CoolProp.CoolProp import PropsSI

   fluide, P = "R134a", 4.0e5
   mel = Mixer.Object()
   mel.pressure_rule = "inlet_a"          # pression du refoulement BP

   # Refoulement du compresseur BP : vapeur à 45 °C
   mel.Inlet1.fluid, mel.Inlet1.P, mel.Inlet1.F = fluide, P, 1.0
   mel.Inlet1.h = PropsSI("H", "P", P, "T", 45 + 273.15, fluide)

   # Injection : liquide pris au condenseur (40 °C, saturé), détendu à 4 bar
   mel.Inlet2.fluid, mel.Inlet2.P, mel.Inlet2.F = fluide, P, 0.15
   mel.Inlet2.h = PropsSI("H", "T", 40 + 273.15, "Q", 0, fluide)

   mel.calculate()
   Tsat = PropsSI("T", "P", P, "Q", 1, fluide) - 273.15
   print(f"Débit aspiré par l'étage HP : {mel.Outlet.F:.2f} kg/s")
   print(f"Température d'aspiration HP : {mel.To:.1f} °C")
   print(f"Surchauffe restante         : {mel.To - Tsat:.1f} K")

Sortie réelle :

.. code-block:: text

   Débit aspiré par l'étage HP : 1.15 kg/s
   Température d'aspiration HP : 19.5 °C
   Surchauffe restante         : 10.5 K

Augmentez ``mel.Inlet2.F`` pour refroidir davantage. Gardez une surchauffe
positive : à 0 K, le compresseur aspire du liquide.

Scènes livrées : :ref:`injection de désurchauffe et sous-refroidissement
<scene_3_bi_etage_inj_partielle_sous_refroid_et_desurchauffe>`.

**Ce qui n'est pas ce mélangeur**, parce que le calcul est différent :

- l'éjecteur, qui conserve la quantité de mouvement ;
- le té, qui ajoute une perte de charge ;
- la bouteille flash, qui sépare liquide et vapeur ;
- le mélange d'air humide, qui suit aussi la teneur en eau.

.. note::
   Une entrée non reliée compte pour un débit nul. Avant la version
   202612241300, un mélangeur de PyqtSimulator relié par sa seule première
   entrée comptait ce courant deux fois.

.. _flashtank:

Bouteille flash (``ThermodynamicCycles.FlashTank``)
---------------------------------------------------

Rôle
~~~~

Le modèle ``ThermodynamicCycles.FlashTank.FlashTank`` (portage du modèle Modelica
``FlashTank_pressureFixed``) simule une **détente flash à pression imposée**. Un
fluide (souvent sous-refroidi ou saturé) entre à :math:`P_a`, est détendu à
:math:`P_{flash} < P_a`, produisant un mélange diphasique. Le ballon **sépare la
vapeur du liquide**, tous deux saturés à :math:`P_{flash}`.

Connecteurs
~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Port
     - Modelica
     - Rôle
   * - ``Inlet``
     - ``port_a``
     - entrée amont (haute pression, liquide en général)
   * - ``Outlet_vapor``
     - ``port_b``
     - vapeur saturée à :math:`P_{flash}`
   * - ``Outlet_liquid``
     - ``port_c``
     - liquide saturé à :math:`P_{flash}`

Équations
~~~~~~~~~

Enthalpies de saturation à :math:`P_{flash}` (CoolProp,
:math:`Q=1` rosée / :math:`Q=0` bulle) :

.. math::

   h_v = h(P_{flash}, Q=1)
   \qquad
   h_l = h(P_{flash}, Q=0)
   \qquad
   T_{flash} = T(P_{flash}, Q=0)

Bilans de masse et d'énergie (:math:`m_a = m_b + m_c`,
:math:`m_a h_a = m_b h_b + m_c h_c`) donnent la **fraction vapeur produite** par
conservation de l'enthalpie, bornée dans :math:`[0, 1]` :

.. math::

   x = \frac{h_a - h_l}{h_v - h_l}, \qquad x \in [0, 1]

Débits séparés et chaleur latente libérée par la vapeur produite :

.. math::

   F_v = x\,F_a \qquad F_l = (1 - x)\,F_a
   \qquad
   Q_{flash} = F_v\,(h_v - h_l)

.. note::
   **Entrée hors de la cloche : rien ne se sépare.** Un liquide sous-refroidi
   (:math:`h_a < h_l`) sort entièrement par ``Outlet_liquid``, une vapeur surchauffée
   (:math:`h_a > h_v`) par ``Outlet_vapor``, **à l'enthalpie d'entrée** ; ``phase`` vaut
   ``"liquide"`` ou ``"vapeur"`` au lieu de ``"diphasique"``. Avant la version 202612241500, la
   sortie était rendue saturée : 1 kg/s d'eau à 20 °C et 3 bar gagnait 477 kW sans source.

Paramètres
~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 16 62

   * - Attribut
     - Défaut
     - Description
   * - ``P_flash``
     - ``None``
     - pression de flash (Pa) ; si ``None``, prend ``Inlet.P`` (pas de détente)
   * - ``single_phase``
     - ``"pass"``
     - entrée monophasique : ``"pass"`` la laisse passer, ``"refuse"`` lève ``SinglePhaseInletError``
       (:ref:`option <flashtank_single_phase>`)
   * - ``Timestamp``
     - ``None``
     - horodatage reporté dans ``df``

Sorties : ``x`` (fraction vapeur), ``h_vapor`` / ``h_liquid`` (J/kg),
``T_flash_degC`` (contenu du ballon), ``T_sat_degC``, ``phase``, ``Q_flash_W``, les ports ``Outlet_vapor`` / ``Outlet_liquid``,
et ``df`` (dont ``F_vapor_kgs``, ``F_liquid_kgs``, ``Q_flash_kW``).

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.FlashTank import FlashTank
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    flash = FlashTank.Object()

    # Eau saturée à 10 bar détendue à 1 bar
    P_in = 10e5
    flash.Inlet.fluid = "water"
    flash.Inlet.P = P_in
    flash.Inlet.F = 1.0
    flash.Inlet.h = ThermoPropsSI("H", "P", P_in, "Q", 0, "water")  # liquide saturé
    flash.P_flash = 1e5

    flash.calculate()
    print("Fraction vapeur x :", round(flash.x, 4))
    print("T flash           :", round(flash.T_flash_degC, 2), "°C")
    print("Débit vapeur      :", round(flash.Outlet_vapor.F, 4), "kg/s")

Sortie réelle :

.. code-block:: text

   Fraction vapeur x : 0.1528
   T flash           : 99.61 °C
   Débit vapeur      : 0.1528 kg/s

.. _flashtank_single_phase:

Option ``single_phase`` : ballon de flash ou séparateur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Réglez ``single_phase`` selon ce que doit faire le ballon d'une entrée qui n'est pas diphasique :

- ``"pass"`` (défaut, calcul historique du ballon) : le liquide sous-refroidi ou la vapeur surchauffée traverse à son
  enthalpie d'entrée. À choisir dans un cycle où l'entrée peut sortir de la cloche pendant une itération.
- ``"refuse"`` : l'entrée monophasique lève ``FlashTank.SinglePhaseInletError``. À choisir pour un séparateur, qui n'a
  alors rien à séparer.

Un séparateur liquide-vapeur est un ballon de flash sans détente. ``Fittings.Separator_Simple`` est donc cette même
classe, réglée sur ``P_flash = None`` (pression d'entrée) et ``single_phase = "refuse"`` : mêmes bilans, mêmes sorties,
une seule erreur (:doc:`raccords_fittings`).

.. code-block:: python

    from ThermodynamicCycles.Fittings import Separator_Simple
    from ThermodynamicCycles.FlashTank import FlashTank


    def ballon_r134a(classe, h_kJ, **reglages):
        m = classe.Object()
        m.Inlet.fluid, m.Inlet.F, m.Inlet.P, m.Inlet.h = "R134a", 1.0, 3.5e5, h_kJ * 1e3
        for nom, valeur in reglages.items():
            setattr(m, nom, valeur)
        m.calculate()
        return m


    # Gicquel (2021), fig. 11.5 p. 291 : séparateur R134a à 3,5 bar, entrée à 320,75 kJ/kg
    sans_detente = ballon_r134a(FlashTank, 320.75, single_phase="refuse")      # P_flash vide : pas de détente
    separateur = ballon_r134a(Separator_Simple, 320.75)
    print(f"Ballon sans détente : titre {sans_detente.x:.4f}, {sans_detente.T_sat_degC:.2f} °C, "
          f"vapeur {sans_detente.h_vapor / 1e3:.2f} kJ/kg, liquide {sans_detente.h_liquid / 1e3:.2f} kJ/kg")
    print("Séparateur identique :", (separateur.x, separateur.h_vapor, separateur.h_liquid)
          == (sans_detente.x, sans_detente.h_vapor, sans_detente.h_liquid))

    # liquide sous-refroidi à 190 kJ/kg : rien à séparer
    passe = ballon_r134a(FlashTank, 190.0)                                     # défaut : single_phase = "pass"
    print(f"pass   : phase {passe.phase}, liquide {passe.Outlet_liquid.F:.1f} kg/s à "
          f"{passe.Outlet_liquid.h / 1e3:.1f} kJ/kg, vapeur {passe.Outlet_vapor.F:.1f} kg/s")
    try:
        ballon_r134a(FlashTank, 190.0, single_phase="refuse")
    except FlashTank.SinglePhaseInletError as refus:
        print("refuse :", str(refus)[:72])

Sortie réelle :

.. code-block:: text

   Ballon sans détente : titre 0.5853, 5.03 °C, vapeur 401.51 kJ/kg, liquide 206.79 kJ/kg
   Séparateur identique : True
   pass   : phase liquide, liquide 1.0 kg/s à 190.0 kJ/kg, vapeur 0.0 kg/s
   refuse : FlashTank : entree liquide sous-refroidi (titre -0.0862 hors de [0, 1] ;

Pourquoi deux réglages : rendre saturée une entrée monophasique créerait de l'énergie. Le ballon la laisse donc passer
telle quelle ; le séparateur, lui, signale que le montage n'a pas de sens.

.. list-table:: Validation : Gicquel (2021), fig. 11.5 p. 291, séparateur R134a à 3,5 bar
   :header-rows: 1
   :widths: 40 20 20 20

   * - Grandeur
     - Publié
     - Calculé
     - Écart
   * - Titre à l'entrée
     - 0,5854 kg/kg
     - 0,5853 kg/kg
     - −0,0001
   * - Température
     - 5,04 °C
     - 5,03 °C
     - −0,01 K
   * - Enthalpie de la vapeur saturée
     - 401,41 kJ/kg
     - 401,51 kJ/kg
     - +0,02 %
   * - Enthalpie du liquide saturé
     - 206,87 kJ/kg
     - 206,79 kJ/kg
     - −0,04 %

Les écarts sont ceux des tables de propriétés (Thermoptim dans le livre, CoolProp ici).

- **R. Gicquel**, *Energy Systems: A New Approach to Engineering Thermodynamics*, 2e éd., CRC Press, 2021, ch. 11,
  fig. 11.5, p. 291.
- Tests : ``test/PyqtSimulator/test_separateur_ballon_flash_fusion.py``.

**Dans PyqtSimulator.** Nœud « Ballon de flash / séparateur » (380). Choix « Pression du ballon » : « Pression de flash
saisie » (défaut) ou « Pression d'entrée (séparateur) ». Choix « Entrée monophasique (rien à séparer) » : « La laisser
passer » (défaut) ou « La refuser ». L'ancien nœud « Séparateur liq/vap » (370) reste lu dans les scènes enregistrées ;
il n'est plus dans la palette.

Le défaut reste le calcul historique : sans rien régler, le ballon détend à ``P_flash`` et laisse passer une entrée
monophasique ; ``Separator_Simple`` garde son nom, ses ports, son ``df`` et son refus.

.. _flashtank_dynamique:

Ballon dynamique physique (``ThermodynamicCycles.FlashTank.FlashTankDynamique``)
--------------------------------------------------------------------------------

Rôle
~~~~

La classe précédente répond à une question de **consigne** : « la pression est
imposée, que sort-il ? ». Un ballon réel est d'abord **un volume fermé** : sa
pression monte ou descend selon ce qui entre, ce qui sort et ce qu'on y
apporte. Un modèle statique ne peut donc pas répondre à « en combien de temps
la pression retombe ? » ni à « quel volume amortit cet appel ? ».

``FlashTankDynamique`` est la **troisième classe** de la famille, à côté du
**design** (``steam_line_sizing``, ``AirCoolerDesignHEX`` : besoin → matériel)
et de la **consigne** (``FlashTank`` : P imposée → bilans). Elle suit le
couple **masse / énergie interne** du contenu sur un volume rigide :

.. math::

   \frac{dM}{dt} = \sum \dot m_e - \sum \dot m_s
   \qquad
   \frac{dU}{dt} = \sum \dot m_e h_e - \sum \dot m_s h_s + Q

L'état est ensuite déduit par CoolProp de la densité et de l'énergie interne
massique, sans aucune table interne :

.. math::

   v = \frac{V}{M}, \qquad u = \frac{U}{M}
   \;\longrightarrow\;
   P,\ T,\ x,\ \text{niveau} = f(v, u)

.. note::
   ``FlashTank`` (consigne) **reste le défaut** des scènes : cette classe est
   le modèle physique optionnel, à mobiliser quand le volume et le temps
   comptent. Aucune donnée constructeur n'a de valeur par défaut : le volume
   ``V``, le pas de temps ``dt`` et l'état initial sont des **entrées
   obligatoires**.

Paramètres
~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Attribut
     - Défaut
     - Description
   * - ``V``
     - *(requis)*
     - volume interne du ballon (m³), strictement positif
   * - ``fluid``
     - *(requis)*
     - fluide du contenu (``"Water"``, …)
   * - ``dt``
     - *(requis)*
     - pas de temps (s)
   * - ``P0`` + ``x0``
     - —
     - état initial diphasique (pression Pa, titre massique)
   * - ``P0`` + ``T0``
     - —
     - état initial monophasique (pression Pa, température K)
   * - ``M0`` + ``U0``
     - —
     - état initial déjà en masse (kg) et énergie interne (J)
   * - ``Inlet`` / ``Outlet``
     - —
     - ``FluidPort`` ; seul ``F`` (kg/s) est lu en sortie, ``h`` (J/kg) en entrée
   * - ``Chaleur``
     - ``None``
     - puissance thermique reçue (W) ; ``None`` vaut 0
   * - ``UA_paroi`` + ``T_amb``
     - ``None``
     - échange avec le local : conductance de la paroi (W/K) et température ambiante (K). ``None`` : paroi isolée
   * - ``Drain.F``
     - ``None``
     - purge en bas du ballon (kg/s). Écrit : capacité de la purge. Lu après ``calculate()`` : débit évacué
   * - ``humid_air`` + ``RH0``
     - ``False``
     - contenu en air humide, avec condensat ; ``RH0`` : humidité relative initiale, de 0 à 1
       (:ref:`reservoir_air_comprime`)

Sorties : ``M`` (kg), ``U`` (J), ``P`` (Pa), ``T`` (K), ``x`` (titre, ``None``
si monophasique), ``rho``, ``u``, ``niveau`` (fraction de volume liquide),
ainsi que les bilans du dernier pas ``dM``, ``dU``, ``mdot_in``, ``mdot_out``,
``Q_W``, ``dPdt`` et **``bilan_energie_W``** (résidu du bilan).

.. important::
   ``bilan_energie_W`` n'est jamais masqué : c'est le contrôle de convergence
   en pas de temps. Le schéma est explicite (enthalpie de sortie prise à l'état
   du ballon en début de pas), donc stable tant que ``dt`` reste petit devant
   le temps de séjour :math:`V\rho/\dot m`. Si le résidu devient comparable à
   la puissance échangée, il faut réduire ``dt``.

Garde-fous
~~~~~~~~~~

* Volume, pas de temps, fluide et état initial absents → ``ValueError``
  explicite (aucune valeur « plausible » inventée).
* État hors du domaine CoolProp, ou ballon vidé (``M ≤ 0``) →
  ``EtatHorsDomaineError``, qui invite à réduire ``dt``.

Exemple
~~~~~~~

Ballon de 2 m³ d'eau saturée à 10 bar que l'on soutire à 0,5 kg/s :

.. code-block:: python

    from ThermodynamicCycles.FlashTank import FlashTankDynamique

    b = FlashTankDynamique.Object()
    b.V = 2.0
    b.fluid = "Water"
    b.dt = 1.0
    b.P0 = 10e5          # 10 bar
    b.x0 = 0.0           # liquide saturé
    b.calculate()
    print("M0  =", round(b.M0, 2), "kg")

    b.Outlet.F = 0.5     # soutirage
    for _ in range(60):
        b.calculate()    # 60 pas de 1 s = une minute

    print("P   =", round(b.P / 1e5, 3), "bar")
    print("dP/dt =", round(b.dPdt, 1), "Pa/s")

Sortie réelle :

.. code-block:: text

   M0  = 1774.26 kg
   P   = 8.295 bar
   dP/dt = -2683.9 Pa/s

Quel pas de temps choisir
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    # à la suite : même soutirage pendant 10 min, quatre pas de temps
    for pas in (600, 60, 10, 1):
        b = FlashTankDynamique.Object()
        b.V, b.fluid, b.dt, b.P0, b.x0 = 2.0, "Water", pas, 10e5, 0.0
        b.calculate()
        b.Outlet.F = 0.5
        for _ in range(600 // pas):
            b.calculate()
        print(f"pas {pas:3d} s : {b.P / 1e5:.3f} bar   résidu {b.bilan_energie_W / 1000:6.1f} kW")

Sortie réelle :

.. code-block:: text

    pas 600 s : 0.552 bar   résidu  -63.9 kW
    pas  60 s : 0.603 bar   résidu   -8.9 kW
    pas  10 s : 0.609 bar   résidu   -1.5 kW
    pas   1 s : 0.610 bar   résidu   -0.2 kW

Divisez le pas par 10 : si la pression ne bouge plus à la précision voulue, il est assez court. Ici, 60 s donnent la
pression à 1 % près. Un seul pas de 600 s se trompe de 9 %.

.. _volume_reservoir_air:

Quel volume de réservoir d'air comprimé ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Deux besoins, deux calculs : limiter les démarrages du compresseur, ou couvrir un appel d'air ponctuel.

.. code-block:: python

    from ThermodynamicCycles.FlashTank.receiver_sizing import receiver_volume_intermittent, receiver_volume_load_unload

    # Compresseur tout ou rien : 10 m3/min d'air libre, un cycle toutes les 30 s au plus, 0,5 bar entre marche et arrêt
    COMPRESSEUR = dict(q_c=10 / 60, p1=1.0e5, T1=293.15, T0=308.15)      # m3/s, Pa absolus, K (aspiration), K (réservoir)
    V = receiver_volume_load_unload(**COMPRESSEUR, f_max=1 / 30, dp_band=0.5e5)
    print(f"marche / arrêt : {1000 * V:.0f} litres")

    # Durée d'un cycle avec ce volume, selon la demande d'air
    def duree_cycle(volume, part, dp_band=0.5e5):
        q = COMPRESSEUR["q_c"] * COMPRESSEUR["T0"] / COMPRESSEUR["T1"] * COMPRESSEUR["p1"]      # débit ramené au réservoir, Pa.m3/s
        return volume * dp_band * (1 / (q * part) + 1 / (q * (1 - part)))

    for part in (0.1, 0.3, 0.5, 0.7, 0.9):
        print(f"  demande à {100 * part:.0f} % du débit : un cycle toutes les {duree_cycle(V, part):.0f} s")

Sortie réelle :

.. code-block:: text

    marche / arrêt : 2628 litres
      demande à 10 % du débit : un cycle toutes les 83 s
      demande à 30 % du débit : un cycle toutes les 36 s
      demande à 50 % du débit : un cycle toutes les 30 s
      demande à 70 % du débit : un cycle toutes les 36 s
      demande à 90 % du débit : un cycle toutes les 83 s

Le pire cas est une demande à **mi-débit** : le réservoir se remplit et se vide aussi vite. C'est lui que la formule
retient.

.. list-table::
   :header-rows: 1
   :widths: 26 74

   * - Réglage
     - Valeur à saisir
   * - ``q_c``
     - Débit du compresseur en **air libre**, en m³/s. À vitesse variable : débit à la vitesse minimale
   * - ``p1``, ``T1``
     - Pression absolue (Pa) et température maximale (K) à l'aspiration
   * - ``T0``
     - Température de l'air dans le réservoir, en K : environ 10 K au-dessus du local
   * - ``f_max``
     - Cycles par seconde admis par le constructeur. ``1 / 30`` chez Atlas Copco
   * - ``dp_band``
     - Écart de pression entre marche et arrêt, en **Pa**

.. code-block:: python

    # variante : écart de pression entre marche et arrêt
    for bande in (0.3, 0.5, 1.0):
        V = receiver_volume_load_unload(**COMPRESSEUR, f_max=1 / 30, dp_band=bande * 1e5)
        print(f"écart {bande} bar : {1000 * V:.0f} litres")

    # variante : une machine prend 100 l/s pendant 20 s ; le réseau peut passer de 7,0 à 6,2 bar
    V = receiver_volume_intermittent(q=0.100, t=20, p_high=7.0e5, p_low=6.2e5, p_free_air=1.0e5)
    print(f"appel ponctuel : {1000 * V:.0f} litres, jusqu'à {1400 * V:.0f} si l'air n'a pas le temps de se réchauffer")

    # cas refusé : pressions inversées
    try:
        receiver_volume_intermittent(q=0.100, t=20, p_high=6.2e5, p_low=7.0e5, p_free_air=1.0e5)
    except ValueError as refus:
        print("refusé :", refus)

    # contrôle : manuel Atlas Copco 2015
    V1 = receiver_volume_load_unload(q_c=0.450, p1=1e5, T1=303, T0=313, f_max=1 / 30, dp_band=0.5e5)
    V2 = receiver_volume_intermittent(q=0.200, t=40, p_high=6.42e5, p_low=5.5e5, p_free_air=1e5)
    print(f"§ 5.3.3 : {1000 * V1:.0f} litres (imprimé 6895) ; § 5.6 : {1000 * V2:.0f} litres (publié 8700)")

Sortie réelle :

.. code-block:: text

    écart 0.3 bar : 4380 litres
    écart 0.5 bar : 2628 litres
    écart 1.0 bar : 1314 litres
    appel ponctuel : 2500 litres, jusqu'à 3500 si l'air n'a pas le temps de se réchauffer
    refusé : receiver_volume_intermittent : p_high > p_low attendu
    § 5.3.3 : 6973 litres (imprimé 6895) ; § 5.6 : 8696 litres (publié 8700)

* **Doubler le volume permet de réduire l'écart de moitié**, donc de baisser la pression haute du compresseur.
* **Prenez la taille du commerce au-dessus** : c'est un volume minimal.
* **Appel ponctuel** : la formule ne compte pas l'air fourni par le compresseur pendant l'appel. Placez le réservoir près de la machine.
  Le compresseur doit pouvoir le remplir avant l'appel suivant.
* **Contrôle** : Atlas Copco, *Compressed Air Manual*, 8ᵉ éd., 2015, § 5.3.3 p. 116 et § 5.6 p. 120. Le second cas est exact à l'arrondi. Pour le
  premier, le manuel imprime 6,895, soit 1,1 % de moins que sa propre formule avec ses données.

.. _reservoir_air_comprime:

Réservoir d'air comprimé : condensat et purge
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Avec ``humid_air = True``, le ballon contient de l'air humide. L'eau se condense quand l'air refroidit, et la purge
l'évacue.

.. code-block:: python

    # réservoir d'air comprimé : 1 m³ à 8 bar absolus, air saturé à 40 °C, local à 20 °C
    reservoir = FlashTankDynamique.Object()
    reservoir.humid_air = True
    reservoir.V, reservoir.dt = 1.0, 300.0                           # m³, s
    reservoir.P0, reservoir.T0, reservoir.RH0 = 8e5, 313.15, 1.0     # Pa, K, fraction de 0 à 1
    reservoir.UA_paroi, reservoir.T_amb = 20.0, 293.15               # W/K, K

    for minute in range(5, 61, 5):
        reservoir.calculate()
        if minute in (5, 15, 30, 60):
            print(f"{minute:2d} min : {reservoir.T - 273.15:4.1f} °C   {reservoir.P / 1e5:.2f} bar   "
                  f"condensat {1000 * reservoir.M_liquide:4.1f} g")

    reservoir.Drain.F = 0.01                                         # purge ouverte : capacité de 10 g/s
    reservoir.calculate()
    print(f"purge  : {1000 * reservoir.Drain.F * reservoir.dt:.1f} g évacués, "
          f"{1000 * reservoir.M_liquide:.1f} g restants")

Sortie réelle :

.. code-block:: text

     5 min : 33.1 °C   7.80 bar   condensat 15.3 g
    15 min : 25.2 °C   7.58 bar   condensat 28.0 g
    30 min : 21.1 °C   7.47 bar   condensat 32.7 g
    60 min : 20.1 °C   7.44 bar   condensat 33.9 g
    purge  : 33.9 g évacués, 0.0 g restants

* **La pression baisse sans aucun soutirage** : 0,56 bar perdu, car l'air refroidit et sa vapeur se condense.
* **La purge ne retire que le condensat présent**, même si sa capacité est plus grande.
* **Comptez environ 1 s de calcul par pas.**

Contrôle : appel d'air intermittent (Atlas Copco)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.FluidPort import humid_air as HA

    rho_libre = PropsSI("D", "T", 303.15, "P", 1e5, HA.humid_air_fluid(0.0))   # air libre, 1 bar et 30 °C
    for cas, UA in (("paroi très conductrice", 1e6), ("paroi isolée", None)):
        r = FlashTankDynamique.Object()
        r.humid_air = True
        r.V, r.dt = 0.200 * 40 / 0.92, 10.0                          # 8,70 m³ : formule du manuel
        r.P0, r.T0, r.RH0 = 7.42e5, 303.15, 0.0                      # 6,42 bar relatifs, air sec
        r.UA_paroi, r.T_amb = UA, 303.15
        r.calculate()
        depart = r.P
        r.Outlet.F = 0.200 * rho_libre                               # 200 l/s d'air libre pendant 40 s
        for _ in range(4):
            r.calculate()
        print(f"{cas:22} : chute {(depart - r.P) / 1e5:.3f} bar   air à {r.T - 273.15:.1f} °C")

Sortie réelle :

.. code-block:: text

    paroi très conductrice : chute 0.918 bar   air à 30.0 °C
    paroi isolée           : chute 1.269 bar   air à 13.8 °C

.. admonition:: Validation : Atlas Copco 2015, § 5.6 p. 120
   :class: validation

   **Source** : Atlas Copco, *Compressed Air Manual*, 8ᵉ éd., 2015, § 5.6 p. 120 : 200 l/s d'air libre pendant 40 s, de
   6,42 à 5,5 bar relatifs. Le manuel calcule V = q·t / (p₁ − p₂) ≈ 8 700 l. **Montage** : code ci-dessus, avec ce volume.

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Chute de pression en 40 s (bar)
        - Publié
        - Modèle
        - Écart
      * - Paroi très conductrice (air à 30 °C)
        - 0,92
        - 0,918
        - −0,2 %
      * - Paroi isolée
        - non traité
        - 1,269
        - —

   **Ce que disent les chiffres.** La formule suppose que l'air garde sa température. En 40 s, un réservoir réel échange
   peu : l'air se refroidit et la pression chute davantage, jusqu'à 38 % de plus si la paroi n'échange rien. Pour tenir
   5,5 bar, prévoyez une marge sur le volume de la formule.

   **Conclusion.** Vidange contrôlée contre une formule, pas contre une mesure. Le condensat n'est pas contrôlé ici : le test
   de la bibliothèque le compare à CoolProp (``HAPropsSI``), à 3 % près.

Validation (Moran 2003, § 4.3)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le modèle reproduit deux exercices de référence de M. J. Moran,
*Introduction to Thermal Systems Engineering* (2003), source enregistrée au
registre des références du dépôt :

* **Exemple 4.3, p. 73** — réservoir rigide de 10 ft³ de vapeur saturée à
  212 °F, agité jusqu'à 20 lbf/in² : la masse vaut 0,373 lb et le travail
  apporté 31,4 Btu. Le modèle retrouve :math:`u_2 = 2701{,}7` kJ/kg contre
  2701,9 kJ/kg annoncés (écart 0,007 %) et une pression finale de 20,00 lbf/in².
* **Problème 4.13, p. 92** — 5 kg d'eau à 20 bar, :math:`x = 50\%`, chauffés à
  volume constant jusqu'à la vapeur saturée.

Ces deux cas sont couverts par
``test/ThermodynamicCycles/FlashTank/test_flash_tank_dynamique.py``.


.. _flash_multiconstituants:

Flash multi-constituants (``ThermodynamicCycles.FlashTank.MulticomponentFlash``)
--------------------------------------------------------------------------------

Rôle
~~~~

``FlashTank`` partage un **corps pur** entre vapeur et liquide saturés.
``MulticomponentFlash`` partage un **mélange** de plusieurs constituants
(hydrocarbures, gaz de procédé) entre une vapeur et un liquide en équilibre, à
température et pression fixées : c'est le ballon séparateur d'une unité de
fractionnement, ou le calcul qui dit quelle part d'un condensat se revaporise.

Il résout l'équation de **Rachford-Rice** (Seader, Henley & Roper, *Separation
Process Principles*, 3e éd., Wiley 2011, table 4.4), sur des **moles** :

.. math::

   \sum_i \frac{z_i\,(K_i - 1)}{1 + \Psi\,(K_i - 1)} = 0,
   \qquad x_i = \frac{z_i}{1 + \Psi\,(K_i - 1)}, \qquad y_i = K_i\,x_i

où :math:`z_i` est la composition d'alimentation, :math:`K_i = y_i/x_i` le
coefficient de partage de chaque constituant et :math:`\Psi = V/F` le taux de
vaporisation **molaire**. Les :math:`K_i` sont soit imposés (``K_values`` :
abaque, mesure), soit demandés à une équation d'état (``eos``, par exemple
``Distillation.PengRobinson.PengRobinsonEOS``), auquel cas le modèle itère
jusqu'à ce que :math:`\Psi` ne bouge plus.

Connecteurs : ``Inlet`` (doit porter une composition **molaire**, posée par
``set_composition(..., basis="mole")``), ``Outlet_vapor`` (composition
:math:`y_i`) et ``Outlet_liquid`` (composition :math:`x_i`).

Exemple : l'exemple 4.1 de Seader
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

100 kmol/h d'un mélange propane / n-butane / n-pentane / n-hexane (10, 20, 30,
40 % molaires) à 100 psia et 200 °F. Les :math:`K_i` sont ceux que Seader lit
sur son abaque (figure 2.4). Résultat publié : :math:`\Psi = 0{,}1219`.

.. code-block:: python

    from ThermodynamicCycles.FlashTank import MulticomponentFlash

    alimentation = {"C3": 0.10, "nC4": 0.20, "nC5": 0.30, "nC6": 0.40}   # fractions molaires

    ballon = MulticomponentFlash.Object()
    ballon.Inlet.set_composition(alimentation, basis="mole")
    ballon.F_mol = 100 / 3.6                                             # mol/s (100 kmol/h)
    ballon.K_values = {"C3": 4.2, "nC4": 1.75, "nC5": 0.74, "nC6": 0.34}
    ballon.molar_masses = {"C3": 0.04410, "nC4": 0.05812,                # kg/mol : pour
                           "nC5": 0.07215, "nC6": 0.08618}               # remplir les F en kg/s
    ballon.calculate()

    print(f"Psi = V/F = {ballon.psi:.4f}")
    print(f"Vapeur : {ballon.V_mol * 3.6:.2f} kmol/h ({ballon.Outlet_vapor.F:.4f} kg/s)")
    print(f"Liquide : {ballon.L_mol * 3.6:.2f} kmol/h ({ballon.Outlet_liquid.F:.4f} kg/s)")
    for espece in alimentation:
        print(f"  {espece:4s} liquide x = {ballon.x[espece]:.4f}   vapeur y = {ballon.y[espece]:.4f}")

Sortie réelle :

.. code-block:: text

   Psi = V/F = 0.1219
   Vapeur : 12.19 kmol/h (0.2074 kg/s)
   Liquide : 87.81 kmol/h (1.7968 kg/s)
     C3   liquide x = 0.0719   vapeur y = 0.3022
     nC4  liquide x = 0.1832   vapeur y = 0.3207
     nC5  liquide x = 0.3098   vapeur y = 0.2293
     nC6  liquide x = 0.4350   vapeur y = 0.1479

Le modèle retrouve le résultat publié : **12,19 kmol/h de vapeur**, trois fois
plus riche en propane que l'alimentation (30 % contre 10 %), et un liquide
enrichi en hexane.

Paramètres à personnaliser (flash multi-constituants)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 50 16 12

   * - Entrée
     - Effet
     - Plage
     - Unité
   * - ``Inlet.set_composition(z, basis="mole")``
     - Composition d'alimentation ; la base **massique est refusée**
     - somme = 1
     - —
   * - ``F_mol``
     - Débit molaire d'alimentation ; à défaut, déduit de ``Inlet.F`` et de
       ``molar_masses``
     - > 0
     - mol/s
   * - ``K_values``
     - Coefficients de partage imposés, un par constituant ; prioritaires sur
       ``eos``
     - au moins un > 1 et un < 1
     - —
   * - ``eos``, ``T``, ``P``
     - Équation d'état exposant ``K_values(T, P, x, y)`` et l'état du ballon
       (utilisés si ``K_values`` est vide)
     - —
     - K, Pa
   * - ``stability_check``
     - Vérifie d'abord que le mélange se sépare ; agit avec ``CoolPropEOS`` seulement. **À activer**
     - ``False`` (défaut), ``True``
     - —
   * - ``molar_masses``
     - Masses molaires, pour publier des débits massiques sur les ports ;
       absentes, ``Outlet_*.F`` restent ``None``
     - —
     - kg/mol

Variante : les K d'une équation d'état
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Même alimentation, mais les :math:`K_i` sont calculés par l'équation de
Peng-Robinson de la bibliothèque, à 200 °F et 100 psia, au lieu d'être lus sur
l'abaque. L'hexane s'y nomme ``C6``.

.. code-block:: python

    # variante : K calculés par Peng-Robinson plutôt que lus sur l'abaque
    from Distillation.PengRobinson import PengRobinsonEOS

    alimentation_pr = {"C3": 0.10, "nC4": 0.20, "nC5": 0.30, "C6": 0.40}
    ballon_pr = MulticomponentFlash.Object()
    ballon_pr.Inlet.set_composition(alimentation_pr, basis="mole")
    ballon_pr.F_mol = 100 / 3.6
    ballon_pr.eos = PengRobinsonEOS(list(alimentation_pr))
    ballon_pr.T = (200 - 32) / 1.8 + 273.15      # K (200 °F)
    ballon_pr.P = 100 * 6894.757                 # Pa (100 psia)
    ballon_pr.calculate()

    print(f"Psi = V/F = {ballon_pr.psi:.4f} en {ballon_pr.iterations} itérations")
    for espece, K in ballon_pr.K_effectifs.items():
        print(f"  K {espece:4s} = {K:.3f}")

Sortie réelle :

.. code-block:: text

   Psi = V/F = 0.1287 en 7 itérations
     K C3   = 3.995
     K nC4  = 1.721
     K nC5  = 0.776
     K C6   = 0.360

Peng-Robinson donne des :math:`K_i` à 6 % près de ceux de l'abaque, et un taux de
vaporisation de **0,1287 au lieu de 0,1219** (+5,6 %). Le choix de la source des
:math:`K_i` pèse donc autant que la précision de la mesure de composition.

Un mélange qui n'est pas diphasique est **refusé**, pas borné : si tous les
:math:`K_i` sont inférieurs à 1 (liquide sous-refroidi), ``calculate()`` lève
``SinglePhaseError`` (sous-classe de ``ValueError``) en nommant la phase.

.. code-block:: python

    from ThermodynamicCycles.FlashTank.rachford_rice import SinglePhaseError

    trop_froid = MulticomponentFlash.Object()
    trop_froid.Inlet.set_composition(alimentation, basis="mole")
    trop_froid.F_mol = 1.0
    trop_froid.K_values = {"C3": 0.9, "nC4": 0.5, "nC5": 0.3, "nC6": 0.1}
    try:
        trop_froid.calculate()
    except SinglePhaseError as erreur:
        print("Refusé, phase :", erreur.phase)

Sortie réelle :

.. code-block:: text

   Refusé, phase : liquid

.. _flash_coolprop:

Variante : un gaz naturel refroidi, avec CoolProp
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

``CoolPropEOS`` calcule les :math:`K_i` pour les corps purs de CoolProp : hydrocarbures, azote, CO₂… Ici, un gaz naturel
à 40 bar : à partir de quelle température condense-t-il ?

.. code-block:: python

    # variante : équation d'état de CoolProp, pour tout mélange de ses corps purs
    from ThermodynamicCycles.FlashTank.coolprop_eos import CoolPropEOS

    def flash(melange, T_degC, P_bar, equation="PR", kij=None):
        """Flash de 1 mol/s de mélange (noms CoolProp, fractions molaires)."""
        ballon = MulticomponentFlash.Object()
        ballon.Inlet.set_composition(melange, basis="mole")
        ballon.F_mol = 1.0
        ballon.eos = CoolPropEOS(list(melange), backend=equation, kij=kij)
        ballon.T, ballon.P = T_degC + 273.15, P_bar * 1e5
        ballon.stability_check = True
        ballon.calculate()
        return ballon

    gaz = {"Methane": 0.85, "Ethane": 0.08, "n-Propane": 0.05, "n-Butane": 0.02}
    for T in (-40, -20, -10, 0):
        try:
            ballon = flash(gaz, T, 40)
            print(f"{T:4d} °C : {100 * ballon.L_mol:4.1f} % de condensat, dont {100 * ballon.x['n-Butane']:.0f} % de butane")
        except SinglePhaseError:
            print(f"{T:4d} °C : une seule phase, aucun condensat")

Sortie réelle :

.. code-block:: text

     -40 °C : 11.0 % de condensat, dont 15 % de butane
     -20 °C :  3.4 % de condensat, dont 27 % de butane
     -10 °C :  0.3 % de condensat, dont 34 % de butane
       0 °C : une seule phase, aucun condensat

Le condensat apparaît entre 0 et −10 °C. Le butane condense en premier : 34 % du liquide à −10 °C, pour 2 % du gaz.

* ``backend`` : ``'PR'`` (Peng-Robinson, défaut), ``'SRK'``, ou ``'HEOS'``, les équations de référence de CoolProp.
* ``kij`` : correction d'interaction entre deux corps, repérés par leur rang : ``{(0, 1): 0.0267}``. Nulle par défaut, refusée
  avec ``'HEOS'``.
* Les corps se donnent dans le même ordre que la composition ; sinon, le calcul est refusé.

.. _validation_flash_coolprop:

Contrôle : azote et méthane à 144 K
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # Gmehling et al. (2019), exemple 5.11 : azote-méthane à 144,26 K ; mesuré à 20,684 bar
    azote_methane = {"Nitrogen": 0.35, "Methane": 0.65}
    print("                        azote liquide   azote vapeur")
    print("mesuré                      0.2152         0.5804")
    for nom, equation, kij in (("SRK, kij = 0,0267", "SRK", {(0, 1): 0.0267}), ("SRK, sans kij", "SRK", None),
                               ("PR, sans kij", "PR", None), ("HEOS (référence)", "HEOS", None)):
        ballon = flash(azote_methane, 144.26 - 273.15, 20.684, equation, kij)
        print(f"{nom:24}    {ballon.x['Nitrogen']:.4f}         {ballon.y['Nitrogen']:.4f}")

    # pression d'équilibre quand le liquide contient 21,52 % d'azote (calcul du livre : 20,733 bar, vapeur à 0,5893)
    from scipy.optimize import brentq

    srk = lambda P: flash(azote_methane, 144.26 - 273.15, P, "SRK", {(0, 1): 0.0267})
    P = brentq(lambda P: srk(P).x["Nitrogen"] - 0.2152, 20, 21)
    print(f"pression d'équilibre : {P:.3f} bar, azote vapeur {srk(P).y['Nitrogen']:.4f}")

Sortie réelle :

.. code-block:: text

                            azote liquide   azote vapeur
    mesuré                      0.2152         0.5804
    SRK, kij = 0,0267           0.2168         0.5904
    SRK, sans kij               0.2430         0.6024
    PR, sans kij                0.2480         0.6027
    HEOS (référence)            0.2164         0.5888
    pression d'équilibre : 20.599 bar, azote vapeur 0.5889

.. admonition:: Validation : Gmehling et al. 2019, exemple 5.11
   :class: validation

   **Source.** J. Gmehling, M. Kleiber, B. Kolbe, J. Rarey, *Chemical Thermodynamics for Process Simulation*, 2e éd., 2019,
   exemple 5.11 p. 238-242 : calcul du livre et mesure.

   **Montage.** Azote-méthane à 144,26 K, équation SRK, :math:`k_{12} = 0{,}0267` (code ci-dessus).

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Pression d'équilibre, calcul du livre (bar)
        - 20,733
        - 20,599
        - −0,6 %
      * - Azote dans la vapeur, calcul du livre
        - 0,5893
        - 0,5889
        - −0,1 %
      * - Azote dans le liquide à 20,684 bar, mesuré
        - 0,2152
        - 0,2168
        - +0,7 %
      * - Azote dans la vapeur à 20,684 bar, mesuré
        - 0,5804
        - 0,5904
        - +1,7 %

   **Ce que disent les chiffres.** Le calcul du livre est retrouvé à 0,6 % près, avec des constantes critiques un peu
   différentes. Sans ``kij``, l'azote du liquide est surestimé de 13 % (SRK) à 15 % (PR).

   **Conclusion.** Validé sur un mélange de deux corps et un point. Pour un mélange contenant azote ou CO₂, saisissez un
   ``kij`` publié ou prenez ``'HEOS'``.

Pièges (flash multi-constituants)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Près du point critique, le calcul est long, puis refusé.** Jusqu'à 2 000 itérations ; ``converged`` et ``residual``
  disent si l'équilibre est atteint :

  .. code-block:: python

      melange = {"Methane": 0.75, "n-Propane": 0.25}                      # 270 K : point critique proche
      for P_bar in (80, 98, 101):
          ballon = MulticomponentFlash.Object()
          ballon.Inlet.set_composition(melange, basis="mole")
          ballon.F_mol, ballon.T, ballon.P = 1.0, 270.0, P_bar * 1e5
          ballon.eos, ballon.stability_check = CoolPropEOS(list(melange)), True
          try:
              ballon.calculate()
              print(f"{P_bar} bar : Psi = {ballon.psi:.3f} en {ballon.iterations} itérations, convergé : {ballon.converged}")
          except SinglePhaseError as refus:
              print(f"{P_bar} bar : refusé, une seule phase, nom : {refus.phase}")

  Sortie réelle :

  .. code-block:: text

      80 bar : Psi = 0.684 en 41 itérations, convergé : True
      98 bar : Psi = 0.532 en 437 itérations, convergé : True
      101 bar : refusé, une seule phase, nom : None

  Avant la version 202612230630, le calcul s'arrêtait à 50 itérations sans le dire : 0,543 au lieu de 0,532 à 98 bar.
  Refaites les flashs proches du point critique.
- **Activez** ``stability_check`` **pour connaître la phase d'un mélange non partagé.** ``erreur.phase`` vaut ``None`` quand le fluide est
  trop dense pour être nommé gaz ou liquide. Sans ce contrôle, le nom donné n'a pas de valeur près du point critique.
- **Tout est en moles** : :math:`\Psi` est un rapport de débits molaires. En
  masse, la vapeur ne pèse ici que 10,3 % du débit (0,2074 sur 2,0042 kg/s),
  pas 12,19 %.
- **Pas de bilan d'énergie** : le flash est isotherme à :math:`(T, P)` donnés ;
  la chaleur à fournir au ballon n'est pas calculée, et les deux ports de
  sortie reçoivent **l'enthalpie de l'entrée, recopiée telle quelle**. Ne pas
  lire ``Outlet_vapor.h`` comme l'enthalpie de la vapeur.
- **Les noms de constituants sont des clés** : ils doivent être identiques dans
  la composition, ``K_values`` et ``molar_masses``, et connus de l'équation
  d'état (``C6`` et non ``nC6`` pour ``PengRobinsonEOS``). Un K manquant lève
  ``ValueError`` en le nommant.
- Pour un **corps pur**, utiliser :ref:`FlashTank <flashtank>` : sans
  composition sur le port, ``MulticomponentFlash`` lève ``ValueError``.

.. _stockage_melange:

Stockage mélangé (``ThermodynamicCycles.Tank.MixedStorage``)
------------------------------------------------------------

Rôle
~~~~

Le modèle ``ThermodynamicCycles.Tank.MixedStorage`` simule un **ballon monocouche
parfaitement mélangé** (température uniforme) alimenté par un flux, avec pertes
vers l'ambiance. Sur un pas de temps, la température suit une **relaxation
exponentielle** vers une valeur d'équilibre, solution analytique du bilan
thermique du réservoir agité.

Connecteurs
~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Port
     - Type
     - Rôle
   * - ``Inlet``
     - ``FluidPort``
     - flux entrant (fournit ``F``, ``P``, ``h``, ``fluid``)
   * - ``Outlet``
     - ``FluidPort``
     - flux sortant, à la température :math:`T` du ballon

En sortie, le débit et la pression sont recopiés de l'entrée
(``Outlet.F = Inlet.F``, ``Outlet.P = Inlet.P``) ; l'enthalpie sortante est
évaluée à la température du ballon.

Équations
~~~~~~~~~

Le débit et la température d'entrée sont lus sur le port :
:math:`m = F_{in}`, :math:`T_i = T(P, h_{in}) - 273{,}15`. La température
d'équilibre (asymptote) et la constante de temps sont :

.. math::

   T_\infty = \frac{m\,C_p\,T_i + U\,S\,T_{amb}}{m\,C_p + U\,S}
   \qquad
   k = \frac{m\,C_p + U\,S}{\rho\,V\,C_p}

La température du ballon après un pas :math:`t` suit la relaxation exponentielle
depuis l'état initial :

.. math::

   T(t) = T_\infty + (T_{init} - T_\infty)\,e^{-k\,t}

L'énergie stockée sur le pas, sa version horaire et le cumul :

.. math::

   Q_{str} = \rho\,V\,C_p\,(T - T_{init})
   \qquad
   Q_{str,kWh} = \frac{Q_{str}}{3{,}6\times 10^{6}}

Le :math:`C_p` est réévalué à la température du ballon (CoolProp,
``CPMASS``) avant le calcul de l'énergie.

.. note::
   **État persistant** : en fin de ``calculate()``, ``Tinit_degC`` est réaffecté
   à la température courante ``T_degC``. Chaque appel enchaîné représente donc le
   **pas de temps suivant** ; ``cumul_Qstr_kWh`` accumule l'énergie stockée au fil
   des appels.

Paramètres
~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 16 64

   * - Attribut
     - Défaut
     - Description
   * - ``V``
     - 1 m³
     - volume du ballon
   * - ``rho``
     - 1000 kg/m³
     - masse volumique du fluide stocké
   * - ``Cp``
     - 4181 J/kg/K
     - capacité thermique massique (réévaluée au calcul)
   * - ``Tinit_degC``
     - 12 °C
     - température initiale du ballon (mise à jour à chaque pas)
   * - ``t``
     - 3600 s
     - pas de temps
   * - ``U``
     - 0 W/m²/K
     - coefficient global d'échange vers l'ambiance
   * - ``S``
     - 3 m²
     - surface d'échange vers l'ambiance
   * - ``Tamb_degC``
     - 12 °C
     - température ambiante
   * - ``Timestamp``
     - ``None``
     - horodatage reporté dans ``df``

Sorties : ``T_degC`` (température du ballon), ``Qstr_J`` / ``Qstr_kWh`` /
``Qstr_kW`` (énergie et puissance stockées sur le pas), ``cumul_Qstr_kWh``
(énergie cumulée), ``Outlet`` et ``df``.

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Tank import MixedStorage
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    tank = MixedStorage.Object()
    tank.V = 0.5
    tank.Tinit_degC = 15          # ballon initialement à 15 °C
    tank.U = 1.0                  # pertes actives
    tank.Tamb_degC = 12
    tank.t = 3600                 # 1 h par pas

    # Alimentation : eau à 60 °C, 0,05 kg/s
    P = 3e5
    tank.Inlet.fluid = "water"
    tank.Inlet.P = P
    tank.Inlet.F = 0.05
    tank.Inlet.h = ThermoPropsSI("H", "P", P, "T", 60 + 273.15, "water")

    for _ in range(6):            # 6 pas horaires successifs
        tank.calculate()

    print("T ballon         :", round(tank.T_degC, 2), "°C")
    print("Énergie cumulée  :", round(tank.cumul_Qstr_kWh, 3), "kWh")

Sortie réelle :

.. code-block:: text

   T ballon         : 54.37 °C
   Énergie cumulée  : 22.853 kWh

.. admonition:: Validation : ce qui est vérifié, et ce qui ne l'est pas
   :class: validation

   **Il n'existe pas, dans les sources détenues, d'exemple numérique publié d'un
   ballon parfaitement mélangé alimenté en continu.** Recherche faite le 06/12/2026
   dans Cengel 2008, Cengel 2015, Moran 2003 et ASHRAE Fundamentals 2021 : les
   seuls cas de ballon publiés sont des réservoirs **rigides** (masse constante,
   sans écoulement), qui ne régissent pas la même équation. Le modèle n'est donc
   **pas validé sur une valeur publiée**, et la page ne prétend pas le contraire.

   Ce qui est vérifié, en revanche, est une **identité analytique**, pas une
   valeur de recette : la solution de l'équation différentielle est connue
   exactement et se calcule à la main. Avec :math:`\tau = \rho V C_p / (\dot m C_p + US)`
   et :math:`T_\infty = (\dot m C_p T_i + U S T_{amb})/(\dot m C_p + US)`, la
   température du ballon suit, à :math:`C_p` constant,

   .. math::

      T(t) = T_\infty + \left(T_0 - T_\infty\right) e^{-t/\tau}

   C'est exactement la loi de réponse du premier ordre (Cengel 2008, § 6,
   échangeur de chaleur à courant continu ; même forme que la réponse d'un
   capteur à constante de temps, cf. ASHRAE Fundamentals 2021, ch. 16, temps de
   renouvellement). Ce contrôle a été **fait le 06/12/2026** sur le cas de la page
   (V = 0,5 m³, T₀ = 15 °C, U = 1 W/m²/K, S = 3 m², T_amb = 12 °C, eau à
   60 °C et 0,05 kg/s, six pas d'une heure) :

   ==========  ==============  ==============  ==========
   Pas         Classe (°C)     Analytique      Écart (K)
   ==========  ==============  ==============  ==========
   1           28,559          28,559          0,000
   2           37,969          37,969          0,000
   3           44,501          44,501          0,000
   4           49,035          49,035          0,000
   5           52,181          52,182          −0,001
   6           54,366          54,366          0,000
   ==========  ==============  ==============  ==========

   avec :math:`\tau` = 9 858,5 s et :math:`T_\infty` = 59,321 °C. L'écart est
   **nul à l'affichage** : la classe n'applique pas un schéma d'Euler mais
   **la solution exacte** de l'équation, recalculée à chaque pas avec le
   :math:`C_p` du pas (d'où le −0,001 K du 5\ :sup:`e` pas).

   **Ce que cela garantit, et ce que cela ne garantit pas.** Cela garantit que
   l'intégration n'introduit aucune erreur et que :math:`\tau` et
   :math:`T_\infty` sont bien construits ; cela **ne garantit pas** que les
   valeurs absolues soient justes, puisque aucun cas publié ne permet de le dire.
   La limite est écrite ici, pas contournée.


