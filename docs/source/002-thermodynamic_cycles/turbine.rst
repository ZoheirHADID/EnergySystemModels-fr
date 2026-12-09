.. _turbine:

Turbine — Turbine
=================

.. figure:: ../images/schema_turbine.svg
   :alt: Schéma de la turbine
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

Le module ``Turbine`` modélise une détente. Comme le compresseur, l'état d'entrée
provient d'un composant amont **connecté via** ``Fluid_connect(TURB.Inlet, amont.Outlet)`` ;
la pression d'échappement est fixée par ``LP`` (en Pa, défaut 1 bar).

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
   * - ``LP``
     - Pression d'échappement (basse pression)
     - Pa
   * - ``IsenEff``
     - Rendement isentropique (défaut 0,7)
     - —

Exemple
-------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Turbine import Turbine
    from ThermodynamicCycles.Connect import Fluid_connect

    # État d'entrée : gaz chaud sous pression fourni par une Source
    SOURCE = Source.Object()
    SOURCE.Pi_bar = 8
    SOURCE.Ti_degC = 400
    SOURCE.fluid = "air"
    SOURCE.F = 1                 # kg/s
    SOURCE.calculate()

    # Turbine alimentée par la Source
    TURBINE = Turbine.Object()
    Fluid_connect(TURBINE.Inlet, SOURCE.Outlet)
    TURBINE.LP = 1.01325 * 100000     # pression d'échappement en Pa (~1 atm)
    TURBINE.calculate()

    print(TURBINE.df)

Sortie réelle (``TURBINE.df``) :

.. code-block:: text

                    Turbine
    Fluid               air
    IsenEff             0.7
    Inlet.P (bar)       8.0
    LP (bar)           1.01
    F (kg/s)              1
    To (C)           195.83
    Ho (J/kg)      597537.4
    So (J/kg.K)     4339.17
    Q_turb (W)     213456.9

Principaux résultats : température d'échappement ``To`` ≈ 195,8 °C et puissance
récupérée ``Q_turb`` ≈ 213,5 kW pour une détente de 8 bar / 400 °C à ~1 atm.

.. note::
   La turbine ne définit pas ``Pi_bar``/``Ti_degC``/``F`` : ces grandeurs
   viennent du port ``Inlet`` connecté à l'amont. Sans ``Fluid_connect``,
   ``calculate()`` lève une erreur.

Turbine à aubes — TurbineBlade
------------------------------

**À quoi ça sert.** ``ThermodynamicCycles.Turbine.TurbineBlade`` (repris de
Modelica ``RotatingMachines.TurbineBlade``) sert à suivre une turbine **hors de
son point nominal**. Le débit n'est plus celui de l'amont : il est **fixé par les
pressions** selon la loi de l'ellipse de Stodola, ce qui permet de répondre à
« quel débit passe si la pression d'admission baisse ? ».

.. math::

   \dot m^2 = K\,\frac{P_a^2 - P_b^2}{T_a}, \qquad
   h_b = h_a + \varepsilon_s\,(h_{is,b} - h_a), \qquad
   P_{ext} = -\dot m\,(h_b - h_a)

``K`` (kg²·K·s⁻²·Pa⁻²) caractérise la turbine ; il se **cale sur un point de
fonctionnement connu** : :math:`K = \dot m_0^2\,T_{a,0} / (P_{a,0}^2 - P_{b,0}^2)`.
C'est ce que fait le mode ``purpose = "design"`` depuis le 28/09/2026 ; en mode
``"simulation"``, ``K`` est une donnée **obligatoire** (il n'a plus de valeur par
défaut).
Nœud IHM : « Turbine à aubes ».

