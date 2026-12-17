.. _echangeur_double_tube:

Échangeur double tube — ``DoublePipe``
======================================

À quoi ça sert
--------------

Un échangeur double tube est un tube placé dans un autre. Un fluide passe dans le tube intérieur,
l'autre dans l'espace annulaire. ``DoublePipe`` calcule sa conductance ``UA`` et ses pertes de charge à
partir des **dimensions**. Utilisez-le pour :

* choisir une longueur ou des diamètres ;
* estimer l'effet de l'encrassement ;
* décider quel fluide passe à l'intérieur.

``DoublePipe`` décrit la géométrie. ``TwoStreamSteadyHEX`` (:doc:`echangeurs`) calcule les températures de
sortie. Pour un faisceau de tubes dans une calandre, voir :doc:`echangeur_calandre`.

Exemple : eau à 80 °C refroidie par de l'eau à 15 °C
----------------------------------------------------

.. code-block:: python

   from HeatTransfer.DoublePipe import DoublePipe
   from ThermodynamicCycles.Connect import Fluid_connect
   from ThermodynamicCycles.HEX.TwoStreamSteadyHEX import TwoStreamSteadyHEX
   from ThermodynamicCycles.Source import Source

   def eau(T_degC, debit_kgs):
       s = Source.Object()
       s.fluid, s.Ti_degC, s.Pi_bar, s.F = "water", T_degC, 3.0, debit_kgs
       s.calculate()
       return s.Outlet

   def echangeur(tube, chaud=(80, 0.3), froid=(15, 0.4), fluide1="tube", pertes=True):
       ech = TwoStreamSteadyHEX(mode="ntu")          # contre-courant par défaut
       Fluid_connect(ech.Inlet1, eau(*chaud))
       Fluid_connect(ech.Inlet2, eau(*froid))
       ech.geometry = tube                           # UA calculé, plus imposé
       ech.geometry_side1 = fluide1                  # où passe le fluide 1 : "tube" ou "annulus"
       ech.geometry_pressure_drop = pertes           # pertes de charge calculées aussi
       ech.calculate()
       return ech

   def ligne(nom, e):
       print(f"{nom:24s} UA {e.UA:5.0f} W/K  {e.Qth / 1000:5.1f} kW  chaud {e.Outlet1.T - 273.15:.1f} °C  "
             f"froid {e.Outlet2.T - 273.15:.1f} °C  pertes {e.P_drop / 1000:.1f} / {e.P_drop_2 / 1000:.1f} kPa")

   # tube inox 16/20 mm dans un tube de 32 mm, 6 m de long
   tube = DoublePipe(d_i=0.016, d_o=0.020, D=0.032, L=6.0, lambda_wall=15.0)
   ligne("6 m, propre", echangeur(tube))

Sortie réelle :

.. code-block:: text

   6 m, propre              UA   704 W/K   30.7 kW  chaud 55.6 °C  froid 33.3 °C  pertes 8.6 / 5.6 kPa

Les pertes de charge sont données dans l'ordre fluide 1 / fluide 2, donc ici tube / espace annulaire. Le
modèle recalcule ``UA`` jusqu'à ce que les températures moyennes ne changent plus ; ``geometry_status`` vaut
alors ``"converged"``.

**Dans l'interface** : nœud de l'échangeur ε-NUT, champ « Origine de UA », choix « Double tube (géométrie,
VDI) ». Les diamètres s'y saisissent en millimètres.

UA selon le débit du fluide froid
---------------------------------

