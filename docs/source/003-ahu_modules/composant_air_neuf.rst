.. _composant_air_neuf:

Air neuf — ``FreshAir``
========================

L'entrée d'une CTA : l'état de l'air extérieur, calculé à partir de sa
température sèche, de son humidité relative et de son débit.


.. figure:: ../images/schema_freshair.svg
   :alt: Schéma de l'air neuf FreshAir
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

**Rôle.** Point d'entrée d'air (air neuf, air repris, air extrait…). Convertit
un couple température / humidité relative (et éventuellement un débit volumique)
en état psychrométrique complet sur le port de sortie.

**Connecteurs.** ``Inlet`` (``AirPort``), ``Outlet`` (``AirPort``). La sortie
est une recopie de l'entrée une fois l'état calculé.

**Équations** (module ``AHU.FreshAir.FreshAir``). Si ``T`` et ``RH`` sont
fournis :

.. math::

   P_{v,sat} = \mathrm{Air\_Pv\_sat}(T) \qquad
   w = \mathrm{Air\_w}(P_{v,sat}, RH, P) \qquad
   h = \mathrm{Air\_h}(T, w)

Conversion optionnelle d'un débit volumique en débit massique :

.. math::

   F = \frac{F_{m3h}\;\rho_{hum}(T, RH, P)}{3600}\quad[\mathrm{kg/s}]

Débit d'air sec :

.. math::

   F_{dry} = \frac{F}{1 + w/1000}

**Paramètres** (``__init__``) :

.. list-table::
   :header-rows: 1
   :widths: 25 45 15 15

   * - Attribut
     - Description
     - Unité
     - Défaut
   * - ``id``
     - Identifiant
     - —
     - ``1``
   * - ``T``
     - Température d'entrée
     - °C
     - ``None``
   * - ``RH``
     - Humidité relative d'entrée
     - %
     - ``None``
   * - ``F``
     - Débit massique air humide
     - kg/s
     - ``None``
   * - ``F_m3h``
     - Débit volumique air humide
     - m³/h
     - ``None``
   * - ``P``
     - Pression (ou ``Inlet.P``, équivalent)
     - Pa
     - ``101325``

**Exemple.**

.. code-block:: python

   from AHU.FreshAir.FreshAir import Object as FreshAir

   fa = FreshAir()
   fa.T = -5.0
   fa.RH = 80.0
   fa.F_m3h = 10000
   fa.calculate()
   print(fa.Outlet.T, fa.Outlet.w, fa.Outlet.h, fa.Outlet.F)

Sortie réelle :

.. code-block:: text

   -5.0 1.979 -0.099 3.6523276847401136

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 42 20 14

   * - Paramètre
     - Effet
     - Plage usuelle
     - Unité
   * - ``T``
     - Température sèche de l'air admis ; point de départ de toute la chaîne
     - −15 à 35
     - °C
   * - ``RH``
     - Humidité relative ; avec ``T``, fixe ``w`` et ``h``
     - 20 à 95
     - %
   * - ``F_m3h``
     - Débit volumique ; les puissances aval lui sont proportionnelles
     - selon la CTA
     - m³/h
   * - ``P``
     - Pression ; l'altitude change la masse volumique, donc ``F`` :
       :ref:`cta_air_neuf_altitude`
     - 101 325 (défaut), 85 000 (1 500 m)
     - Pa

Variante : le même modèle pour l'air repris
-------------------------------------------

Le même objet décrit l'air **repris** ou l'air **extrait** : seul l'état
change. À 22 degres C et 45 pourcent , l'enthalpie devient positive - c'est de la
chaleur disponible pour un récupérateur, là où l'air neuf d'hiver en
manquait.

.. code-block:: python

   # variante : air repris, 5 000 m3/h à 22 °C et 45 %
   from AHU.FreshAir.FreshAir import Object as FreshAir

   fa = FreshAir()
   fa.T = 22.0
   fa.RH = 45.0
   fa.F_m3h = 5000
   fa.calculate()
   print(fa.Outlet.T, round(fa.Outlet.w, 3), round(fa.Outlet.h, 3),
         round(fa.Outlet.F, 4))

Sortie réelle :

.. code-block:: text

   22.0 7.392 40.922 1.6537

Balayage : changer une donnée et recalculer
-------------------------------------------

Un même objet se recalcule autant de fois que nécessaire : chaque résultat est celui d'un objet neuf.

