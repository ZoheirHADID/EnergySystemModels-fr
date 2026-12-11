.. _echangeur_tubes_segmentes:

Condenseur et évaporateur à tubes, par segments
===============================================

À quoi ça sert
--------------

``SegmentedTubeCondenser`` et ``SegmentedTubeEvaporator`` calculent la puissance d'un échangeur dont vous
connaissez les **tubes**. Le fluide frigorigène circule dans les tubes, l'eau ou l'air autour, à contre-courant.
Le tube est découpé en cellules, car l'échange change beaucoup entre la vapeur, le mélange et le liquide.
Utilisez-les pour :

* choisir une longueur ou un nombre de tubes ;
* vérifier que le fluide sort bien liquide du condenseur, ou vapeur de l'évaporateur ;
* voir où l'échange est faible le long du tube.

Si vous voulez seulement le bilan du cycle, à températures imposées, :doc:`condenseur_evaporateur` suffit.

Exemple : condenseur au R134a refroidi par de l'eau
---------------------------------------------------

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.HEX import SegmentedTubeCondenser, SegmentedTubeEvaporator

   def remplir(port, fluide, P, h, debit):
       port.fluid, port.P, port.h, port.F = fluide, P, h, debit

   def condenseur(L=7.0, h_eau=3000.0, T_eau=30.0, correlation="cavallini"):
       c = SegmentedTubeCondenser.Object()
       c.d_i, c.d_o, c.L, c.n_tubes = 0.008, 0.00952, L, 4     # 4 tubes de cuivre en parallèle
       c.lambda_wall, c.h_o = 380.0, h_eau                     # cuivre ; échange côté eau, à fournir
       c.N, c.correlation = 40, correlation
       P = PropsSI("P", "T", 313.15, "Q", 1, "R134a")          # condensation à 40 °C
       remplir(c.Refrigerant_Inlet, "R134a", P, PropsSI("H", "P", P, "T", 333.15, "R134a"), 0.03)   # vapeur à 60 °C
       remplir(c.Secondary_Inlet, "Water", 3e5, PropsSI("H", "P", 3e5, "T", T_eau + 273.15, "Water"), 0.3)
       c.calculate()
       return c

   def ligne(nom, e):
       s, eau = e.Refrigerant_Outlet, e.Secondary_Outlet
       T = PropsSI("T", "P", s.P, "H", s.h, s.fluid) - 273.15
       h_l, h_v = (PropsSI("H", "P", s.P, "Q", q, s.fluid) for q in (0, 1))
       x = (s.h - h_l) / (h_v - h_l)
       etat = "liquide" if x <= 0 else "vapeur" if x >= 1 else f"titre {x:.2f}"
       T_eau = PropsSI("T", "P", eau.P, "H", eau.h, "Water") - 273.15
       print(f"{nom:22s} {e.Q_W / 1000:5.2f} kW  UA {e.UA_WK:4.0f} W/K  sortie {T:4.1f} °C, {etat:10s}  eau {T_eau:.1f} °C")

   c = condenseur()
   ligne("condenseur, 7 m", c)
   for i in (0, 10, 20, 30, 39):
       print(f"  cellule {i + 1:2d} : titre {c.x_profile[i]:5.2f}, échange intérieur {c.h_i_profile[i]:5.0f} W/(m².K)")

Sortie réelle :

.. code-block:: text

   condenseur, 7 m         5.75 kW  UA  709 W/K  sortie 35.3 °C, liquide     eau 34.6 °C
     cellule  1 : titre  1.12, échange intérieur   389 W/(m².K)
     cellule 11 : titre  0.89, échange intérieur  2631 W/(m².K)
     cellule 21 : titre  0.52, échange intérieur  2178 W/(m².K)
     cellule 31 : titre  0.15, échange intérieur  1421 W/(m².K)
     cellule 40 : titre -0.04, échange intérieur   397 W/(m².K)

L'échange est faible dans la vapeur surchauffée et dans le liquide, et six fois plus fort au début de la
condensation. Le fluide sort liquide à 35,3 °C, soit 4,7 K sous la température de condensation.

