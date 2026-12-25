.. _raccords_fittings:

Raccords — Fittings
===================

Le module ``ThermodynamicCycles.Fittings`` fournit trois raccords de
**répartition et de mélange de débit**, transposés des modèles Modelica
``Fittings.*``. Contrairement aux :ref:`singularités hydrauliques
<coudes_tes_singularites>` (coudes, tés, rétrécissements…), **ces raccords ne
modélisent AUCUNE perte de charge** : les ports partagent la même pression
(:math:`p_a = p_b = p_c`). Il n'y a donc **pas de coefficient** :math:`\xi`
**ni de loi** :math:`\Delta P`. Les raccords se limitent aux bilans de masse et
d'énergie (mélange enthalpique, séparation liquide/vapeur, division de débit).

.. figure:: ../images/schema_raccords.svg
   :alt: Trois raccords — Mixer (deux entrées vers une), Splitter (une entrée
         vers deux selon un ratio), Separator_Simple (séparation
         liquide/vapeur selon le titre)
   :width: 100%
   :align: center

   Trois raccords, trois topologies. Le **Mixer** additionne deux débits et
   mélange les enthalpies ; le **Splitter** divise un débit selon un ratio sans
   toucher aux propriétés ; le **Separator_Simple** sépare selon le titre
   d'entrée.

   La règle commune est en bas : :math:`p_a = p_b = p_c`. Ce sont des raccords
   de **topologie**, pas de résistance — à ne pas confondre avec les
   :ref:`singularités hydrauliques <coudes_tes_singularites>`, qui ont, elles,
   un :math:`\xi` et une loi :math:`\Delta P`.


Chaque raccord expose une classe ``Object`` avec une méthode ``calculate()`` et
alimente un ``DataFrame`` pandas ``.df`` pour le reporting. Les connecteurs sont
des ``FluidPort`` reliés par ``Fluid_connect``.

Vue d'ensemble
--------------

.. list-table::
   :header-rows: 1
   :widths: 22 18 60

   * - Classe
     - Ports
     - Rôle
   * - ``Fittings.Mixer``
     - 2 entrées → 1 sortie
     - **Mélangeur** : additionne deux débits et mélange leurs enthalpies.
   * - ``Fittings.Splitter``
     - 1 entrée → 2 sorties
     - **Répartiteur** : divise un débit selon un ratio, propriétés inchangées.
   * - ``Fittings.Separator_Simple``
     - 1 entrée → 2 sorties
     - **Séparateur** liquide/vapeur statique : sépare selon le titre d'entrée.

Mixer -- mélangeur 2 entrées / 1 sortie
---------------------------------------

Mélange deux flux (``Inlet_a``, ``Inlet_b``) en une sortie ``Outlet``, sans
perte de charge. Le calcul est celui de :ref:`ThermodynamicCycles.Mixer
<melangeur>`, avec la pression de l'entrée a.

