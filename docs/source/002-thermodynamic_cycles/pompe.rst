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

Dans les deux cas la pompe est traitée comme **isotherme** côté fluide : une pompe
liquide n'échauffe/ne refroidit pas de façon significative, la **température
d'aspiration est conservée** et l'enthalpie de refoulement est **recalculée à la
pression de refoulement** (voir plus bas).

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
4. **isotherme** : la température d'aspiration est conservée, l'enthalpie de
   refoulement est recalculée à la pression réseau
   ``Outlet.h = ThermoPropsSI('H','P',Outlet.P,'T',Ti_degC+273.15,fluid)`` ;
5. le rendement est réévalué par ``calculate_eta()``.

Des garde-fous (attributs ``_calculating`` / ``_calculating_inverse``) évitent les
boucles infinies pendant les phases de calcul.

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
   * - ``Timestamp``
     - ``None``
     - horodatage propagé dans le DataFrame résultat

Sorties principales
-------------------

- ``df`` : DataFrame de synthèse. En **mode courbe** : ``pump_F_kgs``,
  ``pump_F_m3h``, ``hmt(m)``, ``delta_p (Pa)``, ``Qpump(KW)``, ``self.eta``. En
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

.. _pompe_scenes:

Les deux scènes livrées : parallèle avec clapets, série
-------------------------------------------------------

Deux montages qui se rencontrent partout en chaufferie et en réseau, et dont le
comportement diffère du tout au tout. Les deux sont livrés dans le menu
**Fichier > Exemples > 3 - Hydraulique > Pompes**.

### Deux pompes en parallèle, avec clapets

**Le montage** (17 nœuds) : une bâche, une aspiration DN80, un té qui sépare vers
**P1** et **P2** — deux pompes **identiques** —, un clapet anti-retour sur chacune,
un té de refoulement, puis le réseau (DN80, 60 m, deux coudes, une vanne TA à
3 tours) et le retour.

Les deux pompes partagent **la même courbe** : (5 ; 20 ; 35) m³/h → (32 ; 28 ; 20) m,
rendements (0,45 ; 0,72 ; 0,62), η_is 0,7, refoulement visé 5 bar.

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026, exécution
hors IHM) :

.. code-block:: text

   État : converged, résidu max 1.2e-15 < tolérance 1e-08 (23 évaluations)

   Bâche (10)                p_eff = 2.000 bar
   Aspiration DN80 (530)     v = 1.3553 m/s  re = 108065  dp = 1177.10 Pa
   Pompe P1 (260)            pref = 4.9761 bar  q = 1.637 m³/h
                             hmt  = 30.52 m     eta = 0.630  flowop = 12.423 m³/h
   Pompe P2 (260)            pref = 4.9744 bar  q = 1.614 m³/h
                             hmt  = 30.60 m     eta = 0.624  flowop = 12.102 m³/h
   Clapet P1 (934)           dp = 1079.58 Pa   pout = 4.9653 bar
   Clapet P2 (934)           dp = 1024.50 Pa   pout = 4.9642 bar
   Réseau DN80 - 60 m (530)  v = 1.3553 m/s  re = 108065  dp = 14125.17 Pa
   Coude (540) ×2            dp = 240.42 Pa chacun
   Vanne TA (520)            dp = 267320.64 Pa  kv = 15.000  q = 24.525 m³/h
   Retour DN80 - 60 m (530)  v = 1.3553 m/s  re = 108065  dp = 14125.17 Pa
   Capteur Q P1              display = 12.4 m³/h
   Capteur Q P2              display = 12.1 m³/h
   Capteur Q total           display = 24.5 m³/h

**Ce que ça apprend.** Les deux pompes ne donnent pas le même débit — **12,4** et
**12,1 m³/h** — alors qu'elles sont identiques. L'écart de **2,7 %** vient de la
géométrie du collecteur : P1 est plus près du té d'aspiration, donc moins étranglée.
Ce n'est pas un défaut du modèle, c'est le comportement réel d'un montage en
parallèle sans symétrie stricte.

Autre point : **le débit total (24,5 m³/h) n'est pas le double** du débit d'une
seule pompe en fonctionnement isolé (≈ 16,5 m³/h d'après la courbe au point de
refoulement). Deux pompes en parallèle **ne doublent jamais le débit** — elles
doublent la *capacité* à basse pression, et le réseau décide du reste. C'est la
première chose à comprendre avant de monter une seconde pompe.

**Les clapets** ne coûtent que **1,08** et **1,02 kPa** : ils sont là pour empêcher
le reflux quand une pompe s'arrête, pas pour réguler.

### Deux pompes en série

**Le montage** (13 nœuds) : bâche, aspiration DN65, **P1 (gavage)**, liaison courte,
**P2 (surpression)**, réseau DN50 de 150 m, deux coudes, vanne TA à 2 tours, retour.

Mêmes courbes que ci-dessus, refoulement visé 5 bar pour chacune.

**Paramètres et valeurs de la scène livrée** :

.. code-block:: text

   État : converged, résidu max 1.2e-15 < tolérance 1e-08 (26 évaluations)

   Bâche (10)                p_eff = 2.000 bar
   Aspiration (530)          v = 1.3871 m/s  re = 89862  dp = 1590.35 Pa
   Pompe 1 gavage (260)      pref = 4.8492 bar  q = 1.909 m³/h
                             hmt  = 29.27 m     eta = 0.691  flowop = 16.570 m³/h
   Liaison (530)             v = 1.3871 m/s  re = 89862  dp = 954.21 Pa
   Pompe 2 surpression (260) pref = 7.7048 bar  q = 1.909 m³/h
                             hmt  = 29.27 m     eta = 0.691  flowop = 16.570 m³/h
   Réseau DN50 - 150 m (530) v = 2.3442 m/s  re = 116821  dp = 178896.71 Pa
   Coude (540) ×2            dp = 710.05 Pa chacun
   Vanne TA (520)            dp = 211269.31 Pa  kv = 11.400  q = 16.570 m³/h
   Retour DN50 - 150 m (530) v = 2.3442 m/s  re = 116821  dp = 178896.71 Pa
   Capteur Q réseau          display = 16.6 m³/h

**Ce que ça apprend, et c'est l'inverse du parallèle.** En série, les deux pompes
ont **exactement le même débit** (16,570 m³/h) et **la même HMT** (29,27 m) : elles
ajoutent leurs **pressions**, pas leurs débits. Le refoulement passe de **4,85** à
**7,70 bar** — soit **+2,86 bar**, la hauteur d'une pompe convertie en pression.

Et le débit, lui, **dépasse** celui d'une pompe seule (16,57 contre ≈ 16,5 m³/h) :
il ne double pas non plus. La série sert à **vaincre une perte de charge élevée**,
pas à augmenter le débit — ici le réseau DN50 de 150 m en demande 178,9 kPa sur
l'aller seul.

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
