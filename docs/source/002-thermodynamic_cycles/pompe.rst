.. _pompe:

Pompe — Pump
============

.. figure:: ../images/schema_pump.svg
   :alt: Schéma de la pompe
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

Le module ``ThermodynamicCycles.Pump`` modélise une **pompe** de circulation de
liquide. Selon les paramètres fournis, il fonctionne dans **deux modes** distincts
(chemin additif, sans redondance) :

- un mode **débit imposé / thermodynamique** (compression liquide isentropique
  avec rendement), adapté aux cycles de puissance (Rankine, ORC) et aux essais à
  débit constant ;
- un mode **courbe caractéristique**, où le point de fonctionnement est déterminé
  par régression polynomiale (scikit-learn) sur la courbe HMT / rendement de la
  pompe et son intersection avec la caractéristique du réseau.

Dans les deux cas le **bilan d'énergie se ferme** : le fluide reçoit toute la
puissance à l'arbre, pertes comprises, et sort un peu plus chaud
(:ref:`pompe_refoulement`).

La classe s'instancie via ``ThermodynamicCycles.Pump.Pump.Object()``.

Connecteurs
-----------

.. list-table::
   :header-rows: 1
   :widths: 18 20 62

   * - Port
     - Type
     - Rôle
   * - ``Inlet``
     - ``FluidPort``
     - aspiration (fluide, pression :math:`P`, enthalpie :math:`h`, débit
       :math:`F` en kg/s)
   * - ``Outlet``
     - ``FluidPort``
     - refoulement ; porte un **callback** ``on_pressure_change`` déclenché quand
       le réseau aval impose ``Outlet.P``

Mode 1 — Débit imposé / thermodynamique (isentropique + rendement)
------------------------------------------------------------------

Ce mode est **actif dès que** ``IsenEff`` est défini (cycle de puissance) **ou**
que ``F_impose`` (kg/s) est fourni (essai à débit constant). Il **court-circuite**
la courbe caractéristique : le débit est imposé, et la température de refoulement
est un **résultat** de la compression liquide isentropique.

Le rendement isentropique retenu est :math:`\eta = \text{IsenEff}` (ou ``0.7`` par
défaut si seul ``F_impose`` est fourni). Avec :math:`HP` la pression de
refoulement (``Pdischarge`` ou, à défaut, ``Inlet.P``) :

.. math::

   s_1 &= s(P_{in},\, h_{in}) \\
   h_{o,is} &= h(HP,\, s_1) \\
   h_{o} &= h_{in} + \frac{h_{o,is} - h_{in}}{\eta} \\
   T_{o} &= T(HP,\, h_{o}) \\
   \dot W_{pump} &= F \,\bigl(h_{o} - h_{in}\bigr)

Le refoulement est écrit sur ``Outlet`` (``Outlet.h = Ho``, ``Outlet.P = HP``,
``Outlet.F = Inlet.F``), le callback étant neutralisé pendant l'écriture de la
pression. En prime, une **courbe de pompe idéale** passant par le point de
fonctionnement :math:`(Q^\*, HMT^\*)` est proposée (centrifuge parabolique
:math:`HMT(Q) = H_0 - k\,Q^2` avec :math:`H_0 = 1{,}25\,HMT^\*`, rendement maximal
au BEP), puis ajustée par régression : le **même modèle** sert ainsi au
dimensionnement et à la simulation.

Mode 2 — Courbe caractéristique (régression polynomiale)
--------------------------------------------------------

En l'absence de ``IsenEff`` et de ``F_impose``, la pompe utilise sa **courbe
caractéristique**. Les points de construction sont fournis via ``X_F`` (débit
volumique, m³/h), ``Y_hmt`` (hauteur manométrique, m) et ``Y_eta`` (rendement).
Valeurs par défaut si non renseignés :

.. code-block:: python

   X_F   = [7, 50, 100, 150]     # m³/h
   Y_hmt = [12, 60, 80, 68]      # m
   Y_eta = [0.5, 0.7, 0.5, 0.4]  # -

Une régression polynomiale ``LinearRegression`` sur ``PolynomialFeatures`` de
**degré** :math:`n = \text{len}(X\_F) - 1` (interpolation exacte des points)
ajuste séparément HMT(Q) et η(Q). La qualité d'ajustement HMT est reportée
(``rmse_hmt``, ``r2_hmt``).

Selon les données fournies, le point de fonctionnement est déterminé ainsi :

- **``Pdischarge`` donnée** → ``calculate_flow_rate()`` : la HMT cible est déduite
  du réseau (:math:`HMT = \Delta P / (\rho g)`), puis le débit correspondant est
  trouvé sur la courbe HMT(Q) par minimisation ``L-BFGS-B`` de
  :math:`|HMT_{pred}(Q) - HMT|` ;
- **``F_m3h`` donné, sans ``Pdischarge``** → ``calculate_hmt()`` : la HMT est
  prédite par la corrélation au débit donné, puis :math:`\Delta P = \rho g\,HMT`.

Le rendement au point de fonctionnement provient de ``calculate_eta()``
(prédiction η(Q)). La puissance absorbée vaut :

.. math::

   \Delta P = \rho\, g\, HMT
   \qquad
   Q_{pump} = \frac{\dot V \,\Delta P}{\eta}

avec :math:`\dot V` = ``F_m3s`` (débit volumique, m³/s) et :math:`\rho` la masse
volumique du fluide à l'aspiration (``ThermoPropsSI("D", ...)``), :math:`g = 9{,}81`
m/s².

Équations clés
--------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Grandeur
     - Relation
   * - HMT ↔ pression
     - :math:`\Delta P = \rho\, g\, HMT` ; réciproquement :math:`HMT = \Delta P/(\rho g)`
   * - Rendement (mode courbe)
     - :math:`\eta = \eta_{model}(Q)` (corrélation polynomiale)
   * - Puissance (mode courbe)
     - :math:`Q_{pump} = \dot V \,\Delta P / \eta`
   * - Compression isentropique (mode thermo)
     - :math:`h_o = h_{in} + (h_{o,is}-h_{in})/\eta`
   * - Puissance (mode thermo)
     - :math:`\dot W_{pump} = F\,(h_o - h_{in})`

Comportement réseau (couplage courbe ∩ réseau)
----------------------------------------------

Le ``Outlet`` porte un callback ``on_pressure_change`` : lorsque le **réseau aval
impose** une nouvelle pression ``Outlet.P``, la pompe **recalcule automatiquement
son point de fonctionnement** via ``calculate_from_network_pressure()`` :

