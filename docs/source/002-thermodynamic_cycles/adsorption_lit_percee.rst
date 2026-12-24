.. _adsorption-lit-percee:

Lit d'adsorption : percée et dimensionnement
============================================

Un lit fixe (charbon actif, gel de silice, tamis) retient un polluant ou une humidité en faible teneur. Deux classes du
paquet ``ThermodynamicCycles.Separation``, selon votre question :

.. list-table::
   :header-rows: 1
   :widths: 62 38

   * - Votre question
     - Classe
   * - Mon lit existe : au bout de combien de temps le polluant sort-il, quelle part du lit sert ?
     - ``AdsorptionBed``
   * - Quelle longueur et quelle masse d'adsorbant pour tenir une durée de service ?
     - ``AdsorptionBedDesign``

Les deux partagent les mêmes modèles : la longueur dimensionnée est celle dont la percée arrive exactement au bout de la
durée de service.

.. math::

   \xi = \frac{k \, \rho_b \, q_e \, L}{c_0 \, u_s}, \qquad
   \tau = k \left( t - \frac{\varepsilon L}{u_s} \right), \qquad
   t_{st} = \frac{\varepsilon L}{u_s} + \frac{\rho_b \, q_e \, L}{c_0 \, u_s}

- ``ξ`` : nombre d'unités de transfert du lit ; ``τ`` : temps réduit, compté après le passage du gaz ;
- *t*\ :sub:`st` : durée d'un lit idéal, à front raide ;
- ``q_e`` : charge d'équilibre à la teneur d'**entrée** ; isotherme linéaire, vitesse de transfert ``dq/dt = k (q* − q)``.

