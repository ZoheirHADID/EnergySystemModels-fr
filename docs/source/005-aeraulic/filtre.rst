.. _filter_air:

Filtre de CTA — Filter
======================

.. figure:: ../images/schema_filter_air.svg
   :alt: Schéma du filtre de CTA : Source, Filter, Sink, point nominal et exposant
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

Chiffrer la perte de charge d'un **filtre de CTA** hors de son point nominal. On
saisit le point donné par le fabricant (perte de charge ``delta_P_nominal`` au débit
``qv_nominal_m3_h``) et le modèle l'extrapole au débit réel :

.. math::

   \Delta P = \Delta P_{nominal} \left(\frac{Q_v}{Q_{v,nominal}}\right)^{n}

avec ``exponent`` = 2 par défaut (loi quadratique). La perte de charge ne dépend
que du débit : la section (``a``, ``b`` ou ``d_hyd``) sert seulement à afficher la
vitesse frontale.

Le modèle suit aussi l'**encrassement**, si vous avez la courbe d'essai du filtre : :ref:`filtre_encrassement`.

Exemple minimal
---------------

Filtre donné pour 150 Pa à 5000 m³/h, traversé par 4000 m³/h d'air à 20 °C. Le
composant amont est une ``Source`` d'air (ports fluide ``FluidPort``, voir
:doc:`../ports_connexions`).

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import Filter
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Sink import Sink
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "air"
    SOURCE.Ti_degC = 20           # °C
    SOURCE.Pi_bar = 1.01325       # bar
    SOURCE.F_m3h = 4000           # débit réel de la CTA [m³/h]
    SOURCE.calculate()

    FILTRE = Filter()             # le paquet Aeraulic exporte la classe elle-même
    FILTRE.a, FILTRE.b = 0.600, 0.600   # section frontale [m]
    FILTRE.delta_P_nominal = 150        # perte de charge du fabricant [Pa]...
    FILTRE.qv_nominal_m3_h = 5000       # ... à ce débit nominal [m³/h]
    FILTRE.exponent = 2.0               # loi quadratique

    Fluid_connect(FILTRE.Inlet, SOURCE.Outlet)
    FILTRE.calculate()
    SINK = Sink.Object()
    Fluid_connect(SINK.Inlet, FILTRE.Outlet)
    SINK.calculate()

    print(FILTRE.df)

Sortie réelle :

.. code-block:: text

                                     Filter
   Timestamp     2026-09-28 13:12:09.824332
   section (m2)                        0.36
   rho (kg/m3)                     1.204575
   Qv (m3/s)                       1.111111
   u (m/s)                          3.08642
   delta_P (Pa)                        96.0
   P_in_Pa                         101325.0
   P_out_Pa                        101229.0

À 80 % du débit nominal, la loi quadratique donne 150 × 0,8² = 96 Pa.

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Effet
     - Valeur / plage
   * - ``delta_P_nominal``
     - Perte de charge du fabricant au point nominal ; propre, ou finale
       (encrassé) selon ce qu'on veut chiffrer
     - Pa, défaut ``120.0``
   * - ``qv_nominal_m3_h``
     - Débit du point nominal
     - m³/h, défaut ``1000.0`` ; strictement > 0
   * - ``exponent``
     - Forme de la loi : 2 = quadratique (turbulent), plus bas si le fabricant
       l'indique
     - défaut ``2.0``
   * - ``a``, ``b`` ou ``d_hyd``
     - Section frontale : vitesse affichée, et poussière par m² si l'encrassement est suivi
     - m
   * - ``kv``
     - Débit qui donne 1 Pa ; remplace le point nominal
     - m³/h, défaut ``None``
   * - ``loading_curve``
     - Courbe d'essai : liste de couples (poussière retenue, perte de charge)
     - kg/m² et Pa, défaut ``None``
   * - ``loading_curve_qv_m3_h``
     - Débit de cet essai ; ``None`` reprend ``qv_nominal_m3_h``
     - m³/h
   * - ``dust_load_kg_m2``
     - Poussière déjà retenue
     - kg par m² de section frontale, défaut ``0.0``
   * - ``face_area_m2``
     - Section frontale du filtre, si elle diffère de la gaine
     - m², défaut ``None``
   * - ``delta_P_final``
     - Seuil de remplacement ; remplit ``clogging_ratio`` et ``replace_needed``
     - Pa, défaut ``None``
   * - ``filter_class`` / ``filter_type``
     - Fiche d'efficacité et plages usuelles de perte de charge. **Sans effet sur la perte de charge calculée**
     - ``"F7"``, ``"ISO ePM1 70%"``, ``"H13"``, ``"MERV 13"`` / ``"extended_surface"``…

