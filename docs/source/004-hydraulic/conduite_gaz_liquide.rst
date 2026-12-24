.. _conduite-gaz-liquide:

Conduite gaz-liquide : perte de charge et taux de vide
======================================================

Un gaz et un liquide circulent ensemble dans le même tube, sans changer de phase (air et eau, gaz et huile) ? Donnez les
deux débits, les masses volumiques et les viscosités. ``Hydraulic.TwoPhasePipe`` rend la perte par frottement, la
hauteur statique et le taux de vide.

.. math::

   \Delta P = \Delta P_{frottement} + \left[ \varepsilon \rho_G + (1 - \varepsilon) \rho_L \right] g L \sin \theta

- frottement : corrélation au choix (``method``), calculée par ``fluids.two_phase`` ;
- ``ε`` : taux de vide (``voidage_method``), calculé par ``fluids.two_phase_voidage`` ; ``θ`` : pente, 90° = vertical montant.

Avec ``C_chisholm`` donné, le frottement suit Chisholm (1967), éq. 55 :

.. math::

   \phi_L^2 = 1 + \frac{C}{X} + \frac{1}{X^2}, \qquad
   \Delta P = \phi_L^2 \, \Delta P_L, \qquad X^2 = \frac{\Delta P_L}{\Delta P_G}

- Δ\ *P*\ :sub:`L`, Δ\ *P*\ :sub:`G` : perte de chaque phase seule dans le tube ;
- ``C`` = 20 turbulent-turbulent, 12 liquide laminaire, 10 gaz laminaire, 5 laminaire-laminaire.

Un fluide pur en équilibre (vapeur humide, frigorigène) se vaporise en route : prenez :doc:`perte_pression_lineaire`.

Premier calcul : colonne montante
---------------------------------

Sans raccord, les débits et propriétés sont saisis dans les champs.

.. code-block:: python

    from ThermodynamicCycles.Hydraulic import TwoPhasePipe

    # VDI Heat Atlas (2010), L2.2, Example 1 : R-12, DN 150 vertical montant, 10 m, 13 kg/s, titre 0,02
    r12 = dict(D=0.15, L=10.0, angle=90, m_gas=0.26, rho_gas=9.1, mu_gas=9.3e-6,
               m_liquid=12.74, rho_liquid=1460.0, mu_liquid=0.3e-3, sigma=0.01456)

    def conduite(**champs):
        m = TwoPhasePipe.Object()
        for nom, valeur in champs.items():
            setattr(m, nom, valeur)
        m.calculate()
        return m

    c = conduite(method='Chisholm', voidage_method='Smith', **r12)
    print(f"Titre {c.quality:.3f}, vitesses superficielles : gaz {c.v_gas:.2f} m/s, liquide {c.v_liquid:.2f} m/s")
    print(f"Taux de vide : {c.voidage:.3f}")
    print(f"Frottement : {c.dP_friction:.0f} Pa (liquide seul : {c.dP_liquid:.0f} Pa, phi_L = {c.phi_L:.2f}, X = {c.X:.2f})")
    print(f"Hauteur statique : {c.dP_static:.0f} Pa")
    print(f"Perte totale : {c.dP:.0f} Pa")

Sortie réelle :

.. code-block:: text

   Titre 0.020, vitesses superficielles : gaz 1.62 m/s, liquide 0.49 m/s
   Taux de vide : 0.601
   Frottement : 1281 Pa (liquide seul : 166 Pa, phi_L = 2.78, X = 3.72)
   Hauteur statique : 57664 Pa
   Perte totale : 58945 Pa

Le livre publie 60 800 Pa, dont 1 550 Pa de frottement, et un taux de vide de 0,59 : écart de −3,1 % sur le total. Dans
une colonne montante, la hauteur statique domine : le taux de vide compte plus que le frottement.

Comparer les méthodes
---------------------