**Dans l'interface** : nœuds « Condenseur segmenté (tubes) » et « Évaporateur segmenté (tubes) ».

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 22 52

   * - Paramètre
     - Défaut
     - Ce qu'il change
   * - ``d_i``, ``d_o``
     - à saisir
     - Diamètres intérieur et extérieur du tube, en mètres.
   * - ``L``, ``n_tubes``
     - à saisir
     - Longueur parcourue par le fluide (m) et nombre de tubes **en parallèle**.
   * - ``lambda_wall``
     - à saisir
     - Conductivité du tube, en W/(m.K). Cuivre : environ 380.
   * - ``h_o``
     - à saisir
     - Coefficient d'échange côté eau ou air, en W/(m².K), rapporté à la surface extérieure du tube. Il n'est pas
       calculé.
   * - ``correlation``, condenseur
     - ``"cavallini"``
     - Ou ``"shah_2009"``, ``"dobson_chato"``.
   * - ``correlation``, évaporateur
     - ``"gungor_winterton"``
     - Ou ``"kandlikar"`` (certains fluides demandent ``F_fl``), ``"kim_mudawar"`` (petits tubes).
   * - ``N``
     - ``20``
     - Nombre de cellules. Prenez 40 ou plus si la vapeur entre surchauffée.

Variante : longueur, côté eau, évaporateur
------------------------------------------

.. code-block:: python

   # variante : longueur, côté eau, formule, puis évaporateur
   ligne("condenseur, 4 m", condenseur(L=4.0))
   ligne("condenseur, 10 m", condenseur(L=10.0))
   ligne("eau, échange de 1 000", condenseur(h_eau=1000.0))
   for nom in ("shah_2009", "dobson_chato"):
       ligne(nom, condenseur(correlation=nom))

   def evaporateur(L=4.0, N=40, correlation="gungor_winterton"):
       e = SegmentedTubeEvaporator.Object()
       e.d_i, e.d_o, e.L, e.n_tubes = 0.008, 0.00952, L, 4
       e.lambda_wall, e.h_o, e.N, e.correlation = 380.0, 3000.0, N, correlation
       P = PropsSI("P", "T", 275.15, "Q", 1, "R134a")          # évaporation à 2 °C
       remplir(e.Refrigerant_Inlet, "R134a", P, PropsSI("H", "P", P, "Q", 0.2, "R134a"), 0.03)      # titre 0,2 après détente
       remplir(e.Secondary_Inlet, "Water", 3e5, PropsSI("H", "P", 3e5, "T", 285.15, "Water"), 0.3)  # eau à 12 °C
       e.calculate()
       return e

   ligne("évaporateur, 3 m", evaporateur(L=3.0))
   ligne("évaporateur, 4 m", evaporateur(L=4.0))

Sortie réelle :

.. code-block:: text

   condenseur, 4 m         4.02 kW  UA  436 W/K  sortie 40.0 °C, titre 0.31  eau 33.2 °C
   condenseur, 10 m        5.96 kW  UA  823 W/K  sortie 30.6 °C, liquide     eau 34.8 °C
   eau, échange de 1 000   4.37 kW  UA  485 W/K  sortie 40.0 °C, titre 0.24  eau 33.5 °C
   shah_2009               5.72 kW  UA  701 W/K  sortie 36.1 °C, liquide     eau 34.6 °C
   dobson_chato            5.79 kW  UA  720 W/K  sortie 34.4 °C, liquide     eau 34.6 °C
   évaporateur, 3 m        4.28 kW  UA  524 W/K  sortie  2.0 °C, titre 0.92  eau 8.6 °C
   évaporateur, 4 m        4.85 kW  UA  616 W/K  sortie  6.3 °C, vapeur      eau 8.1 °C

* **Longueur** : à 4 m, un tiers du fluide sort encore en vapeur. De 7 à 10 m, la puissance n'augmente que de 4 %.
* **Côté eau** : un échange trois fois plus faible retire 24 % de la puissance, et la condensation n'est plus complète.
* **Formule** : les trois formules de condensation donnent la même puissance à 1 % près sur ce cas.
* **Évaporateur** : il faut environ 4 m pour que le fluide sorte en vapeur.

