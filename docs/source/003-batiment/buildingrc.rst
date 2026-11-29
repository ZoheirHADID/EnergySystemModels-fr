.. _batiment_buildingrc:

Modèle thermique de bâtiment — ``Building.BuildingRC``
=====================================================

**Rôle.** Modèle RC à **deux nœuds** (air intérieur + enveloppe/mur) pour
simuler l'évolution de la température d'un local desservi par la CTA. Il ne
possède pas de port ``AirPort`` : l'action de la CTA est représentée par un
débit et une température de soufflage.

.. note::

   Ce modèle vit dans le paquet ``AHU.Building``, mais ce n'est **pas** un
   composant de centrale de traitement d'air : c'est la **zone desservie**. Il
   est donc documenté dans le chapitre *Bâtiment*, à côté du
   :doc:`volume_batiment` — l'autre modèle thermique de bâtiment de la
   bibliothèque.

   * ``BuildingRC`` suit la **température** dans le temps (deux nœuds, Euler
     explicite) et intègre l'action de la CTA par un débit de soufflage ;
   * :doc:`volume_batiment` calcule le **besoin de chauffage** en régime établi
     ou par pas de temps, et gère le renouvellement d'air et l'inertie de
     l'enveloppe via un réseau thermique.

**Structure RC.** Deux capacités thermiques (:math:`C_{air}`, :math:`C_{mur}`)
et trois résistances : mur↔extérieur (:math:`R_{ext,mur}`), air↔mur
(:math:`R_{int,mur}`), sol↔air (:math:`R_{sol,int}`).

**Équations** (module ``AHU.Building.BuildingRC``). Résistances (demi-mur de
part et d'autre du nœud d'enveloppe) :

.. math::

   R_{ext,mur} = \frac{1}{h_{ext}\,A_{env}} + \frac{e_{mur}}{2\,\lambda_{mur}\,A_{env}}
   \qquad
   R_{int,mur} = \frac{e_{mur}}{2\,\lambda_{mur}\,A_{env}} + \frac{1}{h_{int}\,A_{env}}

.. math::

   R_{sol,int} = \frac{1}{h_{sol}\,A_{sol}}

Capacités thermiques :

.. math::

   C_{air} = \rho_{air}\,c_{p,air}\,V_{int}
   \qquad
   C_{mur} = \rho_{mur}\,c_{p,mur}\,A_{env}\,e_{mur}

Débit massique de soufflage :
:math:`\dot m_{air} = \dot V_{souff}\,\rho_{air}/3600`. La consigne de soufflage
est régulée : :math:`T_{souff} = T_{froid}` si :math:`T_{int} > T_{froid}`,
:math:`T_{chaud}` si :math:`T_{int} < T_{chaud}`, sinon :math:`T_{int}`.

Intégration temporelle (Euler explicite, sous-pas de 30 s maxi) des deux
nœuds :

.. math::

   \frac{dT_{int}}{dt} = \frac{1}{C_{air}}\Bigg[
      \frac{T_{mur} - T_{int}}{R_{int,mur}}
    + \frac{T_{sol} - T_{int}}{R_{sol,int}}
    + \dot m_{air}\,c_{p,air}\,(T_{souff} - T_{int})
   \Bigg]

.. math::

   \frac{dT_{mur}}{dt} = \frac{1}{C_{mur}}\Bigg[
      \frac{T_{int} - T_{mur}}{R_{int,mur}}
    + \frac{T_{ext} - T_{mur}}{R_{ext,mur}}
   \Bigg]

Puissances et énergies stockées :

.. math::

   \dot Q_{vent} = \dot m_{air}\,c_{p,air}\,(T_{souff} - T_{int})
   \qquad
   \dot Q_{dep} = \frac{T_{ext} - T_{mur}}{R_{ext,mur}}
   \qquad
   \dot Q_{sol} = \frac{T_{sol} - T_{int}}{R_{sol,int}}

.. math::

   E_{air} = (C_{air}\,T_{int} - E_{air,init})\;/\;3.6{\times}10^{6}\ [\mathrm{kWh}]


**Paramètres** (``__init__``, extrait) :

.. list-table::
   :header-rows: 1
   :widths: 25 40 15 20

   * - Attribut
     - Description
     - Unité
     - Défaut
   * - ``V_int``
     - Volume intérieur
     - m³
     - ``1000``
   * - ``A_env`` / ``A_sol``
     - Surface enveloppe / sol
     - m²
     - ``800`` / ``200``
   * - ``e_mur``
     - Épaisseur mur
     - m
     - ``0.2``
   * - ``lambda_mur``
     - Conductivité thermique mur
     - W/m·K
     - ``1.7``
   * - ``rho_mur`` / ``cp_mur``
     - Masse volumique / chaleur massique mur
     - kg/m³, J/kg·K
     - ``2300`` / ``880``
   * - ``h_ext`` / ``h_int`` / ``h_sol``
     - Coefficients de convection ext / int / sol
     - W/m²·K
     - ``25`` / ``7.7`` / ``5.9``
   * - ``T_ext`` / ``T_sol``
     - Température extérieure / sol
     - °C
     - ``5`` / ``18``
   * - ``debit_soufflage``
     - Débit de soufflage
     - m³/h
     - ``0``
   * - ``T_consigne_chaud`` / ``T_consigne_froid``
     - Consignes chauffage / rafraîchissement
     - °C
     - ``19`` / ``25``

**Exemple.**

.. code-block:: python

   from AHU.Building.BuildingRC import Object as BuildingRC

   local = BuildingRC()
   local.T_ext = -2.0
   local.debit_soufflage = 500     # m³/h
   local.T_int = 18.0

   for _ in range(60):             # 60 pas de 60 s = 1 h
       local.calculate(dt=60)
   print(local.T_int, local.Q_total, local.E_mur)

Sortie réelle :

.. code-block:: text

   18.18538828587805 -162763.9071177696 -171.27880431530977

.. seealso::

   :doc:`volume_batiment` — besoin de chauffage, renouvellement d'air et
   inertie de l'enveloppe par réseau thermique. C'est le modèle à utiliser
   pour dimensionner une puissance, là où ``BuildingRC`` suit une température
   au pas de temps.
