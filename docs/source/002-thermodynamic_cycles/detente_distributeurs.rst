.. _detente_distributeurs:

Détente et distributeurs directionnels
======================================

Cette page documente deux familles de composants backend d'``EnergySystemModels`` :

- le **détendeur** (``ThermodynamicCycles.Expansion_Valve``), qui réalise une
  détente **isenthalpique** d'un fluide ;
- les **distributeurs directionnels** (``ThermodynamicCycles.DirectionalControl``),
  qui **routent** un fluide entre les ports P, A, B et T selon un état logique
  (vannes 3/2, 4/2, 4/3).

Tous ces modèles s'appuient sur le connecteur commun ``FluidPort`` (fluide,
pression :math:`P` en Pa, enthalpie massique :math:`h` en J/kg, débit massique
:math:`F` en kg/s). La méthode ``calculate()`` propage l'état d'un port amont vers
un port aval.

.. _expansion_valve:

Détendeur / vanne d'expansion (``Expansion_Valve``)
---------------------------------------------------

.. figure:: ../images/schema_expansion_valve.svg
   :alt: Schéma du détendeur
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

Rôle
~~~~

Le détendeur modélise la **détente isenthalpique** (laminage, sans travail
extérieur) d'un fluide entre une haute pression amont et une basse pression aval.
C'est l'organe de détente classique d'un cycle frigorifique.

Connecteurs / ports
~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 20 20 60

   * - Port
     - Type
     - Rôle
   * - ``Inlet``
     - ``FluidPort``
     - Entrée haute pression (fluide, :math:`h`, :math:`P`, :math:`F` fixés en amont).
   * - ``Outlet``
     - ``FluidPort``
     - Sortie basse pression. La pression ``Outlet.P`` doit être **imposée par
       l'utilisateur** (basse pression cible) avant l'appel à ``calculate()``.

Équations réelles
~~~~~~~~~~~~~~~~~~

La détente est **isenthalpique** : l'enthalpie est conservée, seule la pression
change (imposée à ``Outlet.P``). Le code exécute exactement :

.. math::

   h_{out} &= h_{in} \\
   T_{out} &= \mathrm{ThermoPropsSI}(T \mid P_{out},\, h_{out},\, \text{fluide}) \\
   S_{out} &= \mathrm{ThermoPropsSI}(S \mid P_{out},\, h_{out},\, \text{fluide}) \\
   F_{out} &= F_{in}

La puissance d'échange avec l'extérieur est nulle par construction (détente sans
travail extérieur) ; le modèle la calcule néanmoins et la stocke dans ``Q_exp`` :

.. math::

   Q_{exp} = F_{in} \cdot (h_{out} - h_{in}) = 0

Le fluide de sortie est identique à celui d'entrée
(``Outlet.fluid = Inlet.fluid``), puis ``Outlet.calculate_properties()`` complète
les propriétés (température, entropie, densité...).

Paramètres et attributs
~~~~~~~~~~~~~~~~~~~~~~~~~

Le constructeur ``__init__`` ne prend **aucun argument** ; les attributs sont
renseignés directement.

.. list-table::
   :header-rows: 1
   :widths: 22 20 58

   * - Attribut
     - Unité
     - Description
   * - ``Inlet``
     - ``FluidPort``
     - Port d'entrée (fluide, :math:`h`, :math:`P`, :math:`F`).
   * - ``Outlet``
     - ``FluidPort``
     - Port de sortie ; ``Outlet.P`` (basse pression) est à imposer avant calcul.
   * - ``Q_exp``
     - W
     - Puissance de détente (nulle par construction), calculée à l'appel.
   * - ``df``
     - ``DataFrame``
     - Synthèse (fluide, ``Outlet.F``, ``To(°C)``, ``Ho (kJ/kg)``, ``So(kJ/kg-K)``).

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Expansion_Valve import Expansion_Valve
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    detendeur = Expansion_Valve.Object()

    # Entrée : R134a liquide à la haute pression (ex. 10 bar)
    detendeur.Inlet.fluid = "R134a"
    detendeur.Inlet.F = 1.0                        # kg/s
    detendeur.Inlet.P = 10.17e5                     # Pa (haute pression)
    detendeur.Inlet.h = ThermoPropsSI("H", "P", 10.17e5, "T", 40 + 273.15, "R134a")

    # Basse pression cible imposée sur la sortie (ex. 3,5 bar)
    detendeur.Outlet.P = 3.5e5                       # Pa

    detendeur.calculate()
    print(detendeur.df)
    print("Q_exp =", detendeur.Q_exp, "W")          # ~ 0 (isenthalpique)

