.. _echangeur_pincement:

Chaleur récupérable sur un fluide qui condense ou qui bout
==========================================================

À quoi ça sert
--------------

Calculer la chaleur **maximale** qu'un échangeur à contre-courant peut transférer quand l'un des fluides change d'état :

* eau chaude sur les gaz chauds d'un groupe froid ;
* vapeur sur des fumées ;
* condenseur ou évaporateur d'une machine frigorifique.

Vous donnez les deux débits, les entrées et le **pincement**, c'est-à-dire l'écart de température le plus faible admis entre
les deux fluides. Le modèle ``TwoStreamPinchBalanceHEX`` rend la puissance, les sorties et la surface.

Pourquoi un modèle à part ? Avec un changement d'état, le pincement se place souvent **au milieu** de l'échangeur. Vérifier
les deux extrémités ne suffit pas.

Exemple : eau chaude sur les gaz chauds d'un groupe à ammoniac
--------------------------------------------------------------

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.HEX import TwoStreamPinchBalanceHEX

   def echangeur(chaud, froid, pincement, U=800.0, points=100, modele=TwoStreamPinchBalanceHEX):
       """chaud et froid : (fluide, pression Pa, température °C, débit kg/s). U en W/m².K."""
       hx = modele()
       for port, (fluide, P, T, debit) in ((hx.Inlet1, chaud), (hx.Inlet2, froid)):
           port.fluid, port.P, port.F = fluide, P, debit
           port.h = PropsSI("H", "P", P, "T", T + 273.15, fluide)
       hx.pinch, hx.U, hx.n_segments = pincement, U, points
       hx.calculate()
       return hx

   # gaz chauds d'une installation à l'ammoniac : 110 °C, condensation à 35 °C, 0,1 kg/s
   P_cond = PropsSI("P", "T", 35 + 273.15, "Q", 1, "ammonia")
   gaz = ("ammonia", P_cond, 110, 0.1)

   hx = echangeur(gaz, ("water", 3e5, 15, 0.3), pincement=3)
   print(f"chaleur récupérée  {hx.Q_flow / 1000:.1f} kW")
   print(f"eau                15 -> {hx.Outlet2.T - 273.15:.1f} °C")
   print(f"surface            {hx.A:.1f} m²")
   print(f"pincement          {hx.dT_min:.1f} K, position : {hx.pinch_location}")

Sortie réelle :

.. code-block:: text

   chaleur récupérée  42.3 kW
   eau                15 -> 48.7 °C
   surface            4.5 m²
   pincement          3.0 K, position : internal

``internal`` : le pincement est à l'intérieur, au point où l'ammoniac commence à condenser. L'eau sort plus chaude que les
35 °C de condensation grâce à la désurchauffe des gaz.

**Dans l'interface** : nœud « Évapocondenseur ».

Ce que coûte un pincement plus petit
------------------------------------

.. figure:: ../images/002_pinch_balance_pincement.svg
   :alt: Puissance récupérée et surface selon le pincement, ammoniac 110 °C contre eau 15 °C

   Même montage, débit d'eau porté à 0,8 kg/s, pincement variable de 0,5 à 20 K. La puissance récupérée
   (bleu, axe gauche) diminue quand le pincement augmente ; la surface avec U = 800 W/m².K (rouge, axe droit)
   suit la même pente. Le trait pointillé marque la bascule mesurée de la position du pincement : entre 19
   et 20 K il quitte l'intérieur (``internal``) et passe en sortie chaude (``hot_outlet``) — l'ammoniac sort
   entièrement condensé. Passer de 20 à 1 K multiplie la chaleur récupérée par 4 (20,9 → 84,5 kW), mais la
   surface passe de 0,6 à 14,3 m² : c'est ce compromis que règle le pincement. Courbes tracées avec l'ancien profil
   (``saturation_points = False``) : la puissance y est trop haute de moins de 1 %, la surface de 12 % à 0,5 K et de 1 % à 1 K.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Paramètre
     - Ce qu'il change
   * - ``Inlet1``, ``Inlet2``
     - Fluide, pression, enthalpie et débit. ``Inlet1`` est toujours le fluide **chaud**.
   * - ``pinch``
     - Écart minimal (K). Plus petit : plus de chaleur, mais plus de surface.
   * - ``U``
     - Coefficient d'échange (W/m².K). Il ne change que la surface, pas la puissance.
   * - ``n_segments``
     - Nombre de tranches de chaleur égale le long de l'échangeur. 40 par défaut ; l'exemple en prend 100.
   * - ``saturation_points``
     - ``True`` par défaut : les points de bulle et de rosée des deux fluides sont contrôlés en plus des tranches. ``False``
       redonne le calcul des versions jusqu'à 202612230300.
   * - ``P_drop``, ``P_drop_2``
     - Pertes de charge (Pa), appliquées aux sorties seulement.

