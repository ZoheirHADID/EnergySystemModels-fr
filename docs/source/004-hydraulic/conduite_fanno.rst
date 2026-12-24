.. _conduite-fanno:

Conduite adiabatique avec frottement : écoulement de Fanno
==========================================================

Un réservoir de gaz se vide par un tube court, sans échange de chaleur ? Donnez l'état du réservoir, le diamètre et la
longueur. ``Hydraulic.FannoPipe`` rend les nombres de Mach, les pressions et températures statiques aux deux bouts, et
dit si le tube est bloqué (sortie sonique, débit maximal).

Gaz parfait à γ constant. Une tuyère isentropique relie l'état d'arrêt du port ``Inlet`` à l'entrée du tube, puis :

.. math::

   \frac{f L^*}{D} = \frac{1 - M^2}{\gamma M^2}
   + \frac{\gamma + 1}{2 \gamma} \ln \frac{(\gamma + 1) M^2}{2 + (\gamma - 1) M^2}, \qquad
   \frac{f L}{D} = \frac{f L^*}{D}(M_1) - \frac{f L^*}{D}(M_2)

- ``f`` : coefficient de Darcy, *L*\ :sup:`*` : longueur qui amène l'écoulement à Mach 1 ;
- la température d'arrêt reste constante le long du tube.

Deux calculs (``calcul``) : ``P_sortie``, le débit du port est donné ; ``debit``, la contre-pression ``P_back`` est donnée.
Sans contre-pression, ou si elle est assez basse, le tube est bloqué.

Pour une longue conduite à température constante, prenez :doc:`conduite_gaz`.

Premier calcul : débit donné
----------------------------

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.FluidPort.FluidPort import FluidPort
    from ThermodynamicCycles.Hydraulic import FannoPipe

    def reservoir(debit_kg_s=None, P=100e3, T=300.0):
        port = FluidPort(fluid='Air', h=PropsSI('H', 'P', P, 'T', T, 'Air'), F=debit_kg_s)
        port.P = P
        return port

    def conduite(L, debit_kg_s=None, **champs):
        m = FannoPipe.Object()
        m.Inlet = reservoir(debit_kg_s)
        m.D, m.L = 0.03, L
        m.f_darcy, m.gamma, m.molar_mass = 0.02, 1.4, 28.8e-3      # valeurs de l'exemple
        for nom, valeur in champs.items():
            setattr(m, nom, valeur)
        m.calculate()
        return m

    # Babu (2015), Example 5.1 : réservoir à 100 kPa et 300 K, entrée à 100 m/s, soit 0,0783 kg/s
    c = conduite(1.0, 0.0782909)
    print(f"Entrée : Mach {c.M1:.3f}, {c.P1/1e3:.1f} kPa, {c.T1:.1f} K")
    print(f"Sortie : Mach {c.M2:.3f}, {c.P2/1e3:.1f} kPa, {c.T2:.1f} K")
    print(f"Longueur de blocage : {c.L_star:.2f} m ; débit maximal de ce tube : {c.F_max:.4f} kg/s")
    print(f"Bloqué : {c.choked}")

Sortie réelle :

.. code-block:: text

   Entrée : Mach 0.290, 94.3 kPa, 295.1 K
   Sortie : Mach 0.303, 90.1 kPa, 294.6 K
   Longueur de blocage : 8.73 m ; débit maximal de ce tube : 0.1328 kg/s
   Bloqué : non

Le livre publie Mach 0,29, 94 kPa, 295 K et 8,698 m. Ce débit ne passe donc que dans un tube de moins de 8,73 m.

Tube plus long : il se bloque
-----------------------------

Le tube fait 14,5 m. ``calcul = 'debit'`` sans contre-pression rend le débit maximal ; le débit du port n'est pas lu.

.. code-block:: python

    b = conduite(14.5, calcul='debit')
    print(f"Bloqué : {b.choked}, débit {b.F_kg_s:.4f} kg/s")
    print(f"Entrée : Mach {b.M1:.3f}, {b.P1/1e3:.1f} kPa")
    print(f"Sortie : Mach {b.M2:.3f}, {b.P2/1e3:.1f} kPa, {b.T2:.1f} K, pression d'arrêt {b.P02/1e3:.1f} kPa")

