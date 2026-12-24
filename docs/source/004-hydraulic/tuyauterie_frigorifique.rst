.. _tuyauterie-frigorifique:

Tuyauterie frigorifique : chute de température de saturation et choix du tube
=============================================================================

Vous vérifiez une ligne d'aspiration, de refoulement ou de liquide ? Donnez l'état du frigorigène, le diamètre et la
longueur équivalente. ``Hydraulic.RefrigerantLine`` rend la perte de charge et la chute de température de saturation
qu'elle représente. ``Hydraulic.RefrigerantLineDesign`` choisit le plus petit tube de cuivre de type L qui tient la
chute admise.

.. math::

   \Delta T_{sat} = T_{sat}(P_1) - T_{sat}(P_1 - \Delta P), \qquad
   \Delta P = \Delta P_{frottement} + \rho \, g \, h

- frottement : Darcy et Colebrook (calcul de ``StraightPipe``), sur ``L`` + ``L_fittings``, rugosité du cuivre par défaut ;
- *T*\ :sub:`sat` : point de rosée pour la vapeur, point de bulle pour le liquide ; ``h`` : dénivelé montant ``rise``.

La perte est exprimée en kelvins de saturation parce que c'est elle qui coûte au compresseur.

Premier calcul : une ligne d'aspiration
---------------------------------------

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.FluidPort.FluidPort import FluidPort
    from ThermodynamicCycles.Hydraulic import RefrigerantLine, RefrigerantLineDesign

    PSI, FT, IN, TON = 6894.757293168, 0.3048, 0.0254, 3516.85
    K = lambda F: (F + 459.67) / 1.8                      # °F -> K

    def entree(fluide, debit_kg_s, P, h):
        port = FluidPort(fluid=fluide, h=h, F=debit_kg_s)
        port.P = P
        return port

    # McQuay AG 31-011, p. 25 à 28 : R-134a, 50 tons, évaporation à 40 °F, surchauffe de 10 °F, liquide à 120 °F
    P = PropsSI('P', 'T', K(40), 'Q', 1, 'R134a')
    h = PropsSI('H', 'P', P, 'T', K(50), 'R134a')
    debit = 50 * TON / (h - PropsSI('H', 'T', K(120), 'Q', 0, 'R134a'))
    print(f"Aspiration : {P/1e5:.3f} bar, {debit:.4f} kg/s")

    ligne = RefrigerantLine.Object()
    ligne.Inlet = entree('R134a', debit, P, h)
    ligne.D, ligne.L = 2.945 * IN, 64 * FT                # tube 3-1/8 in, 64 ft équivalents
    ligne.calculate()
    print(f"Frottement : {ligne.dP_friction/1e3:.2f} kPa, soit {ligne.dP_friction/PSI:.2f} psi")
    print(f"Chute de température de saturation : {ligne.dT_sat:.2f} K, soit {ligne.dT_sat*1.8:.2f} °F")
    print(f"Vitesse : {ligne.velocity:.1f} m/s, gradient : {ligne.friction_gradient:.0f} Pa/m")
    print(f"Port de sortie : {ligne.Outlet.P/1e5:.3f} bar")

Sortie réelle :

.. code-block:: text

   Aspiration : 3.430 bar, 1.2897 kg/s
   Frottement : 7.62 kPa, soit 1.11 psi
   Chute de température de saturation : 0.64 K, soit 1.16 °F
   Vitesse : 18.0 m/s, gradient : 391 Pa/m
   Port de sortie : 3.353 bar

Le guide publie 1,16 psi et 1,2 °F pour cette ligne.

Choisir le tube
---------------

``RefrigerantLineDesign`` essaie les tubes de 1/2 à 8-1/8 in dans l'ordre et garde le premier dont la chute par
frottement reste sous ``dT_sat_max`` (1,11 K par défaut, soit 2 °F).

.. code-block:: python

    choix = RefrigerantLineDesign.Object()
    choix.Inlet = entree('R134a', debit, P, h)
    choix.L = 64 * FT
    choix.calculate()
    print(f"Tube retenu : {choix.tube} in, {choix.D*1e3:.1f} mm intérieur")
    print(f"Chute : {choix.dT_sat:.2f} K pour {choix.dT_sat_max} K admis ; vitesse {choix.velocity:.1f} m/s")
    for d_in, nom in ((2.465, '2-5/8'), (2.945, '3-1/8'), (3.425, '3-5/8')):
        ligne.D = d_in * IN
        ligne.calculate()
        print(f"{nom} in : {ligne.dT_sat:.2f} K, {ligne.dP_friction/1e3:.2f} kPa, {ligne.velocity:.1f} m/s")