1. :math:`\Delta P_{réseau} = Outlet.P - Inlet.P` puis
   :math:`HMT = \Delta P_{réseau}/(\rho g)` ;
2. le **débit** correspondant est cherché sur la courbe HMT(Q) par minimisation
   ``L-BFGS-B`` — c'est l'**intersection courbe pompe ∩ courbe réseau** ;
3. la **masse** est propagée : ``Inlet.F = F_m3s·ρ``, ``Outlet.F = Inlet.F`` (et
   le callback amont ``Inlet.callback`` est appelé si présent) ;
4. le rendement est réévalué par ``calculate_eta()``, puis la puissance,
   l'enthalpie de refoulement et le tableau ``df``.

Des garde-fous (attributs ``_calculating`` / ``_calculating_inverse``) évitent les
boucles infinies pendant les phases de calcul.

.. _pompe_refoulement:

Température de refoulement et rendement hors courbe
---------------------------------------------------

En mode courbe, le fluide reçoit la puissance à l'arbre :

.. math::

   h_2 = h_1 + \frac{\Delta P}{\rho_1\,\eta}
   \qquad
   \dot m\,(h_2 - h_1) = W_{pump}

.. code-block:: python

    from ThermodynamicCycles.Pump import Pump
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    def pompe(debit_kg_s, X_F, Y_eta, etat="energy_balance"):
        p = Pump.Object()
        p.Inlet.fluid, p.Inlet.F = "water", debit_kg_s
        p.Inlet.h = ThermoPropsSI("H", "P", 3e5, "T", 60 + 273.15, "water")
        p.Inlet.P = 3e5
        p.X_F, p.Y_hmt, p.Y_eta = X_F, [480, 450, 380], Y_eta
        p.outlet_state = etat
        p.calculate()
        return p

    for etat in ("energy_balance", "isothermal"):
        p = pompe(5, [0, 40, 80], [0.1, 0.7, 0.6], etat)
        recu = p.Inlet.F * (p.Outlet.h - p.Inlet.h) / 1000
        print(f"{etat:15s} arbre {p.W_pump/1000:5.1f} kW, reçu par l'eau {recu:5.1f} kW, sortie {p.To-273.15:.2f} °C")

    p = pompe(10, [0, 10, 20], [0.4, 0.7, 0.3])
    print("rendement :", p.eta, "; lu sur la courbe :", round(p.eta_curve, 2))

.. code-block:: text

   energy_balance  arbre  50.1 kW, reçu par l'eau  50.1 kW, sortie 61.49 °C
   isothermal      arbre  50.1 kW, reçu par l'eau  19.1 kW, sortie 60.00 °C
   rendement : nan ; lu sur la courbe : -1.91

* **``outlet_state = "isothermal"``** redonne le calcul d'avant la version 202612241500 : l'eau sortait à la
  température d'aspiration et les pertes disparaissaient du bilan. L'écart est inférieur à 0,1 K sous 5 bar ; il
  compte sur une pompe alimentaire de chaudière.
* **Rendement impossible.** Hors des points de la courbe, le polynôme peut donner un rendement négatif ou supérieur
  à 1. ``eta`` et ``W_pump`` valent alors ``nan``, et ``eta_warning`` dit pourquoi. Ajoutez des points de courbe
  jusqu'au débit calculé.

Paramètres configurables
------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 16 62

   * - Paramètre
     - Défaut
     - Description
   * - ``IsenEff``
     - ``None``
     - rendement isentropique ; **active le mode thermodynamique** (``1`` = pompe idéale)
   * - ``F_impose``
     - ``None``
     - débit massique imposé (kg/s) ; **active le mode débit imposé**
   * - ``Pdischarge_bar``
     - ``None``
     - pression de refoulement (bar) ; convertie en ``Pdischarge`` (Pa)
   * - ``Pdischarge``
     - ``None``
     - pression de refoulement (Pa)
   * - ``eta``
     - ``None``
     - rendement (renseigné/prédit selon le mode)
   * - ``X_F``
     - ``[7,50,100,150]``
     - points de débit volumique de la courbe (m³/h)
   * - ``Y_hmt``
     - ``[12,60,80,68]``
     - points de hauteur manométrique (m)
   * - ``Y_eta``
     - ``[0.5,0.7,0.5,0.4]``
     - points de rendement (-)
   * - ``outlet_state``
     - ``"energy_balance"``
     - mode courbe : ``"energy_balance"`` (pertes rendues au fluide) ou ``"isothermal"`` (ancien calcul)
   * - ``Timestamp``
     - ``None``
     - horodatage propagé dans le DataFrame résultat

Sorties principales
-------------------

- ``df`` : DataFrame de synthèse. En **mode courbe** : ``pump_F_kgs``,
  ``pump_F_m3h``, ``hmt(m)``, ``delta_p (Pa)``, ``Qpump(KW)``, ``self.eta``,
  ``T_refoulement_degC``. En
  **mode thermodynamique** : ``P_aspiration_bar``, ``P_refoulement_bar``,
  ``T_refoulement_degC``, ``eta_is``, ``W_pump_kW``.
- ``F_m3h`` / ``F_m3s`` : débit volumique au point de fonctionnement.
- ``hmt`` / ``delta_p`` : hauteur manométrique (m) et différence de pression (Pa).
- ``eta``, ``Q_pump`` (mode courbe) ; ``W_pump``, ``To``, ``Ho``, ``Ho_is``
  (mode thermodynamique).
- ``rmse_hmt`` / ``r2_hmt`` : indicateurs d'ajustement de la corrélation HMT.

Exemple (Source → Pompe, courbe caractéristique)
------------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Pump import Pump
    from ThermodynamicCycles.Connect import Fluid_connect

    # Source d'eau : 20 °C, 1 bar, 5 kg/s
    source = Source.Object()
    source.fluid = "water"
    source.Ti_degC = 20
    source.Pi_bar = 1.0
    source.F = 5.0
    source.calculate()

    # Pompe alimentée par la source
    pump = Pump.Object()
    Fluid_connect(pump.Inlet, source.Outlet)   # copie fluide, P, h, F

    # Point de fonctionnement fixé par la pression de refoulement (mode courbe)
    pump.Pdischarge_bar = 4.0
    pump.calculate()

    print(pump.df)               # F_m3h, hmt, delta_p, Qpump, eta
    pump.plot_pump_curve()       # courbe HMT/ΔP + rendement, point de fonctionnement

