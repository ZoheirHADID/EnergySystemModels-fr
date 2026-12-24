.. _conduite-gaz:

Longue conduite de gaz : pression d'arrivée, débit, diamètre
============================================================

Vous transportez du gaz sur des kilomètres ? Donnez le diamètre, la longueur et deux des trois grandeurs débit, pression
d'entrée, pression de sortie. ``Hydraulic.GasPipeline`` rend la troisième. ``Hydraulic.GasPipelineDesign`` rend le
diamètre qui passe exactement le débit entre deux pressions données.

Quatre équations au choix (``method``) :

- ``weymouth``, ``panhandle_a``, ``panhandle_b`` : formules empiriques du transport de gaz, calculées par
  ``fluids.compressible``, à l'efficacité ``E`` près ;
- ``isotherme`` (défaut) : bilan de quantité de mouvement à température constante, frottement de Darcy donné ou calculé
  par Colebrook.

.. math::

   \dot m^2 = A^2 \, \frac{\rho_1}{P_1} \, \frac{P_1^2 - P_2^2}{f L / D + 2 \ln (P_1 / P_2)}, \qquad
   P_{moy} = \frac{2}{3} \left( P_1 + P_2 - \frac{P_1 P_2}{P_1 + P_2} \right)

- ``A`` : section du tube, *ρ*\ :sub:`1` : masse volumique à l'entrée, ``f`` : coefficient de Darcy ;
- le facteur ``Z`` est pris à *P*\ :sub:`moy` et à la température moyenne ;
- le débit volumique ``Q_base`` est compté aux conditions de base ``Tb_degC`` et ``Pb``, gaz idéal.

Pour une ligne d'usine avec pertes singulières ou parois non isothermes, prenez :doc:`perte_pression_lineaire`. Pour un
écoulement adiabatique rapide, :doc:`conduite_fanno`.

Premier calcul : pression à l'arrivée
-------------------------------------

Le port ``Inlet`` porte le fluide, le débit massique, la pression et l'enthalpie.

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.FluidPort.FluidPort import FluidPort
    from ThermodynamicCycles.Hydraulic import GasPipeline, GasPipelineDesign

    def entree(fluide, debit_kg_s, P, T):
        port = FluidPort(fluid=fluide, h=PropsSI('H', 'P', P, 'T', T, fluide), F=debit_kg_s)
        port.P = P
        return port

    # Menon (2004), Example 7.22 : 36 Mm3/j de gaz de densité 0,64, 150 km, 8 000 kPa à l'entrée
    gaz = dict(gravity=0.64, T_avg_degC=19.85, Tb_degC=14.85, Pb=101e3, efficiency=0.95, Z=0.85, z_model='impose')
    rho_base = 101e3 * 0.64 * GasPipeline.M_AIR / (GasPipeline.R_GAS * (14.85 + 273.15))
    debit = 36e6 / 86400 * rho_base
    print(f"Débit massique : {debit:.1f} kg/s")

    conduite = GasPipeline.Object()
    conduite.Inlet = entree('Methane', debit, 8e6, 293.0)
    conduite.D, conduite.L, conduite.method = 0.87878, 150e3, 'panhandle_a'
    for nom, valeur in gaz.items():
        setattr(conduite, nom, valeur)
    conduite.calculate()
    print(f"Pression de sortie : {conduite.P2/1e3:.1f} kPa")
    print(f"Pression moyenne : {conduite.P_avg/1e3:.1f} kPa, Z = {conduite.Z_avg:.2f}")
    print(f"Débit de base : {conduite.Q_base*86400/1e6:.2f} Mm3/j, vitesse de sortie : {conduite.v_out:.2f} m/s")
    print(f"Port de sortie : {conduite.Outlet.F:.1f} kg/s à {conduite.Outlet.P/1e5:.2f} bar")

Sortie réelle :

.. code-block:: text

   Débit massique : 325.8 kg/s
   Pression de sortie : 5000.0 kPa
   Pression moyenne : 6615.4 kPa, Z = 0.85
   Débit de base : 36.00 Mm3/j, vitesse de sortie : 12.00 m/s
   Port de sortie : 325.8 kg/s à 50.00 bar

