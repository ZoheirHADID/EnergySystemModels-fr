.. _chiller:

Groupe froid et pompe à chaleur — Chiller
=========================================

Le module ``Chiller`` modélise un cycle frigorifique complet : évaporateur, compresseur, désurchauffeur, condenseur, détendeur. En mode PAC, la chaleur au condenseur est valorisée.

.. figure:: ../images/schema_cycle_chiller.svg
   :alt: Schéma du cycle frigorifique Chiller
   :align: center
   :width: 100%

   Le fluide frigorigène traverse successivement l'évaporateur, le
   compresseur, le désurchauffeur, le condenseur et le détendeur.

.. figure:: ../images/scene_machine_frigorifique.svg
   :alt: Scène « Machine frigorifique » de l'IHM PyqtSimulator
   :align: center
   :width: 100%

   Le même cycle dans l'IHM : scène livrée « 2 - Froid et cryogenie / Machine
   frigorifique », exportée telle quelle. De gauche à droite : source de R134a
   vapeur BP, compresseur (12 bar), condenseur (sous-refroidissement 5 K),
   détendeur (1 bar), évaporateur (surchauffe 5 K), sortie.

Le groupe se décrit par un fluide et trois dictionnaires — ``evap_params``,
``comp_params``, ``cond_params`` — détaillés dans la table
:ref:`chiller-personnalisation`.

Exemple
-------

.. code-block:: python

    from ThermodynamicCycles.Chiller import Object as Chiller

    ch = Chiller(
        fluid='R134a',
        evap_params={'Ti_degC': 5, 'surchauff': 5, 'F': 1.0},
        comp_params={'Tcond_degC': 40, 'eta_is': 0.75, 'Tdischarge_target': 90},
        cond_params={'subcooling': 3}
    )
    ch.calculate_cycle()
    print(ch.df)

    # Diagramme température-entropie du cycle (dôme de saturation + isobares + cycle)
    ch.plot()                 # figsize=(10, 6) par défaut
    # ch.plot(figsize=(12, 7))  # taille personnalisée
    # ch.plot_TS_diagram()      # alias de ch.plot()

Sortie ``ch.df`` (valeurs réelles pour l'exemple ci-dessus, R134a) :

.. list-table::
   :widths: 40 30 30
   :header-rows: 1

   * - Index (``ch.df``)
     - Valeur
     - Unité
   * - ``Fluid``
     - R134a
     - -
   * - ``T_evap (C)``
     - 5
     - degC
   * - ``T_cond (C)``
     - 40
     - degC
   * - ``Lift (K)``
     - 35
     - K
   * - ``EER``
     - 5,072
     - -
   * - ``COP``
     - 6,072
     - -
   * - ``COP_Carnot``
     - 8,95
     - -
   * - ``Eta_Carnot (%)``
     - 67,9
     - %
   * - ``Q_comp (kW)``
     - 30,39
     - kW
   * - ``Q_losses (kW)``
     - 0,0
     - kW
   * - ``Q_evap (kW)``
     - 154,13
     - kW
   * - ``Q_condTot (kW)``
     - 184,51
     - kW
   * - ``T_refoulement (C)``
     - 55,5
     - degC
   * - ``P_evap (bar)``
     - 3,50
     - bar
   * - ``P_cond (bar)``
     - 10,17
     - bar

Diagramme T-S généré par ``ch.plot()``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La méthode ``ch.plot()`` (alias ``ch.plot_TS_diagram()``) construit un diagramme
température-entropie via ``Temperature_Entropy_Chart`` : dôme de saturation du
fluide (courbe liquide en bleu, vapeur en rouge), isobares en pointillés
étiquetées en bar, et les huit points du cycle (``ch.points``) reliés par des
flèches — évaporation, surchauffe, compression, désurchauffe, condensation,
sous-refroidissement, détente et retour à l'évaporateur.

.. figure:: ../images/002_chiller_plot_ts.svg
   :alt: Diagramme T-S réel du cycle Chiller R134a
   :align: center

   Sortie réelle de ``ch.plot()`` pour le cycle R134a de l'exemple (générée en
   exécutant la bibliothèque). Les points rouges parcourent le cycle
   frigorifique dans le sens horaire.

.. _chiller-personnalisation:

Paramètres à personnaliser
--------------------------

Les défauts de la colonne « si la clé manque » s'appliquent quand le
dictionnaire est fourni mais incomplet (relevé dans ``Chiller.py``).

.. list-table::
   :widths: 18 16 12 54
   :header-rows: 1

   * - Clé
     - Dictionnaire
     - Si la clé manque
     - Effet
   * - ``fluid``
     - (argument)
     - ``'R134a'``
     - Nom CoolProp du frigorigène (``'R290'``, ``'R717'``, ``'R1234ze(E)'``…).
       Fluide sous-critique uniquement (voir le cas limite ci-dessous).
   * - ``Ti_degC``
     - ``evap_params``
     - 5
     - Température d'évaporation (°C). +1 K ≈ +3,7 % d'EER.
   * - ``surchauff``
     - ``evap_params``
     - 2
     - Surchauffe en sortie d'évaporateur (K).
   * - ``F``
     - ``evap_params``
     - 1
     - Débit massique de frigorigène (kg/s). Toutes les puissances lui sont
       proportionnelles ; l'EER n'en dépend pas.
   * - ``Tcond_degC``
     - ``comp_params``
     - 40
     - Température de condensation (°C) ; fixe la haute pression.
       −1 K ≈ +3,5 % d'EER.
   * - ``eta_is``
     - ``comp_params``
     - 0,8
     - Rendement isentropique du compresseur (0 à 1).
   * - ``Tdischarge_target``
     - ``comp_params``
     - 80
     - Refoulement maximal (°C). Au-delà, le compresseur est refroidi et la
       chaleur retirée sort du cycle (``Q_losses``).
   * - ``Q_comp``
     - ``comp_params``
     - absent
     - Puissance compresseur imposée (W). Si elle est donnée, c'est elle qui
       fixe le débit, et ``F`` est ignoré.
   * - ``subcooling``
     - ``cond_params``
     - 2
     - Sous-refroidissement en sortie de condenseur (K).

