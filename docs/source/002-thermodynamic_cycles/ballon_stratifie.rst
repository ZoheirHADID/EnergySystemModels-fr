.. _ballon_stratifie:

Ballon de stockage stratifié — StratifiedStorageTank
====================================================

Le modèle ``ThermodynamicCycles.Tank.StratifiedStorageTank`` simule un **ballon
d'eau chaude stratifié** à :math:`N` couches (traduction Python d'un modèle
Modelica). Il combine **advection** (transport upwind entre couches),
**conduction** verticale et **pertes ambiantes**, avec une intégration temporelle
**Euler explicite** à sous-pas (critère CFL automatique).

.. seealso::

   :doc:`../013-simulation-temporelle/ballon_stratifie_temps` — une journée de
   charge et de puisage, avec le **profil de température dans la hauteur** et
   l'effet du nombre de couches ``N``. C'est cette page qui montre le modèle en
   action ; celle-ci décrit la classe et ses connecteurs.

   La figure y compare ``N = 20`` et ``N = 5`` : avec peu de couches, la
   thermocline est **étalée** par le schéma numérique, et la température de
   sortie baisse plus tôt. Le nombre de couches fait donc partie du résultat,
   pas seulement du réglage de calcul.




Connecteurs (4 ports)
---------------------

.. figure:: ../images/schema_ballon_stratifie.svg
   :alt: Ballon stratifié — coupe avec zone chaude en haut, thermocline au
         milieu, zone froide en bas, et les quatre ports d'entrée et de sortie
   :width: 100%
   :align: center

   La coupe du ballon. L'eau chaude entre et sort **en haut**, l'eau froide
   entre et sort **en bas** : c'est ce qui conserve la stratification. Les
   quatre ports sont nommés comme dans le tableau ci-dessous — attention,
   ``cold_a`` est l'**entrée** et ``cold_b`` la **sortie**, contre-intuitif si
   l'on se fie aux suffixes.

.. list-table::
   :header-rows: 1
   :widths: 22 18 60

   * - Port
     - Position
     - Rôle
   * - ``port_cold_a``
     - bas
     - **entrée** froide (:math:`F>0` entrant)
   * - ``port_hot_a``
     - haut
     - **entrée** chaude
   * - ``port_hot_b``
     - haut
     - **sortie** chaude
   * - ``port_cold_b``
     - bas
     - **sortie** froide

Les débits de sortie sont **déduits** par croisement (échangeur à contre-courant) :
ce qui entre en bas ressort en haut (``port_hot_b.F = port_cold_a.F``) et ce qui
entre en haut ressort en bas (``port_cold_b.F = port_hot_a.F``). Le **bilan de
masse** à volume constant est donc **conservé par construction** :

.. math::

   F_{cold,a} + F_{hot,a} = F_{cold,b} + F_{hot,b}

Bilan d'énergie par couche
--------------------------

Chaque couche :math:`i` suit :math:`\rho\,V_i\,C\,\dfrac{dT_i}{dt} = P_i`, avec
:math:`P_i` la somme des flux :