Variante : débit d'eau, puis vapeur sur fumées
----------------------------------------------

.. code-block:: python

   # variante 1 : débit d'eau
   for debit in (0.2, 0.5, 1.0, 3.0):
       hx = echangeur(gaz, ("water", 3e5, 15, debit), pincement=3)
       print(f"eau {debit:.1f} kg/s   {hx.Q_flow / 1000:5.1f} kW   sortie {hx.Outlet2.T - 273.15:4.1f} °C   {hx.A:4.1f} m²   {hx.pinch_location}")

   # variante 2 : vapeur à 8 bar sur des fumées à 300 °C (assimilées à de l'air), eau alimentaire à 105 °C
   from scipy.optimize import brentq
   h_vapeur = PropsSI("H", "P", 8e5, "Q", 1, "water")

   def vapeur(pincement, U=50.0):
       """Débit d'eau qui sort juste en vapeur saturée."""
       calcul = lambda debit: echangeur(("air", 1.013e5, 300, 2.0), ("water", 8e5, 105, debit), pincement, U)
       debit = brentq(lambda d: calcul(d).Outlet2.h - h_vapeur, 0.08, 0.2, xtol=1e-4)
       return debit, calcul(debit)

   for pincement in (10, 20, 40):
       debit, hx = vapeur(pincement)
       print(f"pincement {pincement} K   vapeur {debit * 3600:.0f} kg/h   fumées à {hx.Outlet1.T - 273.15:.0f} °C   {hx.A:.0f} m²")

Sortie réelle :

.. code-block:: text

   eau 0.2 kg/s    35.2 kW   sortie 57.1 °C    3.7 m²   internal
   eau 0.5 kg/s    56.5 kW   sortie 42.0 °C    6.3 m²   internal
   eau 1.0 kg/s    92.0 kW   sortie 37.0 °C   11.2 m²   internal
   eau 3.0 kg/s   141.3 kW   sortie 26.3 °C   11.7 m²   hot_outlet
   pincement 10 K   vapeur 434 kg/h   fumées à 164 °C   130 m²
   pincement 20 K   vapeur 398 kg/h   fumées à 175 °C   93 m²
   pincement 40 K   vapeur 326 kg/h   fumées à 198 °C   57 m²

* **Débit d'eau** : avec peu d'eau, elle sort à 57 °C, mais on récupère le quart de la chaleur obtenue à fort débit. Choisissez
  selon la température utile.
* **Position du pincement** : à 3 kg/s, il passe à la sortie de l'ammoniac, qui est alors entièrement condensé.
* **Vapeur** : passer le pincement de 40 à 10 K donne un tiers de vapeur en plus, pour 2,3 fois plus de surface.

Cas limites
-----------

.. code-block:: python

   def essai(nom, calcul):
       try:
           hx = calcul()
           print(f"{nom} : accepté, {hx.Q_flow / 1000:.1f} kW, {hx.A:.1f} m²")
       except Exception as exc:
           print(f"{nom} : {exc}")

   eau = ("water", 3e5, 15, 1.0)
   essai("fluides inversés", lambda: echangeur(eau, gaz, 3))
   essai("pincement trop grand", lambda: echangeur(gaz, eau, 100))
   essai("débit nul", lambda: echangeur(("ammonia", P_cond, 110, 0.0), eau, 3))
   essai("pincement négatif", lambda: echangeur(gaz, eau, -2))
   essai("U négatif", lambda: echangeur(gaz, eau, 3, U=-800))

   # mauvais modèle : cp constant, pris à l'entrée
   from ThermodynamicCycles.HEX import TwoStreamPinchConstrainedDesignHEX
   essai("modèle sans condensation", lambda: echangeur(gaz, eau, 3, modele=TwoStreamPinchConstrainedDesignHEX))

