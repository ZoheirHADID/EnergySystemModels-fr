.. _fluid_source:

Source de fluide — Source
=========================

.. figure:: ../images/schema_source.svg
   :alt: Schéma de la source de fluide
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

Utilisation
-----------

.. code-block:: python

    from ThermodynamicCycles.Source import Source

    # Créer un objet Source
    SOURCE = Source.Object()

    # Paramètres d'entrée
    SOURCE.Pi_bar = 1.01325
    SOURCE.Ti_degC = 25          # température d'entrée obligatoire
    SOURCE.fluid = "air"
    SOURCE.F = 1                 # débit massique [kg/s]

    # Calcul
    SOURCE.calculate()

    # Résultats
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

Le DataFrame contient : la température d'entrée ``Ti_degC`` [°C], la pression
``Pi_bar`` [bar], les débits déclinés en Sm³/h, Nm³/h, m³/h, kg/h, kg/s, m³/s,
Sm³/s, et l'enthalpie de sortie ``Outlet.h`` [J/kg].

.. note::
   ``SOURCE.fluid``, ``SOURCE.Pi_bar`` et ``SOURCE.Ti_degC`` sont **obligatoires** :
   si l'un manque, ``calculate()`` lève ``Source.MissingInputError`` (une
   ``ValueError``) qui nomme l'entrée absente, par exemple « entrée(s)
   obligatoire(s) non renseignée(s) : Ti_degC ». Jusqu'à la version de la
   bibliothèque du 28/09/2026, l'absence de ``Ti_degC`` finissait en
   ``TypeError`` sur un ``None``.

Paramètres possibles
--------------------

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
   Pour la liste complète des fluides disponibles, consultez la documentation officielle de CoolProp : http://www.coolprop.org/fluid_properties/PurePseudoPure.html

**Types de débits disponibles** :

- ``F`` : Débit massique [kg/s]
- ``F_kgh`` : Débit massique [kg/h]
- ``F_Sm3s`` / ``F_Sm3h`` : Débit volumique standard [Sm³/s] / [Sm³/h]
- ``F_Nm3s`` / ``F_Nm3h`` : Débit volumique normal [Nm³/s] / [Nm³/h]
- ``F_m3s`` / ``F_m3h`` : Débit volumique aux conditions d'entrée [m³/s] / [m³/h]

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 26 52

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``fluid``
     - nom CoolProp exact (``"water"``, ``"Methane"``, ``"R134a"``…)
     - Obligatoire. Un nom inconnu (``"eau"``) lève une ``ValueError`` de
       CoolProp.
   * - ``Pi_bar``
     - pression **absolue** en bar
     - Obligatoire. Avec ``Ti_degC``, fixe l'état (liquide, vapeur,
       supercritique) et ``Outlet.P`` en Pa.
   * - ``Ti_degC``
     - température en °C
     - Obligatoire. ``Outlet.h`` est l'enthalpie à (``Pi_bar``, ``Ti_degC``).
   * - Un seul débit parmi ``F`` (kg/s), ``F_kgh``, ``F_m3h``, ``F_m3s``,
       ``F_Nm3h``, ``F_Nm3s``, ``F_Sm3h``, ``F_Sm3s``
     - l'unité de votre compteur ou de votre fiche technique
     - Converti en kg/s. Nm³ : 1,01325 bar et 0 °C ; Sm³ : 1,01325 bar et
       15 °C ; m³ : conditions réelles (``Pi_bar``, ``Ti_degC``).

Variante exécutée : un débit de gaz naturel dans trois unités
-------------------------------------------------------------

Un compteur de gaz affiche des m³ réels, une facture des Nm³ ou des kWh, une
fiche de brûleur des Sm³/h : la source convertit dans les deux sens.