Variante — même machine, trois fluides
--------------------------------------

Même débit massique (1 kg/s), mêmes températures : seul le fluide change.

.. code-block:: python

    from ThermodynamicCycles.Chiller import Object as Chiller

    # variante : même machine, même débit massique, trois fluides
    for fluide in ["R134a", "R290", "R717"]:
        ch = Chiller(
            fluid=fluide,
            evap_params={'Ti_degC': 5, 'surchauff': 5, 'F': 1.0},
            comp_params={'Tcond_degC': 40, 'eta_is': 0.75, 'Tdischarge_target': 90},
            cond_params={'subcooling': 3}
        )
        ch.calculate_cycle()
        r = ch.df['Chiller']
        q_pertes = r['Q_losses (kW)'] + 0.0   # + 0.0 : affiche 0.00 et non -0.00
        print(f"{fluide:6s} EER {r['EER']:.3f}  Q_evap {r['Q_evap (kW)']:7.2f} kW  "
              f"Q_comp {r['Q_comp (kW)']:6.2f} kW  Q_losses {q_pertes:5.2f} kW  "
              f"refoulement {r['T_refoulement (C)']:.1f} °C")

Sortie réelle :

.. code-block:: text

   R134a  EER 5.072  Q_evap  154.13 kW  Q_comp  30.39 kW  Q_losses  0.00 kW  refoulement 55.5 °C
   R290   EER 4.988  Q_evap  290.78 kW  Q_comp  58.29 kW  Q_losses  0.00 kW  refoulement 55.1 °C
   R717   EER 5.163  Q_evap 1104.93 kW  Q_comp 213.99 kW  Q_losses 55.55 kW  refoulement 90.0 °C

Ce qu'il faut en lire :

- **à débit massique égal, la puissance frigorifique n'a rien de comparable** :
  l'ammoniac porte 7 fois plus de chaleur latente par kilogramme que le R134a.
  Pour comparer des fluides à puissance égale, divisez ``F`` par le rapport des
  ``Q_evap`` — l'EER, lui, ne change pas ;
- l'ammoniac refoulerait bien au-delà de 90 °C : la limite
  ``Tdischarge_target`` s'active, 55,55 kW sont retirés au compresseur et
  **n'arrivent pas au condenseur**. L'EER reste juste, le COP chauffage baisse.

Variante — dimensionner à puissance compresseur imposée
-------------------------------------------------------

Quand on connaît la puissance absorbée d'un compresseur (plaque signalétique,
mesure) plutôt que son débit, on la donne par ``Q_comp`` (en **W**) :

.. code-block:: python

    from ThermodynamicCycles.Chiller import Object as Chiller

    # variante : puissance compresseur imposée (50 kW) au lieu du débit
    ch = Chiller(
        fluid='R134a',
        evap_params={'Ti_degC': 5, 'surchauff': 5},
        comp_params={'Tcond_degC': 40, 'eta_is': 0.75, 'Tdischarge_target': 90,
                     'Q_comp': 50000},          # W
        cond_params={'subcooling': 3}
    )
    ch.calculate_cycle()
    print(f"débit calculé : {ch.COMP.F:.3f} kg/s")
    print(ch.df.loc[['EER', 'Q_comp (kW)', 'Q_evap (kW)', 'Q_condTot (kW)']])

Sortie réelle :

.. code-block:: text

   débit calculé : 1.646 kg/s
                  Chiller
   EER              5.072
   Q_comp (kW)       50.0
   Q_evap (kW)     253.62
   Q_condTot (kW)  303.62

L'EER est celui de l'exemple (mêmes températures) ; le débit, donc toutes les
puissances, est mis à l'échelle de 50 / 30,39 = 1,646.

Variante — le même cycle assemblé à la main
-------------------------------------------

``Chiller`` n'est qu'un enchaînement de cinq composants du paquet, reliés par
``Fluid_connect``. Les assembler soi-même donne exactement les mêmes chiffres et
ouvre la porte à ce que ``Chiller`` ne permet pas : intercaler un échangeur, lire
l'état entre deux composants, changer de détendeur.

.. code-block:: python

    from ThermodynamicCycles.Evaporator import Evaporator
    from ThermodynamicCycles.Compressor import Compressor
    from ThermodynamicCycles.Desuperheater import Desuperheater
    from ThermodynamicCycles.Condenser import Condenser
    from ThermodynamicCycles.Expansion_Valve import Expansion_Valve
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    # variante : les cinq composants du Chiller, reliés à la main
    fluide = "R134a"
    EVAP, COMP = Evaporator.Object(), Compressor.Object()
    DESURCH, COND, DET = Desuperheater.Object(), Condenser.Object(), Expansion_Valve.Object()
    for c in (EVAP, COMP, DESURCH, COND, DET):
        c.fluid = fluide

    EVAP.Ti_degC, EVAP.surchauff, EVAP.Inlet.F = 5, 5, 1.0
    COMP.Tcond_degC, COMP.eta_is, COMP.Tdischarge_target = 40, 0.75, 90
    COND.subcooling = 3

    # 1er passage : entrée évaporateur estimée (liquide à 40 °C sous 1 bar)
    EVAP.Inlet.h = ThermoPropsSI("H", "P", 1e5, "T", 40 + 273.15, fluide)
    EVAP.calculate()
    Fluid_connect(COMP.Inlet, EVAP.Outlet);    COMP.calculate()
    Fluid_connect(DESURCH.Inlet, COMP.Outlet); DESURCH.calculate()
    Fluid_connect(COND.Inlet, DESURCH.Outlet); COND.calculate()
    Fluid_connect(DET.Inlet, COND.Outlet)
    Fluid_connect(DET.Outlet, EVAP.Inlet)      # la basse pression remonte au détendeur
    DET.calculate()
    # Rebouclage : l'évaporateur est recalculé avec le titre réel en sortie de détendeur
    Fluid_connect(EVAP.Inlet, DET.Outlet);     EVAP.calculate()

    EER = EVAP.Q_evap / COMP.Q_comp
    Q_chaud = COND.Q_cond + DESURCH.Qdesurch
    print(f"Q_evap   = {EVAP.Q_evap/1000:.2f} kW")
    print(f"Q_comp   = {COMP.Q_comp/1000:.2f} kW")
    print(f"Qdesurch = {DESURCH.Qdesurch/1000:.2f} kW ; Q_cond = {COND.Q_cond/1000:.2f} kW")
    print(f"EER = {EER:.3f} ; COP = {Q_chaud/COMP.Q_comp:.3f}")
    print(f"titre en entrée d'évaporateur : {ThermoPropsSI('Q','P',EVAP.Inlet.P,'H',EVAP.Inlet.h,fluide):.3f}")

