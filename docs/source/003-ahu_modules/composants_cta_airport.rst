.. _composants_cta_airport:

Le connecteur ``AirPort``
==========================

Tous les composants de CTA communiquent par un même objet : ``AirPort``.
Cette page décrit ce qui circule entre eux, avant d'entrer dans chaque
équipement.


Le connecteur ``AirPort``
-------------------------

Tous les composants communiquent via des objets ``AHU.AirPort.AirPort``. Un
``AirPort`` porte l'état d'un flux d'air humide :

.. list-table::
   :header-rows: 1
   :widths: 20 55 25

   * - Attribut
     - Signification
     - Unité
   * - ``F``
     - Débit massique d'air humide
     - kg/s
   * - ``F_dry``
     - Débit massique d'air sec
     - kg/s
   * - ``P``
     - Pression (défaut ``101325``)
     - Pa
   * - ``h``
     - Enthalpie spécifique
     - kJ/kg air sec
   * - ``w``
     - Humidité absolue
     - g H₂O / kg air sec

Les propriétés ``T`` (°C), ``RH`` (%) et ``Pv_sat`` (Pa) sont **calculées à la
demande** à partir de ``h``, ``w`` et ``P`` (propriétés Python en lecture seule) :

* ``T`` = ``air_humide.Air_T_db(h, w)`` ;
* ``Pv_sat`` = ``air_humide.Air_Pv_sat(T)`` ;
* ``RH`` = ``air_humide.Air_RH(Pv_sat, w, P)``.

La méthode ``update_properties()`` force le recalcul (invalide le cache
``_T`` / ``_RH`` / ``_Pv_sat``). Elle est appelée par chaque composant après
mise à jour de son port de sortie.