.. code-block:: python

    print("méthode                  frottement (Pa)   total (Pa)")
    for methode in ('Lockhart_Martinelli', 'Friedel', 'Chisholm', 'Baroczy_Chisholm', 'Muller_Steinhagen_Heck',
                    'Gronnerud', 'Theissing', 'Kim_Mudawar'):
        v = conduite(method=methode, voidage_method='Smith', **r12)
        print(f"{methode:24s} {v.dP_friction:12.0f} {v.dP:12.0f}")
    print()
    for vide in ('Smith', 'Rouhani 1', 'Rouhani 2', 'homogeneous'):
        v = conduite(method='Chisholm', voidage_method=vide, **r12)
        print(f"{vide:12s} : taux de vide {v.voidage:.3f}, statique {v.dP_static:.0f} Pa")

Sortie réelle :

.. code-block:: text

   méthode                  frottement (Pa)   total (Pa)
   Lockhart_Martinelli              1092        58756
   Friedel                          1085        58749
   Chisholm                         1281        58945
   Baroczy_Chisholm                 1186        58850
   Muller_Steinhagen_Heck            787        58451
   Gronnerud                         335        57999
   Theissing                         729        58393
   Kim_Mudawar                      1239        58903

   Smith        : taux de vide 0.601, statique 57664 Pa
   Rouhani 1    : taux de vide 0.613, statique 56008 Pa
   Rouhani 2    : taux de vide 0.564, statique 62944 Pa
   homogeneous  : taux de vide 0.766, statique 34181 Pa

Le frottement va de 335 à 1 281 Pa selon la méthode, la hauteur statique de 34 à 63 kPa selon le taux de vide. Ne
retenez pas un seul chiffre : encadrez. Le modèle homogène (pas de glissement entre phases) sous-estime la colonne.

Avec deux ports raccordés
-------------------------

Raccordez ``Gas_Inlet`` et ``Liquid_Inlet`` : débits, masses volumiques et viscosités sont lus dans les ports, la
tension superficielle dans CoolProp. Les deux sorties sont à la même pression.

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.FluidPort.FluidPort import FluidPort

    def entree(fluide, debit_kg_s, P, T):
        port = FluidPort(fluid=fluide, h=PropsSI('H', 'P', P, 'T', T, fluide), F=debit_kg_s)
        port.P = P
        return port

    # air et eau à 3 bar et 20 °C dans 20 m de tube horizontal de 50 mm
    m = TwoPhasePipe.Object()
    m.D, m.L = 0.05, 20.0
    m.Gas_Inlet = entree('Air', 0.02, 3e5, 293.15)
    m.Liquid_Inlet = entree('Water', 1.0, 3e5, 293.15)
    m.calculate()
    print(f"X = {m.X:.2f}, phi_L = {m.phi_L:.2f}")
    print(f"Perte : {m.dP:.0f} Pa, dont statique {m.dP_static:.0f} Pa")
    print(f"Sorties : gaz {m.Gas_Outlet.P/1e5:.3f} bar, liquide {m.Liquid_Outlet.P/1e5:.3f} bar")
    print(f"Taux de vide : {m.voidage}")

Sortie réelle :

.. code-block:: text

   X = 3.02, phi_L = 2.77
   Perte : 9729 Pa, dont statique 0 Pa
   Sorties : gaz 2.903 bar, liquide 2.903 bar
   Taux de vide : None

À l'horizontale (``angle`` = 0), le taux de vide n'est pas calculé : il ne sert qu'à la hauteur statique.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 12 20 42

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``D``
     - m
     - vide
     - Diamètre intérieur
   * - ``L``
     - m
     - vide
     - Longueur
   * - ``angle``
     - °
     - 0,0
     - Pente, de −90 à 90 ; 90 = vertical montant
   * - ``roughness``
     - m
     - 0,0
     - Rugosité
   * - ``C_chisholm``
     - –
     - vide
     - Constante ``C`` donnée ; elle remplace la méthode de frottement
   * - ``m_gas``, ``rho_gas``, ``mu_gas``
     - kg/s, kg/m³, Pa.s
     - vide
     - Gaz, quand ``Gas_Inlet`` n'est pas raccordé
   * - ``m_liquid``, ``rho_liquid``, ``mu_liquid``
     - kg/s, kg/m³, Pa.s
     - vide
     - Liquide, quand ``Liquid_Inlet`` n'est pas raccordé
   * - ``sigma``
     - N/m
     - vide
     - Tension superficielle : demandée par Friedel, Kim_Mudawar et les taux de vide de Rouhani
   * - ``method``
     - choix
     - ``Lockhart_Martinelli``
     - ``Lockhart_Martinelli``, ``Friedel``, ``Chisholm``, ``Baroczy_Chisholm``, ``Muller_Steinhagen_Heck``,
       ``Gronnerud``, ``Theissing``, ``Kim_Mudawar``
   * - ``voidage_method``
     - choix
     - ``Rouhani 2``
     - ``Smith``, ``Rouhani 1``, ``Rouhani 2``, ``homogeneous``