Sortie réelle :

.. code-block:: text

   Q_evap   = 154.13 kW
   Q_comp   = 30.39 kW
   Qdesurch = 17.03 kW ; Q_cond = 167.49 kW
   EER = 5.072 ; COP = 6.072
   titre en entrée d'évaporateur : 0.232

On retrouve l'EER et le COP de l'exemple, et l'on voit en plus ce que
``ch.df`` ne publie pas : la part du désurchauffeur (17,03 kW, soit 9 % de la
chaleur rejetée, disponible au-dessus de 40 °C) et le titre de 23 % de vapeur
de flash à l'entrée de l'évaporateur. Pour un cycle à recyclage résolu par
itération plutôt que par ce passage unique, voir ``FlowsheetSolver`` dans
:doc:`outils_diagrammes`.

Variante — raccorder le groupe à son eau glacée et à son condenseur
-------------------------------------------------------------------

``Chiller`` prend des **températures de saturation** du frigorigène. Une
installation, elle, se décrit par ses fluides secondaires : retour d'eau
glacée, eau de tour ou air extérieur.
``ThermodynamicCycles.ChillerPerf.secondary_chiller`` réutilise ``Chiller`` tel
quel et lui ajoute quatre ports (``Cold_Inlet``, ``Cold_Outlet``, ``Hot_Inlet``,
``Hot_Outlet``), en eau ou en air :

* T évaporation = consigne de sortie du fluide froid − approche ;
* T condensation = sortie du fluide chaud + approche, recalculée jusqu'à
  stabilisation (la chaleur rejetée vaut froid + compresseur) ; le résidu
  est publié ;
* hypothèses écrites dans le module : approche prise à la sortie du fluide
  secondaire, air **sec** (pas de condensation sur batterie), pas de perte
  de charge côté secondaire.

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.ChillerPerf import secondary_chiller as SC

    g = SC.Object()
    g.fluid = 'R134a'
    for port, T, F in ((g.Cold_Inlet, 12.0, 5.0), (g.Hot_Inlet, 30.0, 8.0)):
        port.fluid, port.P, port.F = 'water', 2e5, F
        port.h = PropsSI('H', 'P', 2e5, 'T', T + 273.15, 'Water')
    g.T_cold_out_C = 7.0
    g.approach_evap_K, g.approach_cond_K = 3.0, 4.0
    g.superheat_K, g.subcooling_K, g.eta_is = 5.0, 3.0, 0.75
    g.calculate()
    print(f"Froid {g.Q_cold_W/1e3:.1f} kW, compresseur {g.W_comp_W/1e3:.1f} kW, rejet {g.Q_hot_W/1e3:.1f} kW")
    print(f"T_evap {g.T_evap_C:.1f} C, T_cond {g.T_cond_C:.2f} C, eau de condenseur {g.T_hot_out_C:.2f} C")
    print(f"EER {g.EER:.3f}, {g.iterations} iterations, residu {g.residual:.1e} K")

Sortie (exécutée le 02/12/2026) :

.. code-block:: text

    Froid 104.9 kW, compresseur 19.8 kW, rejet 124.7 kW
    T_evap 4.0 C, T_cond 37.73 C, eau de condenseur 33.73 C
    EER 5.295, 5 iterations, residu 2.5e-07 K