Sortie réelle :

.. code-block:: text

                           Expansion_Valve
   Timestamp    2026-09-28 11:58:04.096158
   fluid                             R134a
   Outlet.F                            1.0
   To(°C)                         5.028072
   Ho (kJ/kg)                   256.409166
   So(kJ/kg-K)                    1.202842
   Q_exp = 0.0 W

.. note::
   L'enthalpie ``Inlet.h`` (et la pression ``Outlet.P``) doivent être fixées avant
   ``calculate()``. Dans un cycle complet (voir :ref:`chiller`), ces valeurs sont
   propagées automatiquement depuis le condenseur en amont.

Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

Le détendeur n'a aucun réglage propre : tout se joue sur ce qui lui arrive et
sur la basse pression qu'on lui impose.

.. list-table::
   :header-rows: 1
   :widths: 24 26 50

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``Inlet.h`` (et ``Inlet.P``)
     - liquide en sortie de condenseur, saturé ou sous-refroidi
     - Plus le liquide est froid, moins il se vaporise à la détente (moins de
       gaz de flash) : l'effet frigorifique de l'évaporateur augmente.
   * - ``Outlet.P``
     - basse pression en Pa, souvent la pression de saturation à la
       température d'évaporation visée
     - Fixe la température de sortie ; plus elle est basse, plus il y a de gaz
       de flash.
   * - ``Inlet.fluid``, ``Inlet.F``
     - nom CoolProp, débit en kg/s
     - Recopiés en sortie ; ``Q_exp`` reste nul quel que soit le débit.

Variante exécutée : gaz de flash et effet frigorifique
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Le titre en sortie (part du débit déjà vaporisée) ne figure pas dans le ``df`` :
on le lit avec ``ThermoPropsSI`` à partir de ``Outlet.P`` et ``Outlet.h``.
L'effet frigorifique est ce qu'il reste à évaporer jusqu'à la vapeur saturée.

.. code-block:: python

    # variante : gaz de flash selon le sous-refroidissement et la basse pression
    from ThermodynamicCycles.Expansion_Valve import Expansion_Valve
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    FLUIDE = "R134a"
    P_HP = ThermoPropsSI("P", "T", 40 + 273.15, "Q", 0, FLUIDE)   # condensation à 40 °C

    def detente(sous_refroidissement_K, T_evap_degC):
        v = Expansion_Valve.Object()
        v.Inlet.fluid = FLUIDE
        v.Inlet.F = 1.0                                           # kg/s
        v.Inlet.P = P_HP
        T_liq = 40 + 273.15 - sous_refroidissement_K
        v.Inlet.h = (ThermoPropsSI("H", "P", P_HP, "Q", 0, FLUIDE)
                     if sous_refroidissement_K == 0
                     else ThermoPropsSI("H", "P", P_HP, "T", T_liq, FLUIDE))
        v.Outlet.P = ThermoPropsSI("P", "T", T_evap_degC + 273.15, "Q", 1, FLUIDE)
        v.calculate()
        titre = ThermoPropsSI("Q", "P", v.Outlet.P, "H", v.Outlet.h, FLUIDE)
        h_vap = ThermoPropsSI("H", "P", v.Outlet.P, "Q", 1, FLUIDE)
        return v.Outlet.T - 273.15, titre, (h_vap - v.Outlet.h) / 1000

    for sr in [0, 5, 10]:
        T, x, q = detente(sr, -5)
        print(f"sous-refr. {sr:2d} K, évap. -5 °C : sortie {T:5.2f} °C, "
              f"flash {x:5.1%}, effet frigorifique {q:6.2f} kJ/kg")
    for te in [5, -10, -25]:
        T, x, q = detente(0, te)
        print(f"sous-refr.  0 K, évap. {te:3d} °C : sortie {T:5.2f} °C, "
              f"flash {x:5.1%}, effet frigorifique {q:6.2f} kJ/kg")

Sortie réelle :