Sortie réelle :

.. code-block:: text

   fluides inversés : Pinch balance mode: stream 1 must be the HOT stream (T1 = 15.00 C < T2 = 110.00 C)
   pincement trop grand : Pinch balance mode infeasible: inlet temperature difference 95.000 K <= pinch 100 K
   débit nul : Pinch balance mode requires non-zero mass flow on both streams
   pincement négatif : Échangeur sous pincement : pincement = -2 K ; une valeur positive ou nulle est attendue
   U négatif : Échangeur sous pincement : U = -800 W/(m².K) ; un coefficient global strictement positif est attendu
   modèle sans condensation : Pincement à cp constant : le flux chaud (ammonia, 13.5 bar) change d'état entre 110.00 °C et 18.00 °C (saturation à 35.00 °C) ; le cp d'entrée ne vaut plus. Employer TwoStreamPinchBalanceHEX (bilan d'enthalpie).

Tous ces cas sont refusés. Le dernier message indique le bon modèle. Jusqu'à la version 202612230300, un ``U`` négatif donnait
une surface négative et le modèle à cp constant rendait 23 kW au lieu de 92, sans avertir.

Pièges
------

* **N'employez pas ``TwoStreamPinchConstrainedDesignHEX`` ici.** Son nom est proche, mais il garde la chaleur massique de
  l'entrée. Il ne convient qu'à deux fluides qui restent liquides ou gazeux, et refuse un changement d'état.
* **Fluide proche du point critique.** La chaleur massique varie alors fortement, et un pincement peut tomber entre deux
  points contrôlés. Augmentez ``n_segments`` et vérifiez que la puissance ne bouge plus. Loin du point critique, 10 points
  suffisent pour la puissance (contrôle ci-dessous).
* **Mélanges.** Si les points de bulle et de rosée ne sont pas calculables, un ``RuntimeWarning`` le dit : le pincement interne
  peut alors être manqué.
* **Un seul U pour tout l'échangeur.** Désurchauffe et condensation ont des coefficients très différents. La surface est un
  ordre de grandeur ; pour choisir un appareil, voir :doc:`condenseur_calandre` ou :doc:`echangeur_plaques`.
* **Puissance maximale, pas puissance d'un appareil existant.** Pour une surface connue, voir :doc:`echangeurs`.
* **Fumées.** L'air sec ne condense pas. Vérifiez à part le point de rosée, surtout l'acide.

Contrôle : Çengel et calculs à la main
--------------------------------------

.. code-block:: python

   # 1. Çengel, exemple 11-3 : vapeur condensée à 30 °C, eau de lac de 14 à 22 °C, U = 2 100 W/m².K
   P30 = PropsSI("P", "T", 303.15, "Q", 1, "water")
   hx = TwoStreamPinchBalanceHEX()
   hx.Inlet1.fluid, hx.Inlet1.P, hx.Inlet1.F, hx.Inlet1.h = "water", P30, 0.5, PropsSI("H", "P", P30, "Q", 1, "water")
   hx.Inlet2.fluid, hx.Inlet2.P, hx.Inlet2.F = "water", 3e5, 1087e3 / (4184 * 8)
   hx.Inlet2.h = PropsSI("H", "P", 3e5, "T", 14 + 273.15, "water")
   hx.pinch, hx.U = 30 - 22, 2100.0
   hx.calculate()
   print(f"puissance Çengel      {hx.Q_flow / 1000:.0f} kW")
   print(f"écart moyen Çengel    {hx.LMTD:.2f} K")
   print(f"surface Çengel        {hx.A:.1f} m²")

   # 2. pincement interne, à la main : au point de rosée (35 °C), l'eau est à 35 - 3 = 32 °C
   h_eau = lambda T: PropsSI("H", "P", 3e5, "T", T + 273.15, "water")
   desurchauffe = 0.1 * (PropsSI("H", "P", P_cond, "T", 383.15, "ammonia") - PropsSI("H", "P", P_cond, "Q", 1, "ammonia"))
   main = 1.0 * (h_eau(32) - h_eau(15)) + desurchauffe
   print(f"ammoniac, à la main   {main / 1000:.2f} kW")
   for points in (10, 40, 100, 400):
       print(f"ammoniac, {points:3d} points  {echangeur(gaz, eau, 3, points=points).Q_flow / 1000:.2f} kW")

   class AncienProfil(TwoStreamPinchBalanceHEX):          # variante : sans les points de bulle et de rosée
       def __init__(self):
           super().__init__()
           self.saturation_points = False

   for points in (10, 100):
       q = echangeur(gaz, eau, 3, points=points, modele=AncienProfil).Q_flow
       print(f"ancien profil, {points:3d} points  {q / 1000:.2f} kW")

   # 3. vapeur sur fumées, à la main : pincement de 20 K au début de l'ébullition
   h_air = lambda T: PropsSI("H", "P", 1.013e5, "T", T, "air")
   T_eb = PropsSI("T", "P", 8e5, "Q", 0, "water")
   debit = 2.0 * (h_air(573.15) - h_air(T_eb + 20)) / (h_vapeur - PropsSI("H", "P", 8e5, "Q", 0, "water"))
   print(f"vapeur, à la main     {debit * 3600:.1f} kg/h")
   print(f"vapeur, modèle        {vapeur(20)[0] * 3600:.1f} kg/h")

Sortie réelle :

.. code-block:: text

   puissance Çengel      1087 kW
   écart moyen Çengel    11.54 K
   surface Çengel        44.9 m²
   ammoniac, à la main   92.04 kW
   ammoniac,  10 points  92.04 kW
   ammoniac,  40 points  92.04 kW
   ammoniac, 100 points  92.04 kW
   ammoniac, 400 points  92.04 kW
   ancien profil,  10 points  100.88 kW
   ancien profil, 100 points  92.33 kW
   vapeur, à la main     398.4 kg/h
   vapeur, modèle        398.5 kg/h

.. admonition:: Validation : Çengel 11-3 et deux calculs à la main
   :class: validation

   **Source** : Y. A. Çengel et A. J. Ghajar, *Heat and Mass Transfer*, 5e éd. (2015), exemple 11-3 p. 667-668. Les deux
   autres contrôles sont des bilans à la main, sans source publiée.
   **Montage** : code ci-dessus. Pour Çengel, le débit d'eau est déduit de la puissance publiée et le pincement vaut
   30 − 22 = 8 K.

   .. list-table::
      :header-rows: 1
      :widths: 40 20 20 20

      * - Grandeur
        - Attendu
        - Modèle
        - Écart
      * - Puissance, Çengel
        - 1 087 kW
        - 1 087 kW
        - 0 (imposé par le montage)
      * - Écart moyen, Çengel
        - 11,5 K
        - 11,54 K
        - +0,3 %
      * - Surface, Çengel
        - 45 m²
        - 44,9 m²
        - −0,3 %
      * - Ammoniac, de 10 à 400 points
        - 92,04 kW
        - 92,04 kW
        - 0
      * - Vapeur sur fumées
        - 398,4 kg/h
        - 398,5 kg/h
        - +0,03 %

   **Ce que disent les chiffres.** La surface de Çengel est retrouvée. Le pincement interne est bien placé, au point de rosée
   de l'ammoniac comme au début de l'ébullition de l'eau. Le résultat ne dépend plus du nombre de points ;
   avec l'ancien profil, il était trop haut de 10 % à 10 points.

   **Conclusion.** La puissance maximale est validée pour un contre-courant parfait. La surface ne l'est qu'avec un ``U``
   uniforme, en condensation. Aucun appareil réel n'est comparé ici.

Voir aussi
----------

- :doc:`echangeurs` — les autres modèles d'échangeurs ;
- :doc:`../006-pinch_analysis/index` — le pincement de tout un site, avec plusieurs flux.
