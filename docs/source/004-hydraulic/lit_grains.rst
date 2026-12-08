.. _ergun_packed_bed:

Lit de grains
=============

.. figure:: ../images/schema_ergunpackedbed.svg
   :alt: Schéma de ErgunPackedBed : forme, ports et connexions
   :align: center
   :width: 100%

   Forme, ports et raccordement de ``ErgunPackedBed`` ; paramètres sous leur
   nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

``ErgunPackedBed`` donne la perte de charge d'un fluide qui traverse un **lit de
grains** : filtre à sable, lit de charbon actif, garnissage, lit de résine. La
relation est celle de type Ergun rappelée par Idel'chik (section 8, éq. 8.7 et
8.8) :

.. math::

   \zeta = \left[\frac{360 (1-\varepsilon)^2}{\varepsilon^3 Re_1}
           + \frac{B' (1-\varepsilon)}{\varepsilon^3}\right]\frac{l_0}{\delta},
   \qquad \Delta P = \zeta \frac{\rho w_1^2}{2}

avec ``w1`` la vitesse en fût vide (débit / section de la cuve), ``δ = φ₁ dgr``
la taille caractéristique des grains et ``Re1 = w1 δ / ν``. Le premier terme
(visqueux) domine aux faibles vitesses, le second (inertiel) aux fortes.

Exemple : filtre à sable de 1,6 m, 20 m³/h d'eau
-------------------------------------------------

.. code-block:: python

    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect
    from ThermodynamicCycles.Hydraulic import ErgunPackedBed

    def source(debit_m3h=20.0):
        s = Source.Object()
        s.fluid, s.Ti_degC, s.Pi_bar = "water", 15, 3.0
        s.F_m3h = debit_m3h
        s.calculate()
        return s

    FILTRE = ErgunPackedBed.Object()
    FILTRE.d_hyd = 1.6                 # cuve de 1,6 m de diamètre
    FILTRE.epsilon_prime = 0.42        # porosité du lit de sable
    FILTRE.dgr = 0.001                 # grains de 1 mm
    FILTRE.phi1 = 1.0                  # coefficient de forme
    FILTRE.Bprime = 1.8                # grains lisses (4,0 rugueux)
    FILTRE.l0 = 1.0                    # 1 m de sable
    Fluid_connect(FILTRE.Inlet, source().Outlet)
    FILTRE.calculate()
    print(f"vitesse de filtration {FILTRE.w1 * 3600:.1f} m/h, Re1 = {FILTRE.Re1:.1f}, "
          f"dP = {FILTRE.delta_P / 1000:.2f} kPa ({FILTRE.delta_P / 9806.65:.2f} m d'eau)")

Sortie réelle :

.. code-block:: text

   vitesse de filtration 9.9 m/h, Re1 = 2.4, dP = 2.62 kPa (0.27 m d'eau)

Fiche du modèle
---------------

* **Ports** : ``Inlet``, ``Outlet`` (voir :doc:`../ports_connexions`).
* **Nœud de l'IHM** : « Lit de grains (Ergun) ».
* **Exceptions levées par le code** : ``ValueError``.

.. list-table::
   :header-rows: 1
   :widths: 26 26 48

   * - Entrée
     - Défaut
     - Commentaire du code
   * - ``d_hyd``
     - ``0.1``
     - m
   * - ``epsilon_prime``
     - ``0.4``
     - porosite (0..1)
   * - ``dgr``
     - ``0.01``
     - m, taille moyenne des grains
   * - ``phi1``
     - ``1.0``
     - coeff. de forme des grains
   * - ``Bprime``
     - ``1.8``
     - 1.8 lisse ; 4.0 rugueux
   * - ``l0``
     - ``0.5``
     - m, epaisseur du lit

Lignes du ``df`` de sortie : ``fluid``, ``F_kgs``, ``d_hyd_mm``, ``epsilon_prime``, ``dgr_mm``, ``phi1``, ``Bprime``, ``l0_m``, ``w1_ms``, ``Re1``, ``lambda_bed``, ``ksi_loc``, ``dP_Pa``, ``dP_kPa``.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 30 48

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``d_hyd``
     - diamètre de la **cuve** (m), pas d'un grain
     - Fixe la vitesse en fût vide ``w1``.
   * - ``epsilon_prime``
     - porosité du lit, strictement entre 0 et 1
     - Effet très fort, en ``(1 − ε)² / ε³`` : c'est elle qui baisse quand le
       filtre se colmate.
   * - ``dgr`` et ``phi1``
     - taille moyenne des grains (m) et coefficient de forme ; ``δ = φ₁ dgr``
     - En régime visqueux, la perte varie comme ``1/δ²``.
   * - ``Bprime``
     - 1,8 grains lisses, 4,0 grains rugueux (commentaire du code)
     - Pèse sur le terme inertiel, donc aux fortes vitesses.
   * - ``l0``
     - épaisseur du lit (m)
     - Proportionnelle.

Variante exécutée : taille des grains et colmatage
--------------------------------------------------

Même filtre, même débit ; on change le sable et on simule le colmatage par une
porosité qui baisse.

.. code-block:: python

    # variante : taille des grains et colmatage (porosité qui baisse), à la suite
    print("grains   porosité 0,45   porosité 0,42   porosité 0,38   porosité 0,34  (kPa)")
    for d_mm in [0.5, 1.0, 2.0]:
        ligne = []
        for eps in [0.45, 0.42, 0.38, 0.34]:
            FILTRE.dgr, FILTRE.epsilon_prime = d_mm / 1000, eps
            FILTRE.calculate()
            ligne.append(FILTRE.delta_P / 1000)
        print(f"{d_mm:3.1f} mm " + "".join(f"{x:15.2f}" for x in ligne))

Sortie réelle :

.. code-block:: text

   grains   porosité 0,45   porosité 0,42   porosité 0,38   porosité 0,34  (kPa)
   0.5 mm            7.59          10.38          16.01          25.31
   1.0 mm            1.92           2.62           4.04           6.39
   2.0 mm            0.49           0.67           1.03           1.63

Lecture : diviser la taille des grains par deux multiplie la perte par
quatre (régime visqueux). Une porosité qui passe de 0,42 à 0,34 en se
colmatant multiplie la perte par 2,4 : c'est la montée de ΔP qu'on surveille
pour déclencher un lavage, et la pompe doit être dimensionnée sur le filtre
**colmaté**, pas propre.

Cas limites refusés
-------------------

.. code-block:: python

    # à la suite : saisies refusées
    for nom, reglage in [("porosité 1,0", dict(epsilon_prime=1.0)),
                         ("grains de 0 mm", dict(epsilon_prime=0.42, dgr=0.0))]:
        for attribut, valeur in reglage.items():
            setattr(FILTRE, attribut, valeur)
        try:
            FILTRE.calculate()
        except ValueError as erreur:
            print(f"{nom:15s} refusé : {erreur}")

Sortie réelle :

.. code-block:: text

   porosité 1,0    refusé : epsilon_prime doit etre dans ]0,1[
   grains de 0 mm  refusé : dgr doit etre > 0

Pièges
------

.. code-block:: python

    # à la suite : rebrancher le même filtre sur une autre source
    from ThermodynamicCycles.Connect import detach_port

    FILTRE.dgr, FILTRE.epsilon_prime = 0.001, 0.42
    for debit in [200.0, 50.0]:                   # sans détacher : débits empilés
        Fluid_connect(FILTRE.Inlet, source(debit).Outlet)
        FILTRE.calculate()
        print(f"sans detach_port, source {debit:5.0f} m3/h : débit vu {FILTRE.Inlet.F * 3.6:6.1f} t/h")
    detach_port(FILTRE.Inlet)                     # on repart d'un port propre
    Fluid_connect(FILTRE.Inlet, source(50.0).Outlet)
    FILTRE.calculate()
    print(f"avec detach_port, source    50 m3/h : débit vu {FILTRE.Inlet.F * 3.6:6.1f} t/h")

Sortie réelle :

.. code-block:: text

   sans detach_port, source   200 m3/h : débit vu  199.8 t/h
   sans detach_port, source    50 m3/h : débit vu  219.8 t/h
   avec detach_port, source    50 m3/h : débit vu   50.0 t/h

* **Rebrancher un composant déjà raccordé empile les débits.** Un nouveau
  ``Fluid_connect`` sur le même port ajoute une branche au nœud hydraulique
  au lieu de remplacer l'ancienne : à partir du troisième branchement, le
  débit vu est la somme des sources précédentes (219,8 t/h au lieu de 50).
  Dans une boucle, appelez ``detach_port(port)`` (module
  ``ThermodynamicCycles.Connect``) avant de rebrancher, ou créez un objet neuf.
  Ce comportement vaut pour tous les composants à ports, pas seulement pour
  ce modèle.
* **Le sens d'écoulement n'est pas vu** : un lavage à contre-courant qui
  soulève le lit (fluidisation) n'est pas modélisé ; au-delà de la vitesse de
  fluidisation, la perte réelle plafonne au poids apparent du lit.
* **d_hyd est le diamètre de la cuve** : y mettre la taille des grains donne
  une vitesse absurde sans message.

.. _validation_lit_ergun:

Validation chiffrée : l'exemple 15.4 de Towler & Sinnott
--------------------------------------------------------

**Source.** G. Towler, R. Sinnott, *Chemical Engineering Design*, 3ᵉ éd.,
Butterworth-Heinemann, 2022, **Example 15.4, p. 551-552** (relu le 08/12/2026) :
perte de charge du dernier lit (R150) d'un réacteur catalytique à six lits par
l'équation d'Ergun (éq. 15.28). Données de la Table 15.8 p. 551 : ρ = 4,37 kg/m³,
μ = 1,65·10⁻⁵ Pa·s, 10 151 m³/h ; lit de 1,262 m pour un diamètre de 1,829 m,
billes de 1,588 mm, ε = 0,4. Résultat publié : u = 1,073 m/s, **ΔP = 73 027 Pa**
(0,73 bar).

**Montage.** La relation d'Ergun s'obtient avec ``A_lam = 300`` et
``Bprime = 3,5`` (150 et 1,75 de l'éq. 15.28 multipliés par 2, car le modèle
rapporte ζ à ρw²/2). Le gaz de l'exemple (mélange hydrogène-hydrocarbures) n'est
pas un fluide CoolProp : seules ρ et μ entrent dans la relation, on prend donc un
fluide de substitution qui a exactement ces deux valeurs. Le même lit est ensuite
calculé avec les constantes par défaut du modèle, celles d'Idel'chik (360 ; 1,8).

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Connect import Fluid_connect, reset_network
   from ThermodynamicCycles.Hydraulic import ErgunPackedBed

   # Towler & Sinnott, Chemical Engineering Design, 3e éd. (2022), Example 15.4,
   # lit R150, p. 551-552 : rho = 4,37 kg/m3, mu = 1,65e-5 Pa.s (Table 15.8),
   # 10 151 m3/h, lit de 1,262 m, diamètre 1,829 m, billes de 1,588 mm, eps = 0,4.
   # Seules rho et mu entrent dans la relation : on prend un fluide de SUBSTITUTION
   # qui a exactement ces deux valeurs (hydrogène à 450,74 °C et 135,293 bar).
   def lit(A_lam, Bprime):
       reset_network()
       s = Source.Object()
       s.fluid, s.Ti_degC, s.Pi_bar = "Hydrogen", 723.8886740852996 - 273.15, 135.29298376304098
       s.F_m3h = 10151
       s.calculate()
       b = ErgunPackedBed.Object()
       b.d_hyd, b.epsilon_prime, b.dgr, b.phi1, b.l0 = 1.829, 0.4, 0.001588, 1.0, 1.262
       b.A_lam, b.Bprime = A_lam, Bprime
       Fluid_connect(b.Inlet, s.Outlet)
       b.calculate()
       return b

   ergun = lit(300.0, 3.5)          # constantes d'Ergun (150 et 1,75, éq. 15.28)
   print(f"rho = {ergun.rho:.3f} kg/m3, mu = {ergun.mu:.3e} Pa.s, u = {ergun.w1:.4f} m/s")
   print(f"Ergun (A_lam 300, B' 3,5) : dP = {ergun.delta_P:.0f} Pa   (publié 73 027 Pa, "
         f"{(ergun.delta_P / 73027 - 1) * 100:+.2f} %)")
   idel = lit(360.0, 1.8)           # défaut du modèle : constantes d'Idel'chik
   print(f"Idel'chik (défaut 360, 1,8) : dP = {idel.delta_P:.0f} Pa   "
         f"({(idel.delta_P / 73027 - 1) * 100:+.1f} %)")

Sortie réelle :

.. code-block:: text

   rho = 4.370 kg/m3, mu = 1.650e-05 Pa.s, u = 1.0732 m/s
   Ergun (A_lam 300, B' 3,5) : dP = 73104 Pa   (publié 73 027 Pa, +0.10 %)
   Idel'chik (défaut 360, 1,8) : dP = 42723 Pa   (-41.5 %)

.. list-table:: Synthèse
   :header-rows: 1
   :widths: 40 20 20 20

   * - Réglage
     - Publié
     - Modèle
     - Écart
   * - ``A_lam = 300``, ``Bprime = 3,5`` (Ergun)
     - 73 027 Pa
     - 73 104 Pa
     - **+0,10 %**
   * - défaut ``360`` / ``1,8`` (Idel'chik)
     - 73 027 Pa
     - 42 723 Pa
     - **−41,5 %**

**Ce que les chiffres disent.**

- Réglé sur les constantes d'Ergun, le modèle retrouve l'exemple à 0,10 % ; le
  reste vient de la vitesse, arrondie à 1,073 m/s dans l'ouvrage (1,0732 ici).
- Avec ses constantes par défaut (Idel'chik, lit de grains lisses), il donne
  41,5 % de moins. Ce n'est pas une erreur de calcul mais un écart **entre deux
  corrélations** : Idel'chik annonce lui-même une précision de ±20 à 35 % pour les
  lits granulaires (*Handbook of Hydraulic Resistance*, 2008, p. 582, relu).

**Conclusion.** Validé contre l'exemple 15.4 avec les constantes d'Ergun. Pour un
lit de billes ou de catalyseur dimensionné « à la Ergun », régler
``A_lam = 300`` et ``Bprime = 3.5`` ; le défaut reste celui d'Idel'chik.

Voir :doc:`index` pour la liste de tous les modèles hydrauliques.

.. admonition:: Validation : Towler & Sinnott 2022, Example 15.4 p. 552
   :class: validation

   **Source** : G. Towler, R. Sinnott, *Chemical Engineering Design*, 3ᵉ éd., 2022,
   Example 15.4 (lit R150), p. 551-552, éq. 15.28 d'Ergun. **Montage** : même lit,
   ``A_lam = 300``, ``Bprime = 3,5``.

   .. list-table::
      :header-rows: 1

      * - Réglage
        - Publié
        - Modèle
        - Écart
      * - Ergun (300 ; 3,5)
        - 73 027 Pa
        - 73 104 Pa
        - +0,10 %
      * - Défaut Idel'chik
        - 73 027 Pa
        - 42 723 Pa
        - −41,5 %

   **Conclusion.** Validé avec les constantes d'Ergun (détail :
   :ref:`validation_lit_ergun`).