.. figure:: ../images/002_tubes_segmentes_profils.svg
   :alt: Échange intérieur et titre de vapeur par cellule le long du condenseur de 7 m et de l'évaporateur de 4 m
   :align: center
   :width: 652px

   Profils par cellule lus sur ``SegmentedTubeCondenser`` (exemple, 7 m) et ``SegmentedTubeEvaporator``
   (variante, 4 m) : ``h_i_profile`` en bleu, ``x_profile`` en ocre, cellules monophasiques en rouge pâle.
   Au condenseur, la cellule 11 redonne l'exemple : titre 0,89 et 2 631 W/(m².K). Les 7 premières cellules
   (vapeur surchauffée) et les 4 dernières (liquide) échangent autour de 400 W/(m².K). À l'évaporateur,
   l'échange monte à 3 491 W/(m².K), puis tombe à environ 320 W/(m².K) dans les 5 dernières cellules,
   en vapeur : c'est là que la sortie passe à 6,3 °C.

Cas limites refusés
-------------------

.. code-block:: python

   def sans_echange_eau():
       return condenseur(h_eau=None)

   for nom, calcul in (
           ("échange côté eau oublié", sans_echange_eau),
           ("formule d'ébullition", lambda: condenseur(correlation="gungor_winterton")),
           ("Kandlikar au R134a", lambda: evaporateur(correlation="kandlikar")),
           ("Kim-Mudawar, tube de 8 mm", lambda: evaporateur(correlation="kim_mudawar"))):
       try:
           calcul()
           print(nom, ": accepté")
       except ValueError as exc:
           print(f"{nom} : {exc}")

   ligne("eau à 45 °C", condenseur(T_eau=45.0))      # accepté : plus chaude que la condensation

Sortie réelle :

.. code-block:: text

   échange côté eau oublié : Condenseur segmenté : à spécifier : h_o
   formule d'ébullition : corrélation 'gungor_winterton' : ('cavallini', 'shah_2009', 'dobson_chato')
   Kandlikar au R134a : Kandlikar (1990) : F_fl n'est tabule (Table 4) que pour Neon, Nitrogen, R11, R113, R114, R12, R13B1, R152A, R22, Water ; fournir F_fl pour 'R134a'.
   Kim-Mudawar, tube de 8 mm : Dh = 0.008 hors de la base [0.00019 ; 0.0065] (Kim & Mudawar 2013)
   eau à 45 °C             0.49 kW  UA  249 W/K  sortie 45.0 °C, vapeur      eau 45.4 °C

Le dernier cas n'est pas refusé. L'eau est plus chaude que la température de condensation : la vapeur refroidit un
peu, mais ne condense pas. Lisez toujours l'état de sortie.

Pièges
------

* **La pression est constante.** Les pertes de charge ne sont pas calculées. Dans un tube long et fin, elles abaissent
  la température de saturation et changent la puissance.
* **``h_o`` décide souvent du résultat**, surtout avec de l'air. Avec des ailettes, saisissez une valeur équivalente
  rapportée au tube nu.
* **Assèchement ignoré.** Dans l'évaporateur, la formule d'ébullition est appliquée jusqu'au titre 1. L'échange réel
  chute avant.
* **``n_tubes`` compte les tubes en parallèle.** Pour un circuit de plusieurs passes, allongez ``L``.
* **Maillage doublé automatiquement.** Si ``N_used`` est plus grand que ``N``, l'échange d'ébullition est faussé
  (contrôle ci-dessous). Relancez avec ``N`` égal à ``N_used`` ou plus. Le défaut est signalé à la bibliothèque.
* **Kim & Mudawar ne vaut que pour les mini-canaux.** Le domaine de la base (2013) est Dh de 0,19 à 6,5 mm,
  G de 19 à 1 608 kg/(m² s), P/P_crit de 0,005 à 0,69. Hors domaine, ``KimMudawarRangeError`` (une ``ValueError``).
  Appel direct de la formule :

  .. code-block:: python

     from CoolProp.CoolProp import PropsSI
     from HeatTransfer import FlowBoiling

     P = PropsSI("P", "T", 273.15 + 5, "Q", 0, "R134a")   # R134a à 5 °C
     args = dict(fluid="R134a", P=P, G=300.0, x=0.3, q_H=10_000.0)
     print("Dh 2 mm  : h =", round(FlowBoiling.kim_mudawar_2013(Dh=0.002, **args)), "W/m²K")
     try:
         FlowBoiling.kim_mudawar_2013(Dh=0.012, **args)
     except FlowBoiling.KimMudawarRangeError as err:
         print("Dh 12 mm : refusé :", err)

  Sortie réelle :

  .. code-block:: text

     Dh 2 mm  : h = 3135 W/m²K
     Dh 12 mm : refusé : Dh = 0.012 hors de la base [0.00019 ; 0.0065] (Kim & Mudawar 2013)

  Pour un tube de 8 à 12 mm, prenez ``"gungor_winterton"``.