Dans l'IHM, c'est le nœud **« Groupe froid raccordé (eau / air) »** (palette
*Production d'utilités*) : entrée 0 = fluide froid, entrée 1 = fluide chaud ;
eau ou air selon la source branchée. Scène livrée : « 2 - Froid et
cryogenie / Groupe froid raccorde - eau glacee et condenseur a eau ». Les
contrôles sont de **cohérence** (même EER que ``Chiller`` aux mêmes
températures à 1e-12, bilans des deux côtés à 1e-9) : aucun cas publié de ce
couplage n'est détenu.

.. _chiller_gordon_ng:

Le COP en trois paramètres — Gordon & Ng
----------------------------------------

**Module documenté :** ``ThermodynamicCycles.ChillerPerf.gordon_ng``.

**Rôle.** ``Chiller`` construit un cycle complet ; ``part_load.CourbePLR`` décrit
les points **mesurés** d'une courbe de charge (:doc:`groupe_froid_charge_partielle`). Entre les deux manque un modèle qui
donne le COP d'un groupe **réel** à partir de trois nombres et de deux
températures d'eau. C'est ce que fait Gordon & Ng : trois paramètres ajustés une
fois, puis le COP se calcule à n'importe quel point **dans le domaine de
validité**.

**L'équation** (Gordon & Ng 1994, éq. 7 p. 2771) :

.. math::

   \frac{1}{\mathrm{COP}} = -1 + \frac{T_c}{T_e}
        + \frac{-A_0 + A_1 T_c - A_2\,T_c/T_e}{Q_{evap}}

où :math:`T_c` est la température d'**entrée** d'eau au condenseur (K),
:math:`T_e` la température de **sortie** d'eau glacée (K), :math:`Q_{evap}` la
puissance frigorifique (kW), et :math:`A_0` (kW), :math:`A_1` (kW/K),
:math:`A_2` (kW) les trois paramètres du groupe.

Elle se lit en deux morceaux : les deux premiers termes forment le COP d'un
groupe **endoreversible** (Carnot dégradé par les écarts de température) ; le
troisième porte les **pertes** — fuites thermiques, laminage, désurchauffe. C'est
pourquoi l'équation est **linéaire** en :math:`A_0, A_1, A_2` : trois points de
catalogue suffisent à les identifier (``fit``).

**Le domaine de l'article** (Table I p. 2771) est **explicite et appliqué** :
groupes à pistons au R-12, 30 à 1 300 kW, :math:`T_e` de 4,4 à 15 °C,
:math:`T_c` de 23,9 à 53 °C, COP de 2,33 à 6,29. Hors domaine, ``cop`` **lève**
``GordonNgDomainError`` plutôt que d'extrapoler en silence — sauf ``strict=False``,
choix explicite.

Exemple : le groupe Carrier 30HKA015 de la Table II
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les trois paramètres sont **publiés** (Table II p. 2772, 30 groupes) : ils ne sont
pas ajustés ici.

.. code-block:: python

   from ThermodynamicCycles.ChillerPerf import gordon_ng as GN

   g = GN.GordonNgChiller.from_table("Carrier 30HKA015")
   print(f"A0={g.A0}, A1={g.A1}, A2={g.A2}, T*={g.T_star:.2f} K")
   print(f"COP(Q=30 kW, Te=10 C, Tc=35 C) = {g.cop(30.0, 10.0, 35.0):.4f}")
   print(f"COP(Q=47.6 kW, Te=10 C, Tc=35 C) = {g.cop(47.6, 10.0, 35.0):.4f}")

Sortie réelle :

.. code-block:: text

   A0=18.21, A1=0.2239, A2=39.53, T*=257.88 K
   COP(Q=30 kW, Te=10 C, Tc=35 C) = 2.8809
   COP(Q=47.6 kW, Te=10 C, Tc=35 C) = 3.9775

**Lecture.** :math:`T^* = (A_0 + A_2)/A_1` vaut **257,88 K** pour ce groupe :
c'est la température d'eau glacée sous laquelle il ne produit plus de froid utile,
indépendante de la charge. À charge nominale (47,6 kW), le COP vaut **3,9775** ; à
63 % de charge (30 kW), il tombe à **2,8809** — une chute de **27,6 %**.

Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Ce qu'on règle, et ce que ça change
   :header-rows: 1
   :widths: 20 18 62

   * - Paramètre
     - Valeur (Carrier)
     - Effet
   * - ``A0``, ``A1``, ``A2``
     - 18,21 / 0,2239 / 39,53
     - propres à **un** groupe, obtenus par ``fit`` sur trois points de catalogue.
       Ne pas les transposer d'un modèle à l'autre
   * - ``Q_evap_kW``
     - 30 à 1 300
     - le COP **monte** avec la charge (moins de pertes relatives)
   * - ``T_evap_out_C``
     - 4,4 à 15
     - sortie d'eau glacée ; plus elle est haute, meilleur est le COP
   * - ``T_cond_in_C``
     - 23,9 à 53
     - entrée d'eau au condenseur ; plus elle est basse, meilleur est le COP
   * - ``strict``
     - ``True``
     - ``True`` refuse hors domaine ; ``False`` extrapole, à vos risques

Variante : effet des températures et de la charge
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les températures d'abord, la charge ensuite :

.. code-block:: python

   # variante : effet des temperatures, puis de la charge
   # (GN est celui de l'exemple precedent, meme espace de noms)
   g = GN.GordonNgChiller.from_table("Carrier 30HKA015")

   for Te, Tc in ((7.0, 25.0), (10.0, 30.0), (10.0, 35.0), (12.0, 40.0), (13.0, 45.0)):
       print(f"Te={Te:5.1f}  Tc={Tc:5.1f} -> COP {g.cop(47.6, Te, Tc):.4f}")

   for Q in (30.0, 35.0, 40.0, 47.6, 60.0):
       print(f"Q={Q:6.1f} kW -> COP {g.cop(Q, 10.0, 35.0):.4f}")

Sortie réelle :

.. code-block:: text

   Te=  7.0  Tc= 25.0 -> COP 4.9925
   Te= 10.0  Tc= 30.0 -> COP 4.4464
   Te= 10.0  Tc= 35.0 -> COP 3.9775
   Te= 12.0  Tc= 40.0 -> COP 3.6152
   Te= 13.0  Tc= 45.0 -> COP 3.3064
   Q=  30.0 kW -> COP 2.8809
   Q=  35.0 kW -> COP 3.2244
   Q=  40.0 kW -> COP 3.5410
   Q=  47.6 kW -> COP 3.9775
   Q=  60.0 kW -> COP 4.5934

**Ce que la variante apprend.** À 10 °C d'eau glacée, 5 K de plus au condenseur
(30 → 35 °C) font perdre **10,5 %** de COP, soit environ 2 % par kelvin. La charge
compte aussi beaucoup : de 30 à 47,6 kW, le COP gagne **38 %**. Il faut donc
refroidir le condenseur **et** éviter de faire tourner le groupe à faible charge.

.. warning::

   **L'écart de l'article, gardé tel quel.** La Table II contient une ligne
   incohérente, **Trane CGWC C90R** : ses trois paramètres redonnent
   :math:`T^* = 220{,}0` K là où l'article imprime **242,7 K**. La table est
   conservée **telle qu'imprimée**, le groupe est signalé dans
   ``TABLE_II_INCOHERENT``, et ``from_table`` le **refuse** sauf
   ``allow_inconsistent=True``. On ne corrige pas une donnée publiée en silence —
   et on ne la masque pas non plus.

.. _chiller_composants:

Le groupe assemblé pièce par pièce
----------------------------------

**Module documenté :** ``ThermodynamicCycles.ChillerPerf.component_chiller``.

**Rôle, et différence avec ``secondary_chiller``.** ``secondary_chiller``
**impose** les températures d'évaporation et de condensation par des approches.
Ici, les **pressions sont des inconnues** : elles résultent de l'équilibre entre le
débit que le compresseur peut aspirer et ce que les échangeurs peuvent transférer.
C'est le modèle qui « trouve » son point de fonctionnement, comme une machine
réelle.

**Rien n'est réécrit.** La classe assemble :

* ``Compressor.ReciprocatingCompressorWinandy`` — débit et puissance ;
* ``HEX.SegmentedTubeCondenser`` / ``ThermodynamicCycles.HEX.SegmentedTubeEvaporator`` — l'UA est
  **calculé** par les coefficients locaux sur la géométrie donnée
  (:doc:`echangeur_tubes_segmentes`) ;
* ``Expansion_Valve`` — détente isenthalpique.

Deux équations en enthalpie (continues dans le diphasique) : sortie évaporateur =
vapeur surchauffée de ``superheat_K``, sortie condenseur = liquide sous-refroidi de
``subcooling_K``. Résolution par ``scipy.optimize.root`` sur les deux températures
de saturation, **résidus mesurés et publiés**.

**Le maillage n'est pas un détail.** Il faut choisir ``N`` assez fin pour que les
échangeurs convergent **sans affinage automatique** — sinon le maillage change d'une
évaluation à l'autre et le résidu devient **discontinu**. Cas mesuré dans le
module : avec ``N = 10``, ``root`` annonce une convergence alors que le résidu vaut
**1,37 K** ; le calcul est alors refusé. Avec ``N = 20``, il converge.

**Hypothèses déclarées :** pertes de charge des échangeurs et des lignes négligées ;
aspiration du compresseur = sortie évaporateur ; refoulement = entrée condenseur ;
pas d'accumulateur ni de bouteille.

Exemple : groupe au R-12, eau glacée à 12 °C, eau de condenseur à 30 °C
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Douze tubes de 8 mm intérieur, 8 m au condenseur et 10 m à l'évaporateur,
compresseur Winandy à 10 tr/s :

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.ChillerPerf import component_chiller as CC
   from ThermodynamicCycles.Compressor import ReciprocatingCompressorWinandy as W

   g = CC.Object()
   g.fluid, g.superheat_K, g.subcooling_K = "R12", 5.0, 3.0
   g.compressor.set_parameters(**W.PARAMETRES_WINANDY_2002)
   g.compressor.N, g.compressor.T_amb = 10.0, 298.15

   for hx, L in ((g.condenser, 8.0), (g.evaporator, 10.0)):
       hx.d_i, hx.d_o, hx.L, hx.n_tubes = 8e-3, 9.52e-3, L, 12
       hx.lambda_wall, hx.h_o, hx.N = 380.0, 4000.0, 20

   for port, T, F in ((g.Cold_Inlet, 285.15, 0.8), (g.Hot_Inlet, 303.15, 1.2)):
       port.fluid, port.P, port.F = "Water", 3e5, F
       port.h = PropsSI("H", "P", 3e5, "T", T, "Water")

   g.calculate()
   print(f"{g.status}, residu {g.residual_K:.1e} K")
   print(f"T_evap {g.T_evap_C:.2f} C, T_cond {g.T_cond_C:.2f} C")
   print(f"froid {g.Q_cold_W/1e3:.1f} kW, rejet {g.Q_hot_W/1e3:.1f} kW, "
         f"compresseur {g.W_comp_W/1e3:.1f} kW, EER {g.EER:.4f}")

Sortie réelle :

.. code-block:: text

   converged, residu 5.4e-10 K
   T_evap 5.74 C, T_cond 38.19 C
   froid 15.1 kW, rejet 18.6 kW, compresseur 4.1 kW, EER 3.7274

**Lecture.** Les deux températures de saturation **sortent du calcul** : 5,74 °C à
l'évaporateur et 38,19 °C au condenseur, soit 2,3 K sous l'eau glacée et 8,2 K
au-dessus de l'eau de condenseur — les pincements réels des deux échangeurs. Le
résidu de **5,4 × 10⁻¹⁰ K** montre que l'équilibre est trouvé à la précision de la
machine.

**Le bouclage est exact, et il faut savoir le lire.** La chaleur cédée au
condenseur vaut **18 610,8 W**, et
``Q_cold + M·(h_ref − h_asp)`` aussi : écart **0,0 W**. Mais le travail *à l'arbre*
(4 062,9 W) n'est pas le terme enthalpique du frigorigène (**3 466,6 W**) : la
différence, **596,3 W**, est la chaleur que le carter cède à l'ambiance. Confondre
les deux ferait croire à un défaut de bilan qui n'existe pas.

Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Ce qu'on règle, et ce que ça change
   :header-rows: 1
   :widths: 22 20 58

   * - Paramètre
     - Valeur de l'exemple
     - Effet
   * - ``d_i``, ``d_o``, ``L``, ``n_tubes``
     - 8 mm / 9,52 mm / 8-10 m / 12
     - la **géométrie** fixe l'UA de chaque échangeur, donc les pincements et les
       pressions trouvées
   * - ``N`` (maillage)
     - 20
     - **en dessous de 20, la convergence ment** (résidu 1,37 K à N = 10) ; le
       calcul est refusé dans ce cas
   * - ``superheat_K`` / ``subcooling_K``
     - 5 K / 3 K
     - la surchauffe et le sous-refroidissement imposés aux deux sorties
   * - ``h_o``
     - 4 000 W/m²/K
     - coefficient côté eau ; le diminuer fait chuter l'UA et remonter les écarts
   * - ``Hot_Inlet.F``
     - 1,2 kg/s
     - plus d'eau au condenseur abaisse la température de condensation (variante)

Variante : plus d'eau au condenseur
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le sens physique attendu — exécuté :

.. code-block:: python

   # variante : plus d'eau au condenseur -> T_cond plus basse, EER plus eleve
   # (PropsSI vient de l'exemple plus haut, meme espace de noms)
   from ThermodynamicCycles.ChillerPerf import component_chiller as CC

   for F_hot in (1.2, 1.6):
       x = CC.Object()
       x.fluid, x.superheat_K, x.subcooling_K = "R12", 5.0, 3.0
       x.compressor.set_parameters(**W.PARAMETRES_WINANDY_2002)
       x.compressor.N, x.compressor.T_amb = 10.0, 298.15
       for hx, L in ((x.condenser, 8.0), (x.evaporator, 10.0)):
           hx.d_i, hx.d_o, hx.L, hx.n_tubes = 8e-3, 9.52e-3, L, 12
           hx.lambda_wall, hx.h_o, hx.N = 380.0, 4000.0, 20
       for port, T, F in ((x.Cold_Inlet, 285.15, 0.8), (x.Hot_Inlet, 303.15, F_hot)):
           port.fluid, port.P, port.F = "Water", 3e5, F
           port.h = PropsSI("H", "P", 3e5, "T", T, "Water")
       x.calculate()
       print(f"F_hot={F_hot:4.1f} -> T_cond {x.T_cond_C:6.2f} C  EER {x.EER:6.4f}")

Sortie réelle :

.. code-block:: text

   F_hot= 1.2 -> T_cond  38.19 C  EER 3.7274
   F_hot= 1.6 -> T_cond  37.76 C  EER 3.7487

**Ce que la variante apprend, et sa petitesse.** Augmenter le débit d'eau de
**33 %** ne fait gagner que **0,43 K** de condensation et **0,021** d'EER : à
1,2 kg/s, le condenseur n'est **pas** le facteur limitant. Le modèle le montre
sans qu'on ait à l'affirmer — et c'est exactement l'usage : chercher **quel**
échangeur bride le groupe avant de redimensionner.

.. warning::

   **Au-delà de 1,6 kg/s, le calcul s'arrête sur une erreur de CoolProp, pas sur un
   refus du modèle.** À ``F_hot = 2,0``, l'itération sort du domaine du R-12 et la
   classe laisse remonter le message brut :

   .. code-block:: text

      ValueError: Conformal state solver failed; error was Not able to get a
      solution : PropsSI("L","P",921588.5527,"H",238221.7079,"R12")

   C'est le **même défaut de famille** que celui de ``ReciprocatingCompressorWinandy``
   à 40 tr/s (voir :ref:`compresseur_winandy`) : un point hors domaine physique
   remonte l'erreur de la bibliothèque de propriétés au lieu d'un refus nommé. À
   écrire côté code, à contourner côté utilisateur — la plage utile de cet exemple
   s'arrête à **1,6 kg/s**.

Cas limite que le modèle refuse — cycle transcritique
-----------------------------------------------------
.. code-block:: python

    from ThermodynamicCycles.Chiller import Object as Chiller

    # Cas limite : CO2 (R744) condensé à 40 °C, au-delà de son point critique (31 °C)
    ch = Chiller(
        fluid='R744',
        evap_params={'Ti_degC': 5, 'surchauff': 5, 'F': 1.0},
        comp_params={'Tcond_degC': 40, 'eta_is': 0.75, 'Tdischarge_target': 90},
        cond_params={'subcooling': 3}
    )
    try:
        ch.calculate_cycle()
    except ValueError as err:
        print("refusé :", err)

Sortie réelle :

.. code-block:: text

   refusé : Temperature to QT_flash [313.15 K] may not be above the numerical critical point of 304.128200002981 K

Le refus est juste : au-dessus de 31 °C, le CO\ :sub:`2` ne se condense plus.
Un groupe au CO\ :sub:`2` en climat chaud (refroidisseur de gaz, haute pression
optimisée) n'est pas modélisé par ``Chiller``.

.. _validation_chiller:

Validation chiffrée : cycle idéal de Moran, Exemple 8.5
-------------------------------------------------------

**Résultat.** COP 9,236 pour 9,24 publié ; puissances à +0,8 % au plus.

**Source** (relue) : M. J. Moran *et al.*, *Introduction to Thermal Systems
Engineering*, Wiley, 2003, **Example 8.5, p. 211-213** : R-134a, vapeur saturée à
0 °C à l'aspiration, liquide saturé à 26 °C en sortie de condenseur, 0,08 kg/s,
compression isentropique. Publié : h1 = 247,23, h2s = 264,7, h3 = h4 = 85,75 kJ/kg.

Montage : ``surchauff = 0``, ``subcooling = 0``, ``eta_is = 1`` et
``Tdischarge_target`` relevé pour ne pas refroidir le compresseur.

.. code-block:: python

    from ThermodynamicCycles.Chiller import Object as Chiller

    # Moran et al. (2003), Example 8.5 p. 211-213 : cycle idéal à compression de vapeur,
    # R-134a, vapeur saturée à 0 °C, liquide saturé à 26 °C, 0,08 kg/s, compression isentropique.
    PUBLIE = {"compresseur (kW)": 0.08 * (264.7 - 247.23), "froid (kW)": 0.08 * (247.23 - 85.75), "COP": 9.24}

    ch = Chiller(
        fluid="R134a",
        evap_params={"Ti_degC": 0, "surchauff": 0, "F": 0.08},
        comp_params={"Tcond_degC": 26, "eta_is": 1.0, "Tdischarge_target": 150},
        cond_params={"subcooling": 0},
    )
    ch.calculate_cycle()
    modele = {"compresseur (kW)": ch.COMP.Q_comp / 1e3,
              "froid (kW)": ch.EVAP.Q_evap / 1e3,
              "COP": ch.EVAP.Q_evap / ch.COMP.Q_comp}
    for k, ref in PUBLIE.items():
        print(f"{k:18s} publié {ref:7.3f} / modèle {modele[k]:7.3f}  ({100 * (modele[k] / ref - 1):+.1f} %)")

Sortie réelle :

.. code-block:: text

    compresseur (kW)   publié   1.398 / modèle   1.409  (+0.8 %)
    froid (kW)         publié  12.918 / modèle  13.010  (+0.7 %)
    COP                publié   9.240 / modèle   9.236  (-0.0 %)

**Pourquoi l'écart sur les puissances.** Les tables de Moran (Table T-6) et
CoolProp ne donnent pas la même différence d'enthalpie : 162,6 kJ/kg à
l'évaporateur avec CoolProp contre 161,5 dans la table. Le COP, rapport de deux
différences, n'est pas touché (−0,04 %).

.. _validation_chiller_meunier:

Validation chiffrée : cinq fluides de Meunier, tableau 3.19
-----------------------------------------------------------

**Résultat.** COP à 0,015 près et refoulement à 0,7 K près, pour cinq fluides
dont l'eau (R-718).

**Source** (relue) : F. Meunier, P. Rivet *et al.*, *Froid industriel*, 2e éd.,
Dunod, 2010, **tableau 3.19, p. 114-115** : évaporation 2 °C, condensation
40 °C, surchauffe 10 K, sous-refroidissement 5 K, compression isentropique.

.. code-block:: python

    from ThermodynamicCycles.Chiller import Object as Chiller

    # Meunier, Rivet et al., Froid industriel, 2e éd. (Dunod 2010), tableau 3.19 p. 114-115 :
    # évaporation 2 °C, condensation 40 °C, surchauffe 10 K, sous-refroidissement 5 K,
    # compression isentropique. Publié : COP et température de refoulement (°C).
    PUBLIE = {"R134a": (6.21, 53.0), "R22": (6.12, 67.3), "Isobutane": (6.39, 45.5),
              "Ammonia": (6.20, 102.0), "Water": (5.69, 231.5)}

    for fluide, (cop_pub, t2_pub) in PUBLIE.items():
        ch = Chiller(
            fluid=fluide,
            evap_params={"Ti_degC": 2, "surchauff": 10, "F": 1.0},
            comp_params={"Tcond_degC": 40, "eta_is": 1.0, "Tdischarge_target": 300},
            cond_params={"subcooling": 5},
        )
        ch.calculate_cycle()
        cop = ch.EVAP.Q_evap / ch.COMP.Q_comp
        t2 = ch.COMP.Outlet.T - 273.15
        print(f"{fluide:9s} COP publié {cop_pub:4.2f} / modèle {cop:5.3f}   "
              f"refoulement publié {t2_pub:5.1f} / modèle {t2:5.1f} °C")

Sortie réelle :

.. code-block:: text

    R134a     COP publié 6.21 / modèle 6.212   refoulement publié  53.0 / modèle  53.7 °C
    R22       COP publié 6.12 / modèle 6.125   refoulement publié  67.3 / modèle  67.0 °C
    Isobutane COP publié 6.39 / modèle 6.375   refoulement publié  45.5 / modèle  45.8 °C
    Ammonia   COP publié 6.20 / modèle 6.184   refoulement publié 102.0 / modèle 102.6 °C
    Water     COP publié 5.69 / modèle 5.695   refoulement publié 231.5 / modèle 231.2 °C

**Ce que montre le tableau.** À COP presque égal, le refoulement va de 46 °C
(isobutane) à 231 °C (eau) : c'est lui, pas le COP, qui départage les fluides
(huile, matériaux, compression bi-étagée).

**Pourquoi ``Tdischarge_target = 300``.** La valeur est relevée pour que le
compresseur ne soit pas refroidi : le livre suppose une compression adiabatique.
Laissée au défaut, elle plafonnerait le refoulement de l'ammoniac et de l'eau.

**Écarts.** Propriétés du livre contre CoolProp, valeurs publiées arrondies ;
le plus grand écart de COP est celui de l'isobutane (−0,2 %).

**Le même livre dans PyqtSimulator.** Les tableaux 3.19 (cinq fluides), 4.1
(cycle de référence −25 / +40 °C : R-134a, R-404A, R-717) et 4.6 (échangeur
liquide-vapeur, R-134a et R-717) sont livrés en scènes d'exemple, famille
« 2 - Froid et cryogenie » : « Froid - cinq fluides … », « Froid - cycle de
reference … », « Froid - echangeur liquide-vapeur … ». Le tableau 4.6 montre
qu'un échangeur interne idéal **améliore** le COP du R-134a (4,03 → 4,25) mais
**dégrade** celui de l'ammoniac (4,29 → 3,90) : ``Chiller`` n'a pas d'échangeur
interne, ce cas passe par la scène.

Pièges
------

- **Un dictionnaire omis ou vide est ignoré.** Sans ``comp_params`` (ou avec
  ``comp_params={}``), les défauts de la table ne s'appliquent pas :
  ``Tcond_degC`` reste à ``None`` et ``calculate_cycle()`` lève
  ``MissingInputError: Compresseur : donner HP_bar ou Tcond_degC``. Sans
  ``evap_params``, c'est ``Ti_degC`` qui manque, et le message est moins clair :
  ``TypeError: PropsSI(): incompatible function arguments``.
  Passez toujours les trois dictionnaires avec **au moins une clé** chacun
  (``comp_params={'eta_is': 0.8}`` suffit à déclencher les autres défauts).
- **Fluide sec et bon rendement : compression humide refusée.** Avec du R245fa
  (45 °C / 105 °C, surchauffe 5 K, ``eta_is`` 0,85), le refoulement tombe dans
  la cloche (titre 0,986) et le calcul lève ``WetDischargeError``. Augmentez la
  surchauffe : à 10 K, le même cas passe, avec un COP de 4,10. Surchauffe minimale par
  fluide : :ref:`compresseur_fluide_sec`.
- ``Q_comp`` s'exprime en **W** dans ``comp_params`` mais se lit en **kW**
  dans ``ch.df``.
- ``Q_losses`` peut s'afficher ``-0.0`` : c'est un zéro.

Étude paramétrique
------------------

Le module fournit aussi ``Chiller.parametric_study(...)`` pour comparer le COP
selon la température source et la température cible.

.. code-block:: python

    from ThermodynamicCycles.Chiller import Object as Chiller

    df_study = Chiller.parametric_study(
        fluid="R134a",
        T_source_range=[0, 5, 10],
        T_cible_range=[35, 40, 45, 50],
        superheat=5,
        subcool=3,
        eta_is=0.78,
        save_fig="chiller_parametric.svg",
    )

    print(df_study)

Colonnes du DataFrame ``df_study`` retourné :

.. list-table::
   :widths: 35 45 20
   :header-rows: 1

   * - Résultat
     - Colonne du DataFrame
     - Unité
   * - Température source
     - ``T_source (degC)``
     - degC
   * - Température cible
     - ``T_cible (degC)``
     - degC
   * - Lift thermique
     - ``Lift (K)``
     - K
   * - COP chauffage
     - ``COP``
     - -
   * - EER froid
     - ``EER``
     - -
   * - COP de Carnot
     - ``COP Carnot``
     - -
   * - Efficacité de Carnot
     - ``Eta Carnot (%)``
     - %
   * - Puissance compresseur
     - ``W_comp (kW)``
     - kW
   * - Puissance condenseur
     - ``Q_cond (kW)``
     - kW

Extrait de ``df_study`` (R134a) — une ligne par couple (source, cible) valide :

.. list-table::
   :widths: 16 16 12 12 14 15 15
   :header-rows: 1

   * - T_source
     - T_cible
     - Lift
     - COP
     - W_comp
     - Q_cond
     - Eta Carnot
   * - 5
     - 40
     - 35
     - 6,28
     - 29,2
     - 183,3
     - 70,1 %
   * - 10
     - 40
     - 30
     - 7,40
     - 24,5
     - 181,6
     - 70,9 %
   * - 0
     - 50
     - 50
     - 4,30
     - 41,3
     - 177,4
     - 66,5 %

Plot sauvegardé par l'étude paramétrique (argument ``save_fig``) :

.. figure:: ../images/002_chiller_plot_parametric.svg
   :alt: Plot paramétrique réel COP et puissance compresseur Chiller
   :align: center

   Sortie réelle : figure à deux panneaux — à gauche le COP chauffage en
   fonction du lift thermique, à droite la puissance compresseur en fonction de
   la température cible, avec une courbe par température source.

Principe de calcul
------------------

``calculate_cycle()`` résout le cycle **séquentiellement**, composant par
composant. ``Fluid_connect(sortie, entrée)`` recopie l'état du fluide (débit,
pression, température, enthalpie, entropie) de la sortie d'un composant vers
l'entrée du suivant :