.. code-block:: text

   sous-refr.  0 K, évap. -5 °C : sortie -5.00 °C, flash 31.2%, effet frigorifique 139.25 kJ/kg
   sous-refr.  5 K, évap. -5 °C : sortie -5.00 °C, flash 27.5%, effet frigorifique 146.67 kJ/kg
   sous-refr. 10 K, évap. -5 °C : sortie -5.00 °C, flash 23.9%, effet frigorifique 153.94 kJ/kg
   sous-refr.  0 K, évap.   5 °C : sortie  5.00 °C, flash 25.5%, effet frigorifique 145.08 kJ/kg
   sous-refr.  0 K, évap. -10 °C : sortie -10.00 °C, flash 33.8%, effet frigorifique 136.26 kJ/kg
   sous-refr.  0 K, évap. -25 °C : sortie -25.00 °C, flash 41.3%, effet frigorifique 127.04 kJ/kg

Lecture : en R134a, un tiers du liquide se vaporise dès le détendeur et ne
produit pas de froid. Chaque kelvin de sous-refroidissement rend environ
1,5 kJ/kg d'effet frigorifique (+10,5 % pour 10 K) ; descendre l'évaporation de
+5 à −25 °C en coûte 12 %. C'est le même effet frigorifique que celui de
l'évaporateur à surchauffe nulle (:ref:`evaporateur`).

Cas limite refusé : basse pression non imposée
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Expansion_Valve import Expansion_Valve

    v = Expansion_Valve.Object()
    v.Inlet.fluid = "R134a"
    v.Inlet.F = 1.0
    v.Inlet.P = 10e5
    v.Inlet.h = 256000          # liquide vers 40 °C
    # Outlet.P oublié
    try:
        v.calculate()
    except ValueError as erreur:
        print("Refusé :", type(erreur).__name__, "-", erreur)

Sortie réelle :

.. code-block:: text

   Refusé : MissingInputError - Détendeur : Outlet.P n'est pas renseigné.

Le message nomme l'entrée à renseigner. Une version plus ancienne affiche à la
place une erreur de CoolProp (``PropsSI(): incompatible function arguments``).

Pièges
~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Expansion_Valve import Expansion_Valve
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    # « Détente » vers une pression PLUS HAUTE que l'entrée
    v = Expansion_Valve.Object()
    v.Inlet.fluid = "R134a"
    v.Inlet.F = 1.0
    v.Inlet.P = 3.5e5
    v.Inlet.h = ThermoPropsSI("H", "P", 3.5e5, "T", 273.15, "R134a")
    v.Outlet.P = 10e5           # 10 bar en sortie pour 3,5 bar en entrée
    try:
        v.calculate()
    except ValueError as erreur:
        print("Refusé :", erreur)

Sortie réelle :

.. code-block:: text

   Refusé : Détendeur : pression de sortie 10 bar supérieure à l'entrée 3.5 bar.

* **Une pression de sortie plus haute que l'entrée est refusée** depuis le
  10/12/2026. Avec une version plus ancienne, le modèle « détend » de 3,5 à
  10 bar sans message : vérifiez ``Outlet.P < Inlet.P``.
* **Le titre de sortie n'est pas publié** : ni ``df`` ni ``Outlet`` ne portent
  ``Q`` ; calculez-le comme dans la variante.
* **Q_exp vaut toujours 0** : c'est la définition d'une détente
  isenthalpique, pas un résultat de calcul. La perte du détendeur se lit dans
  le gaz de flash, pas dans ``Q_exp``.

.. _validation_detendeur:

Validation chiffrée : calorimètre à laminage, Moran et al., Example 5.9
-----------------------------------------------------------------------

**Résultat.** Le détendeur retrouve la sortie d'un calorimètre à laminage
publié : 249,4 °F pour 250, enthalpie 1 168,5 Btu/lb pour 1 168,8.

**Source** (relue) : M. J. Moran *et al.*, *Introduction to Thermal Systems
Engineering*, Wiley, 2003, **Example 5.9 « Measuring Steam Quality »,
p. 115-116**. Vapeur humide à 300 lbf/in² laminée jusqu'à 14,7 lbf/in² ; la
sortie mesurée (250 °F) donne un titre de 0,957.

**Montage.** Le livre remonte de la sortie au titre ; ici on impose le titre
publié à l'entrée et on compare la sortie calculée.