Le livre part de 5 000 kPa à l'arrivée et publie 878,78 mm : le même tube redonne ici 5 000 kPa. La densité 0,64 saisie
remplace la masse molaire du fluide du port.

Choisir le diamètre
-------------------

Même gaz, mêmes pressions : ``GasPipelineDesign`` cherche le diamètre. Ce modèle n'a pas de port de sortie.

.. code-block:: python

    for equation in ('panhandle_a', 'panhandle_b', 'weymouth', 'isotherme'):
        choix = GasPipelineDesign.Object()
        choix.Inlet = entree('Methane', debit, 8e6, 293.0)
        choix.L, choix.P_out, choix.method = 150e3, 5e6, equation
        for nom, valeur in gaz.items():
            setattr(choix, nom, valeur)
        choix.calculate()
        print(f"{equation:12s} : D = {choix.D*1e3:7.2f} mm, sortie à {choix.v_out:.2f} m/s")

Sortie réelle :

.. code-block:: text

   panhandle_a  : D =  878.78 mm, sortie à 12.00 m/s
   panhandle_b  : D =  903.93 mm, sortie à 11.34 m/s
   weymouth     : D =  951.96 mm, sortie à 10.23 m/s
   isotherme    : D =  971.03 mm, sortie à 9.83 m/s

Les quatre équations s'écartent de 10 % sur le diamètre. Weymouth est la plus prudente des trois formules empiriques.
La ligne « isotherme » garde ici ``E`` = 0,95 et la rugosité par défaut, 0,046 mm.

Avec une série de tubes (``schedule``), le premier diamètre intérieur suffisant est rendu :

.. code-block:: python

    # un débit douze fois plus faible, tube de la série 40
    choix.Inlet = entree('Methane', debit / 12, 8e6, 293.0)
    choix.method, choix.schedule = 'panhandle_a', '40'
    choix.calculate()
    print(f"Calculé : {choix.D*1e3:.1f} mm ; tube retenu : NPS {choix.NPS:g}, {choix.D_tube*1e3:.1f} mm intérieur")

Sortie réelle :

.. code-block:: text

   Calculé : 340.2 mm ; tube retenu : NPS 16, 381.0 mm intérieur

L'épaisseur du tube, donc sa tenue à la pression, n'est pas calculée.

Variante : le débit entre deux pressions
----------------------------------------

``calcul = 'debit'`` : les deux pressions sont données, le débit du port d'entrée n'est pas lu.

.. code-block:: python

    # Rennels (2022), p. 50 et 51 : 100 miles, 1 300 -> 300 psia, f = 0,0127
    PSI, MMSCFD = 6894.757293168, 1e6 * 0.3048**3 / 86400
    ligne = GasPipeline.Object()
    ligne.Inlet = entree('Methane', None, 1300 * PSI, 277.6)
    ligne.calcul, ligne.P_out = 'debit', 300 * PSI
    ligne.D, ligne.L, ligne.f_darcy = 1.115 * 0.3048, 100 * 1609.344, 0.0127
    ligne.gravity, ligne.T_avg_degC, ligne.Tb_degC, ligne.Pb = 20.06 / 28.9647, (40 - 32) / 1.8, (60 - 32) / 1.8, 14.7 * PSI
    ligne.Z, ligne.z_model = 1.0, 'impose'
    for equation, E in (('isotherme', 1.0), ('weymouth', 1.0), ('panhandle_a', 0.92)):
        ligne.method, ligne.efficiency = equation, E
        ligne.calculate()
        print(f"{equation:12s} E = {E:.2f} : {ligne.Q_base/MMSCFD:6.1f} MMSCFD, {ligne.F_kg_s:.2f} kg/s")

Sortie réelle :

.. code-block:: text

   isotherme    E = 1.00 :  108.3 MMSCFD, 30.07 kg/s
   weymouth     E = 1.00 :  105.2 MMSCFD, 29.21 kg/s
   panhandle_a  E = 0.92 :  128.3 MMSCFD, 35.63 kg/s