.. code-block:: python

    import contextlib, io
    from ThermodynamicCycles.Turbine import TurbineBlade

    # Point nominal : vapeur 40 bar / 400 °C détendue à 10 bar, 5 kg/s
    VAP = Source.Object()
    VAP.fluid = "water"
    VAP.Pi_bar = 40
    VAP.Ti_degC = 400
    VAP.F = 5
    with contextlib.redirect_stdout(io.StringIO()):
        VAP.calculate()

    # Calage de K sur ce point nominal
    m0, Ta0, Pa0, Pb0 = 5.0, 400 + 273.15, 40e5, 10e5
    K = m0**2 * Ta0 / (Pa0**2 - Pb0**2)
    print(f"K calé : {K:.4e} kg2.K/(s2.Pa2)")

    # Le même calage par le modèle : mode "design", débit nominal imposé
    TB0 = TurbineBlade.Object()
    Fluid_connect(TB0.Inlet, VAP.Outlet)
    TB0.purpose = "design"
    TB0.dp_design = 30e5        # 40 -> 10 bar
    TB0.m_flow_design = 5.0     # kg/s (à défaut : Inlet.F)
    TB0.calculate()
    print(f"K du mode design : {TB0.K:.4e} kg2.K/(s2.Pa2)")

    TB = TurbineBlade.Object()
    Fluid_connect(TB.Inlet, VAP.Outlet)
    TB.purpose = "simulation"   # pression aval imposée, débit par Stodola
    TB.Outlet.P = 10e5          # Pa
    TB.K = K
    TB.epsilon_s = 0.8
    TB.calculate()

    print(TB.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

    K calé : 1.1219e-09 kg2.K/(s2.Pa2)
    K du mode design : 1.1219e-09 kg2.K/(s2.Pa2)
                   TurbineBlade
    fluid                 water
    m_flow_kgs              5.0
    Ti_degC               400.0
    Tiso_degC        215.343067
    To_degC          246.180861
    P_ext_kW        1399.050195
    Pa_bar                 40.0
    Pb_bar                 10.0
    purpose          simulation
    K_stodola       1.12192e-09
    F_upstream_kgs            5

Le mode ``"design"`` retrouve le même ``K`` que le calcul à la main, et le débit
recalculé en ``"simulation"`` retombe sur les 5 kg/s du calage, ce qui valide
``K`` ; la turbine fournit 1,40 MW, avec une vapeur encore surchauffée à la
sortie. ``F_upstream_kgs`` rappelle le débit que portait le port d'entrée avant
que Stodola ne le remplace.

Personnaliser TurbineBlade
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 50 28

   * - Attribut
     - Effet
     - Défaut
   * - ``K``
     - Coefficient de Stodola : **obligatoire** en ``"simulation"`` (sinon
       ``ValueError``) ; **calculé** en ``"design"``
     - ``None`` (1,0 avant le 28/09/2026)
   * - ``epsilon_s``
     - Rendement isentropique de la détente
     - 0,7
   * - ``purpose``
     - ``"simulation"`` : on impose ``Outlet.P`` et ``K``, le débit est calculé ;
       ``"design"`` : on impose la détente ``dp_design`` (``P_b = P_a −
       dp_design``) et le débit nominal, ``K`` est déduit
     - ``"simulation"``
   * - ``m_flow_design``
     - Débit nominal (kg/s) du mode ``"design"`` ; à défaut, ``Inlet.F``
     - ``None``
   * - ``Outlet.P``
     - Pression aval (Pa), obligatoire en mode ``"simulation"`` (sinon ``ValueError``)
     - —
   * - ``dp_design``
     - Détente imposée (Pa) en mode ``"design"``
     - 1e5

.. code-block:: python

    # variante : la chaudière glisse de 40 à 30 bar, même turbine (même K)
    VAP30 = Source.Object()
    VAP30.fluid, VAP30.Pi_bar, VAP30.Ti_degC, VAP30.F = "water", 30, 400, 5
    with contextlib.redirect_stdout(io.StringIO()):
        VAP30.calculate()
    TB30 = TurbineBlade.Object()
    Fluid_connect(TB30.Inlet, VAP30.Outlet)
    TB30.Outlet.P, TB30.K, TB30.epsilon_s = 10e5, K, 0.8
    TB30.calculate()
    print(f"Débit     : {TB.m_flow:.2f} -> {TB30.m_flow:.2f} kg/s")
    print(f"Puissance : {TB.P_ext/1000:.0f} -> {TB30.P_ext/1000:.0f} kW")
    print(f"Débit annoncé par la source : {VAP30.F} kg/s, débit lu sur le port : {TB30.Inlet.F:.2f} kg/s")

Sortie réelle :

.. code-block:: text

    Débit     : 5.00 -> 3.65 kg/s
    Puissance : 1399 -> 848 kW
    Débit annoncé par la source : 5 kg/s, débit lu sur le port : 3.65 kg/s

À 30 bar, l'ellipse ne laisse plus passer que 3,65 kg/s : c'est la turbine qui
fixe le débit, pas la source. Le modèle **réécrit** ``Inlet.F`` avec son propre
débit, et garde celui de la source dans ``TB30.F_upstream``.

.. warning::

   - **Corrigé le 28/09/2026** : ``K`` valait 1,0 par défaut, ce qui donnait
     environ 149 000 kg/s sur le point ci-dessus sans aucun message ; il n'a
     plus de défaut et son absence lève ``ValueError`` en ``"simulation"``.
   - **Corrigé le 28/09/2026** : le mode ``"design"`` appliquait le ``K`` saisi
     sans rien dimensionner ; il **déduit** maintenant ``K`` du débit nominal
     (``m_flow_design``, sinon ``Inlet.F``).
   - Le débit calculé remplace celui de la source amont sur ``Inlet.F`` (il
     reste lisible dans ``F_upstream``) : dans une chaîne, vérifiez que l'amont
     peut effectivement fournir ce débit.
   - ``P_a <= P_b`` lève ``ValueError`` (« aucune détente ») ; il donnait un
     débit nul sans exception jusqu'au 28/09/2026.
   - Dans ``PyqtSimulator``, le champ « Coefficient Stodola K » du nœud vaut
     encore 1,0 par défaut : en mode « simulation », renseignez-le.

.. admonition:: Validation : Varbanov, Doyle & Smith 2004, Table 9 et Fig. 24-25, relu
   :class: validation

   **Source** : P. S. Varbanov, S. Doyle, R. Smith, *Chem. Eng. Res. Des.*
   82(A5) (2004) 561-578, Table 9 p. 574, Fig. 24 p. 574 et Fig. 25 p. 575.
   **Montage** : turbines T3 et T4, HP 42 bara / 400 °C → MP 9,6 bara,
   droite de Willans de la Table 9.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié (MW)
        - Modèle
        - Écart
      * - T3, Fig. 25 (63,6 t/h)
        - 4,545
        - 4.5427
        - −0,05 %
      * - T4, Fig. 25 (67,4 t/h)
        - 4,686
        - 4.6831
        - −0,06 %
      * - T3, Fig. 24 (20,0 t/h)
        - 0,092
        - 0.0925
        - +0,59 %
      * - T4, Fig. 24 (20,9 t/h)
        - 0,520
        - 0.5184
        - −0,30 %

   **Conclusion.** Droite de Willans validée : 0,06 % à pleine charge, 0,6 % au
   plus à charge partielle (détail : :ref:`validation_turbine_varbanov`).

.. _validation_turbine_varbanov:

Exemple de l'article — étude de cas de ``ThermodynamicCycles.Turbine.SteamTurbineWillans``
------------------------------------------------------------------------------------------

Les valeurs ci-dessous sont celles de l'article, pas un cas choisi par nous :
Table 9 p. 574 (``L`` et ``B`` des turbines T3 et T4), Fig. 24 p. 574
(fonctionnement initial) et Fig. 25 p. 575 (après optimisation), relues sur
l'image des pages. La vapeur vient du collecteur HP
(42 bara, 400 °C) et s'échappe au collecteur MP (9,6 bara) ; ``m_max`` est le
débit de pleine charge publié, ``eta_machine`` = 0,994 celui de l'article.

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Turbine import SteamTurbineWillans as STW

    P_HP, T_HP, P_MP = 42e5, 673.15, 9.6e5

    def turbine(debit_t_h, L, B, m_max_t_h):
        t = STW.Object()
        t.Inlet.fluid = 'Water'
        t.Inlet.P = P_HP
        t.Inlet.h = PropsSI('H', 'P', P_HP, 'T', T_HP, 'Water')
        t.Inlet.F = debit_t_h / 3.6
        t.P_out, t.m_max, t.B, t.L = P_MP, m_max_t_h / 3.6, B, L
        t.eta_machine = 0.994
        return t.calculate()

    # (nom, L, B, m_max, debit, puissance publiee dans l'article)
    CAS = [('T3, Fig. 24', 0.429, 1.43, 63.6, 20.0, 0.092),
           ('T3, Fig. 25', 0.429, 1.43, 63.6, 63.6, 4.545),
           ('T4, Fig. 24', 0.289, 1.47, 67.4, 20.9, 0.520),
           ('T4, Fig. 25', 0.289, 1.47, 67.4, 67.4, 4.686)]
    for nom, L, B, m_max, debit, publie in CAS:
        t = turbine(debit, L, B, m_max)
        print(f"{nom} : {debit} t/h -> {t.W/1e6:.4f} MW "
              f"(article {publie} MW, ecart {100*(t.W/1e6-publie)/publie:+.2f} %)")

Sortie réelle :

.. code-block:: text

    T3, Fig. 24 : 20.0 t/h -> 0.0925 MW (article 0.092 MW, ecart +0.59 %)
    T3, Fig. 25 : 63.6 t/h -> 4.5427 MW (article 4.545 MW, ecart -0.05 %)
    T4, Fig. 24 : 20.9 t/h -> 0.5184 MW (article 0.52 MW, ecart -0.30 %)
    T4, Fig. 25 : 67.4 t/h -> 4.6831 MW (article 4.686 MW, ecart -0.06 %)

Lecture : à pleine charge les quatre points de l'article sont retrouvés à
0,06 % et mieux ; les deux points de charge partielle (Fig. 24) s'écartent de
0,3 % et 0,6 %, dans la tolérance du test
``test/ThermodynamicCycles/Turbine/test_turbine_willans_varbanov.py``. Un
débit intermédiaire (40 t/h sur T3) n'est **pas** un point de l'article : la
bibliothèque le calcule (2,134 MW à 63 % de charge) par la droite de Willans,
mais il n'a pas de valeur publiée à confronter.

.. _turbine_willans_scene:

La scène livrée : les quatre points de Varbanov dans l'interface
----------------------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Turbines vapeur de Willans (Varbanov 2004)**. La scène contient **quatre turbines
indépendantes**, chacune alimentée par sa propre source — de quoi comparer les
quatre points de l'article **côte à côte**, sans changer les paramètres.

**Paramètres**, relevés dans le fichier livré. Les deux turbines partagent la même
vapeur (collecteur HP 42 bara, 400 °C) et le même collecteur aval (9,6 bara) :

.. list-table:: Paramètres des quatre nœuds 621
   :header-rows: 1
   :widths: 26 10 10 10 10 10 24

   * - Nœud
     - ``pout``
     - ``mmax``
     - ``b``
     - ``l``
     - ``etam``
     - Source (op 10)
   * - T3, Fig. 24
     - 9,6
     - 63,6 t/h
     - 1,43
     - 0,429
     - 0,994
     - **20,0 t/h**
   * - T3, Fig. 25
     - 9,6
     - 63,6
     - 1,43
     - 0,429
     - 0,994
     - **63,6 t/h**
   * - T4, Fig. 24
     - 9,6
     - 67,4
     - 1,47
     - 0,289
     - 0,994
     - **20,9 t/h**
   * - T4, Fig. 25
     - 9,6
     - 67,4
     - 1,47
     - 0,289
     - 0,994
     - **67,4 t/h**

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026, exécution
hors IHM) :

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   T3, Fig. 24 (20,0 t/h)   w = 0.0925 MW   wmax = 4.5427 MW   load = 31.4 %
                            dhis = 367.70 kJ/kg
   T3, Fig. 25 (63,6 t/h)   w = 4.5427 MW   wmax = 4.5427 MW   load = 100.0 %
   T4, Fig. 24 (20,9 t/h)   w = 0.5184 MW   wmax = 4.6831 MW   load = 31.0 %
   T4, Fig. 25 (67,4 t/h)   w = 4.6831 MW   wmax = 4.6831 MW   load = 100.0 %