Sortie réelle :

.. code-block:: text

   [SOURCE-CALLBACK] flow update: 5.000 -> 5.731 kg/s
      New volumetric flow: 20.67 m3/h
                                       Pump
   Timestamp     2026-09-28 11:57:48.262405
   pump_fluid                         water
   pump_F_kgs                      5.731113
   pump_F_m3h                     20.669077
   hmt(m)                         30.635984
   delta_p (Pa)                    300000.0
   Qpump(KW)                       2.751426
   self.eta                        0.626011
   T_refoulement_degC             20.047287

Les deux premières lignes sont imprimées par la bibliothèque elle-même : la
pompe a recalé le débit de la source (5 → 5,731 kg/s) sur le point de
fonctionnement de sa courbe à ΔP = 3 bar. C'est ce débit recalé qu'on lit ensuite
dans ``pump_F_kgs``.

Pour un **cycle de puissance** (mode thermodynamique), fixer plutôt
``pump.IsenEff = 0.75`` (et éventuellement ``pump.F_impose`` pour un débit
imposé) avant ``pump.calculate()`` : la température de refoulement ``To`` et la
puissance ``W_pump`` deviennent les résultats de la compression liquide
isentropique.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 22 54

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``Pdischarge_bar``
     - pression de refoulement voulue (bar absolus)
     - Mode courbe : fixe la HMT demandée, la pompe en déduit le débit. Mode
       thermodynamique : pression d'arrivée de la compression.
   * - ``X_F`` / ``Y_hmt`` / ``Y_eta``
     - 3 à 5 points lus sur la courbe du constructeur, **même nombre** dans
       les trois listes
     - Remplacent la courbe par défaut. Le polynôme passe exactement par les
       points (degré = nombre de points − 1).
   * - ``IsenEff``
     - 0,5 à 0,85 (1 = pompe idéale)
     - Bascule en mode thermodynamique : débit imposé par l'amont,
       température de refoulement et ``W_pump`` deviennent des résultats.
   * - ``F_impose``
     - débit massique (kg/s)
     - Mode débit imposé, avec un rendement de 0,7 si ``IsenEff`` est vide.
   * - Fluide et état d'aspiration (``Source``)
     - ``fluid``, ``Ti_degC``, ``Pi_bar``
     - Fixent la masse volumique, donc la conversion HMT ↔ pression.

Variante exécutée : une courbe de constructeur
----------------------------------------------

La courbe par défaut (``X_F = [7, 50, 100, 150]``) n'est pas celle d'une pompe
centrifuge : sa hauteur **croît** avec le débit jusqu'à 100 m³/h. On la remplace
par quatre points d'une petite pompe de chauffage : 35 m à débit nul, 17 m à
30 m³/h.

.. code-block:: python

    # variante : pression de refoulement et courbe constructeur
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Pump import Pump
    from ThermodynamicCycles.Connect import Fluid_connect

    def point(Pdischarge_bar, X_F=None, Y_hmt=None, Y_eta=None):
        source = Source.Object()
        source.fluid = "water"
        source.Ti_degC = 20
        source.Pi_bar = 1.0
        source.F = 5.0                   # débit de départ, recalé par la pompe
        source.calculate()
        pump = Pump.Object()
        if X_F is not None:              # courbe constructeur (3 à 5 points)
            pump.X_F, pump.Y_hmt, pump.Y_eta = X_F, Y_hmt, Y_eta
        Fluid_connect(pump.Inlet, source.Outlet)
        pump.Pdischarge_bar = Pdischarge_bar
        pump.calculate()
        return pump

    print("petite pompe : 0-30 m3/h, 35 m à débit nul")
    for p in [2, 2.5, 3, 3.5, 4]:
        pp = point(p, X_F=[0, 10, 20, 30], Y_hmt=[35, 33, 27, 17],
                   Y_eta=[0.0, 0.55, 0.68, 0.60])
        hors = "  hors courbe" if pp.extrapolated else ""
        print(f"  {p:>3} bar : {pp.F_m3h:5.2f} m3/h, HMT {pp.hmt:4.1f} m, "
              f"eta {pp.eta:.3f}, {pp.Q_pump / 1000:4.2f} kW{hors}")

Sortie réelle :

.. code-block:: text

   petite pompe : 0-30 m3/h, 35 m à débit nul
       2 bar : 35.21 m3/h, HMT 10.2 m, eta 0.545, 1.79 kW  hors courbe
     2.5 bar : 31.37 m3/h, HMT 15.3 m, eta 0.584, 2.24 kW  hors courbe
       3 bar : 27.00 m3/h, HMT 20.4 m, eta 0.634, 2.37 kW
     3.5 bar : 21.76 m3/h, HMT 25.5 m, eta 0.675, 2.24 kW
       4 bar : 14.77 m3/h, HMT 30.6 m, eta 0.652, 1.89 kW

Lecture : plus le réseau résiste (refoulement élevé), moins la pompe débite —
c'est l'intersection courbe pompe ∩ courbe réseau. Sous 2,5 bar, le point tombe
au-delà du dernier point fourni (30 m³/h) : ``pump.extrapolated`` passe à
``True`` et le polynôme est prolongé sans garantie. Les lignes imprimées par la
source (« [SOURCE-CALLBACK] flow update… ») sont omises ici.

Variante exécutée : pompe alimentaire d'un cycle à vapeur
---------------------------------------------------------

En mode thermodynamique, la courbe ne sert plus : le débit vient de l'amont et
le rendement isentropique fixe le travail.

.. code-block:: python

    # variante : pompe alimentaire d'un cycle de Rankine (mode thermodynamique)
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Pump import Pump
    from ThermodynamicCycles.Connect import Fluid_connect

    source = Source.Object()
    source.fluid = "water"
    source.Ti_degC = 40          # condensat sortant du condenseur
    source.Pi_bar = 0.1          # vide du condenseur (saturation 45,8 °C)
    source.F = 10.0              # kg/s
    source.calculate()

    for eta in [1.0, 0.75, 0.5]:
        pump = Pump.Object()
        Fluid_connect(pump.Inlet, source.Outlet)
        pump.IsenEff = eta       # active le mode thermodynamique
        pump.Pdischarge_bar = 80 # pression chaudière
        pump.calculate()
        print(f"eta {eta:.2f} : T refoulement {pump.To - 273.15:6.3f} °C, "
              f"W_pump {pump.W_pump / 1000:6.2f} kW")

Sortie réelle :