.. code-block:: python

    # variante : un même débit de gaz naturel saisi dans trois unités
    from ThermodynamicCycles.Source import Source

    def source_methane(**debit):
        SOURCE = Source.Object()
        SOURCE.fluid = "Methane"
        SOURCE.Ti_degC = 10          # gaz en conduite
        SOURCE.Pi_bar = 5            # 5 bar absolus
        for unite, valeur in debit.items():
            setattr(SOURCE, unite, valeur)
        SOURCE.calculate()
        return SOURCE.df["Source"]   # les débits se lisent dans df

    for saisie in [dict(F_Nm3h=1000), dict(F_Sm3h=1055.3), dict(F_m3h=208.4)]:
        d = source_methane(**saisie)
        print(f"{str(saisie):22s} -> {d['F_Nm3h']:7.1f} Nm3/h, {d['F_Sm3h']:7.1f} Sm3/h, "
              f"{d['F_m3h']:6.1f} m3/h réels, {d['F_kgh']:6.1f} kg/h")

Sortie réelle :

.. code-block:: text

   {'F_Nm3h': 1000}       ->  1000.0 Nm3/h,  1055.3 Sm3/h,  208.4 m3/h réels,  717.5 kg/h
   {'F_Sm3h': 1055.3}     ->  1000.0 Nm3/h,  1055.3 Sm3/h,  208.4 m3/h réels,  717.4 kg/h
   {'F_m3h': 208.4}       ->  1000.1 Nm3/h,  1055.4 Sm3/h,  208.4 m3/h réels,  717.5 kg/h

Lecture : à 5 bar et 10 °C, 1 000 Nm³/h de méthane n'occupent que 208 m³/h
réels ; un m³ « standard » (15 °C) vaut 0,948 Nm³. Confondre les deux fausse
une facture de 5,5 %. Le méthane pur est ici un modèle du gaz naturel : pour
une composition réelle, voir :doc:`ng_heating_value`.

Cas limite refusé : entrée obligatoire manquante
------------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source

    SOURCE = Source.Object()
    SOURCE.fluid = "water"
    SOURCE.Pi_bar = 1.0
    SOURCE.F = 2.0               # Ti_degC oublié
    try:
        SOURCE.calculate()
    except Source.MissingInputError as erreur:
        print("Refusé :", erreur)

Sortie réelle :

.. code-block:: text

   Refusé : Source.calculate() : entrée(s) obligatoire(s) non renseignée(s) : Ti_degC (fluid = nom CoolProp, Pi_bar = pression en bar, Ti_degC = température en °C).

Pièges
------

.. code-block:: python

    from ThermodynamicCycles.Source import Source

    def eau(Ti_degC, Pi_bar=1.01325, **debit):
        SOURCE = Source.Object()
        SOURCE.fluid = "water"
        SOURCE.Ti_degC = Ti_degC
        SOURCE.Pi_bar = Pi_bar
        for unite, valeur in debit.items():
            setattr(SOURCE, unite, valeur)
        SOURCE.calculate()
        return SOURCE

    # 1) deux débits saisis : avertissement, le débit volumique l'emporte sur F
    import warnings
    with warnings.catch_warnings(record=True) as messages:
        warnings.simplefilter("always")
        s = eau(20, F=2.0, F_m3h=36.0)
    print("avertissement :", messages[0].message)
    print("F saisi 2 kg/s, F_m3h 36 m3/h -> F =", round(s.F, 3), "kg/s")
    # 2) aucun débit : pas d'erreur, débit nul
    print("sans débit -> F =", eau(20).F)
    # 3) eau à 100 °C sous 1,01325 bar : déjà de la vapeur
    print("100 °C, 1 atm ->", eau(100, F=1.0).fluid_quality)
    # 4) après calcul, les débits saisis sont remis à None
    print("F_m3h après calcul :", s.F_m3h)

Sortie réelle :

.. code-block:: text

   avertissement : Source : plusieurs debits donnes (F, F_m3h) ; seul F_m3h est retenu
   F saisi 2 kg/s, F_m3h 36 m3/h -> F = 9.982 kg/s
   sans débit -> F = 0
   100 °C, 1 atm -> vapor
   F_m3h après calcul : None

* **Deux débits saisis : un avertissement, et l'un écrase l'autre.** Les unités
  sont lues dans l'ordre ``F_Sm3h``, ``F_Nm3h``, ``F_m3s``, ``F_m3h``,
  ``F_kgh``, ``F_Sm3s``, ``F_Nm3s`` après ``F`` : la dernière renseignée
  gagne. L'avertissement ne paraît qu'au premier calcul de l'objet. Ne saisissez
  qu'un débit.
* **Aucun débit : pas d'erreur, débit nul.** Toute la ligne aval calcule
  alors des puissances nulles.