.. list-table::
   :header-rows: 1
   :widths: 18 82

   * - ``method``
     - Calcul
   * - ``exacte``
     - ``c/c0 = J(ξ, τ)`` d'Anzelius, par la loi du khi-deux décentré
   * - ``klinkenberg``
     - ``c/c0 = ½ [1 + erf(√τ − √ξ + 1/(8√τ) + 1/(8√ξ))]``, approximation usuelle (moins de 0,6 % d'erreur pour ``ξ`` > 2)
   * - ``wheeler``
     - ``t = q_e/(Q c0) [W − (ρ_b Q/K_v) ln(c0/c − 1)]`` : masse ``W``, constante de vitesse globale ``K_v``

Premier calcul : un lit existant
--------------------------------

.. code-block:: python

    import math

    from ThermodynamicCycles.Separation import AdsorptionBed, AdsorptionBedDesign

    FT, LB = 0.3048, 0.45359237

    # Seader, Henley et Roper (2011), Example 15.13 : benzène à 0,9 % dans l'air, gel de silice
    c_benzene = 0.9e-2 * 78.11 / 24.13                     # kg/m3 à 70 °F, 1 atm
    rho_gel = 735 * LB / (6 * math.pi * FT ** 3)           # 735 lb dans un lit de 2 ft x 6 ft

    lit = AdsorptionBed.Object()
    lit.D_bed, lit.L_bed = 2 * FT, 6 * FT                  # m
    lit.void_fraction = 0.5
    lit.rho_b = rho_gel                                    # kg/m3 de lit
    lit.Q_vol = 197 * 0.5 * math.pi * FT ** 3 / 60         # m3/s
    lit.c_in = c_benzene
    lit.q_e = 5120 * c_benzene * 0.5 / rho_gel             # kg/kg, à la teneur d'entrée
    lit.k_ads = 0.206 / 60                                 # 1/s
    lit.c_ratio = 0.05                                     # percée à 5 % de la teneur d'entrée
    lit.calculate()
    print(f"Lit : {lit.m_bed:.0f} kg, vitesse {lit.w:.3f} m/s, {lit.NTU:.1f} unités de transfert")
    print(f"Percée à 5 % : {lit.t_break / 60:.1f} min ; lit idéal : {lit.t_stoich / 60:.1f} min")
    print(f"Part utilisée : {lit.utilization:.1%}, longueur inutilisée {lit.L_unused:.2f} m")
    print(f"À la percée : charge moyenne {lit.loading:.1%} de l'équilibre, {lit.m_adsorbed:.1f} kg adsorbés")

Sortie réelle :

.. code-block:: text

   Lit : 333 kg, vitesse 0.500 m/s, 32.1 unités de transfert
   Percée à 5 % : 96.4 min ; lit idéal : 156.0 min
   Part utilisée : 61.8%, longueur inutilisée 0.70 m
   À la percée : charge moyenne 61.4% de l'équilibre, 24.4 kg adsorbés

Le livre publie 97,1 min, 155 min et 61,6 %. Près de 40 % du lit ne sert pas quand il faut l'arrêter : c'est la zone du
front.

Lit plus long, et état à un instant donné
-----------------------------------------

``t_run`` vide : l'état est rendu à la percée. Donnez ``t_run`` pour l'état après une durée quelconque.

.. code-block:: python

    # un lit cinq fois plus long, puis l'état à mi-cycle
    lit.L_bed = 30 * FT
    lit.calculate()
    print(f"30 ft : percée à {lit.t_break / 60:.1f} min, part utilisée {lit.utilization:.1%}")
    lit.L_bed, lit.t_run = 6 * FT, 60 * 60
    lit.calculate()
    print(f"6 ft après 60 min : c/c0 = {lit.c_out_ratio:.2e}, charge {lit.loading:.1%}")
    lit.t_run = 130 * 60
    lit.calculate()
    print(f"6 ft après 130 min : c/c0 = {lit.c_out_ratio:.3f}, charge {lit.loading:.1%}")

Sortie réelle :

.. code-block:: text

   30 ft : percée à 641.0 min, part utilisée 82.2%
   6 ft après 60 min : c/c0 = 1.51e-03, charge 38.5%
   6 ft après 130 min : c/c0 = 0.264, charge 79.9%

Le livre publie 641 min pour 30 ft. Un lit cinq fois plus long tient 6,7 fois plus longtemps : la zone du front garde la
même longueur, elle pèse moins dans un lit long.

Les deux modèles à coefficient ``k`` se valent ici :

.. code-block:: python

    # les deux modèles
    for methode in ("exacte", "klinkenberg"):
        lit.method, lit.t_run = methode, None
        lit.calculate()
        print(f"{methode} : {lit.t_break / 60:.2f} min, charge {lit.loading:.2%}")

Sortie réelle :

.. code-block:: text

   exacte : 96.37 min, charge 61.39%
   klinkenberg : 96.36 min, charge 61.38%

Dimensionner un lit
-------------------

Donnez la durée de service. La section vient de ``D_bed``, sinon du débit divisé par ``w_max``.

.. code-block:: python

    # Tan (2014), Example 5.3 : charbon actif, 60 jours de service
    filtre = AdsorptionBedDesign.Object()
    filtre.method = "wheeler"
    filtre.t_service = 60 * 86400          # s
    filtre.w_max = 1.0                     # m/s : fixe la section
    filtre.rho_b = 400.0
    filtre.Q_vol = 0.1                     # m3/s
    filtre.c_in = 1.53e-5                  # kg/m3
    filtre.c_ratio = 0.1                   # efficacité de 90 %
    filtre.q_e = 0.128                     # kg/kg
    filtre.K_v = 20.0                      # 1/s
    filtre.calculate()
    print(f"Lit : {filtre.L_bed:.3f} m x {filtre.D:.3f} m, {filtre.m_bed:.2f} kg, {filtre.V_bed:.3f} m3")
    print(f"Lit idéal : {filtre.m_ideal:.2f} kg, part utilisée {filtre.utilization:.1%}")
    filtre.margin = 0.2
    filtre.calculate()
    print(f"Avec 20 % de marge : {filtre.L_bed:.3f} m, {filtre.m_bed:.2f} kg")

Sortie réelle :

.. code-block:: text

   Lit : 1.659 m x 0.357 m, 66.36 kg, 0.166 m3
   Lit idéal : 61.96 kg, part utilisée 93.4%
   Avec 20 % de marge : 1.991 m, 79.63 kg

Le livre publie 66,3 kg et 1,66 m. La marge de 20 % est une donnée de cette page : ``margin`` allonge le lit calculé, il
ne change pas le calcul de percée.

Contrôle : le lit dimensionné, relu par ``AdsorptionBed``, perce bien au bout de la durée demandée.

.. code-block:: python

    # contrôle : le lit dimensionné, relu par AdsorptionBed
    filtre.margin = 0.0
    filtre.calculate()
    controle = AdsorptionBed.Object()
    controle.method, controle.D_bed, controle.L_bed = "wheeler", filtre.D, filtre.L_bed
    controle.rho_b, controle.Q_vol, controle.c_in = 400.0, 0.1, 1.53e-5
    controle.c_ratio, controle.q_e, controle.K_v = 0.1, 0.128, 20.0
    controle.calculate()
    print(f"Percée après {controle.t_break / 86400:.2f} jours")

Sortie réelle :

.. code-block:: text

   Percée après 60.00 jours

Ce contrôle n'est pas une preuve indépendante : les deux classes utilisent le même modèle.

Paramètres à personnaliser
--------------------------

Communs aux deux classes :

.. list-table::
   :header-rows: 1
   :widths: 20 12 12 56

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``method``
     - —
     - ``exacte``
     - ``exacte``, ``klinkenberg`` ou ``wheeler``
   * - ``D_bed``
     - m
     - vide
     - Diamètre du lit ; dans ``AdsorptionBedDesign``, vide = section par ``w_max``
   * - ``void_fraction``
     - —
     - 0,4
     - Porosité du lit, entre 0 et 1
   * - ``rho_b``
     - kg/m³
     - vide
     - Masse d'adsorbant par volume de lit
   * - ``Q_vol``
     - m³/s
     - vide
     - Débit de gaz ; sans effet si un courant est relié
   * - ``c_in``
     - kg/m³
     - vide
     - Teneur du gaz à l'entrée
   * - ``c_ratio``
     - —
     - 0,05
     - Teneur admise en sortie, rapportée à l'entrée
   * - ``q_e``
     - kg/kg
     - vide
     - Charge d'équilibre à la teneur d'entrée
   * - ``k_ads``
     - 1/s
     - vide
     - Coefficient de transfert ``k`` (``exacte``, ``klinkenberg``)
   * - ``K_v``
     - 1/s
     - vide
     - Constante de vitesse globale (``wheeler``)
   * - ``d_particle``
     - m
     - vide
     - Diamètre des grains ; vide = perte de charge non calculée

Propres à ``AdsorptionBed`` :

.. list-table::
   :header-rows: 1
   :widths: 20 12 12 56

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``L_bed``
     - m
     - vide
     - Longueur du lit
   * - ``t_run``
     - s
     - vide
     - Durée déjà faite ; vide = état rendu à la percée

Propres à ``AdsorptionBedDesign`` :

.. list-table::
   :header-rows: 1
   :widths: 20 12 12 56

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``t_service``
     - s
     - vide
     - Durée de service avant percée
   * - ``w_max``
     - m/s
     - vide
     - Vitesse superficielle, lue quand ``D_bed`` est vide
   * - ``margin``
     - —
     - 0,0
     - Marge ajoutée à la longueur calculée

Résultats d'``AdsorptionBed`` : ``t_break``, ``t_stoich`` (s), ``utilization``, ``L_unused`` (m), ``NTU``,
``c_out_ratio``, ``loading``, ``m_adsorbed``, ``m_bed`` (kg), ``w`` (m/s), ``dP`` (Pa). Résultats
d'``AdsorptionBedDesign`` : ``L_bed``, ``D`` (m), ``m_bed``, ``m_ideal`` (kg), ``V_bed`` (m³), ``utilization``, ``NTU``,
``w``, ``dP``.

Variante : courant relié et perte de charge
-------------------------------------------

Un courant relié à ``Inlet`` (``FluidPort``) donne le débit volumique : débit massique divisé par la masse volumique du
gaz. Avec ``d_particle``, la perte de charge d'Ergun est calculée et retirée de la pression de sortie.

.. code-block:: python

    # courant relié et perte de charge
    from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI

    lit.method, lit.Q_vol = "exacte", None
    lit.d_particle = 3e-3                                  # m
    a = lit.Inlet
    a.fluid, a.P = "Air", 101325.0
    a.h = ThermoPropsSI("H", "P", a.P, "T", 294.26, "Air")
    a.F = 0.1784                                           # kg/s
    lit.calculate()
    print(f"Percée : {lit.t_break / 60:.1f} min, perte de charge {lit.dP:.0f} Pa")
    print(f"Sortie : {lit.Outlet.F:.4f} kg/s à {lit.Outlet.P:.0f} Pa")

Sortie réelle :

.. code-block:: text

   Percée : 94.2 min, perte de charge 1896 Pa
   Sortie : 0.1784 kg/s à 99429 Pa

La percée passe de 96,4 à 94,2 min : 0,1784 kg/s d'air à 21,1 °C font un débit volumique un peu plus fort que le
``Q_vol`` de l'exemple. Les grains de 3 mm sont une donnée de cette page.

Refus
-----

.. code-block:: python

    lit.L_bed = 0.05
    try:
        lit.calculate()
    except ValueError as e:
        print("refusé :", e)

Sortie réelle :

.. code-block:: text

   refusé : lit trop court : la teneur admise est dépassée dès le départ (0.86 unités de transfert)

Autres refus : plus de 5 000 unités de transfert (front raide : prenez le lit idéal), perte de charge de plus de 10 % de
la pression (masse volumique constante non valable).

Limites
-------

- **Isotherme linéaire entre 0 et c0.** Isotherme favorable (Langmuir, Freundlich) : le front réel est plus raide, la
  percée calculée arrive plus tôt, côté sûr. Isotherme défavorable : l'inverse.
- **Teneur faible** : échauffement négligé, pas de dispersion axiale.
- **Un seul adsorbat**, lit neuf ou entièrement régénéré.
- **Non traités** : régénération, nombre de lits, tenue mécanique.

Dans PyqtSimulator
------------------

- Nœud « Lit d'adsorption (existant) » (836) : une entrée ``Inlet``, facultative, à gauche ; une sortie ``Outlet`` à
  droite. Il s'ouvre sur le lit de gel de silice de 6 ft.
- Nœud « Lit d'adsorption (dimensionnement) » (837) : mêmes ports. Il s'ouvre sur le charbon actif de 60 jours.

Scène « Adsorption - percee et dimensionnement (Seader 2011, Tan 2014) », dans **Exemples > 7 - Air comprimé et vide** :
deux nœuds 836 (« Gel de silice, 6 ft » et « Gel de silice, 30 ft ») et un nœud 837 (« Charbon actif, 60 jours »), sans
liaison : les débits sont saisis dans les nœuds.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 50 16 16 18

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - Seader 15.13, p. 603 et 604, benzène sur gel de silice, 6 ft : unités de transfert
     - 32,2
     - 32,1
     - −0,2 %
   * - Seader 15.13 : durée du lit idéal
     - 155 min
     - 156,0 min
     - +0,6 %
   * - Seader 15.13 : percée à 5 %
     - 97,1 min
     - 96,4 min
     - −0,8 %
   * - Seader 15.13 : charge moyenne à la percée
     - 61,6 %
     - 61,4 %
     - −0,2 point
   * - Seader 15.13 : lit de 30 ft, percée à 5 %
     - 641 min
     - 641,0 min
     - nul
   * - Seader 15.13, pris à l'envers : longueur pour 97,1 min
     - 6 ft
     - 6,04 ft
     - +0,6 %
   * - Couper 15.2, p. 532, hexane, 3,58 ft : unités de transfert
     - 64,82
     - 64,82
     - nul
   * - Couper 15.2 : percée à 1 %
     - 17,56 min
     - 17,81 min
     - +1,4 %
   * - Couper 15.2 : percée à 5 %
     - 19,74 min
     - 20,60 min
     - +4,3 %
   * - Couper 15.2 : percée à 99 %
     - 40,24 min
     - 40,87 min
     - +1,6 %
   * - Couper 15.2 : part utilisée à 1 %
     - 62,1 %
     - 62,8 %
     - +0,7 point
   * - Tan 5.3, p. 130 et 131, charbon actif, 60 jours : masse
     - 66,3 kg
     - 66,36 kg
     - +0,1 %
   * - Tan 5.3 : longueur
     - 1,66 m
     - 1,659 m
     - arrondi
   * - Tan 5.3 : percée du lit dimensionné, relu par ``AdsorptionBed``
     - 60 jours
     - 60,00 jours
     - nul

La table de ``c/c0`` et de ``q/q_e`` de l'exemple 15.13 à ``τ`` = 20 (16 valeurs) est retrouvée à 1e-5 par
``klinkenberg`` ; la solution exacte s'en écarte de 2e-4 au plus. Conservation : la masse adsorbée égale l'intégrale de
``Q (c0 − c) dt``, moins le gaz des vides, à 1e-4 près.

.. warning::

   - Seader 15.13 : la percée calculée arrive 0,7 min plus tôt que la valeur publiée. La source arrondit ``τ`` à 20.
   - Couper 15.2 : les dix points de la courbe de percée, de 1 à 99 %, sortent entre +0,9 et +4,3 % sur la durée. La
     source lit ``c/c0`` sur un abaque. L'écart est connu et gardé.

- **J. D. Seader, E. J. Henley, D. K. Roper**, *Separation Process Principles - Chemical and Biochemical Operations*,
  3e éd., Wiley, 2011, § 15.3, équations de Klinkenberg, Example 15.13, p. 602 à 604.
- **J. R. Couper et al.**, *Chemical Process Equipment: Selection and Design*, 2e éd. révisée, Butterworth-Heinemann,
  2010, ch. 15, Example 15.2, p. 532.
- **Z. Tan**, *Air Pollution and Greenhouse Gases*, Springer, 2014, § 5.1, Example 5.3, p. 126 à 131.
- Tests : ``test/Reference/test_vb145_adsorption_bed.py``.

Voir aussi
----------

- :doc:`lit_oxyde_zinc` : lit de garde à réaction chimique ;
- :doc:`secheurs` : sécheurs d'air comprimé, dont le sécheur à adsorption ;
- :doc:`separation` : les autres opérations de séparation ;
- :doc:`../004-hydraulic/lit_grains` : perte de charge d'Ergun seule.