Variante : le même filtre, encrassé, avec la perte de charge finale du fabricant
(300 Pa au débit nominal).

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import Filter
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Sink import Sink
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "air"
    SOURCE.Ti_degC = 20           # °C
    SOURCE.Pi_bar = 1.01325       # bar
    SOURCE.F_m3h = 4000           # débit réel de la CTA [m³/h]
    SOURCE.calculate()

    FILTRE = Filter()             # le paquet Aeraulic exporte la classe elle-même
    FILTRE.a, FILTRE.b = 0.600, 0.600   # section frontale [m]
    # variante : filtre encrassé, perte de charge finale du fabricant
    FILTRE.delta_P_nominal = 300        # [Pa] à qv_nominal_m3_h
    FILTRE.qv_nominal_m3_h = 5000       # ... à ce débit nominal [m³/h]
    FILTRE.exponent = 2.0               # loi quadratique

    Fluid_connect(FILTRE.Inlet, SOURCE.Outlet)
    FILTRE.calculate()
    SINK = Sink.Object()
    Fluid_connect(SINK.Inlet, FILTRE.Outlet)
    SINK.calculate()

    print(FILTRE.df)

Sortie réelle :

.. code-block:: text

                                     Filter
   Timestamp     2026-09-28 13:12:22.621496
   section (m2)                        0.36
   rho (kg/m3)                     1.204575
   Qv (m3/s)                       1.111111
   u (m/s)                          3.08642
   delta_P (Pa)                       192.0
   P_in_Pa                         101325.0
   P_out_Pa                        101133.0

La perte de charge au débit réel suit exactement le point nominal saisi : 192 Pa
au lieu de 96 Pa. C'est l'écart à prévoir sur le ventilateur entre filtre propre et
filtre à remplacer.

.. _filtre_encrassement:

Encrassement : quand remplacer le filtre, pour quelle énergie
-------------------------------------------------------------

Exemple : filtre à mailles FcR d'Idel'chik (planche 12.13), 6 000 m³/h, air à 0,1 mg/m³ de poussière. Ce taux est une hypothèse :
mettez le vôtre.

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import Filter
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid, SOURCE.Ti_degC, SOURCE.Pi_bar, SOURCE.F_m3h = "air", 20, 1.01325, 6000
    SOURCE.calculate()

    F = Filter()
    F.a, F.b = 1.0, 1.0                              # 1 m² de section frontale
    F.loading_curve = [(0.0, 29.4), (0.2, 34.3), (0.4, 39.2), (0.8, 49.0),       # essai du fabricant :
                       (1.2, 63.7), (1.6, 83.3), (2.0, 118.0), (2.2, 137.0)]     # (poussière en kg/m², Pa)
    F.loading_curve_qv_m3_h = 6000                   # débit de l'essai
    F.delta_P_final = 100.0                          # seuil de remplacement (Pa)
    Fluid_connect(F.Inlet, SOURCE.Outlet)
    F.calculate()

    heures, energie = 0, 0.0
    while not F.replace_needed:
        if heures % 1000 == 0:
            print(f"{heures:5d} h : {F.dust_load_kg_m2:.2f} kg/m²   {F.delta_P:5.1f} Pa   {100 * F.clogging_ratio:3.0f} % du seuil")
        energie += F.qv_m3_s * F.delta_P / 0.6 * 50 / 1000                       # kWh, ventilateur à 60 %
        F.load_dust(concentration_kg_m3=0.1e-6, efficiency=0.83, duration_s=50 * 3600)   # 0,1 mg/m³ pendant 50 h
        heures += 50
        F.calculate()
    print(f"{heures:5d} h : {F.delta_P:.1f} Pa, filtre à remplacer ; {energie:.0f} kWh de ventilateur, "
          f"dont {F.qv_m3_s * F.delta_P_clean / 0.6 * heures / 1000:.0f} pour un filtre resté propre")