* **L'état se décide sur (P, T).** De l'eau à 100 °C sous 1,01325 bar est de
  la vapeur (saturation à 99,97 °C). Une source définie par (P, T) ne peut
  pas fournir un mélange liquide-vapeur.
* **Les débits saisis sont remis à None après calcul** : lisez-les dans
  ``SOURCE.df`` (ou ``SOURCE.F`` en kg/s), pas sur l'objet.
* **La source affiche des lignes « [SOURCE-CALLBACK] flow update… »** quand
  un composant aval (une pompe, par exemple) recale son débit : ce n'est pas
  une erreur, c'est le débit au point de fonctionnement.

Voir aussi : :doc:`sink` pour l'autre extrémité d'une ligne,
:doc:`pompe` pour le recalage du débit, :doc:`../ports_connexions` pour
``Fluid_connect``.

.. _source_melanges_etats_limites:

Option ``mixture_critical_point`` : mélanges CoolProp et états limites
----------------------------------------------------------------------

Mettez ``mixture_critical_point = False`` pour un courant de gaz en mélange (``PR::A[x]&B[y]``, ``HEOS::…``,
``SRK::…``) dont vous ne lisez pas le titre. La source ne cherche alors pas le point critique du mélange : l'état
(``h``, ``T``, masse volumique, débits) est calculé à l'identique, ``Q`` vaut ``None`` et ``fluid_quality``
``"unknown"``. Sans effet sur un corps pur.

Pourquoi : cette recherche coûte de 0,2 à 15 s au premier calcul d'une composition, et CoolProp ne trouve pas de point
critique pour la plupart des mélanges de gaz (air humide, fumées, gaz naturel). Avec le défaut (``True``), elle est
faite une seule fois par composition, échec compris ; ``Source.clear_mixture_cache()`` vide cette mémoire.

Trois états limites sont traités sans réglage :

- **fumées humides** : pas de liquide saturé, donc pas de titre ; l'état est calculé, ``Q`` vaut ``None`` ;
- **corps pur sous son point triple** (CO₂ à 0,1 bar) : pas de saturation liquide-vapeur ; l'état gazeux est calculé,
  ``Q`` vaut ``None`` et la phase est lue dans CoolProp ;
- **T(P, H) non calculable** : ``Source.StateNotComputableError`` (une ``ValueError``) nomme le fluide, P et H. Avant,
  la température était remplacée en silence par 0 K.

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Source import Source


    def source_etat(fluide, t_degC, p_bar, **reglages):
        src = Source.Object()
        src.fluid, src.Ti_degC, src.Pi_bar, src.F = fluide, t_degC, p_bar, 1.0
        for nom, valeur in reglages.items():
            setattr(src, nom, valeur)
        src.calculate()
        return src


    # 1. gaz dont le titre n'est pas lu : ne pas chercher le point critique du mélange
    GAZ_SEC = "PR::Methane[0.9]&Ethane[0.1]"
    saute = source_etat(GAZ_SEC, 20.0, 10.0, mixture_critical_point=False)
    print(f"Non recherché : {saute.Outlet.T - 273.15:.2f} °C, {saute.Outlet.h / 1e3:.2f} kJ/kg, "
          f"titre {saute.Q}, état {saute.fluid_quality}")
    cherche = source_etat(GAZ_SEC, 20.0, 10.0)                 # défaut : recherché, gardé en mémoire
    print(f"Recherché     : {cherche.Outlet.T - 273.15:.2f} °C, {cherche.Outlet.h / 1e3:.2f} kJ/kg, "
          f"titre {cherche.Q:.3f}, état {cherche.fluid_quality}")

    # 2. fumées humides (14 % d'eau) à 15 bar et 1 000 °C : pas de liquide saturé, état calculé
    FUMEES = "HEOS::Nitrogen[0.72]&CarbonDioxide[0.09]&Water[0.14]&Oxygen[0.05]"
    fumees = source_etat(FUMEES, 1000.0, 15.0)
    print(f"Fumées        : {fumees.Outlet.h / 1e3:.2f} kJ/kg, {fumees.Outlet.rho:.4f} kg/m3, "
          f"titre {fumees.Q}, état {fumees.fluid_quality}")
    print(f"CoolProp seul : {PropsSI('H', 'P', 15e5, 'T', 1273.15, FUMEES) / 1e3:.2f} kJ/kg, "
          f"{PropsSI('D', 'P', 15e5, 'T', 1273.15, FUMEES):.4f} kg/m3")

    # 3. CO2 à 0,1 bar : sous le point triple, pas de saturation, état gazeux calculé
    co2 = source_etat("CO2", 30.0, 0.1)
    print(f"Point triple du CO2 : {PropsSI('ptriple', 'CO2') / 1e5:.2f} bar")
    print(f"CO2 à 0,1 bar : {co2.Outlet.h / 1e3:.2f} kJ/kg, {co2.Outlet.rho:.4f} kg/m3, "
          f"titre {co2.Q}, état {co2.fluid_quality}")
    print(f"CoolProp seul : {PropsSI('H', 'P', 0.1e5, 'T', 303.15, 'CO2') / 1e3:.2f} kJ/kg, "
          f"{PropsSI('D', 'P', 0.1e5, 'T', 303.15, 'CO2'):.4f} kg/m3")

    # 4. T(P, H) que CoolProp n'inverse pas : erreur nommée, plus de 0 K
    try:
        source_etat("PR::Oxygen[0.13768]&Nitrogen[0.86232]", 1547.92 - 273.15, 15.0)
    except Source.StateNotComputableError as refus:
        print("refusé :", str(refus)[:116])
        print("est une ValueError :", isinstance(refus, ValueError))