1. **Évaporateur** : évaporation à ``Ti_degC`` puis surchauffe de
   ``surchauff`` K. Le débit massique est celui de ``evap_params['F']``
   (kg/s). Il est **imposé** : à débit égal, deux fluides ne donnent donc pas
   la même puissance frigorifique.
2. **Compresseur** : compression jusqu'à la pression de saturation de
   ``Tcond_degC``, avec le rendement isentropique ``eta_is``. Si le refoulement
   dépasse ``Tdischarge_target``, le compresseur est refroidi jusqu'à cette
   valeur : la chaleur retirée sort du cycle (``Q_losses``) et n'arrive pas au
   condenseur.
3. **Désurchauffeur** : il ramène la vapeur haute pression à saturation
   (``Qdesurch``, chaleur récupérable à haute température).
4. **Condenseur** : condensation puis sous-refroidissement de ``subcooling`` K
   (``Q_cond``).
5. **Détendeur** : détente isenthalpique jusqu'à la pression d'évaporation.
6. **Rebouclage** : la sortie du détendeur redevient l'entrée de
   l'évaporateur, qui est recalculé avec ce titre vapeur réel.

Indicateurs produits dans ``ch.df`` :

.. math::

   EER = \frac{Q_{evap}}{Q_{comp}} \qquad
   COP = \frac{Q_{cond} + Q_{desurch}}{Q_{comp}} \qquad
   COP_{Carnot} = \frac{T_{cond}}{T_{cond} - T_{evap}}