* **Les formules lisent les propriétés au point de saturation, à P.** Vérifiez-les avec
  ``SaturationProperties`` : T_sat, ρ liquide et vapeur, viscosités, k et cp du liquide,
  chaleur latente, Pr du liquide, pression critique (CoolProp).

  .. code-block:: python

     from CoolProp.CoolProp import PropsSI
     from HeatTransfer.FlowBoiling import SaturationProperties

     P = PropsSI("P", "T", 273.15 + 5, "Q", 0, "R134a")
     s = SaturationProperties("R134a", P)
     print(f"T_sat {s.T_sat - 273.15:.2f} °C, h_lv {s.h_lv / 1000:.1f} kJ/kg")
     print(f"rho_l {s.rho_l:.1f}, rho_v {s.rho_v:.2f} kg/m3, Pr_l {s.Pr_l:.2f}, P/Pcrit {P / s.P_crit:.3f}")

  Sortie réelle :

  .. code-block:: text

     T_sat 5.00 °C, h_lv 194.7 kJ/kg
     rho_l 1278.1, rho_v 17.13 kg/m3, Pr_l 3.77, P/Pcrit 0.086

  P/P_crit = 0,086 est dans le domaine de Kim & Mudawar (0,005 à 0,69).

  .. figure:: ../images/002_r134a_proprietes_saturation.svg
     :alt: Chaleur latente et pression réduite du R134a saturé entre -10 et 60 °C
     :align: center
     :width: 652px

     ``SaturationProperties`` du R134a, de −10 à 60 °C. Le point à 5 °C redonne la sortie ci-dessus :
     194,7 kJ/kg et P/P_crit = 0,086. La chaleur latente baisse de 206,0 à 139,1 kJ/kg ; la pression
     réduite monte de 0,049 à 0,414, toujours sous la limite de 0,69 de Kim & Mudawar.

Contrôle : article de Cavallini et intégration indépendante
-----------------------------------------------------------

.. code-block:: python

   import math
   from scipy.integrate import solve_ivp
   from scipy.optimize import brentq
   from HeatTransfer import FlowBoiling, FlowCondensation

   # 1. formule de Cavallini : R134a, 40 °C, tube de 8 mm, paroi 4 K plus froide, contre la figure 11 de l'article
   P40 = PropsSI("P", "T", 313.15, "Q", 0, "R134a")
   for x, G, publie in ((0.1, 50, 1131), (0.5, 100, 1948), (0.5, 400, 3560), (0.95, 800, 9403)):
       h = FlowCondensation.cavallini_2006("R134a", P40, G, x, 0.008, delta_T=4.0)["h"]
       print(f"titre {x}, {G} kg/(m².s) : publié {publie}, modèle {h:.0f} W/(m².K), {100 * (h / publie - 1):+.1f} %")

   # 2. évaporateur de 3 m réintégré sans le maillage, en partant de l'eau sortante du modèle
   e = evaporateur(L=3.0)
   P2, d_i, d_o = e.Refrigerant_Inlet.P, e.d_i, e.d_o
   latente = PropsSI("H", "P", P2, "Q", 1, "R134a") - PropsSI("H", "P", P2, "Q", 0, "R134a")
   G = 0.03 / 4 / (math.pi * d_i ** 2 / 4)
   paroi = d_o * math.log(d_o / d_i) / (2 * 380.0)

   def derivees(z, y):
       x, h_eau = y
       ecart_T = PropsSI("T", "P", 3e5, "H", h_eau, "Water") - 275.15
       def bilan(q):                                  # q : flux sur la surface intérieure
           h_i = FlowBoiling.gungor_winterton_1986("R134a", P2, G, x, d_i, q, True)["h"]
           return q * d_i - d_o * ecart_T / (d_o / (d_i * h_i) + paroi + 1 / 3000.0)
       puissance = 4 * math.pi * d_i * brentq(bilan, 1.0, 1e5)          # W par mètre, 4 tubes
       return [puissance / 0.03 / latente, puissance / 0.3]

   fin = solve_ivp(derivees, (0.0, 3.0), [0.2, e.Secondary_Outlet.h], rtol=1e-8, atol=1e-8).y[:, -1]
   print(f"puissance : modèle {e.Q_W:.1f} W, intégration {0.03 * latente * (fin[0] - 0.2):.1f} W")
   print(f"eau entrante : donnée 12.000 °C, retrouvée {PropsSI('T', 'P', 3e5, 'H', fin[1], 'Water') - 273.15:.3f} °C")

   # 3. maillage trop grossier, doublé automatiquement
   for N in (5, 10):
       m = evaporateur(L=6.0, N=N)
       print(f"N = {N:2d}, {m.N_used} cellules utilisées : {m.Q_W:.0f} W, échange intérieur maximal {max(m.h_i_profile):.0f} W/(m².K)")