Sortie réelle :

.. code-block:: text

   Non recherché : 20.00 °C, 846.13 kJ/kg, titre None, état unknown
   Recherché     : 20.00 °C, 846.13 kJ/kg, titre 1.466, état vapor
   Fumées        : 1714.64 kJ/kg, 3.9888 kg/m3, titre None, état unknown
   CoolProp seul : 1714.64 kJ/kg, 3.9888 kg/m3
   Point triple du CO2 : 5.18 bar
   CO2 à 0,1 bar : 510.92 kJ/kg, 0.1747 kg/m3, titre None, état vapor
   CoolProp seul : 510.92 kJ/kg, 0.1747 kg/m3
   refusé : Source.calculate() : température non calculable depuis (P, H) pour le fluide 'PR::Oxygen[0.13768]&Nitrogen[0.86232]'
   est une ValueError : True

Un titre supérieur à 1 (1,466 ici) désigne une vapeur surchauffée : c'est la convention historique de la source.

.. list-table:: Contrôle : la source rend l'état de CoolProp appelé seul
   :header-rows: 1
   :widths: 46 18 18 18

   * - Cas
     - CoolProp seul
     - Source
     - Écart
   * - Fumées humides, 15 bar, 1 000 °C : enthalpie
     - 1 714,64 kJ/kg
     - 1 714,64 kJ/kg
     - nul
   * - Fumées humides : masse volumique
     - 3,9888 kg/m³
     - 3,9888 kg/m³
     - nul
   * - CO₂, 0,1 bar, 30 °C : enthalpie
     - 510,92 kJ/kg
     - 510,92 kJ/kg
     - nul
   * - CO₂ : masse volumique
     - 0,1747 kg/m³
     - 0,1747 kg/m³
     - nul

Il n'y a pas d'ouvrage à citer ici : la source ne calcule aucune propriété, elle doit rendre ce que rend CoolProp.
Avant la version du 24/12/2026, les fumées humides échouaient après 3,5 à 7 s à 1, 8 et 15 bar, et le CO₂ à 0,1 bar
était refusé.

- Tests : ``test/ThermodynamicCycles/Source/test_source_melanges_et_etats_limites.py``.

**Dans PyqtSimulator.** Nœud « Source » (10). Choix « Point critique d'un mélange » : « Recherché (titre du mélange) »
(défaut) ou « Non recherché (calcul plus rapide) ».

Le défaut reste le calcul historique : point critique recherché, titre rendu quand CoolProp trouve la saturation ; les
corps purs au-dessus de leur point triple gardent leur chemin, au bit près.

Explication du modèle
----------------------

Le modèle Fluid Source calcule le débit massique en fonction de diverses conditions d'entrée et des propriétés du fluide. Le modèle utilise la bibliothèque CoolProp pour déterminer les propriétés du fluide et effectue les calculs suivants :