Résultats : ``dP``, ``dP_friction``, ``dP_static``, ``dP_liquid``, ``X``, ``phi_L``, ``quality``, ``voidage``, ``v_gas``,
``v_liquid``.

Variante : la constante ``C`` de Chisholm, sur le tube air-eau ci-dessus.

.. code-block:: python

    for C in (20, 12, 10, 5):
        m.C_chisholm = C
        m.calculate()
        print(f"C = {C:2d} : phi_L = {m.phi_L:.2f}, perte {m.dP:.0f} Pa")

Sortie réelle :

.. code-block:: text

   C = 20 : phi_L = 2.78, perte 9804 Pa
   C = 12 : phi_L = 2.25, perte 6445 Pa
   C = 10 : phi_L = 2.10, perte 5606 Pa
   C =  5 : phi_L = 1.66, perte 3507 Pa

Ici les deux phases sont turbulentes : ``C`` = 20 s'applique et redonne la méthode par défaut à 1 % près (9 804 contre
9 729 Pa).

Cas refusés
-----------

.. code-block:: python

    sans_sigma = {k: v for k, v in r12.items() if k != 'sigma'}
    essais = [
        ("Friedel sans tension superficielle", lambda: conduite(method='Friedel', voidage_method='Smith', **sans_sigma)),
        ("Rouhani sans tension superficielle", lambda: conduite(method='Chisholm', **sans_sigma)),
        ("Chisholm et Smith sans tension superficielle",
         lambda: conduite(method='Chisholm', voidage_method='Smith', **sans_sigma)),
        ("pente de 120°", lambda: conduite(**{**r12, 'angle': 120})),
        ("masses volumiques inversées", lambda: conduite(**{**r12, 'rho_gas': 1460.0, 'rho_liquid': 9.1})),
        ("débit de gaz absent", lambda: conduite(**{**r12, 'm_gas': None})),
    ]
    for nom, essai in essais:
        try:
            v = essai()
            print(f"{nom} : accepté, {v.dP:.0f} Pa")
        except ValueError as e:
            print(f"{nom} : {e}")
    m = TwoPhasePipe.Object()
    m.D, m.L = 0.05, 20.0
    m.Gas_Inlet = entree('Air', 0.02, 3e5, 293.15)
    m.Liquid_Inlet = entree('Water', 1.0, 4e5, 293.15)
    try:
        m.calculate()
    except ValueError as e:
        print(f"pressions d'entrée différentes : {e}")

Sortie réelle :

.. code-block:: text

   Friedel sans tension superficielle : Tension superficielle (sigma) : valeur à renseigner
   Rouhani sans tension superficielle : Tension superficielle (sigma) : valeur à renseigner
   Chisholm et Smith sans tension superficielle : accepté, 58945 Pa
   pente de 120° : pente entre -90 et 90° attendue
   masses volumiques inversées : liquide plus léger que le gaz : débits ou masses volumiques inversés
   débit de gaz absent : Débit de gaz (sans raccord) (m_gas) : valeur à renseigner
   pressions d'entrée différentes : pressions du gaz (3e+05 Pa) et du liquide (4e+05 Pa) différentes de plus de 1 %

Limites
-------