Sortie réelle :

.. code-block:: text

   Bloqué : oui, débit 0.0652 kg/s
   Entrée : Mach 0.237, 96.2 kPa
   Sortie : Mach 1.000, 20.9 kPa, 250.0 K, pression d'arrêt 39.6 kPa

Le livre publie 0,066 kg/s et Mach 0,24 à l'entrée, lus dans des tables à deux décimales. Le frottement a coûté 60 % de
la pression d'arrêt.

Contre-pression donnée
----------------------

.. code-block:: python

    for P_back in (95e3, 80e3, 60e3, 40e3, 20e3):
        v = conduite(5.0, calcul='debit', P_back=P_back)
        print(f"aval {P_back/1e3:3.0f} kPa : {v.F_kg_s:.4f} kg/s, Mach de sortie {v.M2:.2f}, "
              f"sortie à {v.P2/1e3:.1f} kPa, bloqué : {v.choked}")

Sortie réelle :

.. code-block:: text

   aval  95 kPa : 0.0357 kg/s, Mach de sortie 0.13, sortie à 95.0 kPa, bloqué : non
   aval  80 kPa : 0.0668 kg/s, Mach de sortie 0.29, sortie à 80.0 kPa, bloqué : non
   aval  60 kPa : 0.0852 kg/s, Mach de sortie 0.49, sortie à 60.0 kPa, bloqué : non
   aval  40 kPa : 0.0926 kg/s, Mach de sortie 0.77, sortie à 40.0 kPa, bloqué : non
   aval  20 kPa : 0.0935 kg/s, Mach de sortie 1.00, sortie à 30.0 kPa, bloqué : oui

Sous 30 kPa en aval, baisser encore la contre-pression ne change plus rien : la sortie du tube reste à 30,0 kPa et le
débit à 0,0935 kg/s.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 12 14 52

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
   * - ``P_back``
     - Pa
     - vide
     - Contre-pression (calcul ``debit``) ; vide = écoulement bloqué
   * - ``f_darcy``
     - –
     - vide
     - Coefficient de Darcy donné ; vide = Colebrook avec ``roughness``
   * - ``roughness``
     - m
     - 0,046e-3
     - Rugosité
   * - ``gamma``
     - –
     - vide
     - Rapport des chaleurs massiques ; vide = CoolProp à l'état du réservoir
   * - ``molar_mass``
     - kg/mol
     - vide
     - Masse molaire ; vide = celle du fluide du port
   * - ``calcul``
     - choix
     - ``P_sortie``
     - ``P_sortie`` (débit du port) ou ``debit`` (contre-pression)

Résultats : ``F_kg_s``, ``F_max``, ``choked`` (« oui » / « non »), ``M1``, ``P1``, ``T1``, ``M2``, ``P2``, ``T2``, ``P02``,
``L_star``, ``f_used``.

Variante : la longueur fait le débit. Même réservoir, sortie libre.

.. code-block:: python

    for L in (1, 5, 14.5, 50, 200):
        v = conduite(L, calcul='debit')
        print(f"{L:5.1f} m : {v.F_kg_s:.4f} kg/s, Mach d'entrée {v.M1:.3f}")

Sortie réelle :

.. code-block:: text

     1.0 m : 0.1328 kg/s, Mach d'entrée 0.561
     5.0 m : 0.0935 kg/s, Mach d'entrée 0.354
    14.5 m : 0.0652 kg/s, Mach d'entrée 0.237
    50.0 m : 0.0389 kg/s, Mach d'entrée 0.138
   200.0 m : 0.0204 kg/s, Mach d'entrée 0.072

Sans rien imposer, γ et la masse molaire viennent de CoolProp et le frottement de Colebrook :