Sortie réelle :

.. code-block:: text

   Tube retenu : 3-1/8 in, 74.8 mm intérieur
   Chute : 0.64 K pour 1.11 K admis ; vitesse 18.0 m/s
   2-5/8 in : 1.57 K, 18.40 kPa, 25.6 m/s
   3-1/8 in : 0.64 K, 7.62 kPa, 18.0 m/s
   3-5/8 in : 0.30 K, 3.62 kPa, 13.3 m/s

Le guide retient le même tube, 3-1/8 in. Un cran en dessous, la chute dépasse 2 °F.

Ligne liquide : sous-refroidissement nécessaire
-----------------------------------------------

Dans une ligne liquide qui monte, frottement et colonne font baisser la pression. Sans sous-refroidissement suffisant,
le liquide se vaporise avant le détendeur.

.. code-block:: python

    # McQuay AG 31-011, p. 20 et 21 : liquide R-410A, 60 tons, 1-3/8 in, 113,6 ft équivalents, montée de 20 ft
    P, h = (PropsSI(k, 'T', K(120), 'Q', 0, 'R410A') for k in 'PH')
    debit = 60 * TON / (PropsSI('H', 'T', K(40), 'Q', 1, 'R410A') - h)
    liquide = RefrigerantLine.Object()
    liquide.Inlet = entree('R410A', debit, P, h)          # liquide saturé à 120 °F
    liquide.D, liquide.L, liquide.rise = 1.265 * IN, 113.6 * FT, 20 * FT
    liquide.calculate()
    print(f"Frottement {liquide.dP_friction/PSI:.2f} psi + colonne {liquide.dP_static/PSI:.2f} psi = {liquide.dP/PSI:.2f} psi")
    print(f"Sous-refroidissement nécessaire : {liquide.subcooling_required:.2f} K, soit {liquide.subcooling_required*1.8:.2f} °F")
    print(f"À l'entrée : {liquide.subcooling_inlet:.2f} K ; revaporisation : {liquide.flash}")

    liquide.Inlet = entree('R410A', debit, P, PropsSI('H', 'P', P, 'T', K(115), 'R410A'))   # sous-refroidi de 5 °F
    liquide.calculate()
    print(f"À l'entrée : {liquide.subcooling_inlet:.2f} K ; revaporisation : {liquide.flash}")

Sortie réelle :

.. code-block:: text

   Frottement 3.93 psi + colonne 7.94 psi = 11.87 psi
   Sous-refroidissement nécessaire : 1.20 K, soit 2.15 °F
   À l'entrée : 0.00 K ; revaporisation : oui
   À l'entrée : 2.78 K ; revaporisation : non

Le guide publie 11,83 psi et 2,2 °F. Le total concorde, pas ses deux termes : voir l'avertissement de la validation.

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
     - Diamètre intérieur (``RefrigerantLine`` seulement ; résultat de ``RefrigerantLineDesign``)
   * - ``L``
     - m
     - vide
     - Longueur droite
   * - ``L_fittings``
     - m
     - 0,0
     - Longueur équivalente des raccords
   * - ``rise``
     - m
     - 0,0
     - Dénivelé montant
   * - ``roughness``
     - m
     - 1,5e-6
     - Rugosité ; le défaut est celle du cuivre
   * - ``oil_gradient_min``
     - Pa/m
     - vide
     - Gradient minimal de retour d'huile (ligne de vapeur) ; vide = non contrôlé
   * - ``dT_sat_max``
     - K
     - 1,11
     - Chute de saturation admise (``RefrigerantLineDesign`` seulement)
   * - ``v_max``, ``v_min``
     - m/s
     - vide
     - Vitesses limite (``RefrigerantLineDesign`` seulement)

Résultats de ``RefrigerantLine`` : ``dT_sat`` (frottement seul), ``dT_sat_total``, ``dP_friction``, ``dP_static``, ``dP``,
``friction_gradient``, ``velocity`` ; pour le liquide ``subcooling_required``, ``subcooling_inlet``, ``flash`` ; pour la
vapeur ``oil_return``. Résultats de ``RefrigerantLineDesign`` : ``tube`` (diamètre extérieur, in), ``D``, ``dT_sat``,
``dP``, ``velocity``, ``friction_gradient``.