- **Pas de changement de phase** : propriétés constantes sur la longueur, phases à la même pression.
- **Pas de terme d'accélération.**
- **Dispersion des corrélations** : plusieurs dizaines de pour cent. Comparez plusieurs méthodes.
- **Un débit nul** sur un port raccordé est refusé : la conduite est monophasique, prenez ``StraightPipe``.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Conduite gaz-liquide » (484) : deux entrées fluides (gaz, liquide) et deux sorties (gaz, liquide). Les entrées
sont facultatives : sans raccord, les champs « sans raccord » sont lus.

Scène « Conduite gaz-liquide - taux de vide et perte de charge (VDI 2010).json », dans **Exemples > 4 - Composants et
utilites** : à gauche l'air et l'eau montants de l'exemple L2.1, raccordés ; à droite le R-12 de l'exemple L2.2, saisi
dans les champs.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - Chisholm 1967, Table 5, p. 1776, ``C`` = 20 : *φ*\ :sub:`L` à ``X`` = 0,1 ; 1 ; 10 ; 100
     - 17,3 ; 4,7 ; 1,73 ; 1,10
     - 17,35 ; 4,69 ; 1,74 ; 1,10
     - 0,3 % au plus
   * - Chisholm 1967, Table 5, ``C`` = 12
     - 14,9 ; 3,75 ; 1,49 ; 1,06
     - 14,87 ; 3,74 ; 1,49 ; 1,06
     - 0,3 % au plus
   * - Chisholm 1967, Table 5, ``C`` = 10
     - 14,1 ; 3,47 ; 1,42 ; 1,05
     - 14,18 ; 3,46 ; 1,42 ; 1,05
     - 0,6 % au plus
   * - Chisholm 1967, Table 5, ``C`` = 5
     - 12,3 ; 2,65 ; (12,3) ; 1,03
     - 12,29 ; 2,65 ; 1,23 ; 1,03
     - 0,5 % au plus, hors ``X`` = 10
   * - VDI L2.1, Example 1, p. 1121 : air-eau, d 20 mm, taux de vide (Rouhani 2)
     - 0,70
     - 0,703
     - +0,4 %
   * - VDI L2.1, Example 1, p. 1121 : hauteur statique sur 0,5 m
     - 1 473 Pa
     - 1 457 Pa
     - −1,1 %
   * - VDI L2.2, Example 1, p. 1128 : R-12, perte totale (Chisholm + Smith)
     - 60 800 Pa
     - 58 945 Pa
     - −3,1 %
   * - VDI L2.2, Example 1, p. 1128 : frottement
     - 1 550 Pa
     - 1 281 Pa
     - −17 %
   * - VDI L2.2, Example 1, p. 1128 : taux de vide
     - 0,59
     - 0,601
     - +1,9 %

- **D. Chisholm**, « A theoretical basis for the Lockhart-Martinelli correlation for two-phase flow », *Int. J. Heat Mass
  Transfer* 10(12), 1967, p. 1767 à 1778 : éq. 55, Tables 4 et 5, p. 1776.
- **VDI-GVC**, *VDI Heat Atlas*, 2e éd. anglaise, Springer, 2010, sections L2.1 et L2.2, p. 1121 et 1128, Examples 1.
- Tests : ``test/Reference/test_vb144_two_phase_and_refrigerant.py``.

.. warning::

   Écart déclaré sur l'exemple L2.2 : le livre suit la corrélation de taux de vide d'Ahmad, absente de ``fluids``, et sa
   propre méthode de frottement. Aucune méthode disponible ne rend ses 1 550 Pa : Chisholm donne 1 281 Pa, Friedel
   1 085 Pa. L'exemple L2.1 arrondit le taux de vide à 0,7 avant de calculer la hauteur statique.

.. warning::

   Chisholm 1967, Table 5, ``C`` = 5, ``X`` = 10 : la table imprime 12,3, répétition de la première colonne. La formule
   donne 1,23. Cette case n'est pas comparée.

Voir aussi
----------

- :doc:`perte_pression_lineaire` : une seule phase, ou fluide pur qui se vaporise ;
- :doc:`tuyauterie_frigorifique` : lignes d'aspiration, de refoulement et de liquide ;
- :doc:`conduite_gaz` : gaz seul sur longue distance.