.. code-block:: python

    from ThermodynamicCycles.Expansion_Valve import Expansion_Valve
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    # Moran et al. (2003), Example 5.9 p. 115-116 : calorimètre à laminage sur une conduite de
    # vapeur à 300 lbf/in² ; la vapeur sort à 14,7 lbf/in² et 250 °F. Titre publié : 0,957.
    # Ici le sens est inversé : on impose le titre publié et on retrouve la sortie.
    PSI = 6894.757
    P1, P2 = 300 * PSI, 14.7 * PSI
    ev = Expansion_Valve.Object()
    ev.Inlet.fluid, ev.Inlet.F = "water", 1.0
    ev.Inlet.P = P1
    ev.Inlet.h = ThermoPropsSI("H", "P", P1, "Q", 0.957, "water")
    ev.Outlet.P = P2
    ev.calculate()

    T2_F = (ev.Outlet.T - 273.15) * 9 / 5 + 32
    print(f"Sortie : {T2_F:.1f} °F (publié 250), {ev.Outlet.T - 273.15:.1f} °C")
    print(f"h2 = h1 : {ev.Outlet.h / 2326:.1f} Btu/lb (publié 1168.8)")
    print(f"État de sortie : {'vapeur surchauffée' if ev.Outlet.T > ThermoPropsSI('T', 'P', P2, 'Q', 1, 'water') else 'diphasique'}")

Sortie réelle :

.. code-block:: text

    Sortie : 249.4 °F (publié 250), 120.8 °C
    h2 = h1 : 1168.5 Btu/lb (publié 1168.8)
    État de sortie : vapeur surchauffée

**Pourquoi 0,6 °F d'écart.** Le titre publié est arrondi à trois chiffres :
0,001 de titre vaut environ 0,8 Btu/lb, soit l'écart observé.

**Consigne.** Le détendeur sert aussi hors du froid : vapeur, gaz naturel,
tout fluide CoolProp. La sortie peut être surchauffée, comme ici.

.. admonition:: Validation : Moran et al. 2003, Example 5.9 p. 115-116, relu
   :class: validation

   **Source** : Moran et al., *Introduction to Thermal Systems Engineering*, 2003.
   **Montage** : eau, 300 → 14,7 lbf/in², titre d'entrée 0,957 imposé.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Sortie (°F)
        - 250
        - 249.4
        - −0,6 °F
      * - h2 = h1 (Btu/lb)
        - 1168,8
        - 1168.5
        - −0,03 %

   **Conclusion.** Détente isenthalpe validée (détail :
   :ref:`validation_detendeur`). Les distributeurs directionnels ne font que
   recopier l'état : aucune valeur publiée à confronter.

.. _directional_control:

Distributeurs directionnels (``DirectionalControl``)
----------------------------------------------------

Les distributeurs directionnels sont des **vannes de routage** (portage
Modelica ``DirectionalControl``). Ils ne modifient ni l'enthalpie ni la pression :
ils **recopient** l'état d'un port source vers un port destination selon un état
logique ``u``. Chaque modèle nomme ses ports d'après la convention hydraulique
standard :

- **P** : pression / alimentation (supply, en provenance de la pompe) ;
- **T** : retour réservoir (tank) ;
- **A**, **B** : ports utilisateur (côté actionneur).

Le routage transmet ``fluid``, ``P``, ``h`` et ``F`` du port source au port
destination ; le port non actif n'est pas alimenté. Le résultat est résumé dans
``df`` (dont la clé ``route`` donne le chemin actif).

.. figure:: ../images/schema_distributeurs_routage.svg
   :alt: Cases de position des distributeurs DCV 3/2, 4/2 et 4/3 centre fermé, avec leurs chemins
   :align: center
   :width: 652px

   Les chemins actifs pour chaque valeur de ``u``, tels que ``route`` les rend après
   ``calculate()`` (vérifiés par exécution des trois modèles). Une case par position, à la
   manière d'un symbole de distributeur.

.. _dcv_3_2:

DCV 3/2 — 3 voies, 2 positions (``DCV_3_2``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Rôle** : sélectionner l'une de deux sources d'alimentation alternatives (P ou T)
vers un port commun A, piloté par un booléen ``u``.

**Ports** : ``Inlet_P`` et ``Inlet_T`` (deux entrées alternatives), ``Outlet_A``
(sortie commune). Type ``FluidPort``.

**Routage** (état logique ``u`` booléen) :

.. list-table::
   :header-rows: 1
   :widths: 20 30 50

   * - ``u``
     - Chemin (``route``)
     - Description
   * - ``False`` (repos)
     - ``P -> A``
     - ``Outlet_A`` alimenté par ``Inlet_P`` ; T isolé.
   * - ``True`` (activé)
     - ``T -> A``
     - ``Outlet_A`` alimenté par ``Inlet_T`` ; P isolé.

Le port actif recopie ``fluid``, ``P``, ``h`` et ``F`` vers ``Outlet_A`` (si le
débit source est ``None``, il est ramené à ``0.0``).

.. list-table:: Attributs (``__init__``)
   :header-rows: 1
   :widths: 22 20 58

   * - Attribut
     - Type / défaut
     - Description
   * - ``Inlet_P``
     - ``FluidPort``
     - Entrée alimentation P.
   * - ``Inlet_T``
     - ``FluidPort``
     - Entrée alternative T (retour réservoir).
   * - ``Outlet_A``
     - ``FluidPort``
     - Sortie commune (port utilisateur).
   * - ``u``
     - ``bool`` = ``False``
     - État logique : ``False`` → P→A, ``True`` → T→A.
   * - ``Timestamp``
     - ``None``
     - Horodatage optionnel (repris dans ``df``).
   * - ``df``
     - ``DataFrame``
     - Synthèse : ``Timestamp``, ``route``, ``u``, ``F_kgs``, ``P_bar``.

.. code-block:: python

    from ThermodynamicCycles.DirectionalControl import DCV_3_2

    v = DCV_3_2.Object()
    v.Inlet_P.fluid = "water"; v.Inlet_P.P = 3e5; v.Inlet_P.h = 1.0e5; v.Inlet_P.F = 1.2
    v.Inlet_T.fluid = "water"; v.Inlet_T.P = 3e5; v.Inlet_T.h = 0.8e5; v.Inlet_T.F = 0.5

    v.u = False        # False : P -> A
    v.calculate()
    print(v.df)        # route = "P->A"

Sortie réelle :

.. code-block:: text

             DCV_3_2
   Timestamp    None
   route        P->A
   u           False
   F_kgs         1.2
   P_bar         3.0

.. _dcv_4_2:

DCV 4/2 — 4 voies, 2 positions (``DCV_4_2``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Rôle** : distributeur d'actionneur (vérin double effet). Il route
**deux paires** de ports simultanément selon ``u`` — un chemin alimentation
(P→actionneur) et un chemin retour (actionneur→T). Pas de mélange : chaque chemin
est indépendant.

**Ports** : ``Inlet_P`` (alimentation), ``Outlet_T`` (retour réservoir),
``port_A`` et ``port_B`` (ports utilisateur côté actionneur, dont le sens dépend
de ``u``). Type ``FluidPort``.

**Routage** (état logique ``u`` booléen) :

.. list-table::
   :header-rows: 1
   :widths: 20 30 50

   * - ``u``
     - Chemin (``route``)
     - Description
   * - ``False``
     - ``P->A, B->T``
     - P alimente ``port_A`` (sortie) ; ``port_B`` (entrée) revient vers T.
       Vérin qui s'étend.
   * - ``True``
     - ``P->B, A->T``
     - P alimente ``port_B`` (sortie) ; ``port_A`` (entrée) revient vers T.
       Vérin qui se rétracte.

Selon ``u``, le port alimenté (A ou B) recopie l'état de ``Inlet_P`` ; le port de
retour recopie son état vers ``Outlet_T`` (débit ``None`` ramené à ``0.0``).

.. list-table:: Attributs (``__init__``)
   :header-rows: 1
   :widths: 22 20 58

   * - Attribut
     - Type / défaut
     - Description
   * - ``Inlet_P``
     - ``FluidPort``
     - Alimentation (supply, côté pompe).
   * - ``Outlet_T``
     - ``FluidPort``
     - Retour réservoir.
   * - ``port_A``
     - ``FluidPort``
     - Port utilisateur A (entrée ou sortie selon ``u``).
   * - ``port_B``
     - ``FluidPort``
     - Port utilisateur B (entrée ou sortie selon ``u``).
   * - ``u``
     - ``bool`` = ``False``
     - ``False`` → P→A, B→T ; ``True`` → P→B, A→T.
   * - ``Timestamp``
     - ``None``
     - Horodatage optionnel.
   * - ``df``
     - ``DataFrame``
     - Synthèse : ``Timestamp``, ``route``, ``u``, ``F_supply_kgs``.

.. code-block:: python

    from ThermodynamicCycles.DirectionalControl import DCV_4_2

    v = DCV_4_2.Object()
    v.Inlet_P.fluid = "oil"; v.Inlet_P.P = 150e5; v.Inlet_P.h = 1.0e5; v.Inlet_P.F = 0.3
    v.port_B.fluid = "oil"; v.port_B.P = 2e5; v.port_B.h = 0.9e5; v.port_B.F = 0.3

    v.u = False        # P -> A (alimentation), B -> T (retour)
    v.calculate()
    print(v.df)        # route = "P->A, B->T"

Sortie réelle :

.. code-block:: text

                    DCV_4_2
   Timestamp           None
   route         P->A, B->T
   u                  False
   F_supply_kgs         0.3

.. _dcv_4_3_b:

DCV 4/3 centre fermé B — 4 voies, 3 positions (``DCV_4_3_B``)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Rôle** : distributeur d'actionneur à **trois positions** avec un centre de type B
(**centre fermé** : tous les ports bloqués en position neutre). Piloté par un
entier ``u`` dans :math:`\{-1, 0, +1\}`.

**Ports** : ``Inlet_P`` (alimentation), ``Outlet_T`` (retour), ``port_A`` et
``port_B`` (côté actionneur). Type ``FluidPort``.

**Routage** (état logique ``u`` entier) :

.. list-table::
   :header-rows: 1
   :widths: 15 30 55

   * - ``u``
     - Chemin (``route``)
     - Description
   * - ``+1``
     - ``P->A, B->T``
     - Mouvement direct : P alimente A, B revient vers T.
   * - ``0``
     - ``centre bloque``
     - Centre fermé (type B) : ``port_A.F = port_B.F = Outlet_T.F = 0.0``.
       Aucun transfert.
   * - ``-1``
     - ``P->B, A->T``
     - Mouvement inverse : P alimente B, A revient vers T.

En position neutre (``u = 0``), seuls les débits sont forcés à ``0.0`` (tous les
ports bloqués). Dans les positions ``+1`` / ``-1``, le routage recopie ``fluid``,
``P``, ``h`` et ``F`` comme pour le DCV 4/2.

.. list-table:: Attributs (``__init__``)
   :header-rows: 1
   :widths: 22 20 58

   * - Attribut
     - Type / défaut
     - Description
   * - ``Inlet_P``
     - ``FluidPort``
     - Alimentation.
   * - ``Outlet_T``
     - ``FluidPort``
     - Retour réservoir.
   * - ``port_A``
     - ``FluidPort``
     - Port utilisateur A.
   * - ``port_B``
     - ``FluidPort``
     - Port utilisateur B.
   * - ``u``
     - ``int`` = ``0``
     - ``+1`` → P→A, B→T ; ``0`` → centre fermé ; ``-1`` → P→B, A→T.
   * - ``Timestamp``
     - ``None``
     - Horodatage optionnel.
   * - ``df``
     - ``DataFrame``
     - Synthèse : ``Timestamp``, ``route``, ``u``, ``F_supply_kgs``.

.. code-block:: python

    from ThermodynamicCycles.DirectionalControl import DCV_4_3_B

    v = DCV_4_3_B.Object()
    v.Inlet_P.fluid = "oil"; v.Inlet_P.P = 150e5; v.Inlet_P.h = 1.0e5; v.Inlet_P.F = 0.3
    v.port_B.fluid = "oil"; v.port_B.P = 2e5; v.port_B.h = 0.9e5; v.port_B.F = 0.3

    v.u = 1            # P -> A, B -> T (mouvement direct)
    v.calculate()
    print(v.df)        # route = "P->A, B->T"

    v.u = 0            # centre fermé : tous débits nuls
    v.calculate()
    print(v.df)        # route = "centre bloque"

Sortie réelle :

.. code-block:: text

                  DCV_4_3_B
   Timestamp           None
   route         P->A, B->T
   u                      1
   F_supply_kgs         0.3
                     DCV_4_3_B
   Timestamp              None
   route         centre bloque
   u                         0
   F_supply_kgs            0.3

.. note::
   Les distributeurs directionnels sont des modèles de **routage logique** : ils
   n'appliquent aucune perte de charge ni loi :math:`K_v`. Pour un réglage
   hydraulique avec perte de charge et autorité, voir la :ref:`valve_3_voies`.


.. _servovalve_scene:

La scène livrée : choisir une servovalve de catalogue
-----------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Distributeur servovalve (Guillon 1991 TI B 6071)**. Quatre nœuds : deux sources
(vérin et retour), la **servovalve** (op 650) et une note.

C'est la seule scène du guide qui traite le distributeur comme un **organe de
catalogue** et non comme un routage logique : elle répond à la question que pose
tout hydraulicien — *quelle servovalve commander ?*

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 26 22 52

   * - Paramètre
     - Valeur
     - Sens
   * - Source « haute pression »
     - 150 bar, 40 °C, 0,15 kg/s
     - ce que l'installation peut fournir
   * - Source « retour vérin »
     - **10 bar**, 40 °C, 0,15 kg/s
     - la contre-pression, à ne pas oublier
   * - Servovalve ``qn``
     - **300 cm³/s**
     - le débit **du catalogue**, sous 200 bar
   * - Servovalve ``dpn``
     - **200 bar**
     - la chute de pression **nominale** du catalogue
   * - Servovalve ``force``
     - **900 N** (en unités CGS : 900)
     - la charge sur le vérin
   * - Servovalve ``section``
     - **10 cm²**
     - la section utile du vérin
   * - Servovalve ``choice_route``
     - *P-A / B-T*
     - vérin en extension

**Paramètres et valeurs de la scène livrée** (relevé du 07/12/2026) :

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   Haute pression (10)  t_eff = 40,000 °C   p_eff = 150,000 bar
   Retour vérin   (10)  t_eff = 40,000 °C   p_eff =  10,000 bar
   Servovalve     (650) dpdispo = 50,000    (bar)
                        qdispo  = 150,00    (cm3/s)
                        vverin  = 15,000    (cm/s)
                        active  = A
                        supply  = 0,1500    (kg/s)
                        return  = 0,1500    (kg/s)

**Le calcul, refait à la main, en trois lignes.** C'est là que la scène est
pédagogique : elle fait le raisonnement d'un bureau d'études.

.. code-block:: text

   charge ramenee en pression : F/S = 900 / 10 = 90 bar
   dp disponible  : 150 - 10 - 90 =     50 bar   (et non 140 !)
   debit obtenu   : 300 x racine(50/200) = 150 cm3/s
   vitesse verin  : 150 / 10 =           15 cm/s, soit 150 mm/s

**Les trois pièges que ce calcul met à jour.**

**1. La contre-pression se retire, l'effort aussi.** Un débutant prend 150 bar
pour la chute de pression de la servovalve. Il y a **deux** soustractions à faire :
le retour (10 bar) et, surtout, **l'effort de la charge divisé par la section** —
90 bar, l'essentiel du total. Confondre les deux fait croire à **140 bar**
disponibles au lieu de **50**, soit un débit surestimé de **67 %**
(√(140/50) = 1,67).

**2. Le catalogue ne donne jamais le débit au point de fonctionnement.** Il donne
`qn` sous `dpn` (300 cm³/s sous 200 bar). Le débit réel suit une racine : ici la
moitié seulement, **150 cm³/s**. C'est la loi d'orifice de Guillon
(§ 1.1.1) : *Q = Qn·√(Δp/Δpn)*.

**3. Les unités de la scène sont en CGS.** `vverin = 15,000` est en **cm/s**
(150 mm/s), pas en mm/s ni en m/s. La cohérence est respectée de bout en bout —
force en N avec section en cm², débit en cm³/s, vitesse en cm/s — mais un lecteur
pressé qui lit « 15 » comme des mm/s se trompe d'un facteur 10.

**À retenir pour un choix de matériel** : si l'on voulait les **150 mm/s**
avec cette charge, il faudrait une servovalve de
**300 × √(200/50) = 600 cm³/s** au catalogue — le double. C'est exactement la
démarche inverse que propose ``debit_nominal_requis`` dans le module.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La scène illustre la **loi d'orifice d'un distributeur de catalogue** ; elle ne
   valide pas un dimensionnement de vérin. Elle ne modélise ni les fuites internes,
   ni la dynamique du tiroir, ni la compressibilité de l'huile — pour cela, il faut
   un modèle de servovalve à deux étages, hors du périmètre de ce module.