Sortie réelle :

.. code-block:: text

   titre 0.1, 50 kg/(m².s) : publié 1131, modèle 1142 W/(m².K), +1.0 %
   titre 0.5, 100 kg/(m².s) : publié 1948, modèle 1958 W/(m².K), +0.5 %
   titre 0.5, 400 kg/(m².s) : publié 3560, modèle 3570 W/(m².K), +0.3 %
   titre 0.95, 800 kg/(m².s) : publié 9403, modèle 9370 W/(m².K), -0.4 %
   puissance : modèle 4284.2 W, intégration 4284.1 W
   eau entrante : donnée 12.000 °C, retrouvée 12.000 °C
   N =  5, 10 cellules utilisées : 4978 W, échange intérieur maximal 2936 W/(m².K)
   N = 10, 10 cellules utilisées : 4983 W, échange intérieur maximal 3469 W/(m².K)

.. admonition:: Validation : Cavallini et al. 2006, et intégration indépendante
   :class: validation

   **Source** : A. Cavallini et al., 2006, figure 11, p. 36 : R134a à 40 °C, tube de 8 mm, paroi 4 K plus froide.
   Figure relue ; les valeurs sont celles relevées sur l'image par le test de la bibliothèque. C'est la courbe
   calculée par les auteurs, pas une mesure.
   **Montage** : code ci-dessus. L'évaporateur est réintégré avec ``scipy``, sans le maillage du modèle mais avec la
   même formule d'ébullition.

   .. list-table::
      :header-rows: 1
      :widths: 40 22 22 16

      * - Cas
        - Attendu
        - Modèle
        - Écart
      * - Cavallini, titre 0,1, 50 kg/(m².s)
        - 1 131 W/(m².K)
        - 1 142 W/(m².K)
        - +1,0 %
      * - Cavallini, titre 0,5, 100 kg/(m².s)
        - 1 948 W/(m².K)
        - 1 958 W/(m².K)
        - +0,5 %
      * - Cavallini, titre 0,5, 400 kg/(m².s)
        - 3 560 W/(m².K)
        - 3 570 W/(m².K)
        - +0,3 %
      * - Cavallini, titre 0,95, 800 kg/(m².s)
        - 9 403 W/(m².K)
        - 9 370 W/(m².K)
        - −0,4 %
      * - Évaporateur de 3 m, intégration à part
        - 4 284,1 W
        - 4 284,2 W
        - moins de 0,01 %

   **Ce que disent les chiffres.** La formule de condensation est bien programmée et le découpage en cellules est
   juste. Quand le modèle double lui-même son maillage, l'échange d'ébullition maximal baisse de 15 % (2 936 au lieu
   de 3 469). Ici, la puissance change peu, car l'évaporateur est assez long.

   **Conclusion.** Le calcul est cohérent, mais aucun essai d'un échangeur complet n'a été comparé. Gardez une
   marge sur la longueur.

Voir aussi
----------

- :doc:`condenseur_evaporateur` — condenseur et évaporateur à températures imposées ;
- :doc:`chiller` — groupe froid assemblé avec ces deux échangeurs ;
- :doc:`echangeur_double_tube` — échangeur sans changement d'état.