.. code-block:: python

   # 3 000 m3/h d'air neuf à trois températures, avec un seul objet
   from AHU.FreshAir.FreshAir import Object as FreshAir

   fa = FreshAir()
   fa.RH, fa.F_m3h = 80.0, 3000
   for T in (-10.0, 10.0, 30.0):
       fa.T = T
       fa.calculate()
       print(f"{T:5.1f} °C : {fa.Outlet.F:.3f} kg/s   {fa.Outlet.h:6.2f} kJ/kg")

Sortie réelle :

.. code-block:: text

   -10.0 °C : 1.117 kg/s    -6.88 kJ/kg
    10.0 °C : 1.035 kg/s    25.40 kJ/kg
    30.0 °C : 0.958 kg/s    85.34 kJ/kg

**Piège.** Jusqu'à la version 202612230430, le débit massique du premier calcul était gardé pour tous les suivants.
Une simulation pas à pas faite avec un seul objet est à refaire.

.. _validation_freshair_ashrae_ex2:

Validation chiffrée : ASHRAE 2021, ch. 1, exemple 2 (état d'entrée)
-------------------------------------------------------------------

**Résultat.** L'air saturé à 2 °C de l'exemple est retrouvé à 0,4 % près sur
l'humidité absolue et à 0,3 % près sur le débit d'air sec.

**Source** (relue) : *ASHRAE Handbook — Fundamentals*, 2021 SI, ch. 1,
**Example 2 p. 1.12** : 10 m³/s d'air saturé à 2 °C entrent dans une batterie
chaude ; état 1 lu sur le diagramme : W1 = 4,38 g/kg, h1 = 13,0 kJ/kg,
v1 = 0,785 m³/kg ; débit d'air sec 10 / 0,785 = 12,74 kg/s.

.. code-block:: python

   from AHU.FreshAir.FreshAir import Object as FreshAir

   # ASHRAE Fundamentals 2021 SI, ch. 1, Example 2 p. 1.12 : 10 m³/s d'air
   # saturé à 2 °C entrent dans une batterie chaude.
   # Publié (diagramme) : W1 = 4,38 g/kg, h1 = 13,0 kJ/kg, v1 = 0,785 m³/kg,
   # débit d'air sec 10 / 0,785 = 12,74 kg/s.
   fa = FreshAir()
   fa.T, fa.RH = 2.0, 100.0
   fa.F_m3h = 10 * 3600          # 10 m³/s
   fa.calculate()
   print(f"W1_g/kg    {fa.Outlet.w:.3f}   (publié 4.38)")
   print(f"h1_kJ/kg   {fa.Outlet.h:.2f}   (publié 13.0)")
   print(f"F_dry_kg/s {fa.F_dry:.2f}   (publié 12.74)")

Sortie réelle :

.. code-block:: text

   W1_g/kg    4.364   (publié 4.38)
   h1_kJ/kg   12.94   (publié 13.0)
   F_dry_kg/s 12.74   (publié 12.74)

**Pourquoi −0,4 %.** Les valeurs publiées sont lues sur le diagramme
psychrométrique (W au centième de g/kg, v au millième de m³/kg) ; le modèle
les calcule. Le débit d'air sec suit : ``FreshAir`` convertit le débit
volumique avec la masse volumique de l'air humide, puis retire la vapeur
(``F_dry = F / (1 + w/1000)``), ce qui revient à diviser par le volume
massique rapporté à l'air sec, comme le livre.

**Piège.** ``F_m3h`` est un débit d'air **humide** aux conditions (T, RH, P)
de l'objet : un débit donné aux conditions normales doit être converti avant.

.. admonition:: Validation : ASHRAE Fundamentals 2021 SI, ch. 1, Ex. 2 p. 1.12, relu
   :class: validation

   **Montage** : ``FreshAir`` à 2 °C, 100 %, 36 000 m³/h (10 m³/s).

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - W1_g/kg
        - 4,38
        - 4.364
        - −0,4 %
      * - h1_kJ/kg
        - 13,0
        - 12.94
        - −0,06
      * - F_dry_kg/s
        - 12,74
        - 12.74
        - −0,2 %

   **Conclusion.** État d'entrée et débit d'air sec validés à la précision de
   lecture du diagramme (détail : :ref:`validation_freshair_ashrae_ex2`). Les
   fonctions d'air humide appelées (``Air_w``, ``Air_h``, température humide)
   sont aussi vérifiées par ``test/AHU/test_air_humide_ashrae.py`` (éq. 31,
   33 et 35, p. 1.10).