Sortie réelle :

.. code-block:: text

        0 h : 0.00 kg/m²    29.4 Pa    29 % du seuil
     1000 h : 0.50 kg/m²    41.6 Pa    42 % du seuil
     2000 h : 1.00 kg/m²    56.2 Pa    56 % du seuil
     3000 h : 1.49 kg/m²    78.1 Pa    78 % du seuil
     3600 h : 100.0 Pa, filtre à remplacer ; 558 kWh de ventilateur, dont 294 pour un filtre resté propre

L'encrassement coûte presque autant que le filtre propre : 264 kWh de plus sur 294. Comparez ce surcoût au prix d'un filtre
pour choisir le seuil.

* **``load_dust()`` ajoute la poussière retenue** ; rappelez ensuite ``calculate()``.
* **``efficiency`` est l'efficacité en masse du fabricant**, pas celle de la classe ePM.
* **Le débit est supposé constant.** Sans variation de vitesse du ventilateur, le débit réel baisse quand le filtre se charge.

Classes de filtre, et cas refusés
---------------------------------

.. code-block:: python

    from ThermodynamicCycles.Aeraulic.Filter import filter_class_info, typical_ranges

    for classe in ("F7", "ISO ePM1 70%", "H13"):
        fiche = filter_class_info(classe)
        print(classe, ":", fiche["standard"], fiche["group"], fiche.get("iso16890_pct") or fiche.get("en779_equivalent")
              or fiche["mpps_integral"]["efficiency_pct"])
    print("filtre à grande surface, propre puis final (Pa) :", typical_ranges("extended_surface")["initial_Pa"],
          typical_ranges("extended_surface")["final_Pa"])

    F.dust_load_kg_m2 = 2.5                          # au-delà de l'essai
    for essai in (F.calculate, lambda: filter_class_info("G1")):
        try:
            essai()
        except ValueError as erreur:
            print("refusé :", str(erreur)[:95])

Sortie réelle :

.. code-block:: text

    F7 : EN 779:2012 ISO ePM1 / ePM2,5 {'ePM10': (80, 90), 'ePM2.5': (65, 75), 'ePM1': (50, 65)}
    ISO ePM1 70% : ISO 16890 ISO ePM1 ['F8']
    H13 : EN 1822 HEPA 99.95
    filtre à grande surface, propre puis final (Pa) : (63.0, 250.0) (125.0, 375.0)
    refusé : z_d = 2.5 kg/m2 hors de la courbe mesuree [0 ; 2.2] kg/m2 : pas d'extrapolation de colmatage.
    refusé : classe 'G1' inconnue. Couvertes : EN 779 G2/G3/G4/M5/M6/F7/F8/F9 ; EN 1822 E10/E11/E12/H13/H14/

La classe renseigne l'efficacité, jamais la perte de charge. Les correspondances EN 779 / ISO 16890 et les classes EN 1822
viennent d'un support de formation, pas des normes : vérifiez-les avant un engagement contractuel. Les plages de perte de
charge viennent de l'ASHRAE (*HVAC Systems and Equipment*, 2024, ch. 29, tableau 2 p. 29.6).

Éprouver le modèle
------------------

Sans débit nominal, la loi n'a pas de sens : le modèle le refuse.

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import Filter
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "air"; SOURCE.Ti_degC = 20; SOURCE.Pi_bar = 1.01325; SOURCE.F_m3h = 4000
    SOURCE.calculate()

    FILTRE = Filter()
    FILTRE.a, FILTRE.b = 0.600, 0.600
    FILTRE.qv_nominal_m3_h = 0    # débit nominal non renseigné
    Fluid_connect(FILTRE.Inlet, SOURCE.Outlet)
    try:
        FILTRE.calculate()
    except ValueError as e:
        print("refusé :", e)