**Ce que ça apprend, et ce que la droite de Willans change.** Les quatre valeurs
sont **exactement** celles de l'article (0,0925 pour 0,092 ; 4,5427 pour 4,545 ;
0,5184 pour 0,520 ; 4,6831 pour 4,686). Mais la colonne ``load`` est celle qui
compte : les Fig. 24 sont **à 31 % de charge**, les Fig. 25 à pleine charge.

**Pourquoi 31 % de charge ne donne pas 31 % de puissance.** À 31,4 % de charge, T3
ne rend que **0,0925 MW** pour 4,5427 à pleine charge — soit **2,0 %**. La droite
de Willans :math:`W = n\,m - W_{int}` a une **ordonnée à l'origine** : une turbine
consomme de la vapeur avant de produire quoi que ce soit. C'est cette ordonnée qui
fait la différence entre une turbine à pleine charge et une turbine qui tourne à
vide, et c'est précisément ce qu'un rendement isentropique constant ne montre pas.

Les deux turbines ont par ailleurs la même détente : ``dhis = 367,70 kJ/kg`` — le
même collecteur amont, le même aval, donc la même chute isentropique. Seuls
changent ``b`` et ``l``, c'est-à-dire les **pertes internes** propres à chaque
machine.

.. _scroll_expander:

Le détendeur spiral de Lemort — ``ScrollExpanderLemort``
--------------------------------------------------------

**Module documenté :** ``ThermodynamicCycles.Turbine.ScrollExpanderLemort``.

**Rôle.** Un **détendeur spiral** (scroll expander) récupère l'énergie d'une
détente au lieu de la dissiper, comme le fait un détendeur thermostatique. C'est
la machine qui rend un cycle ORC possible : sans elle, la détente d'un fluide
organique ne produirait rien.

**Ce que le modèle ajoute à ``Turbine``.** ``Turbine`` suppose une détente
isentropique avec un rendement **imposé**. Le modèle de Lemort est
**semi-empirique** : il calcule le rendement **isentropique effectif**
:math:`\varepsilon_s` à partir de neuf paramètres identifiés sur banc d'essai —
fuites internes, pertes mécaniques, échange thermique avec le carter, perte de
charge à l'admission. Le rendement n'est plus une entrée, c'est une **sortie**.

**Les paramètres** sont ceux de la **Table 3 p. 3100** de l'article
(``PARAMETRES_LEMORT_2009``), identifiés sur un détendeur au **R-123**. Ils ne se
transposent pas à une autre machine sans nouvel essai.

Validation : la Fig. 11 de l'article (5 taux de détente)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Conditions de la figure : **P_su = 10,03 bar**, **T_su = 142 °C**,
**2 296 tr/min**, ambiance 20 °C. La courbe « + leakage » (modèle complet) donne
:math:`\varepsilon_s` pour cinq taux de détente ; les valeurs sont **lues sur la
figure**, à 0,01 près.

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Turbine import ScrollExpanderLemort as L

   FIG11 = {3.0: 0.57, 4.0: 0.66, 5.0: 0.67, 7.0: 0.66, 10.0: 0.625}

   for rp in sorted(FIG11):
       e = L.Object().set_parameters(**L.PARAMETRES_LEMORT_2009)
       e.Inlet.fluid, e.Inlet.P = 'R123', 10.03e5
       e.Inlet.h = PropsSI('H', 'P', 10.03e5, 'T', 142.0 + 273.15, 'R123')
       e.P_out, e.N, e.T_amb = 10.03e5 / rp, 2296.0 / 60.0, 293.15
       e.calculate()
       print(f"rp={rp:4.1f}  eps_s={e.epsilon_s:.4f}  (Fig. 11 : {FIG11[rp]})")