.. code-block:: text

   eta 1.00 : T refoulement 40.234 °C, W_pump  80.39 kW
   eta 0.75 : T refoulement 40.878 °C, W_pump 107.19 kW
   eta 0.50 : T refoulement 42.166 °C, W_pump 160.78 kW

Lecture : relever 10 kg/s d'eau de 0,1 à 80 bar coûte 80 kW au minimum ; le
travail perdu par le rendement échauffe l'eau (+1,9 K à η = 0,5), il n'est pas
perdu pour le cycle.

Cas limite refusé : courbe aux listes de longueurs différentes
--------------------------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Pump import Pump
    from ThermodynamicCycles.Connect import Fluid_connect

    source = Source.Object()
    source.fluid = "water"
    source.Ti_degC = 20
    source.Pi_bar = 1.0
    source.F = 5.0
    source.calculate()

    pump = Pump.Object()
    pump.X_F = [0, 10, 20]               # 3 débits...
    pump.Y_hmt = [35, 33, 27, 17]        # ... pour 4 hauteurs
    pump.Y_eta = [0.0, 0.55, 0.68, 0.60]
    Fluid_connect(pump.Inlet, source.Outlet)
    pump.Pdischarge_bar = 3
    try:
        pump.calculate()
    except ValueError as erreur:
        print("Refusé :", erreur)

Sortie réelle :

.. code-block:: text

   Refusé : Found input variables with inconsistent numbers of samples: [3, 4]

Le message vient de scikit-learn ; il signifie que ``X_F`` et ``Y_hmt`` (ou
``Y_eta``) n'ont pas le même nombre de points.

Pièges
------

Le plus coûteux : une pression de refoulement **hors de portée** de la pompe
n'est pas refusée.

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Pump import Pump
    from ThermodynamicCycles.Connect import Fluid_connect

    source = Source.Object()
    source.fluid = "water"
    source.Ti_degC = 20
    source.Pi_bar = 1.0
    source.F = 5.0
    source.calculate()

    pump = Pump.Object()
    pump.X_F = [0, 10, 20, 30]
    pump.Y_hmt = [35, 33, 27, 17]        # 35 m au maximum, à débit nul
    pump.Y_eta = [0.0, 0.55, 0.68, 0.60]
    Fluid_connect(pump.Inlet, source.Outlet)
    pump.Pdischarge_bar = 4.5            # 35,7 m demandés : hors de portée
    pump.calculate()                     # aucune exception
    print("point trouvé :", pump.operating_point_found)
    print("débit rendu  :", round(pump.F_m3h, 2), "m3/h")
    print(pump.operating_point_warning)

Sortie réelle :

.. code-block:: text

   point trouvé : False
   débit rendu  : 0.1 m3/h
   aucun debit de la courbe ne fournit la hauteur demandee (35.74 m) : sur [0.1 ; 45] m3/h la courbe va de -5.50 a 35.00 m. La pression de refoulement imposee est hors de portee de cette pompe.

* **Testez** ``pump.operating_point_found`` après chaque calcul à pression
  imposée : à ``False``, le débit rendu (ici la borne de 0,1 m³/h) n'est pas un
  point de fonctionnement. Le nœud ``PyqtSimulator`` le refuse, un script
  Python non.
* **La courbe par défaut monte avec le débit** (12 m à 7 m³/h, 80 m à
  100 m³/h) : à 2 bar elle rend 5,80 m³/h sur sa branche montante. Saisissez
  toujours la courbe de votre pompe.