.. code-block:: python

    # sans rien imposer : gamma, masse molaire et frottement lus dans CoolProp et Colebrook
    m = FannoPipe.Object()
    m.Inlet = reservoir()
    m.D, m.L, m.calcul = 0.03, 14.5, 'debit'
    m.calculate()
    print(f"f = {m.f_used:.4f}, débit bloqué {m.F_kg_s:.4f} kg/s, Mach d'entrée {m.M1:.3f}")

Sortie réelle :

.. code-block:: text

   f = 0.0233, débit bloqué 0.0616 kg/s, Mach d'entrée 0.223

Cas refusés
-----------

.. code-block:: python

    essais = [
        ("débit au-dessus du blocage", lambda: conduite(14.5, 0.0782909)),
        ("contre-pression au-dessus du réservoir", lambda: conduite(5.0, calcul='debit', P_back=120e3)),
        ("débit absent", lambda: conduite(1.0)),
        ("gamma de 1", lambda: conduite(1.0, 0.05, gamma=1.0)),
    ]
    for nom, essai in essais:
        try:
            essai()
            print(nom, ": accepté")
        except ValueError as e:
            print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   débit au-dessus du blocage : débit 0.07829 kg/s impossible : la conduite se bloque à 0.06517 kg/s
   contre-pression au-dessus du réservoir : contre-pression supérieure ou égale à la pression du réservoir
   débit absent : débit d'entrée strictement positif attendu
   gamma de 1 : rapport des chaleurs massiques supérieur à 1 attendu

Limites
-------

- **Gaz parfait, section constante**, écoulement subsonique à l'entrée.
- **Pas de perte singulière d'entrée** : la tuyère est isentropique.
- **Le port d'entrée est l'état d'arrêt** (réservoir), pas l'état statique dans le tube.
- **Le port de sortie** porte la pression statique et l'enthalpie d'arrêt : la librairie transporte ``h`` sans énergie
  cinétique. La température statique est le résultat ``T2``.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Conduite adiabatique avec frottement (Fanno) » (483) : une entrée fluide (le réservoir), une sortie fluide.

Scène « Conduite adiabatique bloquee - Fanno (Babu 2015).json », dans **Exemples > 4 - Composants et utilites** : le tube
de 1 m à débit donné et le tube de 14,5 m bloqué. Dans le second, le débit de la source n'est pas utilisé : le nœud rend
le débit maximal.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - Babu, Example 5.1, p. 77 et 78 : Mach à l'entrée
     - 0,29
     - 0,290
     - nul
   * - Babu, Example 5.1 : température et pression statiques à l'entrée
     - 295 K ; 94 kPa
     - 295,1 K ; 94,3 kPa
     - +0,4 % au plus
   * - Babu, Example 5.1 : débit
     - 0,078 kg/s
     - 0,0783 kg/s
     - +0,4 %
   * - Babu, Example 5.1 : longueur de blocage
     - 8,698 m
     - 8,73 m
     - +0,4 %
   * - Babu, Example 5.1, tube de 14,5 m bloqué : Mach à l'entrée
     - 0,24
     - 0,237
     - −1,2 %
   * - Babu, Example 5.1, tube de 14,5 m bloqué : débit
     - 0,066 kg/s
     - 0,0652 kg/s
     - −1,3 %
   * - Recoupement avec ``StraightPipe`` (« adiabatic », gaz réel), 5 m, sortie à 80 kPa
     - 18 910 Pa
     - 18 752 Pa
     - −0,8 %

Les écarts sur le tube de 14,5 m viennent des tables à deux décimales du livre.

- **V. Babu**, *Fundamentals of Gas Dynamics*, 2e éd., Wiley, 2015, ch. 5, p. 77 et 78, Example 5.1.
- Tests : ``test/Reference/test_vb144_gas_lines.py``.

Voir aussi
----------

- :doc:`conduite_gaz` : longue conduite isotherme, Weymouth, Panhandle ;
- :doc:`perte_pression_lineaire` : tube droit en gaz réel, option adiabatique ;
- :doc:`soupape_surete` : débit bloqué à travers un orifice.