Sortie réelle :

.. code-block:: text

   rp= 3.0  eps_s=0.5617  (Fig. 11 : 0.57)
   rp= 4.0  eps_s=0.6543  (Fig. 11 : 0.66)
   rp= 5.0  eps_s=0.6723  (Fig. 11 : 0.67)
   rp= 7.0  eps_s=0.6603  (Fig. 11 : 0.66)
   rp=10.0  eps_s=0.6261  (Fig. 11 : 0.625)

.. list-table:: Les cinq points, et leur écart
   :header-rows: 1
   :widths: 22 28 28 22

   * - Taux de détente
     - Calculé
     - Fig. 11 (lu)
     - Écart
   * - 3,0
     - 0,5617
     - 0,570
     - −1,46 %
   * - 4,0
     - 0,6543
     - 0,660
     - −0,87 %
   * - 5,0
     - 0,6723
     - 0,670
     - **+0,34 %**
   * - 7,0
     - 0,6603
     - 0,660
     - +0,05 %
   * - 10,0
     - 0,6261
     - 0,625
     - +0,18 %

**Ce que ça apprend — et pourquoi la forme de la courbe compte plus que les
points.** Le rendement **culmine à un taux de détente d'environ 5** (≈ 0,67), puis
**retombe** : à 10, il n'est plus que de 0,625. Ce n'est pas un défaut du modèle,
c'est la physique du détendeur spiral — au-delà d'un certain taux, les fuites
internes rattrapent le gain de détente.