* **La pompe réécrit le débit de la source** (5 → 5,731 kg/s dans l'exemple) :
  le débit saisi sur ``Source`` n'est qu'un point de départ en mode courbe.
* **Une pression de refoulement inférieure à l'aspiration** donne une HMT
  négative ; même traitement : ``operating_point_found`` à ``False``.
* **Puissances en W** sur l'objet (``Q_pump``, ``W_pump``) ; ``df`` les
  affiche en kW.

Voir aussi : :doc:`chiller` pour un cycle complet, et les pages du chapitre
hydraulique pour la courbe réseau (pertes de charge des tronçons).

.. _pompe_npsh:

NPSH : la pompe va-t-elle caviter ?
-----------------------------------

Contrôlez le NPSH dès que l'eau est chaude, que la bâche est basse ou que la ligne d'aspiration est longue.
``compute_npsh()`` calcule le NPSH **disponible** de l'installation et le compare au NPSH **requis** du catalogue.

Exemple : pompe KSB Etanorm 150-125-315, roue de 334 mm, 300 m³/h, sous une bâche à l'air libre dont l'eau est 1 m plus
haut.

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Pump import Pump

    def pompe(T_degC, debit_m3h, hauteur_bache, pertes, P_bache=101325.0):
        p = Pump.Object()
        p.Inlet.fluid, p.Inlet.P = "water", P_bache                          # Pa absolus, à la surface de l'eau
        p.Inlet.h = PropsSI("H", "P", P_bache, "T", T_degC + 273.15, "water")
        p.Inlet.F = debit_m3h / 3600 * PropsSI("D", "P", P_bache, "T", T_degC + 273.15, "water")
        p.X_F, p.Y_hmt, p.Y_eta = [100, 200, 300, 350], [39.66, 37.65, 33.20, 30.16], [0.604, 0.810, 0.845, 0.824]
        p.X_npsh, p.Y_npsh = [100, 200, 300, 350], [1.08, 1.64, 2.56, 3.15]  # NPSH requis du catalogue (m³/h, m)
        p.z_suction, p.dh_suction = hauteur_bache, pertes                    # m
        p.calculate()
        p.compute_npsh()                                                     # à appeler après calculate()
        return p

    for T in (20, 60, 80, 90, 95):
        p = pompe(T, 300, hauteur_bache=1.0, pertes=0.5)
        print(f"eau à {T} °C : disponible {p.npsh_available:5.2f} m   requis {p.npsh_required_used:.2f} m   "
              f"rapport {p.npsh_available / p.npsh_required_used:.2f}   {p.cavitation_state}")

Sortie réelle :

.. code-block:: text

    eau à 20 °C : disponible 10.61 m   requis 2.56 m   rapport 4.15   ok
    eau à 60 °C : disponible  8.94 m   requis 2.56 m   rapport 3.49   ok
    eau à 80 °C : disponible  6.16 m   requis 2.56 m   rapport 2.41   ok
    eau à 90 °C : disponible  3.79 m   requis 2.56 m   rapport 1.48   ok
    eau à 95 °C : disponible  2.27 m   requis 2.56 m   rapport 0.89   cavitation

Même pompe, même débit : saine à 80 °C, elle cavite à 95 °C. L'eau est alors trop près de son ébullition.

.. list-table::
   :header-rows: 1
   :widths: 28 16 56

   * - Réglage
     - Défaut
     - Rôle
   * - ``npsh_required``
     - ``None``
     - NPSH requis à votre débit (m), lu au catalogue
   * - ``X_npsh`` / ``Y_npsh``
     - ``None``
     - ou la courbe du catalogue (m³/h, m), lue au débit calculé. Donnez l'un ou l'autre, pas les deux
   * - ``z_suction``
     - ``0.0``
     - hauteur de l'eau au-dessus de la pompe (m) ; négative si la pompe est plus haute que l'eau
   * - ``dh_suction``
     - ``0.0``
     - pertes de charge de la ligne d'aspiration (m)
   * - ``p_inlet_npsh``
     - ``None``
     - pression absolue à la surface de l'eau (Pa) ; ``None`` reprend ``Inlet.P``

Sorties : ``npsh_available``, ``npsh_required_used`` et ``npsh_margin`` (m), ``cavitation_state`` (``'ok'``,
``'marge_faible'`` sous 0,5 m, ``'cavitation'``) et ``npsh_warning``.

Quel remède choisir
~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    # variante : eau à 95 °C, trois remèdes
    for remede, reglages in (("situation de départ", (300, 1.0, 0.5)),
                             ("bâche 3 m plus haut", (300, 4.0, 0.5)),
                             ("débit réduit à 200 m³/h", (200, 1.0, 0.5 * (200 / 300) ** 2)),
                             ("bâche à 1,2 bar absolu", (300, 1.0, 0.5, 1.2e5))):
        p = pompe(95, *reglages)
        print(f"{remede:24} : marge {p.npsh_margin:5.2f} m   rapport {p.npsh_available / p.npsh_required_used:.2f}   {p.cavitation_state}")

Sortie réelle :

.. code-block:: text

    situation de départ      : marge -0.29 m   rapport 0.89   cavitation
    bâche 3 m plus haut      : marge  2.71 m   rapport 2.06   ok
    débit réduit à 200 m³/h  : marge  0.91 m   rapport 1.55   ok
    bâche à 1,2 bar absolu   : marge  1.69 m   rapport 1.66   ok

Les trois remèdes suppriment la cavitation. Remonter la bâche donne la plus grande marge. Réduire le débit agit deux fois :
le NPSH requis baisse, les pertes aussi.

Pièges du NPSH
~~~~~~~~~~~~~~

.. code-block:: python

    p = pompe(20, 300, hauteur_bache=1.0, pertes=0.5)
    print(f"eau à 20 °C : disponible {p.npsh_available:.2f} m, marge {p.npsh_margin:.2f} m")

    # la même pompe, eau passée à 95 °C sans rappeler calculate()
    p.Inlet.h = PropsSI("H", "P", p.Inlet.P, "T", 95 + 273.15, "water")
    p.compute_npsh()
    print(f"eau à 95 °C, compute_npsh() seul : disponible {p.npsh_available:.2f} m, marge {p.npsh_margin}")

    p.Inlet.F = 300 / 3600 * PropsSI("D", "P", p.Inlet.P, "T", 95 + 273.15, "water")
    p.calculate()                            # second calcul de la même pompe
    p.compute_npsh()
    print(f"eau à 95 °C, calculate() rappelé : disponible {p.npsh_available:.2f} m, marge {p.npsh_margin:.2f} m, {p.cavitation_state}")

    p = pompe(20, 360, hauteur_bache=1.0, pertes=0.5)                        # au-delà des 350 m³/h du catalogue
    print("hors catalogue :", p.npsh_margin, p.cavitation_state)

Sortie réelle :

.. code-block:: text

    eau à 20 °C : disponible 10.61 m, marge 8.05 m
    eau à 95 °C, compute_npsh() seul : disponible 2.27 m, marge None
    eau à 95 °C, calculate() rappelé : disponible 2.27 m, marge -0.29 m, cavitation
    hors catalogue : None None

* **Rappelez** ``calculate()`` **puis** ``compute_npsh()`` **quand l'aspiration change.** Une même pompe peut être recalculée.
  ``compute_npsh()`` seul relit la température, mais pas le débit : avec un NPSH requis donné par une courbe, la marge vaut alors
  ``None``. Jusqu'à la version 202612230300, le second ``calculate()`` échouait en mode courbe et ``compute_npsh()`` gardait
  l'ancienne température.
* **``'ok'`` ne suffit pas.** Le seuil de 0,5 m ne vient d'aucune norme. Crane vise un rapport disponible / requis de 1,3 dans
  l'exemple ci-dessous.
* **Une marge nulle, c'est déjà la cavitation.** Le NPSH du catalogue est mesuré quand la hauteur a déjà chuté de 3 %.
* **Ne comptez pas l'aspiration deux fois.** Si ``Inlet.P`` est la pression à la bride de la pompe, laissez ``z_suction`` et
  ``dh_suction`` à 0.
* **Hors de la courbe du catalogue**, la marge vaut ``None``. Testez-la avant de conclure.
* **Eau glycolée** (``INCOMP::MEG-30%``) : calcul refusé à 20 °C, car CoolProp n'a pas sa pression de vapeur.

Contrôle : Crane, exemples 7-32 et 7-33
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Pump import pump_hydraulics

    # Crane TP-410, exemple 7-32 : eau à 60 °F, réservoir à 5 psi relatifs, 25 ft sous la pompe, 6 ft de pertes
    PIED, PSI = 0.3048, 6894.757                                               # ft -> m, psi -> Pa
    T, P = (60 - 32) / 1.8 + 273.15, 19.7 * PSI
    c = Pump.Object()
    c.Inlet.fluid, c.Inlet.P, c.Inlet.h = "water", P, PropsSI("H", "P", P, "T", T, "water")
    c.Ti_degC = T - 273.15
    c.z_suction, c.dh_suction, c.npsh_required = -25 * PIED, 6 * PIED, 1.3 * 20 * PIED
    c.compute_npsh()
    print(f"NPSH disponible : {c.npsh_available / PIED:.1f} ft (publié 13,9)")
    print(f"manque          : {-c.npsh_margin / PIED:.1f} ft (publié 12,1)   {c.cavitation_state}")

    # Crane TP-410, exemple 7-33 : même pompe de 3 500 à 1 700 tr/min
    v = pump_hydraulics.transpose_speed(3500, 1700, flows=[400], heads=[126], powers=[17.5])
    print(f"à 1 700 tr/min  : {v['flows'][0]:.1f} gpm (publié 194,3)   {v['heads'][0]:.1f} ft (publié 29,7)   "
          f"{v['powers'][0]:.2f} hp (publié 2,01)")

Sortie réelle :

.. code-block:: text

    NPSH disponible : 13.9 ft (publié 13,9)
    manque          : 12.1 ft (publié 12,1)   cavitation
    à 1 700 tr/min  : 194.3 gpm (publié 194,3)   29.7 ft (publié 29,7)   2.01 hp (publié 2,01)

.. admonition:: Validation : Crane TP-410, exemples 7-32 et 7-33
   :class: validation

   **Source** : Crane, *Flow of Fluids Through Valves, Fittings and Pipe*, Technical Paper 410, éd. 2009, p. 7-22.
   **Montage** : code ci-dessus ; pression de vapeur et masse volumique viennent de CoolProp.

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - NPSH disponible (ft)
        - 13,9
        - 13,9
        - 0
      * - Hauteur manquante, rapport 1,3 compris (ft)
        - 12,1
        - 12,1
        - 0
      * - Débit à 1 700 tr/min (gpm)
        - 194,3
        - 194,3
        - 0
      * - Hauteur à 1 700 tr/min (ft)
        - 29,7
        - 29,7
        - 0
      * - Puissance à 1 700 tr/min (hp)
        - 2,01
        - 2,01
        - 0

   **Ce que disent les chiffres.** Le modèle conclut comme Crane : la pompe cavite.

   **Conclusion.** Le NPSH disponible et les lois de vitesse sont validés. Le NPSH requis n'est jamais calculé : il vient du
   constructeur.

Signaux publiés par la pompe
----------------------------

Dans l'IHM, l'afficheur multi-signaux et les liaisons de signal lisent les
**attributs du modèle** sous la forme ``Nœud.attribut``. La liste exacte de ce
qu'une pompe publie se lit avec ``list_model_signals`` (tous les attributs
numériques du modèle, paramètres et résultats) :