Le rendement de Carnot affiché (``Eta_Carnot (%)``) est ``COP / COP_Carnot``,
c'est-à-dire en mode chauffage. Sans refroidissement du compresseur
(``Q_losses`` = 0), le bilan ``Q_condTot = Q_evap + Q_comp`` est exact. Dès que
``Q_losses`` > 0, ``Q_condTot = Q_evap + Q_comp - Q_losses`` : l'EER est
inchangé mais le COP baisse.

**Limite : cycle sous-critique uniquement.** Si la température de condensation
dépasse le point critique du fluide (31,0 °C pour le R744/CO\ :sub:`2`), CoolProp
refuse le calcul (``ValueError``). Un cycle transcritique, dont la haute pression
est un degré de liberté et où un refroidisseur de gaz remplace le condenseur,
n'est pas modélisé.

**Ordres de grandeur** (R134a et R717, eau glacée +5 °C, condensation
+40 °C, ``eta_is`` = 0,75 ; calcul réel du module) :

.. list-table::
   :header-rows: 1

   * - Variation
     - Effet sur l'EER
   * - +1 K à l'évaporation
     - +3,7 à +3,8 %
   * - −1 K à la condensation
     - +3,4 à +3,6 %
   * - +1 K de sous-refroidissement
     - +0,5 à +1,0 %
   * - Évaporation 5 → 0 °C
     - −16 % (−18 % si la condensation est à 35 °C)
   * - Condensation 35 → 45 °C (évaporation à 5 °C)
     - −30 %