**Équations** (d'après ``Fittings.Mixer`` Modelica) :

.. math::

   p_a = p_b = p_c

.. math::

   F_c = F_a + F_b \qquad\text{(bilan de masse)}

.. math::

   h_c = \frac{F_a\,h_a + F_b\,h_b}{F_c} \qquad\text{(bilan d'énergie)}

La pression de sortie est prise sur ``Inlet_a`` (les trois ports sont censés
avoir la même pression). Le fluide de sortie est ``Inlet_a.fluid`` (ou
``Inlet_b.fluid`` à défaut). **Cas dégénéré** : si :math:`F_c \le 0`, la sortie
est propagée sans flux (``Outlet.F = 0``). La température ``T_degC`` est
recalculée à partir de :math:`(P, h)` de la sortie pour le reporting.

**Connecteurs**

.. list-table::
   :header-rows: 1
   :widths: 25 20 55

   * - Attribut
     - Type
     - Description
   * - ``Inlet_a``
     - ``FluidPort``
     - Entrée A (port_a)
   * - ``Inlet_b``
     - ``FluidPort``
     - Entrée B (port_b)
   * - ``Outlet``
     - ``FluidPort``
     - Sortie mélangée (port_c)

**Paramètres / attributs** (issus de ``__init__``)

.. list-table::
   :header-rows: 1
   :widths: 22 18 60

   * - Attribut
     - Défaut
     - Description
   * - ``Timestamp``
     - ``None``
     - Horodatage optionnel pour le reporting.
   * - ``T_degC``
     - ``None``
     - **Sortie** : température de mélange (°C), calculée.
   * - ``df``
     - ``[]``
     - **Sortie** : ``DataFrame`` de résultats (fluid, F_a, F_b, F_c, Ta, Tb, Tc).

Splitter -- répartiteur 1 entrée / 2 sorties
--------------------------------------------

Divise le débit d'entrée ``Inlet`` en deux sorties selon un ``Ratio`` (fraction
dirigée vers ``Outlet_b``), sans perte de charge et sans changer les propriétés
thermodynamiques.

**Équations** (d'après ``Fittings.Splitter`` Modelica) :

.. math::

   F_b = \text{Ratio}\cdot F_a \qquad F_c = (1-\text{Ratio})\cdot F_a

.. math::

   h_b = h_c = h_a \qquad p_b = p_c = p_a

Le ``Ratio`` est validé dans :math:`[0,1]` ; une valeur hors bornes lève une
``ValueError``. Fluide, pression et enthalpie sont propagés identiquement sur
les deux sorties.

**Connecteurs**

.. list-table::
   :header-rows: 1
   :widths: 25 20 55

   * - Attribut
     - Type
     - Description
   * - ``Inlet``
     - ``FluidPort``
     - Entrée (port_a)
   * - ``Outlet_b``
     - ``FluidPort``
     - Sortie 1, fraction ``Ratio`` du débit (port_b)
   * - ``Outlet_c``
     - ``FluidPort``
     - Sortie 2, fraction ``1 - Ratio`` (port_c)

**Paramètres / attributs** (issus de ``__init__``)

.. list-table::
   :header-rows: 1
   :widths: 22 18 60

   * - Attribut
     - Défaut
     - Description
   * - ``Timestamp``
     - ``None``
     - Horodatage optionnel.
   * - ``Ratio``
     - ``0.5``
     - **Entrée** : fraction du débit dirigée vers ``Outlet_b`` (0..1).
   * - ``F_b``
     - ``None``
     - **Sortie** : débit vers ``Outlet_b`` (kg/s).
   * - ``F_c``
     - ``None``
     - **Sortie** : débit vers ``Outlet_c`` (kg/s).
   * - ``df``
     - ``[]``
     - **Sortie** : ``DataFrame`` (fluid, F_in, F_b, F_c, Ratio, T_degC).

Separator_Simple -- séparateur liquide/vapeur statique
------------------------------------------------------

Sépare un flux diphasique d'entrée ``Inlet`` en une sortie liquide saturée
``Outlet_liquid`` et une sortie vapeur saturée ``Outlet_vapor``, à la pression
d'entrée (pas de perte de charge).

**Équations** (d'après ``Fittings.Separator_Simple`` Modelica) :

.. math::

   x = \frac{h_{in} - h_{liq}(p)}{h_{vap}(p) - h_{liq}(p)}
   \quad\text{borné à } [0,1]

.. math::

   F_{vapeur} = x\,F_{in} \qquad F_{liquide} = (1-x)\,F_{in}

.. math::

   h_{liquide} = h_{liq}(p)\;(Q{=}0) \qquad h_{vapeur} = h_{vap}(p)\;(Q{=}1)

Le titre vapeur :math:`x` est calculé à partir de l'enthalpie d'entrée et des
enthalpies de saturation (``ThermoPropsSI`` avec ``Q=0`` et ``Q=1``). Un titre
hors de :math:`[0,1]` (entrée monophasique) lève ``SinglePhaseInletError`` — il
était écrêté en silence jusqu'au 28/09/2026. Les deux sorties portent respectivement le liquide
saturé et la vapeur saturée à la pression d'entrée. ``T_sat_degC`` est la
température de saturation à cette pression.

**Connecteurs**

.. list-table::
   :header-rows: 1
   :widths: 25 20 55

   * - Attribut
     - Type
     - Description
   * - ``Inlet``
     - ``FluidPort``
     - Entrée diphasique (port_a)
   * - ``Outlet_liquid``
     - ``FluidPort``
     - Liquide saturé (port_b)
   * - ``Outlet_vapor``
     - ``FluidPort``
     - Vapeur saturée (port_c)

**Paramètres / attributs** (issus de ``__init__``)

.. list-table::
   :header-rows: 1
   :widths: 22 18 60

   * - Attribut
     - Défaut
     - Description
   * - ``Timestamp``
     - ``None``
     - Horodatage optionnel.
   * - ``x``
     - ``None``
     - **Sortie** : titre vapeur à l'entrée (0..1).
   * - ``h_liquid``
     - ``None``
     - **Sortie** : enthalpie du liquide saturé (J/kg).
   * - ``h_vapor``
     - ``None``
     - **Sortie** : enthalpie de la vapeur saturée (J/kg).
   * - ``T_sat_degC``
     - ``None``
     - **Sortie** : température de saturation (°C).
   * - ``df``
     - ``[]``
     - **Sortie** : ``DataFrame`` (fluid, F_in, x_in, F_liquid, F_vapor, Tsat, P_bar).

Exemple (mélangeur)
-------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Fittings import Mixer
    from ThermodynamicCycles.Connect import Fluid_connect

    # Deux sources d'eau à la même pression
    src_a = Source.Object(); src_a.fluid = "water"; src_a.Ti_degC = 80
    src_a.Pi_bar = 3.0; src_a.F = 2.0; src_a.calculate()

    src_b = Source.Object(); src_b.fluid = "water"; src_b.Ti_degC = 20
    src_b.Pi_bar = 3.0; src_b.F = 1.0; src_b.calculate()

    mix = Mixer.Object()
    Fluid_connect(mix.Inlet_a, src_a.Outlet)
    Fluid_connect(mix.Inlet_b, src_b.Outlet)
    mix.calculate()

    print("F_c = %.2f kg/s" % mix.Outlet.F)   # 3.00
    print("T_c = %.1f °C"  % mix.T_degC)       # ~60 °C (mélange 2:1)

Sortie réelle :

.. code-block:: text

   F_c = 3.00 kg/s
   T_c = 60.0 °C

.. _validation_mixer_cengel:

Validation chiffrée : mélangeur, Çengel Ex. 6-9
-----------------------------------------------

**Résultat.** Le mélangeur retrouve la température de sortie publiée :
110,00 °F pour 110 °F.

**Source** (relue) : Y. A. Çengel, *Introduction to Thermodynamics and Heat
Transfer*, 2ᵉ éd., McGraw-Hill, 2008, **Exemple 6-9, p. 221** : douche à
20 psia, eau chaude à 140 °F et froide à 50 °F ; pour sortir à 110 °F, le
rapport des débits chaud/froid vaut y = 2,0. On impose y = 2 et on lit la
température.

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Fittings import Mixer
    from ThermodynamicCycles.Connect import Fluid_connect

    # Çengel 2008, Exemple 6-9 p. 221 : douche à 20 psia, eau chaude 140 °F et froide
    # 50 °F, rapport de débits chaud/froid y = 2,0 publié pour sortir à 110 °F.
    F_to_C = lambda f: (f - 32) / 1.8
    P_bar = 20 * 0.0689476                 # 20 psia

    chaud = Source.Object(); chaud.fluid = "water"; chaud.Ti_degC = F_to_C(140)
    chaud.Pi_bar = P_bar; chaud.F = 2.0; chaud.calculate()
    froid = Source.Object(); froid.fluid = "water"; froid.Ti_degC = F_to_C(50)
    froid.Pi_bar = P_bar; froid.F = 1.0; froid.calculate()

    mix = Mixer.Object()
    Fluid_connect(mix.Inlet_a, chaud.Outlet)
    Fluid_connect(mix.Inlet_b, froid.Outlet)
    mix.calculate()

    T_F = mix.T_degC * 1.8 + 32
    print(f"T_melange_F {T_F:.2f}   (publié 110)")
    print(f"F_sortie {mix.Outlet.F:.3f}   (2 + 1 kg/s)")

Sortie réelle :

.. code-block:: text

    T_melange_F 110.00   (publié 110)
    F_sortie 3.000   (2 + 1 kg/s)

**Pourquoi exact.** Le livre assimile chaque courant au liquide saturé à sa
température (h_f) ; le modèle prend l'eau comprimée à 20 psia (CoolProp). À
cette pression, la différence d'enthalpie est sous 0,01 % : sans effet sur le
résultat.

Exemple (répartiteur)
---------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Fittings import Splitter
    from ThermodynamicCycles.Connect import Fluid_connect

    src = Source.Object(); src.fluid = "water"; src.Ti_degC = 15
    src.Pi_bar = 3.0; src.F = 4.0; src.calculate()

    split = Splitter.Object()
    split.Ratio = 0.25                 # 25 % vers Outlet_b
    Fluid_connect(split.Inlet, src.Outlet)
    split.calculate()

    print("F_b = %.2f kg/s" % split.F_b)   # 1.00
    print("F_c = %.2f kg/s" % split.F_c)   # 3.00

Sortie réelle :

.. code-block:: text

   F_b = 1.00 kg/s
   F_c = 3.00 kg/s

Exemple (séparateur)
--------------------

Du R134a liquide saturé à 10 bar a été détendu jusqu'à 3 bar (détente
isenthalpe) : quelle part ressort en vapeur ? Le séparateur
``ThermodynamicCycles.Fittings.Separator_Simple`` reçoit l'état diphasique
directement sur son port d'entrée (une ``Source`` ne sait pas produire un état
diphasique, elle part d'une température).

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Fittings import Separator_Simple

    sep = Separator_Simple.Object()
    sep.Inlet.fluid = "R134a"
    sep.Inlet.P = 3e5                                        # Pa
    sep.Inlet.h = PropsSI("H", "P", 10e5, "Q", 0, "R134a")   # h du liquide à 10 bar
    sep.Inlet.F = 0.5                                        # kg/s
    sep.calculate()

    def bilan_energie(s):
        """Entrée moins sorties, en W : nul si l'énergie est conservée."""
        return (s.Inlet.F * s.Inlet.h - s.Outlet_liquid.F * s.Outlet_liquid.h
                - s.Outlet_vapor.F * s.Outlet_vapor.h)

    print(f"Titre d'entrée x = {sep.x:.3f}")
    print(f"Liquide : {sep.Outlet_liquid.F:.3f} kg/s ; vapeur : {sep.Outlet_vapor.F:.3f} kg/s")
    print(f"Tsat = {sep.T_sat_degC:.2f} °C")
    print(f"Écart de bilan d'énergie : {abs(bilan_energie(sep)):.1f} W")

Sortie réelle :

.. code-block:: text

   Titre d'entrée x = 0.276
   Liquide : 0.362 kg/s ; vapeur : 0.138 kg/s
   Tsat = 0.67 °C
   Écart de bilan d'énergie : 0.0 W

La détente vaporise 27,6 % du débit : 0,138 kg/s de vapeur « flash » qui ne
produira pas de froid à l'évaporateur. Tant que l'entrée est diphasique, le
bilan d'énergie est fermé.

Paramètres à personnaliser (séparateur)
---------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 20 50 18 12

   * - Entrée
     - Effet
     - Plage usuelle
     - Unité
   * - ``Inlet.fluid``
     - Fluide, nom CoolProp (``R134a``, ``R744``, ``water``…)
     - corps pur
     - —
   * - ``Inlet.P``
     - Pression du ballon : fixe :math:`T_{sat}` et les deux enthalpies de
       saturation
     - sous la pression critique
     - Pa
   * - ``Inlet.h``
     - Enthalpie d'entrée : fixe le titre :math:`x`
     - entre :math:`h_{liq}` et :math:`h_{vap}`
     - J/kg
   * - ``Inlet.F``
     - Débit d'entrée, partagé en :math:`x F` et :math:`(1-x) F`
     - —
     - kg/s

Le modèle n'a **aucun paramètre propre** : tout se règle sur le port d'entrée.

Variante : une entrée qui n'est pas diphasique
----------------------------------------------

.. code-block:: python

    # variante : R134a liquide sous-refroidi à −20 °C sous 3 bar (Tsat = 0,67 °C)
    sep2 = Separator_Simple.Object()
    sep2.Inlet.fluid = "R134a"
    sep2.Inlet.P = 3e5
    sep2.Inlet.h = PropsSI("H", "P", 3e5, "T", 273.15 - 20, "R134a")
    sep2.Inlet.F = 0.5
    try:
        sep2.calculate()
    except Separator_Simple.SinglePhaseInletError as refus:
        print("Refus :", refus)
    print("Sorties publiées :", sep2.Outlet_liquid.F, sep2.Outlet_vapor.F)

Sortie réelle :

.. code-block:: text

   Refus : Separator_Simple : entree liquide sous-refroidi (titre -0.1374 hors de [0, 1] ; h = 173688.3 J/kg, saturation 200903.5 / 398995.1 J/kg a 3 bar). Rien a separer : ecreter le titre renverrait un etat sature et fausserait le bilan d'energie de +1.361e+04 W.
   Sorties publiées : None None

**Le séparateur refuse une entrée monophasique** (depuis le 28/09/2026). Il
écrêtait auparavant le titre à 0 et faisait sortir tout le débit en liquide
**saturé**, donc réchauffé de −20 °C à 0,67 °C sans aucun apport : 13,6 kW
créés sans le signaler. Symétriquement, une vapeur surchauffée est refusée
(elle ressortait en vapeur saturée et perdait de l'énergie). Le message chiffre
l'écart qu'aurait produit l'écrêtage ; aucune sortie n'est publiée.

Pièges (séparateur)
-------------------

- **Entrée monophasique refusée** (variante ci-dessus) : une entrée
  sous-refroidie ou surchauffée lève ``Separator_Simple.SinglePhaseInletError``
  (sous-classe de ``ValueError``). Seul l'arrondi d'une enthalpie calculée
  exactement à saturation (écart de titre < 1e-9) est absorbé. Dans une chaîne
  où l'entrée peut sortir du dôme, rattrapez l'exception.
- **Températures des sorties non calculées** : les ports ``Outlet_liquid`` et
  ``Outlet_vapor`` reçoivent ``P``, ``h`` et ``F`` mais leur ``T`` reste
  ``None`` ; la température commune est ``sep.T_sat_degC``.
- **Pas de perte de charge ni de rendement de séparation** : la séparation est
  parfaite (aucun primage de liquide dans la vapeur).

**Même modèle que le ballon de flash.** ``Separator_Simple.Object`` est ``FlashTank.Object`` réglé sur
``P_flash = None`` (pression d'entrée) et ``single_phase = "refuse"`` : mêmes bilans, mêmes valeurs,
``Separator_Simple.SinglePhaseInletError`` est ``FlashTank.SinglePhaseInletError``. Nom, ports, ``df`` et messages
inchangés. Exemple, validation et nœud unique : :ref:`option single_phase <flashtank_single_phase>`.

Pour une détente **et** une séparation dans le même appareil, voir la
:ref:`bouteille flash <flashtank>` ; pour un mélange de plusieurs constituants,
le :ref:`flash multi-constituants <flash_multiconstituants>`.

.. _purgeur_vapeur:

Purgeur de vapeur en ligne (``ThermodynamicCycles.Hydraulic.SteamTrap``)
------------------------------------------------------------------------

Rôle
~~~~

Un réseau vapeur transporte de la vapeur **humide** : la condensation des
parois se forme dans les points bas. Le purgeur évacue ce condensat **sans
laisser fuir la vapeur vive**. Il se place **en ligne**, entre deux tronçons :

.. code-block:: text

   Inlet (vapeur humide) --> [ purgeur ] --> Outlet (vapeur sèche qui continue)
                                  |
                                  v  Drain (condensat + fuite, à P_back)

Le modèle est un modèle de **comportement** : le matériel est donné (diamètre
d'orifice, contre-pression), le modèle rend les **débits**. Le
**dimensionnement** (capacité et facteur de sécurité) relève d'un modèle
distinct — design et bilan restent séparés.

Connecteurs
~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 22 20 58

   * - Port
     - Rôle
     - Contenu
   * - ``Inlet``
     - vapeur humide amont
     - ``fluid``, ``P`` (Pa), ``h`` (J/kg), ``F`` (kg/s)
   * - ``Outlet``
     - vapeur sèche qui continue
     - même ``P``, débit vapeur **moins** la fuite
   * - ``Drain``
     - retour condensat
     - ``P_back``, débit condensat **plus** la fuite

Équations
~~~~~~~~~

La séparation liquide/vapeur réutilise ``Fittings.Separator_Simple`` (aucune
duplication de code) : au titre d'entrée :math:`x`, on obtient
:math:`\dot m_{liq} = (1-x) F` et :math:`\dot m_{vap} = x F`.

La fuite d'un purgeur défaillant est une **détente isentropique** de la vapeur
saturée à travers l'orifice, jusqu'à la pression de col. CoolProp donne
:math:`s_1`, puis :

.. math::

   G(P) = \rho(P, s_1)\sqrt{2\left(h_1 - h(P, s_1)\right)}
   \qquad
   \dot m_{fuite} = G \cdot \frac{\pi d^2}{4} \cdot f

où :math:`G` est **maximisé sur la pression de col** (écoulement critique) et
pris à :math:`P_{back}` si la contre-pression dépasse la pression critique.
Aucune corrélation n'est recodée (pas de formule de Napier) : c'est CoolProp qui
fixe la thermodynamique.

États du purgeur
~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 24 22 54

   * - ``state``
     - Situation
     - Effet
   * - ``'ok'`` (défaut)
     - purgeur sain
     - condensat évacué, **aucune** vapeur vive ne passe
   * - ``'failed_open'``
     - bloqué ouvert
     - orifice entièrement ouvert : ``G · π d²/4``
   * - ``'leaking'``
     - fuite partielle
     - fraction ``leak_area_fraction`` de la section ouverte

``leak_estimate`` choisit l'hypothèse de fuite : ``'high'`` (vapeur seule dans
l'orifice) ou ``'low'`` (vapeur **freinée par le condensat**, estimation haute
divisée par 1,38 — rapport des deux estimations du tableau 14.1 de Taplin pour
1/8" et 1/2").

Paramètres
~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 24 18 58

   * - Attribut
     - Défaut
     - Description
   * - ``P_back``
     - *(requis)*
     - pression du retour condensat (Pa), **inférieure** à la ligne
   * - ``orifice_diameter``
     - ``None``
     - diamètre d'orifice (m) ; requis dès que ``state`` ≠ ``'ok'``
   * - ``state``
     - ``'ok'``
     - ``'ok'``, ``'failed_open'`` ou ``'leaking'``
   * - ``leak_area_fraction``
     - 1.0
     - part de l'orifice ouverte (état ``'leaking'``), dans [0, 1]
   * - ``leak_estimate``
     - ``'high'``
     - ``'high'`` ou ``'low'``

Sorties : ``x_in`` (titre d'entrée), ``condensate_flow`` (kg/s),
``leak_flow`` (kg/s de vapeur vive perdue), ``mass_flux`` (kg/s/m²),
``choked`` (écoulement critique atteint), et les trois ports renseignés.

Exemple
~~~~~~~

Vapeur humide à 100 psi (titre 95 %), 0,5 kg/s, purgeur de 1/8" **bloqué
ouvert**, retour condensat à la pression atmosphérique :

.. code-block:: python

    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI
    from ThermodynamicCycles.Hydraulic import SteamTrap

    t = SteamTrap.Object()
    P = 100.0 * 6894.757293168      # 100 psi
    t.Inlet.fluid = "Water"
    t.Inlet.P = P
    t.Inlet.F = 0.5                                 # kg/s
    t.Inlet.h = ThermoPropsSI("H", "P", P, "Q", 0.95, "Water")   # titre 95 %
    t.P_back = 1.013e5
    t.orifice_diameter = 0.003175   # 1/8 pouce
    t.state = "failed_open"         # purgeur bloqué ouvert
    t.calculate()

    print("condensat    : %.4f kg/s" % t.condensate_flow)
    print("fuite vapeur : %.6f kg/s" % t.leak_flow)
    print("flux massique: %.1f kg/s/m2" % t.mass_flux)

Sortie réelle :

.. code-block:: text

   condensat    : 0.0250 kg/s
   fuite vapeur : 0.007959 kg/s
   flux massique: 1005.3 kg/s/m2

Validation (Taplin 2014)
~~~~~~~~~~~~~~~~~~~~~~~~

Le modèle reproduit le tableau 14.1 p. 265 de Taplin,
*Boiler Plant and Distribution System Optimization Manual* (3e éd., 2014),
source enregistrée au registre des références : coût annuel de la vapeur perdue
par un purgeur ouvert à 100 psi. L'estimation **haute** est retrouvée à −0,4 %
(1/8") et −0,8 % (1/2") ; l'estimation **basse** (÷ 1,38) à moins de 1 % sur
les trois diamètres.

.. note::
   La valeur 1/4" **haute** du tableau (16 600 $) n'est pas reproduite : elle
   est incohérente avec la loi en :math:`d^2` que suivent ses deux voisines
   (et avec la valeur basse 9 250 = 4 × 2 300). Le modèle rend ~12 700 $. Cet
   écart de la source est **documenté**, pas corrigé en silence.

.. warning::
   Le modèle **refuse** plutôt que de deviner : contre-pression supérieure à la
   ligne, orifice manquant alors que le purgeur est déclaré défaillant, ou
   fuite calculée supérieure au débit de vapeur disponible — chaque cas lève
   ``SteamTrapError`` (sous-classe de ``ValueError``).

**Condensat seul à l'entrée** (échangeur qui condense toute la vapeur) : tout part par ``Drain`` à l'enthalpie
d'entrée, ``Outlet.F`` et ``leak_flow`` valent 0, même si le purgeur est déclaré défaillant.

Le nœud correspondant dans ``PyqtSimulator`` est le **nœud 709** ; pour la
séparation seule, voir le séparateur ci-dessus ; pour la détente **et** la
séparation, la :ref:`bouteille flash <flashtank>`.

.. admonition:: Validation : Çengel 2008 Ex. 6-9 p. 221 et Taplin 2014 Table 14.1, relus
   :class: validation

   **Sources** : Çengel, *Introduction to Thermodynamics and Heat Transfer*,
   2ᵉ éd., 2008 (mélangeur) ; Taplin, *Boiler Plant and Distribution System
   Optimization Manual*, 3ᵉ éd., 2014, Table 14.1 p. 265 (purgeur).
   **Montage** : douche, chaud/froid = 2 à 20 psia ; purgeur ouvert à 100 psi.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - T_melange_F
        - 110
        - 110.00
        - 0

   **Conclusion.** Mélangeur validé (détail : :ref:`validation_mixer_cengel`) ;
   purgeur retrouvé à −0,4 % (1/8") et −0,8 % (1/2") sur l'estimation haute,
   sauf la valeur 1/4" haute de la table, incohérente dans la source. Répartiteur et séparateur statique : pas de cas publié confronté.