.. code-block:: python

    # à la suite : ce qu'une pompe publie comme signaux (afficheur multi-signaux de l'IHM)
    from ThermodynamicCycles.Signals.Signals import list_model_signals

    pp = point(3, X_F=[0, 10, 20, 30], Y_hmt=[35, 33, 27, 17],
               Y_eta=[0.0, 0.55, 0.68, 0.60])
    signaux = list_model_signals(pp)
    print(len(signaux), "attributs publiables")
    for nom in ["F_m3h", "hmt", "delta_p", "eta", "Q_pump", "Pdischarge_bar"]:
        print(f"  {nom:15s} = {signaux[nom]:.4g}")

Sortie réelle :

.. code-block:: text

   36 attributs publiables
     F_m3h           = 27
     hmt             = 20.42
     delta_p         = 2e+05
     eta             = 0.6336
     Q_pump          = 2367
     Pdischarge_bar  = 3

Les unités sont celles du modèle : ``F_m3h`` en m³/h, ``hmt`` en m,
``delta_p`` en Pa, ``Q_pump`` en **W** (pas en kW). Pour un afficheur en kW,
appliquez un facteur 0,001 dans la ligne de l'afficheur. La scène
« Pompes en parallèle avec clapets » (:doc:`../interface/scenes`) affiche ces
grandeurs pour chaque pompe.

Méthodes
--------

* ``calculate()`` — Calcule le point de fonctionnement (aiguille automatiquement vers le bon mode)
* ``calculate_hmt()`` — HMT prédite par la corrélation au débit ``F_m3h``
* ``calculate_flow_rate()`` — Débit sur la courbe pour un ``Pdischarge`` imposé
* ``calculate_eta()`` — Rendement prédit par la corrélation au débit ``F_m3h``
* ``calculate_from_network_pressure()`` — Recalcul du point sur pression réseau imposée (callback)
* ``compute_npsh()`` — NPSH disponible, marge et risque de cavitation (:ref:`pompe_npsh`)
* ``transpose_speed(omega_new, omega_ref)`` — Courbe transposée à une autre vitesse (tr/min), refusée si la pompe cavite

.. _pompe_scenes:

Les deux scènes livrées : parallèle avec clapets, série
-------------------------------------------------------

Deux montages qui se rencontrent partout en chaufferie et en réseau, et dont le
comportement diffère du tout au tout. Les deux sont livrés dans le menu
**Fichier > Exemples > 3 - Hydraulique > Pompes**.

Deux pompes en parallèle, avec clapets
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Le montage** (17 nœuds) : une bâche, une aspiration DN80, un té qui sépare vers
**P1** et **P2** — deux pompes **identiques** —, un clapet anti-retour sur chacune,
un té de refoulement, puis le réseau (DN80, 60 m, deux coudes, une vanne TA à
3 tours) et le retour.

Les deux pompes partagent **la même courbe** : (5 ; 20 ; 35) m³/h → (32 ; 28 ; 20) m,
rendements (0,45 ; 0,72 ; 0,62), η_is 0,7, refoulement visé 5 bar.

**Paramètres et valeurs de la scène livrée** (relevé du 10/12/2026, exécution
hors IHM) :

.. code-block:: text

   État : converged, résidu max 1.2e-15 < tolérance 1e-08 (23 évaluations)

   Bâche (10)                p_eff = 2.000 bar
   Aspiration DN80 (530)     v = 1.3558 m/s  re = 108105  dp = 1177.90 Pa
   Pompe P1 (260)            pref = 4.9760 bar  P arbre = 1.637 kW
                             hmt  = 30.52 m     eta = 0.630  flowop = 12.428 m³/h
   Pompe P2 (260)            pref = 4.9743 bar  P arbre = 1.614 kW
                             hmt  = 30.60 m     eta = 0.624  flowop = 12.106 m³/h
   Clapet P1 (934)           dp = 1080.36 Pa   pout = 4.9652 bar
   Clapet P2 (934)           dp = 1025.24 Pa   pout = 4.9641 bar
   Réseau DN80 - 60 m (530)  v = 1.3558 m/s  re = 108105  dp = 14134.84 Pa
   Coude (540) ×2            dp = 240.58 Pa chacun
   Vanne TA (520)            dp = 267287.30 Pa  kv = 15.000  q = 24.534 m³/h
   Retour DN80 - 60 m (530)  v = 1.3558 m/s  re = 108105  dp = 14134.84 Pa
   Capteur Q P1              display = 12.4 m³/h
   Capteur Q P2              display = 12.1 m³/h
   Capteur Q total           display = 24.5 m³/h