Le rapport ``Q_condTot / Q_evap`` du cycle vaut 1,13 à 1,24 sur ces cas : c'est
``1 + 1/EER`` tant que ``Q_losses`` = 0.

Méthodes
--------

* ``ch.calculate_cycle()`` — Calcule le cycle complet
* ``ch.df`` — DataFrame de synthèse (EER, COP, puissances, pressions)
* ``ch.print_results()`` — Affiche le df de chaque composant
* ``ch.plot()`` — Diagramme T-S du cycle
* ``ch.summary()`` — Synthèse technique du cycle
* ``Chiller.parametric_study(...)`` — Étude paramétrique COP, EER, lift et puissance compresseur

.. admonition:: Validation : Moran et al. 2003, Example 8.5 p. 211-213, relu
   :class: validation

   **Source** : Moran et al., *Introduction to Thermal Systems Engineering*, 2003.
   **Montage** : cycle idéal R-134a, 0 °C / 26 °C, 0,08 kg/s, compression isentropique.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - COP
        - 9,24
        - 9,236
        - −0,04 %
      * - Puissance frigorifique
        - 12,92 kW
        - 13,01 kW
        - +0,7 %
      * - Puissance compresseur
        - 1,398 kW
        - 1,409 kW
        - +0,8 %

   **Conclusion.** Cycle validé ; écart des puissances dû aux tables de propriétés
   (détail : :ref:`validation_chiller`).

   **Second cas** : Meunier, Rivet et al., *Froid industriel*, 2010, tableau 3.19
   p. 114-115, cinq fluides (R-134a, R-22, R-600a, R-717, R-718) à 2 / 40 °C :
   COP à 0,015 près, refoulement à 0,7 K près (détail :
   :ref:`validation_chiller_meunier`).