Même conduite, 22 % d'écart entre Weymouth et Panhandle A : annoncez toujours l'équation avec le résultat.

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
     - Diamètre intérieur (``GasPipeline`` seulement ; résultat de ``GasPipelineDesign``)
   * - ``L``
     - m
     - vide
     - Longueur
   * - ``P_out``
     - Pa
     - vide
     - Pression de sortie imposée : calculs ``debit`` et ``P_entree``, et dimensionnement
   * - ``efficiency``
     - –
     - 1,0
     - Efficacité ``E`` de la conduite
   * - ``gravity``
     - –
     - vide
     - Densité par rapport à l'air ; vide = masse molaire du fluide de l'entrée
   * - ``T_avg_degC``
     - °C
     - vide
     - Température moyenne ; vide = celle de l'entrée
   * - ``Z``
     - –
     - vide
     - Facteur ``Z`` donné
   * - ``Tb_degC``, ``Pb``
     - °C, Pa
     - 15,0 et 101 325
     - Conditions de base du débit volumique
   * - ``roughness``
     - m
     - 0,046e-3
     - Rugosité (isotherme)
   * - ``f_darcy``
     - –
     - vide
     - Coefficient de Darcy donné (isotherme) ; vide = Colebrook
   * - ``mu``
     - Pa.s
     - vide
     - Viscosité donnée (isotherme) ; vide = CoolProp
   * - ``method``
     - choix
     - ``isotherme``
     - ``isotherme``, ``weymouth``, ``panhandle_a``, ``panhandle_b``
   * - ``calcul``
     - choix
     - ``P_sortie``
     - ``P_sortie``, ``debit``, ``P_entree`` (``GasPipeline`` seulement)
   * - ``z_model``
     - choix
     - ``coolprop``
     - ``coolprop``, ``cnga`` (gaz naturel), ``impose`` (valeur de ``Z``)
   * - ``schedule``
     - choix
     - ``aucune``
     - Série de tubes : ``10``, ``20``, ``30``, ``40``, ``80``, ``STD``, ``XS`` (``GasPipelineDesign`` seulement)

Résultats : ``P1``, ``P2``, ``F_kg_s``, ``Q_base`` (m³/s), ``P_avg``, ``Z_avg``, ``f_used`` (isotherme), ``v_out``. Le
dimensionnement rend ``D``, ``NPS``, ``D_tube``, ``Q_base``, ``Z_avg``, ``v_out``.

Cas refusés et débit maximal
----------------------------

.. code-block:: python

    def essai(nom, **champs):
        m = GasPipeline.Object()
        m.Inlet = entree('Air', champs.pop('debit', 0.2), 8e5, 293.15)
        m.D, m.L = 0.05, 300.0
        for k, v in champs.items():
            setattr(m, k, v)
        try:
            m.calculate()
            print(f"{nom} : accepté, P2 = {m.P2/1e5:.3f} bar, {m.F_kg_s:.3f} kg/s")
        except ValueError as e:
            print(f"{nom} : {e}")

    essai("débit normal")
    essai("débit trop fort", debit=5.0)
    essai("sortie presque vide", calcul='debit', P_out=1e3)
    essai("sortie au-dessus de l'entrée", calcul='debit', P_out=9e5)
    essai("Z imposé sans valeur", z_model='impose')

Sortie réelle :

.. code-block:: text

   débit normal : accepté, P2 = 7.305 bar, 0.200 kg/s
   débit trop fort : débit 5 kg/s impossible sous 8e+05 Pa : maximum 0.4865 kg/s dans cette conduite
   sortie presque vide : accepté, P2 = 0.718 bar, 0.487 kg/s
   sortie au-dessus de l'entrée : pression de sortie imposée supérieure ou égale à celle de l'entrée
   Z imposé sans valeur : Facteur Z : valeur à renseigner (choix « impose »)

Troisième ligne : 0,01 bar demandé en sortie, 0,718 bar rendu. En isotherme, le débit plafonne ; la sortie reste à la
pression critique et le débit est le maximum de la conduite.

Limites
-------

- **Conduite horizontale, température constante, un seul diamètre.** Pas de perte singulière, pas de dénivelé.
- **Z « cnga »** : gaz naturel seulement.
- **Le port de sortie** porte l'enthalpie du fluide du port à la température moyenne, même si ``gravity`` est saisie.
- **Épaisseur du tube** non calculée.