**Ce que ça apprend.** Les deux pompes ne donnent pas le même débit — **12,4** et
**12,1 m³/h** — alors qu'elles sont identiques. L'écart de **2,7 %** vient des tés :
P1 est sur le passage droit du collecteur d'aspiration, P2 sur la dérivation, qui
perd davantage.

**La seconde pompe apporte peu ici.** Une pompe seule sur ce réseau donnerait environ
23,0 m³/h : c'est l'intersection de sa courbe avec la résistance du réseau, qui varie
comme le carré du débit. Les deux ensemble en donnent 24,5, soit **+7 %**. La vanne
d'équilibrage prend 267 des 299 kPa de la pompe : c'est elle qui limite le débit.

**Les clapets** ne coûtent que **1,08** et **1,02 kPa** : ils sont là pour empêcher
le reflux quand une pompe s'arrête, pas pour réguler.

Deux pompes en série
~~~~~~~~~~~~~~~~~~~~

**Le montage** (13 nœuds) : bâche, aspiration DN65, **P1 (gavage)**, liaison courte,
**P2 (surpression)**, réseau DN50 de 150 m, deux coudes, vanne TA à 2 tours, retour.

Mêmes courbes que ci-dessus, refoulement visé 5 bar pour chacune.

**Paramètres et valeurs de la scène livrée** :

.. code-block:: text

   État : converged, résidu max 1.4e-15 < tolérance 1e-08 (14 évaluations)

   Bâche (10)                p_eff = 2.000 bar
   Aspiration (530)          v = 1.3873 m/s  re = 89876  dp = 1590.79 Pa
   Pompe 1 gavage (260)      pref = 4.8491 bar  P arbre = 1.909 kW
                             hmt  = 29.27 m     eta = 0.691  flowop = 16.572 m³/h
   Liaison (530)             v = 1.3873 m/s  re = 89876  dp = 954.47 Pa
   Pompe 2 surpression (260) pref = 7.7047 bar  P arbre = 1.909 kW
                             hmt  = 29.27 m     eta = 0.691  flowop = 16.572 m³/h
   Réseau DN50 - 150 m (530) v = 2.3445 m/s  re = 116838  dp = 178946.96 Pa
   Coude (540) ×2            dp = 710.24 Pa chacun
   Vanne TA (520)            dp = 211151.58 Pa  kv = 11.400  q = 16.572 m³/h
   Retour DN50 - 150 m (530) v = 2.3445 m/s  re = 116838  dp = 178946.96 Pa
   Capteur Q réseau          display = 16.6 m³/h

**Ce que ça apprend, et c'est l'inverse du parallèle.** En série, les deux pompes
ont **exactement le même débit** (16,572 m³/h) et **la même HMT** (29,27 m) : elles
ajoutent leurs **pressions**, pas leurs débits. Le refoulement passe de **4,85** à
**7,70 bar** — soit **+2,86 bar**, la hauteur d'une pompe convertie en pression.

**Le débit augmente aussi.** Une pompe seule sur ce réseau donnerait environ 12,0 m³/h
(même calcul que ci-dessus) ; les deux en série en donnent 16,6, soit **+38 %**. Sur
un réseau résistant, la série apporte plus de débit que le parallèle.

.. list-table:: Parallèle ou série : ce que chaque montage change
   :header-rows: 1
   :widths: 18 27 27 28

   * - Montage
     - Débit
     - Pression
     - À utiliser quand
   * - **Parallèle**
     - 12,4 + 12,1 = **24,5 m³/h**
     - refoulement inchangé (≈ 4,97 bar)
     - le réseau est **peu résistant** et on veut plus de débit
   * - **Série**
     - **16,6 m³/h** (identique aux deux pompes)
     - 4,85 → **7,70 bar**
     - le réseau est **très résistant** (longue conduite, grand ΔP)

.. admonition:: Ce que ces sections ne prétendent pas
   :class: note

   Les deux scènes **montrent** deux montages ; elles ne **valident** pas la courbe
   de pompe. La validation porte sur la courbe constructeur KSB Etanorm
   (encadré ci-dessous), six points de 100 à 350 m³/h.

* ``plot_pump_curve(figsize=(14, 10))`` — Tracé de la courbe caractéristique (HMT/ΔP et rendement) avec point de fonctionnement

.. admonition:: Validation : KSB Etanorm 150-125-315, livret 1311.45/12-FR p. 93, relu
   :class: validation

   **Source** : KSB, livret de courbes 1311.45/12-FR (2025), p. 93, feuille
   K1311.454/52/2 ; notice p. 4. **Montage** : roue de 334 mm, 1 450 tr/min ;
   six points donnés au modèle (100 à 350 m³/h), cinq gardés en contrôle.

   .. list-table::
      :header-rows: 1

      * - Grandeur (point de contrôle)
        - Publié
        - Modèle
        - Écart
      * - H à 325 m³/h (m)
        - 31,78
        - 31,807
        - +0,08 %
      * - H à 275 m³/h (m)
        - 34,47
        - 34,455
        - −0,04 %
      * - η à 325 m³/h
        - 0,8379
        - 0,8388
        - +0,09 point

   **Conclusion.** Courbe de pompe validée hors de ses points d'ajustement :
   0,03 m et 0,09 point de rendement au pire (détail :
   :ref:`validation_pompe_ksb`). Test :
   ``test/Reference/test_ksb_etanorm_150_125_315.py``.

.. _validation_pompe_ksb:

Validation croisée : six points pour la courbe, cinq pour la juger
------------------------------------------------------------------

**Le protocole.** La courbe de pompe est un polynôme de degré 5 : six points
suffisent à la définir. Le modèle reçoit donc les points de **100, 150, 200, 250,
300 et 350 m³/h**, et les cinq points intermédiaires — **125, 175, 225, 275 et
325 m³/h** — servent à le **juger**. C'est plus exigeant qu'un simple aller-retour :
un modèle qui interpolerait exactement ses entrées peut très bien se tromper entre.