.. figure:: ../images/002_double_tube_ua_debit.svg
   :alt: UA du double tube selon le débit d'eau froide, avec la bande refusée du VDI

   Le même montage (16/20 mm dans 32 mm, 6 m, eau à 80 °C / 0,3 kg/s contre eau à 15 °C) dont on fait varier
   le débit froid. En bas à gauche le régime annulaire laminaire (``Re*`` ≤ 2 300), à droite le turbulent
   (``Re*`` ≥ 10 000) ; entre 0,107 et 0,464 kg/s (mesuré), le modèle **lève ``VDIRangeError``** : la bande
   2 300 < ``Re*`` < 10 000 n'est couverte ni par la forme laminaire (64/``Re*``) ni par la forme turbulente
   du VDI L1.2. Un débit froid qui tombe dans cette bande n'est pas une erreur de saisie : c'est le modèle
   qui refuse de répondre. Le diamant marque l'exemple de la page (0,4 kg/s, UA 704 W/K).

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Paramètre
     - Défaut
     - Ce qu'il change
   * - ``d_i``, ``d_o``
     - à saisir
     - Diamètres intérieur et extérieur du tube intérieur, en **mètres**.
   * - ``D``
     - à saisir
     - Diamètre **intérieur** du tube extérieur, en mètres.
   * - ``L``
     - à saisir
     - Longueur d'échange (m). Pour plusieurs longueurs en série, saisissez le total.
   * - ``lambda_wall``
     - ``None``
     - Conductivité du tube (W/(m.K)) : environ 15 pour l'inox. ``None`` : résistance de paroi négligée.
   * - ``fouling_i``, ``fouling_o``
     - ``0``
     - Résistances d'encrassement (m².K/W), à l'intérieur et à l'extérieur du tube. Çengel (tableau 11-2,
       p. 657) donne 0,0001 pour une eau à moins de 50 °C et 0,0002 au-dessus.
   * - ``geometry_side1``
     - ``"tube"``
     - Réglage de l'échangeur : côté où passe le fluide 1, ``"tube"`` ou ``"annulus"``.
   * - ``geometry_pressure_drop``
     - ``False``
     - Réglage de l'échangeur : ``True`` pour calculer les pertes de charge.
   * - ``arrangement``
     - ``"counterflow"``
     - Réglage de l'échangeur : contre-courant, ou ``"parallelflow"`` pour des courants parallèles.

Variante : longueur, encrassement, côtés inversés
-------------------------------------------------

.. code-block:: python

   # variante : longueur, encrassement, inversion des côtés
   def inox(L, **options):
       return DoublePipe(0.016, 0.020, 0.032, L, lambda_wall=15.0, **options)

   ligne("12 m", echangeur(inox(12.0)))
   ligne("24 m", echangeur(inox(24.0)))
   ligne("6 m, encrassé", echangeur(inox(6.0, fouling_i=1e-4, fouling_o=1e-4)))
   ligne("6 m, chaud à l'extérieur", echangeur(inox(6.0), fluide1="annulus"))

   # longueur nécessaire pour sortir l'eau chaude à 45 °C (dichotomie)
   court, long = 1.0, 50.0
   while long - court > 0.001:
       milieu = (court + long) / 2
       if echangeur(inox(milieu), pertes=False).Outlet1.T - 273.15 > 45:
           court = milieu
       else:
           long = milieu
   print(f"longueur pour 45 °C : {long:.1f} m")

Sortie réelle :

.. code-block:: text

   12 m                     UA  1425 W/K   46.4 kW  chaud 43.1 °C  froid 42.7 °C  pertes 17.6 / 10.9 kPa
   24 m                     UA  2878 W/K   61.8 kW  chaud 30.8 °C  froid 51.9 °C  pertes 35.8 / 21.3 kPa
   6 m, encrassé            UA   493 W/K   23.8 kW  chaud 61.0 °C  froid 29.2 °C  pertes 8.6 / 5.7 kPa
   6 m, chaud à l'extérieur UA   728 W/K   31.4 kW  chaud 55.0 °C  froid 33.8 °C  pertes 2.8 / 16.8 kPa
   longueur pour 45 °C : 10.8 m

Doubler la longueur double ``UA`` et les pertes de charge, mais pas la puissance : de 12 à 24 m, elle n'augmente
que d'un tiers. Une résistance de 0,0001 m².K/W de chaque côté retire 22 % de la puissance. Inverser les côtés
change peu l'échange, mais triple la perte de charge du fluide froid.

Cas limites refusés
-------------------

.. code-block:: python

   for nom, calcul in (
           ("tube extérieur trop petit", lambda: echangeur(DoublePipe(0.016, 0.020, 0.018, 6.0))),
           ("débit froid de 0,15 kg/s", lambda: echangeur(tube, froid=(15, 0.15))),
           ("côté mal nommé", lambda: echangeur(tube, fluide1="calandre"))):
       try:
           calcul()
           print(nom, ": accepté")
       except ValueError as exc:
           print(f"{nom} : {exc}")
   ligne("0,15 kg/s, sans pertes", echangeur(tube, froid=(15, 0.15), pertes=False))