Variante : le retour d'huile à charge partielle. Le gradient de frottement de la colonne montante se compare au minimum
saisi. Valeurs de l'ASHRAE pour une aspiration à −18 °C : 80 Pa/m jusqu'à 50 mm, 45 Pa/m au-delà ; à −46 °C : 100 et
57 Pa/m.

.. code-block:: python

    # colonne montante d'aspiration : gradient minimal de retour d'huile
    P = PropsSI('P', 'T', K(40), 'Q', 1, 'R134a')
    h = PropsSI('H', 'P', P, 'T', K(50), 'R134a')
    debit = 50 * TON / (h - PropsSI('H', 'T', K(120), 'Q', 0, 'R134a'))
    for charge in (1.0, 0.5, 0.25):
        ligne = RefrigerantLine.Object()
        ligne.Inlet = entree('R134a', debit * charge, P, h)
        ligne.D, ligne.L, ligne.oil_gradient_min = 2.945 * IN, 64 * FT, 45.0
        ligne.calculate()
        print(f"charge {charge:4.0%} : {ligne.friction_gradient:5.0f} Pa/m, {ligne.velocity:4.1f} m/s, retour d'huile : {ligne.oil_return}")

Sortie réelle :

.. code-block:: text

   charge 100% :   391 Pa/m, 18.0 m/s, retour d'huile : oui
   charge  50% :   107 Pa/m,  9.0 m/s, retour d'huile : oui
   charge  25% :    30 Pa/m,  4.5 m/s, retour d'huile : non

Un tube bien dimensionné à pleine charge ne remonte plus l'huile au quart de charge : vérifiez le régime minimal.

Cas refusés
-----------

.. code-block:: python

    def choisir(debit_kg_s=debit, **champs):
        m = RefrigerantLineDesign.Object()
        m.Inlet = entree('R134a', debit_kg_s, P, h)
        m.L = 64 * FT
        for k, v in champs.items():
            setattr(m, k, v)
        m.calculate()
        return m

    def tester(inlet):
        m = RefrigerantLine.Object()
        m.Inlet, m.D, m.L = inlet, 2.945 * IN, 64 * FT
        m.calculate()
        return m

    essais = [
        ("chute admise de 0,25 K", lambda: choisir(dT_sat_max=0.25)),
        ("vitesse limitée à 8 m/s", lambda: choisir(v_max=8.0)),
        ("retour d'huile à 2 000 Pa/m", lambda: choisir(oil_gradient_min=2000.0)),
        ("vitesse d'au moins 20 m/s", lambda: choisir(v_min=20.0)),
        ("débit mille fois plus grand", lambda: choisir(debit * 1000)),
    ]
    for nom, essai in essais:
        try:
            m = essai()
            print(f"{nom} : tube {m.tube} in, {m.dT_sat:.2f} K, {m.velocity:.1f} m/s")
        except ValueError as e:
            print(f"{nom} : {e}")
    for nom, inlet in (("entrée diphasique", entree('R134a', 1.0, P, PropsSI('H', 'P', P, 'Q', 0.5, 'R134a'))),
                       ("CO2 à 100 bar", entree('CO2', 1.0, 100e5, 5e5))):
        try:
            tester(inlet)
            print(nom, ": accepté")
        except ValueError as e:
            print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   chute admise de 0,25 K : tube 4-1/8 in, 0.16 K, 10.2 m/s
   vitesse limitée à 8 m/s : tube 5-1/8 in, 0.05 K, 6.6 m/s
   retour d'huile à 2 000 Pa/m : tube 3-1/8 : gradient 391 Pa/m sous le minimum de retour d'huile 2e+03 Pa/m
   vitesse d'au moins 20 m/s : tube 3-1/8 : vitesse 18 m/s sous le minimum 20 : chute admise trop faible pour cette vitesse
   débit mille fois plus grand : aucun tube de 1/2 à 8-1/8 in ne convient : vitesse d'entree 2611.1 m/s >= vitesse du son 149.1 m/s (Crane p.1-11)
   entrée diphasique : entrée diphasique (titre 0.500) : prendre StraightPipe
   CO2 à 100 bar : pression au-dessus du point critique : pas de température de saturation

``v_min`` et ``oil_gradient_min`` ne font pas choisir un tube plus petit : le tube retenu par la chute admise est refusé
s'il ne les tient pas. Réduisez alors vous-même le tube, ou prévoyez une colonne double.