**Un rendement fixe se trompe beaucoup plus qu'on ne le croit.** Poser
:math:`\varepsilon_s = 0{,}65` « au milieu de la courbe » donne :

.. list-table:: L'erreur d'un rendement constant de 0,65
   :header-rows: 1
   :widths: 24 26 26 24

   * - Taux de détente
     - Valeur de la figure
     - Erreur si l'on pose 0,65
     - Sens
   * - 3,0
     - 0,570
     - **+14,0 %**
     - on croit récupérer plus qu'on ne récupère
   * - 5,0
     - 0,670
     - −3,0 %
     - léger
   * - 10,0
     - 0,625
     - +4,0 %
     - on croit récupérer plus qu'on ne récupère

Au taux de détente **3**, l'erreur atteint **14 %** — et elle va **toujours dans
le sens favorable** : un rendement constant fait surestimer la récupération aux
deux extrémités de la plage. C'est exactement l'erreur qu'un avant-projet d'ORC
ne peut pas se permettre, puisqu'elle porte sur l'énergie produite.

**Les écarts calculés sont ceux de la lecture graphique**, pas du modèle : la
figure donne 0,57 et 0,66 à 0,01 près, ce qui explique le −1,46 % du point 3,0 (le
plus défavorable). Le test asservit à **0,01 d'écart absolu**, la précision de la
source.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   Les cinq points valident le modèle sur **une** machine (R-123, 2 296 tr/min) et
   à **deux** températures d'ambiance. Ils ne valident ni un autre fluide, ni une
   autre vitesse — les neuf paramètres seraient à réidentifier.

.. _scroll_expander_scene:

La scène livrée : les cinq points de la Fig. 11 côte à côte
-----------------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Detendeur spiro (Lemort 2009 fig. 11)**. La scène contient **cinq nœuds 623**
indépendants, chacun à son rapport de pression, tous alimentés par la même vapeur
de R-123 à **10,03 bar et 142 °C**. C'est la fig. 11 de l'article, transformée en
banc d'essai dans l'interface.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 28 20 52

   * - Nœud
     - Paramètre
     - Valeur et sens
   * - Sources (10) ×5
     - ``t`` / ``p``
     - **142 °C** / **10,03 bar** — les conditions de la Fig. 11
   * - Détendeurs (623) ×5
     - rapport de pression
     - **3, 4, 5, 7, 10** — les cinq abscisses de la figure
   * - Détendeurs (623)
     - paramètres
     - ``PARAMETRES_LEMORT_2009`` (Table 3 p. 3100, R-123, 2 296 tr/min)

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026, exécution
hors IHM) :

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   Rapport 3   m = 0.0839 kg/s  w = 1.003 kW  eps = 0.562  tout = 108.53 °C
   Rapport 4   m = 0.0841 kg/s  w = 1.475 kW  eps = 0.654  tout = 100.42 °C
   Rapport 5   m = 0.0843 kg/s  w = 1.758 kW  eps = 0.672  tout =  95.47 °C
   Rapport 7   m = 0.0844 kg/s  w = 2.081 kW  eps = 0.660  tout =  89.74 °C
   Rapport 10  m = 0.0845 kg/s  w = 2.324 kW  eps = 0.626  tout =  85.39 °C
   Fuite interne : leak = 0.0180 sur les cinq points

**Ce que la scène montre, et que le tableau de la section précédente cache.** Les
rendements **0,562 / 0,654 / 0,672 / 0,660 / 0,626** sont exactement ceux de la
Fig. 11 — mais la scène publie aussi la **puissance** (1,00 → 2,32 kW) et la
**température de sortie** (108,5 → 85,4 °C).

Or la puissance **continue d'augmenter** (×2,3) alors que le rendement **baisse**
après le rapport 5. C'est le point que la courbe de rendement seule ne montre pas :
récupérer plus de détente reste rentable même quand le rendement se dégrade, parce
que l'énergie disponible croît plus vite que la perte d'efficacité. Un avant-projet
qui s'arrêterait au « rendement maximal » choisirait le rapport 5 alors que la
puissance maximale est au rapport 10.