.. list-table:: Courbe KSB, roue de 334 mm, n = 1450 tr/min
   :header-rows: 1
   :widths: 13 9 13 13 12 12 12 12

   * - Rôle
     - Q (m³/h)
     - H catalogue (m)
     - H modèle (m)
     - Écart (m)
     - η catalogue
     - η modèle
     - Écart η
   * - donnée
     - 100
     - 39,66
     - 39,660
     - **0,000**
     - 0,6036
     - 0,6036
     - 0
   * - donnée
     - 150
     - 39,04
     - 39,040
     - **0,000**
     - 0,7365
     - 0,7365
     - 0
   * - donnée
     - 200
     - 37,65
     - 37,650
     - **0,000**
     - 0,8104
     - 0,8104
     - 0
   * - donnée
     - 250
     - 35,62
     - 35,620
     - **0,000**
     - 0,8411
     - 0,8411
     - 0
   * - donnée
     - 300
     - 33,20
     - 33,200
     - **0,000**
     - 0,8452
     - 0,8452
     - 0
   * - donnée
     - 350
     - 30,16
     - 30,160
     - **0,000**
     - 0,8242
     - 0,8242
     - 0
   * - **contrôle**
     - **125**
     - 39,43
     - 39,433
     - **+0,003**
     - 0,6788
     - 0,6779
     - **−0,0009**
   * - **contrôle**
     - **175**
     - 38,45
     - 38,443
     - **−0,007**
     - 0,7800
     - 0,7801
     - **+0,0001**
   * - **contrôle**
     - **225**
     - 36,69
     - 36,695
     - **+0,005**
     - 0,8298
     - 0,8300
     - **+0,0002**
   * - **contrôle**
     - **275**
     - 34,47
     - 34,455
     - **−0,015**
     - 0,8466
     - 0,8459
     - **−0,0008**
   * - **contrôle**
     - **325**
     - 31,78
     - 31,807
     - **+0,027**
     - 0,8379
     - 0,8388
     - **+0,0009**

**Ce que les chiffres disent.**

* Sur les **six points fournis**, l'écart est **exactement nul** — le polynôme passe
  par ses nœuds, comme il doit. Ce n'est pas une validation, c'est un contrôle de
  calcul.
* Sur les **cinq points de contrôle**, qui sont la vraie épreuve, le pire écart de
  hauteur atteint **0,027 m sur 31,78 m**, soit **0,08 %**. Le pire écart de
  rendement est de **0,09 point**.
* **Les signes alternent** (+0,003, −0,007, +0,005, −0,015, +0,027) : le polynôme
  oscille autour du tracé, il ne dérive pas d'un côté. C'est la signature d'un
  ajustement sain sur une courbe lisse.

**Pourquoi ce n'est pas une coïncidence.** Le relevé se contrôle lui-même : le
catalogue imprime un rendement maximal de **84,6 %** pour cette roue, et le
recalcul ρ·g·Q·H/P sur les points relevés culmine à **84,66 %**, au débit où le
constructeur pose son étiquette. Trois courbes relevées séparément (H, P, et
l'étiquette de rendement) se recoupent à **0,1 point**.

**Conclusion.** La courbe de pompe du modèle reproduit le catalogue KSB sur les
points qu'on ne lui a pas donnés, avec un écart maximal de **0,03 m** (0,08 %) et
**0,09 point** de rendement. Les six points fournis rendent zéro par construction ;
ce sont les cinq points de contrôle qui valident le modèle.

.. _validation_pompe_moran:

Validation chiffrée : pompe alimentaire, Moran Ex. 8.1 et 8.2
-------------------------------------------------------------

**Résultat.** En mode thermodynamique, la pompe rend 8,05 kJ/kg pour 8,06
publiés (−0,1 %), et 9,47 pour 9,48 à η = 0,85.

**Source** (relue) : M. J. Moran *et al.*, *Introduction to Thermal Systems
Engineering*, 2003, **Ex. 8.1 p. 191** (liquide saturé à 0,008 MPa relevé à
8,0 MPa, W_p/m = 8,06 kJ/kg) et **Ex. 8.2 p. 197** (rendement 85 %, 9,48 kJ/kg).

.. code-block:: python

    import contextlib, io
    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Pump import Pump
    from ThermodynamicCycles.Connect import Fluid_connect

    # Moran et al. (2003), Ex. 8.1 et 8.2 : pompe alimentaire d'un Rankine, liquide saturé
    # à 0,008 MPa relevé à 8,0 MPa. Publié : W_p/m = 8,06 kJ/kg (isentropique, éq. 8.7b),
    # 8,06 / 0,85 = 9,48 kJ/kg avec un rendement isentropique de 85 %.
    Tsat = PropsSI("T", "P", 0.08e5, "Q", 0, "Water") - 273.15     # 41,51 °C
    for eta in (1.0, 0.85):
        src = Source.Object()
        src.fluid, src.Pi_bar, src.Ti_degC, src.F = "water", 0.08, Tsat - 0.01, 1.0
        with contextlib.redirect_stdout(io.StringIO()):
            src.calculate()
            pump = Pump.Object()
            Fluid_connect(pump.Inlet, src.Outlet)
            pump.IsenEff, pump.Pdischarge_bar = eta, 80.0
            pump.calculate()
        print(f"eta{eta:.2f} : W_p = {pump.W_pump / 1e3:.2f} kJ/kg")

Sortie réelle :

.. code-block:: text

    eta1.00 : W_p = 8.05 kJ/kg
    eta0.85 : W_p = 9.47 kJ/kg

**Pourquoi −0,1 %.** Le livre approche le travail par v·Δp à volume constant
(éq. 8.7b) ; la classe suit l'isentrope exacte de CoolProp, sur laquelle l'eau
se comprime légèrement.

**Consigne.** Le travail sort en W pour le débit de la source : avec
``F = 1`` kg/s, ``W_pump`` se lit directement en J/kg. Donner une température
d'entrée juste sous la saturation (ici −0,01 K) : à la saturation exacte, l'état
est ambigu entre liquide et vapeur.

.. admonition:: Validation : Moran et al. 2003, Ex. 8.1 p. 191 et Ex. 8.2 p. 197, relu
   :class: validation

   **Montage** : ``Source`` (eau, 0,08 bar, 41,50 °C, 1 kg/s) → ``Pump``
   (``IsenEff`` 1,0 puis 0,85, refoulement 80 bar).

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - eta1.00
        - 8,06 kJ/kg
        - 8.05
        - −0,1 %
      * - eta0.85
        - 9,48 kJ/kg
        - 9.47
        - −0,1 %

   **Conclusion.** Mode thermodynamique validé (détail :
   :ref:`validation_pompe_moran`). Le mode courbe est validé séparément sur la
   courbe constructeur KSB Etanorm (plus haut).