Sortie réelle :

.. code-block:: text

   tube extérieur trop petit : calandre : D > d_o requis
   débit froid de 0,15 kg/s : espace annulaire : Re = 4367 dans 2 300-10^4, non couvert par le VDI L1.2 (ni laminaire ni turbulent)
   côté mal nommé : geometry_side1 'calandre' : 'tube' or 'annulus'
   0,15 kg/s, sans pertes   UA   342 W/K   15.7 kW  chaud 67.5 °C  froid 40.0 °C  pertes 0.0 / 0.0 kPa

Entre Re = 2 300 et 10 000, la source ne donne pas de perte de charge pour l'espace annulaire : le modèle
refuse. Calculez alors l'échange seul, avec ``geometry_pressure_drop = False``.

Pièges
------

* **Diamètres en mètres** en Python, en millimètres dans l'interface.
* **Encrassement nul par défaut** : le résultat est celui d'un appareil neuf. Ajoutez une résistance pour
  dimensionner.
* **Les coudes et les raccords ne sont pas comptés** dans les pertes de charge, et le tube est supposé lisse.
* **Fluide visqueux et tube court** : le coefficient d'échange dépend beaucoup de la longueur. Dans le
  contrôle ci-dessous, celui de l'huile est presque trois fois plus élevé sur 5 m que sur 500 m. Ne reprenez
  pas un coefficient d'une longueur à l'autre.
* **La viscosité à la paroi n'est pas corrigée** quand ``DoublePipe`` est utilisé dans l'échangeur. Pour une
  huile, attendez-vous à un écart supplémentaire.
* **Pas de condensation ni d'ébullition** : les formules sont celles d'un liquide ou d'un gaz.

Contrôle : trois exemples publiés
---------------------------------

.. code-block:: python

   import math
   from HeatTransfer.DoublePipe import FluidProps, ua_from_coefficients

   def ecart(nom, publie, modele, unite):
       print(f"{nom:38s} publié {publie:8.4g}  modèle {modele:8.4g} {unite}  {100 * (modele / publie - 1):+.1f} %")

   # Çengel 11-1 : eau 0,5 kg/s dans un tube de 2 cm, huile 0,8 kg/s autour (3 cm), écoulements établis
   def fluide(debit, rho, nu, k, Pr):
       return FluidProps(m_dot=debit, rho=rho, mu=nu * rho, k=k, cp=Pr * k / (nu * rho))

   eau45 = fluide(0.5, 990.1, 0.602e-6, 0.637, 3.91)
   huile80 = fluide(0.8, 852.0, 3.794e-5, 0.138, 499.3)
   tres_long = DoublePipe(d_i=0.0199999, d_o=0.02, D=0.03, L=1e5)        # paroi mince, entrée négligeable
   ecart("11-1, eau dans le tube", 7663, tres_long.alpha_tube(eau45), "W/m².K")
   ecart("11-1, huile autour", 75.2, tres_long.alpha_annulus(huile80), "W/m².K")
   ecart("11-1, coefficient global", 74.5, tres_long.UA(eau45, huile80) / (math.pi * 0.02 * 1e5), "W/m².K")

   # Çengel 11-2 : coefficients et encrassements donnés, tube inox 15/19 mm, 1 m
   ua = ua_from_coefficients(800, 1200, 0.015, 0.019, 1.0, lambda_wall=15.1, fouling_i=4e-4, fouling_o=1e-4)
   ecart("11-2, résistance totale", 0.0532, 1 / ua, "K/W")
   ecart("11-2, U sur la surface intérieure", 399, ua / (math.pi * 0.015), "W/m².K")
   ecart("11-2, U sur la surface extérieure", 315, ua / (math.pi * 0.019), "W/m².K")

   # VDI Heat Atlas, G2 § 7, cas a : décane 0,05 kg/s de 0 à 40 °C, paroi à 100 °C, 18,8 m
   decane = FluidProps(m_dot=0.05, rho=730.0, mu=92.1e-5, k=0.126, cp=2173.0, Pr_w=8.66)
   h = DoublePipe(d_i=0.0199999, d_o=0.02, D=0.04, L=18.8).alpha_annulus(decane)
   ecart("VDI, décane dans l'espace annulaire", 46.9, h, "W/m².K")
   ecart("VDI, puissance", 4337.8, h * math.pi * 0.02 * 18.8 * 40 / math.log(100 / 60), "W")

   # effet de l'entrée : la même huile dans un échangeur court
   for L in (5, 50, 500):
       print(f"huile, {L:3d} m : {DoublePipe(0.0199999, 0.02, 0.03, L).alpha_annulus(huile80):.0f} W/m².K")