Limites
-------

- **Monophasique** : une entrée de titre compris entre 0 et 1 est refusée.
- **Revaporisation** : si ``flash`` vaut « oui », la perte réelle dépasse celle affichée.
- **Enthalpie constante** : pertes thermiques négligées.
- **Sous le point critique** seulement.
- **Retour d'huile** : aucune formule de débit minimal. Seul le gradient saisi est comparé.
- **Dimensionnement** : un seul tube de cuivre de type L, de 1/2 à 8-1/8 in ; pas de colonne double.

Dans PyqtSimulator et sur le site
---------------------------------

- Nœud « Tuyauterie frigorifique » (485) : une entrée fluide, une sortie fluide.
- Nœud « Diamètre d'une tuyauterie frigorifique » (486) : une entrée fluide, une sortie fluide (état après le tube retenu).

Scène « Tuyauterie frigorifique - aspiration et liquide (McQuay AG 31-011).json », dans **Exemples > 4 - Composants et
utilites** : l'aspiration R-134a en 3-1/8 in, le choix du tube pour la même ligne, et la ligne liquide R-410A
sous-refroidie de 5 °F.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - McQuay, p. 25 à 28 : aspiration R-134a, 50 tons, 3-1/8 in, 22 ft
     - 0,41 psi ; 0,42 °F
     - 0,38 psi ; 0,39 °F
     - −0,03 psi
   * - McQuay, p. 25 à 28 : 2-5/8 in, 42 ft
     - 1,78 psi ; 1,84 °F
     - 1,75 psi ; 1,84 °F
     - −1,6 %
   * - McQuay, p. 25 à 28 : 3-1/8 in, 64 ft
     - 1,16 psi ; 1,2 °F
     - 1,11 psi ; 1,16 °F
     - −4,7 %
   * - McQuay, p. 25 à 28 : tube choisi pour 64 ft et moins de 2 °F
     - 3-1/8 in
     - 3-1/8 in
     - nul
   * - McQuay, Table 7, p. 52 : R-134a, sept tubes de 1-3/8 à 4-1/8 in, 100 ft
     - 1,93 psi ; 2 °F
     - 1,93 à 1,94 psi ; 2,03 à 2,04 °F
     - +0,6 % ; +2,2 % au plus
   * - McQuay, Table 8, p. 53 : R-410A, tubes 1-3/8, 2-1/8 et 3-1/8 in, 100 ft
     - 4,50 psi ; 2 °F
     - 4,50 à 4,52 psi ; 2,00 à 2,01 °F
     - +0,4 % au plus
   * - McQuay, p. 20 et 21 : liquide R-410A, perte totale
     - 11,83 psi
     - 11,87 psi
     - +0,3 %
   * - McQuay, p. 20 et 21 : sous-refroidissement nécessaire
     - 2,2 °F
     - 2,15 °F
     - arrondi
   * - McQuay, p. 20 et 21 : colonne de 20 ft
     - 8,6 psi
     - 7,94 psi
     - −7,7 %
   * - McQuay, p. 20 et 21 : frottement
     - 3,23 psi
     - 3,93 psi
     - +22 %

- **McQuay International**, *Refrigerant Piping Design Guide*, Application Guide AG 31-011 (sans date), p. 10, 20, 21, 25
  à 28, 49, 52 et 53 ; Tables 3, 7 et 8.
- **ASHRAE**, *Handbook, Refrigeration*, 2018 (SI), ch. 1, p. 1.2 (rugosité) et 1.18 (retour d'huile).
- Tests : ``test/Reference/test_vb144_two_phase_and_refrigerant.py``.

.. warning::

   Écart déclaré sur la ligne liquide, p. 20 et 21. Le guide arrondit la colonne à 0,43 psi/ft ; à 120 °F, le calcul
   donne 0,40. Son frottement vient d'une table en débit\ :sup:`1,8`, extrapolée d'une condensation à 105 °F. Les deux
   écarts se compensent : le total concorde à 0,3 %.

Voir aussi
----------

- :doc:`perte_pression_lineaire` : le calcul de frottement repris ici, et les entrées diphasiques ;
- :doc:`conduite_gaz_liquide` : gaz et liquide sans changement de phase ;
- :doc:`diametre_economique` : diamètre le moins cher d'une conduite d'eau.