**Le débit est presque constant** (0,0839 → 0,0845 kg/s, soit **+0,7 %**) : le
détendeur spiral est une machine **volumétrique**, et le débit qu'elle admet ne
dépend pas du taux de détente. C'est ce qui la rend simple à réguler.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   Aucune validation nouvelle : la scène **rejoue les cinq points déjà validés** par
   le test. Son intérêt est de les montrer ensemble, avec la puissance et la
   température de sortie que la figure ne donne pas.




.. _turbine_station_detente:

Station de détente vapeur (``SteamLetdownStation``)
---------------------------------------------------

**Module documenté :** ``ThermodynamicCycles.Desuperheater.SteamLetdownStation``,
construit à partir de ``Expansion_Valve`` et de ``Mixer`` (aucune équation
réécrite).

**Rôle.** Entre deux collecteurs d'un réseau de vapeur, la pression doit baisser.
On le fait par un **détendeur** — et la détente isenthalpique **surchauffe** la
vapeur : elle sort plus chaude que nécessaire pour le collecteur aval.
``SteamLetdownStation`` calcule le **débit d'eau de désurchauffe** à injecter pour
ramener la vapeur à la température visée.

**Modèle composé, aucune équation réécrite.** La détente est une
``Expansion_Valve`` (isenthalpique), le mélange est un ``Mixer`` ; la classe ne
calcule que le débit d'eau, par le bilan enthalpique de l'article.

**Équations** (Varbanov, Doyle & Smith 2004, p. 573) :

* **sans désurchauffe** — éq. (58) : :math:`\dot m_{in} - \dot m_{out} = 0` ;
  éq. (59) : :math:`h_{in} = h_{out}` (détente isenthalpique) ;
* **avec désurchauffe** — éq. (60) :
  :math:`\dot m_{in} + \dot m_{DSH} - \dot m_{out} = 0` ;
  éq. (61) : :math:`\dot m_{in}h_{in} + \dot m_{DSH}h_{DSH} - \dot m_{out}h_{out} = 0`.

Il en découle :

.. math::

   \dot m_{DSH} = \dot m_{in}\,\frac{h_{detendu} - h_{cible}}{h_{cible} - h_{DSH}}

avec :math:`h_{cible} = h(P_{out}, T_{cible})` lu par CoolProp. Le résultat est
publié sous le nom ``m_spray``.

**Différence avec ``Desuperheater``.** ``Desuperheater.Desuperheater`` retire de
la **chaleur** jusqu'à la vapeur saturée ; il n'injecte pas d'eau. Les deux
modèles coexistent et ne répondent pas à la même question : l'un dit *combien de
chaleur retirer*, l'autre *combien d'eau injecter*.

**Refus nommés** (``LetdownError``, jamais un chiffre faux) : pression aval
supérieure ou égale à l'amont ; cible **plus chaude** que la vapeur détendue (une
injection ne réchauffe pas) ; cible **sous la saturation** à la pression aval
(vapeur humide en sortie, non traitée) ; eau d'injection absente ou plus chaude
que la cible.

Exemple : détente de 42 à 9,6 bara, puis désurchauffe
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Vapeur surchauffée du collecteur HP (42 bara, 400 °C) détendue au collecteur MP
(9,6 bara), ramenée à 250 °C par injection d'eau à 105 °C :

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Desuperheater import SteamLetdownStation as SDS

   P_HP, T_HP, P_MP = 42e5, 673.15, 9.6e5

   s = SDS.Object()
   s.Inlet.fluid = 'Water'
   s.Inlet.P = P_HP
   s.Inlet.h = PropsSI('H', 'P', P_HP, 'T', T_HP, 'Water')
   s.Inlet.F = 10.0                     # 10 kg/s
   s.P_out = P_MP
   s.T_out_K = 250.0 + 273.15           # cible apres desurchauffe

   s.Water_Inlet.fluid = 'Water'
   s.Water_Inlet.P = P_MP
   s.Water_Inlet.h = PropsSI('H', 'P', P_MP, 'T', 378.15, 'Water')
   s.calculate()

   print(f"m_spray = {s.m_spray:.4f} kg/s")
   print(f"h_after_valve = {s.h_after_valve/1000:.2f} kJ/kg, "
         f"T_after_valve = {s.T_after_valve_K-273.15:.1f} degC")

Sortie réelle :

.. code-block:: text

   m_spray = 1.0639 kg/s
   h_after_valve = 3210.96 kJ/kg, T_after_valve = 374.5 degC