- **advection externe** (entrées/sorties) aux couches haut (1) et bas (N) ;
- **advection interne** upwind (:math:`\dot m_+` ascendant, :math:`\dot m_-`
  descendant), sous forme conservative (télescopage → 0 sur l'ensemble) ;
- **conduction** :math:`\lambda` entre couches voisines ;
- **pertes** :math:`U\,A_i\,(T_{amb}-T_i)`.

Le flux advectif interne étant conservatif, le **bilan global d'énergie** se
réduit au flux enthalpique net (entrées − sorties) moins les pertes — vérifié
numériquement à **< 0,5 %** (l'écart résiduel vient de l'intégration Euler et de
l'approximation :math:`h \approx C\,T`).

Paramètres configurables
------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 20 56

   * - Paramètre
     - Défaut
     - Description
   * - ``Hball`` / ``Dball``
     - 2,0 m / 1,784 m
     - hauteur / diamètre du ballon
   * - ``N``
     - 10
     - nombre de couches (:math:`\ge 5` avec les couches d'extrémité par
       défaut ; sinon ``ValueError``)
   * - ``U``
     - 1,0 W/m²/K
     - coefficient global de pertes
   * - ``Tamb_degC``
     - 12 °C
     - température ambiante
   * - ``Tinit_degC``
     - 12 °C
     - température initiale (uniforme)
   * - ``t``
     - 3600 s
     - pas de temps global
   * - ``n_substeps``
     - 100
     - sous-pas Euler (minimum ; relevé par le critère CFL)

.. note::
   Les couches **haut et bas** sont volontairement plus épaisses
   (:math:`2\,H_{ball}/N`) que les couches internes. La grille est donc **non
   uniforme** (les hauteurs et volumes somment bien à :math:`H_{ball}` et
   :math:`V`).

Sorties principales
-------------------

- ``T_degC`` : profil de température des :math:`N` couches (stratification) ;
- ``Qstr_kWh`` / ``Qstr_kW`` : énergie / puissance échangée sur le pas
  (pondérées par les **volumes réels** des couches) ;
- ``cumul_Qstr_kWh`` : énergie cumulée depuis l'état initial (= variation réelle
  de l'énergie stockée) ;
- ``Delta_u_kWh`` : énergie stockée absolue par rapport à :math:`T_{init}` ;
- ``P_ballon`` : puissance nette du ballon (W) = :math:`dU/dt`.

Utilisation
-----------

.. code-block:: python

    from ThermodynamicCycles.Tank import StratifiedStorageTank
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    ballon = StratifiedStorageTank.Object()
    ballon.N = 10
    ballon.Tinit_degC = 20        # ballon initialement à 20 °C
    ballon.Tamb_degC = 12
    ballon.t = 3600               # 1 h par pas

    # Charge : eau chaude 70 °C injectée en haut (0,5 kg/s)
    P = 3e5
    ballon.port_hot_a.fluid = "water"
    ballon.port_hot_a.P = P
    ballon.port_hot_a.F = 0.5
    ballon.port_hot_a.h = ThermoPropsSI("H", "P", P, "T", 70 + 273.15, "water")

    for _ in range(6):            # 6 h de charge
        ballon.calculate()

    print("Profil (°C) :", [round(t, 1) for t in ballon.T_degC])
    print("Énergie stockée cumulée :", round(ballon.cumul_Qstr_kWh, 2), "kWh")

Sortie réelle :

.. code-block:: text

   Profil (°C) : [69.9, 69.8, 69.8, 69.8, 69.8, 69.7, 69.7, 69.7, 69.6, 69.3]
   Énergie stockée cumulée : 289.26 kWh

.. note::
   **Cohérence énergétique** : l'énergie stockée absolue ``Delta_u_kWh`` est
   pondérée par les **volumes réels** des couches (:math:`V_i`), et non plus par
   la moyenne :math:`V/N`. Elle est donc désormais **cohérente avec**
   ``cumul_Qstr_kWh`` (intégrale de la puissance échangée) — les deux donnent la
   même variation d'énergie stockée sur la grille non uniforme.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 22 54

   * - Paramètre
     - Plage usuelle
     - Effet
   * - ``Hball`` / ``Dball``
     - H/D ≥ 2
     - Volume et élancement ; un ballon haut stratifie mieux.
   * - ``N``
     - 5 à 50
     - Finesse du profil. **Pas moins de 5** : avec 3 ou 4 couches, les couches
       d'extrémité (``2·Hball/N`` chacune) occupent ou dépassent la hauteur du
       ballon ; depuis le 28/09/2026 le modèle le refuse (``ValueError``) au
       lieu de calculer une couche de volume nul ou négatif.
   * - ``U``
     - 0,3 à 3 W/m²/K
     - Isolation : fixe les pertes au repos (variante ci-dessous).
   * - ``Tamb_degC`` / ``Tinit_degC``
     - —
     - Local et état initial ; l'énergie cumulée part de ``Tinit_degC``.
   * - ``t`` / ``n_substeps``
     - 60 à 3600 s / 20 à 100
     - Durée d'un ``calculate()`` et minimum de sous-pas (relevé
       automatiquement si le débit l'exige).
   * - ``port_hot_a`` / ``port_cold_a``
     - ``F`` en kg/s, ``h`` en J/kg
     - Charge par le haut, puisage par le bas ; les sorties se déduisent.
   * - ``lamda``
     - 0,62 W/m/K (eau)
     - Conduction entre couches ; 0 la supprime.
   * - ``conduction_model``
     - ``'conservatif'`` (défaut)
     - ``'legacy'`` : calcul d'avant le 09/12/2026, qui crée de l'énergie (+1,85 kWh en
       48 h sur ce ballon, :ref:`validation_ballon_stratifie`).

Variante : 24 h de repos, ballon isolé ou non
---------------------------------------------

.. code-block:: python

   # variante : ballon à 70 °C laissé 24 h sans débit, U = 1 puis U = 3 W/m²/K
   for U in (1.0, 3.0):
       repos = StratifiedStorageTank.Object()
       repos.N, repos.Tinit_degC, repos.Tamb_degC, repos.t, repos.U = 10, 70, 12, 3600, U
       repos.port_hot_a.fluid = "water"          # fluide des sorties, sans débit
       for _ in range(24):
           repos.calculate()
       print(f"U = {U} : profil {[round(T, 1) for T in repos.T_degC]}")
       print(f"         pertes {-repos.cumul_Qstr_kWh:.2f} kWh en 24 h")

Sortie réelle :

.. code-block:: text

   U = 1.0 : profil [64.7, 67.1, 67.3, 67.4, 67.4, 67.4, 67.4, 67.3, 67.1, 64.7]
            pertes 21.73 kWh en 24 h
   U = 3.0 : profil [55.6, 61.6, 62.4, 62.5, 62.5, 62.5, 62.5, 62.4, 61.6, 55.6]
            pertes 60.60 kWh en 24 h

Sur les 5 m³ du ballon par défaut, une mauvaise isolation (U = 3) triple les
pertes au repos : 62 kWh par jour au lieu de 22. Le profil montre aussi une
**limite du modèle** : la couche du haut, refroidie par le couvercle, reste
plus froide que la couche du dessous. Dans un vrai ballon, cette eau plus dense
redescendrait et brasserait le haut ; le modèle ne représente pas ce brassage
par flottabilité.

.. _validation_ballon_stratifie:

Contrôles chiffrés : solution exacte et conservation de l'énergie
-----------------------------------------------------------------

**Résultat.** Aucun cas publié n'est encore confronté à ce modèle. Deux contrôles
sans source externe : l'énergie est **conservée** (0,0000 kWh en 48 h à pertes
nulles) et la moyenne suit la solution exacte du volume mélangé à 0,1 K près en
72 h.

**Historique.** Jusqu'au 09/12/2026 (bibliothèque 7c2aeee2), la conduction entre
une couche d'extrémité et sa voisine créait de l'énergie : +1,85 kWh en 48 h sur
ce ballon. Ce calcul reste disponible sous ``conduction_model = 'legacy'``
(« Historique » dans le nœud) ; le défaut est ``'conservatif'``.

.. code-block:: python

   import math
   from ThermodynamicCycles.Tank import StratifiedStorageTank
   from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

   # 1) Ballon au repos, uniforme à 60 °C, pièce à 12 °C, 72 h.
   #    Volume mélangé : T(t) = Ta + (T0 - Ta).exp(-UA.t / (rho.V.C))
   for lam in (0.62, 0.0):
       b = StratifiedStorageTank.Object()
       b.N, b.Tinit_degC, b.Tamb_degC, b.U, b.t, b.lamda = 10, 60.0, 12.0, 1.0, 3600, lam
       for _ in range(72):
           b.calculate()
       UA = b.U * (b.A1 + b.An + b.Ai * (b.N - 2))
       exacte = 12 + 48 * math.exp(-72 * 3600 * UA / (b.rho * b.V * b.C))
       moyenne = 60 + b.Delta_u_kWh * 3.6e6 / (b.rho * b.V * b.C)
       print(f"lamda {lam}: moyenne 72 h {moyenne:.3f} °C, volume mélangé {exacte:.3f} °C")

   # 2) Conservation : sans pertes (U = 0) et sans débit, l'énergie doit rester constante.
   P = 3e5
   for modele in ("conservatif", "legacy"):
       b = StratifiedStorageTank.Object()
       b.N, b.Tinit_degC, b.Tamb_degC, b.U, b.t = 10, 20.0, 20.0, 0.0, 3600
       b.conduction_model = modele
       b.port_hot_a.fluid, b.port_hot_a.P, b.port_hot_a.F = "water", P, 0.2
       b.port_hot_a.h = ThermoPropsSI("H", "P", P, "T", 70 + 273.15, "water")
       b.calculate(); b.calculate()          # 2 h de charge : profil stratifié
       b.port_hot_a.F = 1e-12                # puis arrêt
       E0 = b.cumul_Qstr_kWh
       for _ in range(48):
           b.calculate()
       print(f"{modele:11s} U = 0, 48 h au repos : énergie gagnée {b.cumul_Qstr_kWh - E0:+.4f} kWh (attendu 0)")

Sortie réelle :

.. code-block:: text

   lamda 0.62: moyenne 72 h 51.376 °C, volume mélangé 51.281 °C
   lamda 0.0: moyenne 72 h 51.393 °C, volume mélangé 51.281 °C
   conservatif U = 0, 48 h au repos : énergie gagnée +0.0000 kWh (attendu 0)
   legacy      U = 0, 48 h au repos : énergie gagnée +1.8502 kWh (attendu 0)

**Pourquoi l'ancien calcul créait de l'énergie.** La couche du haut (0,4 m)
recevait λ·S·ΔT/0,4 de sa voisine, qui en cédait λ·S·ΔT/0,15. Le défaut
``'conservatif'`` prend une seule conductance par interface,
λS/((H_i + H_i+1)/2) : ce que l'une reçoit, l'autre le cède.

**Lecture du cas 1.** La moyenne reste 0,1 K au-dessus de la solution exacte,
avec ou sans conduction : les couches d'extrémité, plus exposées, refroidissent
plus vite puis perdent moins. C'est l'effet de la discrétisation, pas une fuite.

**Limite.** Au repos, le haut refroidi (55,6 °C) reste au-dessus de couches plus
chaudes (57,8 °C) : le modèle ne mélange pas une inversion de température, que la
flottabilité mélangerait en réalité.

Voir aussi
----------

- :doc:`../013-simulation-temporelle/ballon_stratifie_temps` — une journée de
  charge et de puisage, le nœud de l'IHM et le choix du nombre de couches.

.. admonition:: Validation : contrôles de conservation au repos
   :class: validation

   **Source** : aucune mesure publiée (le modèle Modelica
   ``StratifiedStorageTank.mo`` est le modèle traduit, pas une validation).
   **Montage** : ballon de 5 m³ au repos, solution exacte du volume mélangé et
   bilan d'énergie à pertes nulles.

   .. list-table::
      :header-rows: 1

      * - Contrôle
        - Attendu
        - Modèle
        - Écart
      * - Moyenne à 72 h, λ = 0,62
        - 51,281 °C
        - 51,376 °C
        - +0,10 K
      * - Énergie, U = 0, 48 h, ``'conservatif'`` (défaut)
        - 0 kWh
        - 0,0000 kWh
        - 0
      * - Idem, ``'legacy'``
        - 0 kWh
        - +1,85 kWh
        - non conservatif

   **Conclusion.** Bilan d'énergie vérifié au repos (détail :
   :ref:`validation_ballon_stratifie`). Le puisage est comparé à deux solutions
   exactes dans :doc:`../013-simulation-temporelle/ballon_stratifie_temps`. Aucune
   mesure sur un ballon réel n'est comparée.