Sortie réelle :

.. code-block:: text

   refusé : qv_nominal_m3_h doit etre > 0

Contrôle : l'exposant 2 contre des mesures
------------------------------------------

.. code-block:: python

    import math

    # Idel'chik, planche 12.13, filtres propres : débit par m² (m³/h), puis perte de charge mesurée (Pa)
    debits = [4000, 6000, 8000, 10000, 12000, 14000]
    mesures = {"FcR (courbe 1)": [14.7, 29.4, 49.0, 68.7, 88.3, 108], "FcV (courbe 2)": [14.7, 29.4, 58.8, 88.3, 137, 187]}

    def perte(debit, dp_nominal, exposant):
        SOURCE.F_m3h = debit
        SOURCE.calculate()
        f = Filter()
        f.a, f.b = 1.0, 1.0
        f.delta_P_nominal, f.qv_nominal_m3_h, f.exponent = dp_nominal, 10000, exposant
        Fluid_connect(f.Inlet, SOURCE.Outlet)
        f.calculate()
        return f.delta_P

    print("débit (m³/h)                   ", *(f"{q:6d}" for q in debits))
    for nom, dp in mesures.items():
        n = math.log(dp[-1] / dp[1]) / math.log(debits[-1] / debits[1])          # deux points : 6 000 et 14 000 m³/h
        print(f"{nom} mesuré           ", *(f"{x:6.1f}" for x in dp))
        for exposant in (2.0, n):
            print(f"{nom} exposant {exposant:.2f}    ", *(f"{perte(q, dp[3], exposant):6.1f}" for q in debits))

Sortie réelle :

.. code-block:: text

    débit (m³/h)                      4000   6000   8000  10000  12000  14000
    FcR (courbe 1) mesuré              14.7   29.4   49.0   68.7   88.3  108.0
    FcR (courbe 1) exposant 2.00       11.0   24.7   44.0   68.7   98.9  134.7
    FcR (courbe 1) exposant 1.54       16.8   31.4   48.8   68.7   90.9  115.2
    FcV (courbe 2) mesuré              14.7   29.4   58.8   88.3  137.0  187.0
    FcV (courbe 2) exposant 2.00       14.1   31.8   56.5   88.3  127.2  173.1
    FcV (courbe 2) exposant 2.18       11.9   28.9   54.2   88.3  131.5  184.1

.. admonition:: Validation : Idel'chik, planche 12.13
   :class: validation

   **Source** : I. E. Idel'chik, *Handbook of Hydraulic Resistance*, 4e éd. (2008), planche 12.13 p. 823, filtres propres FcR et
   FcV. **Montage** : code ci-dessus, point nominal pris à 10 000 m³/h par m².

   .. list-table::
      :header-rows: 1
      :widths: 40 20 20 20

      * - Filtre et débit
        - Mesuré
        - Exposant 2
        - Écart
      * - FcR, 4 000 m³/h
        - 14,7 Pa
        - 11,0 Pa
        - −25 %
      * - FcR, 14 000 m³/h
        - 108 Pa
        - 134,7 Pa
        - +25 %
      * - FcV, 4 000 m³/h
        - 14,7 Pa
        - 14,1 Pa
        - −4 %
      * - FcV, 14 000 m³/h
        - 187 Pa
        - 173,1 Pa
        - −7 %

   **Ce que disent les chiffres.** L'exposant 2 convient au FcV, pas au FcR. Avec l'exposant 1,54, tiré de deux points du
   fabricant, l'écart du FcR tombe à 7 % à 14 000 m³/h ; il reste de 14 % à 4 000 m³/h.

   **Conclusion.** Calculez l'exposant avec deux points de votre fiche : n = ln(ΔP₂/ΔP₁) / ln(Q₂/Q₁). À défaut, restez près du
   débit nominal. L'encrassement relit la courbe saisie : il n'est comparé ici à aucun essai indépendant.

Pour aller plus loin
--------------------

- :doc:`registre_lames`, :doc:`obstruction`, :doc:`perte_pression_lineaire` — les
  autres pertes de charge d'un réseau aéraulique.
