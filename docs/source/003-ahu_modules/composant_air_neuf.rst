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
     - Pression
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

   -5.0 1.979 -0.099 3.644504818131823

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
     - Pression ; l'altitude change la masse volumique, donc ``F``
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

   22.0 7.392 40.922 1.6502

.. admonition:: Validation : l'exemple publié
   :class: validation

   **ASHRAE Fundamentals 2021, ch.1 : état de l'air humide** (température humide, humidité absolue, saturation) comparé à ``HAPropsSI``.

   Vérifié par ``test/AHU/test_air_humide_ashrae.py``.

   Source : **ASHRAE Handbook — Fundamentals, 2021 SI**, ch.1, éq. 31, 33 et 35, p.1.10.