1. Convertir les débits volumiques en débits massiques en utilisant la densité du fluide.
2. Calculer l'enthalpie de sortie et déterminer la qualité du fluide (liquide, vapeur, diphasique ou supercritique).
3. Mettre à jour les propriétés de sortie et générer un DataFrame avec les résultats.

Les principales équations utilisées dans le modèle sont :

- Débit massique à partir de mètres cubes standards par heure (Sm³/h) :

  .. math::
    \dot{m} = \frac{F_{Sm3h}}{3600} \cdot \rho(P_{std}, T_{std})

- Débit massique à partir de mètres cubes normaux par heure (Nm³/h) :

  .. math::
    \dot{m} = \frac{F_{Nm3h}}{3600} \cdot \rho(P_{std}, T_{norm})

- Débit massique à partir de mètres cubes par seconde (m³/s) :

  .. math::
    \dot{m} = F_{m3s} \cdot \rho(P_{in}, T_{in})

- Enthalpie de sortie :

  .. math::
    h_{out} = \text{PropsSI}('H', 'P', P_{out}, 'T', T_{in}, \text{fluid})

- Qualité du fluide :

  .. math::
    Q = 1 - \frac{H_v - h_{out}}{H_v - H_l}

où :

- :math:`\rho` est la densité du fluide,
- :math:`P_{std}` et :math:`T_{std}` sont la pression et la température standards,
- :math:`P_{norm}` et :math:`T_{norm}` sont la pression et la température normales,
- :math:`P_{in}` et :math:`T_{in}` sont la pression et la température d'entrée,
- :math:`H_v` et :math:`H_l` sont les enthalpies de la vapeur et du liquide à la pression d'entrée.

.. _validation_source:

Validation chiffrée : vapeur surchauffée, Moran Table T-4
---------------------------------------------------------

**Résultat.** L'état fixé par la Source et le débit volumique qui en découle
retrouvent la table de vapeur du livre : h à 0,01 %, v exact à 4 chiffres.

**Source** (relue) : M. J. Moran *et al.*, *Introduction to Thermal Systems
Engineering*, Wiley, 2003, **Table T-4, p. 525** : vapeur à 10 bar et 200 °C,
v = 0,2060 m³/kg, h = 2 827,9 kJ/kg.

.. code-block:: python

    import contextlib, io
    from ThermodynamicCycles.Source import Source

    # Moran et al. (2003), Table T-4 p. 525 : vapeur surchauffée à 10 bar et 200 °C,
    # v = 0,2060 m³/kg, h = 2 827,9 kJ/kg.
    SOURCE = Source.Object()
    SOURCE.fluid, SOURCE.Pi_bar, SOURCE.Ti_degC, SOURCE.F = "water", 10, 200, 1.0
    with contextlib.redirect_stdout(io.StringIO()):
        SOURCE.calculate()

    print(f"h = {SOURCE.Outlet.h / 1e3:.1f} kJ/kg (publié 2827.9)")
    print(f"v = {SOURCE.df.loc['F_m3h'].iloc[0] / 3600:.4f} m3/kg pour 1 kg/s (publié 0.2060)")

Sortie réelle :

.. code-block:: text

   h = 2828.3 kJ/kg (publié 2827.9)
   v = 0.2060 m3/kg pour 1 kg/s (publié 0.2060)

**Pourquoi 0,4 kJ/kg.** La table de 2003 et la formulation IAPWS-95 de CoolProp
diffèrent dans la dernière décimale publiée.

.. admonition:: Validation : Moran et al. 2003, Table T-4 p. 525, relu
   :class: validation

   **Source** : Moran et al., *Introduction to Thermal Systems Engineering*, 2003.
   **Montage** : ``Source`` en eau, 10 bar, 200 °C, 1 kg/s.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - h =
        - 2 827,9 kJ/kg
        - 2828.3
        - +0,01 %
      * - v =
        - 0,2060 m³/kg
        - 0.2060
        - 0

   **Conclusion.** État d'entrée validé (détail : :ref:`validation_source`). Les
   conversions Nm³ et Sm³ ne sont pas confrontées à une valeur publiée.