Dans PyqtSimulator et sur le site
---------------------------------

- Nœud « Conduite de gaz longue distance » (481) : une entrée fluide, une sortie fluide.
- Nœud « Diamètre d'une conduite de gaz » (482) : une entrée fluide, pas de sortie.

Scène « Conduite de gaz - diametre et pression d'arrivee (Menon 2004).json », dans **Exemples > 4 - Composants et
utilites** : l'exemple 7.22, une conduite en Panhandle A et deux dimensionnements (Panhandle A, Weymouth).

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - Menon, Example 7.18, p. 428 : Panhandle A, Z CNGA, pression de sortie
     - 980,3 psia
     - 980,3 psia
     - nul
   * - Menon, Example 7.19, p. 429 : Panhandle B, Z CNGA, pression de sortie
     - 981,3 psia
     - 981,3 psia
     - nul
   * - Menon, Example 7.20, p. 430 : Panhandle B, pression d'entrée
     - 552,80 psia
     - 552,80 psia
     - nul
   * - Menon, Example 7.20, p. 430 : pression de sortie du second tronçon
     - 146,30 psia
     - 146,33 psia
     - +0,02 %
   * - Menon, Example 7.21, p. 432 : Weymouth, débit
     - 170,84 MMSCFD
     - 170,83 MMSCFD
     - arrondi
   * - Menon, Example 7.22, p. 432 et 433 : diamètre, Panhandle A / B / Weymouth
     - 878,78 ; 903,92 ; 951,96 mm
     - 878,78 ; 903,93 ; 951,96 mm
     - 0,01 mm au plus
   * - Rennels, p. 50 et 51 : isotherme, débit massique
     - 66,25 lb/s
     - 66,29 lb/s
     - +0,06 %
   * - Rennels, p. 50 et 51 : Weymouth ; Panhandle A (E = 0,92)
     - 105,1 ; 128,2 MMSCFD
     - 105,2 ; 128,3 MMSCFD
     - +0,1 %
   * - Peters et Timmerhaus, Example 4, p. 490 : air, pression d'entrée
     - 47 psia
     - 46,7 psia
     - −0,7 % (deux chiffres publiés)
   * - Recoupement avec ``StraightPipe`` (« isothermal », gaz réel par tronçons), air, 1 000 m
     - 268 501 Pa
     - 266 048 Pa
     - −0,9 %

- **E. S. Menon**, *Piping Calculations Manual*, McGraw-Hill, 2004, ch. 7, p. 423 à 433, éq. 7.72a à 7.74a, Examples 7.18 à 7.22.
- **D. C. Rennels**, *Pipe Flow: A Practical and Comprehensive Guide*, 2e éd., Wiley, 2022, p. 50 et 51.
- **M. S. Peters, K. D. Timmerhaus**, *Plant Design and Economics for Chemical Engineers*, 4e éd., McGraw-Hill, 1991,
  ch. 14, p. 490 à 492, Example 4.
- Tests : ``test/Reference/test_vb144_gas_lines.py``.

.. warning::

   Rennels, p. 51 : le livre convertit ses 66,25 lb/s en 136,3 MMSCFD. Or 3600 × 66,25 × 0,8910 fait 212 500 ft³/h et
   non 267 700 : le débit est de 108,2 MMSCFD. Le calcul rend 108,3, en accord avec l'isotherme simplifiée de Crane que le
   livre cite (107,8).

.. warning::

   ``fluids.isothermal_gas`` nomme son argument ``rho`` « densité moyenne ». La formule en (P₁² − P₂²)/P₁ demande la
   densité d'entrée : c'est elle que la classe transmet. Avec la densité moyenne, le cas de Rennels tombe à 52,0 lb/s.

Voir aussi
----------

- :doc:`perte_pression_lineaire` : tube droit en gaz réel, par tronçons, avec dénivelé ;
- :doc:`conduite_fanno` : conduite adiabatique, blocage sonique ;
- :doc:`diametre_economique` : diamètre le moins cher sur un an.