**Lecture.** La détente fait passer la vapeur de 400 °C à **374,5 °C** à enthalpie
constante (3 210,96 kJ/kg) : la surchauffe résiduelle est de **125 K** au-dessus
de la cible. Pour la ramener à 250 °C, il faut injecter **1,064 kg/s** d'eau —
soit **10,6 %** du débit de vapeur. C'est l'ordre de grandeur qui compte dans un
réseau d'utilités : plus d'un dixième du débit part en eau de refroidissement,
qu'il faut traiter et dont il faut tenir compte dans le bilan du collecteur aval.

**Sans désurchauffe** (``T_out_K = None``), la station ne fait que la détente et
``m_spray`` vaut 0 : les éq. (58) et (59) sont alors les seules à jouer.

Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Ce qu'on règle, et ce que ça change
   :header-rows: 1
   :widths: 22 22 56

   * - Paramètre
     - Valeur de l'exemple
     - Effet
   * - ``P_out``
     - 9,6 bara
     - plus la détente est forte, plus la surchauffe résiduelle est grande, donc
       plus il faut d'eau
   * - ``T_out_K``
     - 523,15 K (250 °C)
     - la cible. ``None`` = détente seule. Une cible plus froide augmente
       fortement :math:`\dot m_{DSH}` (voir la variante)
   * - ``Water_Inlet.h``
     - enthalpie de l'eau à 105 °C
     - plus l'eau est froide, plus son enthalpie est basse, plus le débit requis
       est faible
   * - ``Inlet.F``
     - 10 kg/s
     - le débit d'eau est **proportionnel** au débit de vapeur

Variante : la cible se rapproche de la saturation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le débit d'eau n'est pas linéaire en cible — exécuté :

.. code-block:: python

   # variante : la cible de desurchauffe se rapproche de la saturation
   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Desuperheater import SteamLetdownStation as SDS

   P_HP, T_HP, P_MP = 42e5, 673.15, 9.6e5

   for T_cible in (300.0, 275.0, 250.0, 225.0, 200.0):
       s = SDS.Object()
       s.Inlet.fluid = 'Water'
       s.Inlet.P = P_HP
       s.Inlet.h = PropsSI('H', 'P', P_HP, 'T', T_HP, 'Water')
       s.Inlet.F = 10.0
       s.P_out = P_MP
       s.T_out_K = T_cible + 273.15
       s.Water_Inlet.fluid = 'Water'
       s.Water_Inlet.P = P_MP
       s.Water_Inlet.h = PropsSI('H', 'P', P_MP, 'T', 378.15, 'Water')
       s.calculate()
       print(f"cible {T_cible:5.1f} degC -> m_spray = {s.m_spray:6.4f} kg/s "
             f"({100*s.m_spray/s.Inlet.F:5.2f} % du debit)")

Sortie réelle :

.. code-block:: text

   cible 300.0 degC -> m_spray = 0.6060 kg/s ( 6.06 % du debit)
   cible 275.0 degC -> m_spray = 0.8285 kg/s ( 8.28 % du debit)
   cible 250.0 degC -> m_spray = 1.0639 kg/s (10.64 % du debit)
   cible 225.0 degC -> m_spray = 1.3160 kg/s (13.16 % du debit)
   cible 200.0 degC -> m_spray = 1.5916 kg/s (15.92 % du debit)

**Ce que la variante apprend.** Le débit d'eau **n'est pas proportionnel** à
l'écart de température : passer de 300 à 275 °C (25 K) demande 0,606 → 0,829 kg/s
(**×1,37**), alors que passer de 225 à 200 °C (25 K aussi) demande 1,316 →
1,592 kg/s (**×1,21**). Le levier **s'émousse** quand on refroidit : le
dénominateur :math:`(h_{cible} - h_{DSH})` grandit à mesure que la cible
s'approche de la saturation, ce qui freine chaque kelvin gagné. On ne dimensionne
donc pas une station de détente « au prorata des degrés ».

.. warning::

   La cible ne peut pas descendre jusqu'à la saturation : au-delà, la vapeur
   entrerait **humide** et le modèle refuse (``LetdownError``), plutôt que de
   rendre un titre non calculé. À 9,6 bara la saturation est à **178,1 °C** —
   c'est la borne basse absolue de cette variante.