Sortie réelle :

.. code-block:: text

   11-1, eau dans le tube                 publié     7663  modèle     8680 W/m².K  +13.3 %
   11-1, huile autour                     publié     75.2  modèle    73.45 W/m².K  -2.3 %
   11-1, coefficient global               publié     74.5  modèle    72.83 W/m².K  -2.2 %
   11-2, résistance totale                publié   0.0532  modèle  0.05314 K/W  -0.1 %
   11-2, U sur la surface intérieure      publié      399  modèle    399.3 W/m².K  +0.1 %
   11-2, U sur la surface extérieure      publié      315  modèle    315.3 W/m².K  +0.1 %
   VDI, décane dans l'espace annulaire    publié     46.9  modèle    46.89 W/m².K  -0.0 %
   VDI, puissance                         publié     4338  modèle     4337 W  -0.0 %
   huile,   5 m : 230 W/m².K
   huile,  50 m : 115 W/m².K
   huile, 500 m : 80 W/m².K

.. admonition:: Validation : Çengel 2015 et VDI Heat Atlas 2010
   :class: validation

   **Sources** : Çengel & Ghajar, *Heat and Mass Transfer*, 5e éd., 2015, exemples 11-1 (p. 657-659) et 11-2
   (p. 659-660), pages relues ; *VDI Heat Atlas*, 2e éd., 2010, chapitre G2, § 7, tableau 2 p. 706, valeurs
   transcrites dans le test de la bibliothèque.
   **Montage** : section ci-dessus (code exécuté).

   .. list-table::
      :header-rows: 1
      :widths: 38 23 23 16

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Çengel 11-1, eau dans le tube
        - 7 663 W/(m².K)
        - 8 680 W/(m².K)
        - +13,3 %
      * - Çengel 11-1, huile autour
        - 75,2 W/(m².K)
        - 73,4 W/(m².K)
        - −2,3 %
      * - Çengel 11-1, coefficient global
        - 74,5 W/(m².K)
        - 72,8 W/(m².K)
        - −2,2 %
      * - Çengel 11-2, résistance totale
        - 0,0532 K/W
        - 0,0531 K/W
        - −0,1 %
      * - Çengel 11-2, U intérieur / extérieur
        - 399 / 315 W/(m².K)
        - 399 / 315 W/(m².K)
        - +0,1 %
      * - VDI, décane
        - 46,9 W/(m².K)
        - 46,9 W/(m².K)
        - moins de 0,1 %
      * - VDI, puissance
        - 4 338 W
        - 4 337 W
        - moins de 0,1 %

   **Ce que disent les chiffres.** Pour l'eau, Çengel emploie une formule simplifiée (0,023 Re^0,8 Pr^0,4) et le
   modèle celle de Gnielinski, d'où les 13 %. Le coefficient global n'en dépend presque pas, car l'huile
   limite l'échange.

   **Conclusion.** Le calcul des résistances et l'écoulement laminaire autour du tube sont validés. En turbulent
   dans l'espace annulaire, la formule du VDI est appliquée telle qu'imprimée, mais l'exemple résolu du même
   ouvrage donne un échange 5 % plus élevé ; cet écart n'est pas expliqué. Les pertes de charge et l'échangeur
   complet de la première section n'ont pas de référence publiée ici.

Voir aussi
----------

- :doc:`echangeurs` — les autres modèles d'échangeurs ;
- :doc:`echangeur_calandre` — échangeur à faisceau de tubes ;
- :doc:`../004-hydraulic/index` — pertes de charge des coudes et des raccords.
