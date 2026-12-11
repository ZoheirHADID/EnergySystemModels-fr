.. _absorption_froid_negatif:

Froid négatif par absorption : ammoniac et nitrate de lithium
=============================================================

À quoi ça sert
--------------

Savoir si une chaleur perdue à 80-120 °C peut produire du froid **sous 0 °C**, et combien. Les machines courantes au bromure
de lithium ne le peuvent pas : leur réfrigérant est l'eau, qui gèle. Il faut de l'ammoniac, avec l'un de ces absorbants :

* l'**eau** : solution classique, mais il faut un rectifieur pour sécher la vapeur ;
* le **nitrate de lithium** (LiNO₃) : pas de rectifieur, car le sel ne s'évapore pas.

Cette page traite le second. Pour l'eau glacée au-dessus de 5 °C, voir :doc:`froid_absorption`.

Exemple : 100 kW de froid à −10 °C
----------------------------------

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.AbsorptionChiller.WorkingPairs import get_pair

   couple = get_pair("NH3-LiNO3 (Infante Ferreira 1984)")

   def machine(T_gen, T_cond, T_abs, T_evap, echangeur=0.8, froid_kW=100.0):
       """Cycle à simple effet. Températures en °C ; echangeur = efficacité de l'échangeur de solution."""
       P_bas, P_haut = couple.P_evap(T_evap), couple.P_cond(T_cond)                  # kPa
       riche, pauvre = couple.w_rich(T_abs, P_bas), couple.w_poor(T_gen, P_haut)     # fraction massique de NH3
       if riche <= pauvre:
           raise ValueError(f"générateur trop froid : solution riche {riche:.3f}, pauvre {pauvre:.3f}")
       circulation = (1 - pauvre) / (riche - pauvre)                 # kg de solution riche par kg de NH3
       T_retour = echangeur * T_abs + (1 - echangeur) * T_gen        # solution pauvre après l'échangeur
       if T_retour >= 27 and pauvre <= 0.3021 - 0.34e-3 * T_retour - 0.272e-5 * T_retour ** 2:
           raise ValueError(f"cristallisation : solution pauvre {pauvre:.3f} à {T_retour:.0f} °C")
       recupere = (circulation - 1) * (couple.h_sol(T_gen, pauvre) - couple.h_sol(T_retour, pauvre))
       # vapeur surchauffée : température du générateur, pression du condenseur
       vapeur = PropsSI("H", "T", T_gen + 273.15, "P", P_haut * 1000, "ammonia") / 1000 - couple.h_offset_coolprop_kJ
       q_gen = vapeur + (circulation - 1) * couple.h_sol(T_gen, pauvre) - circulation * couple.h_sol(T_abs, riche) - recupere
       q_froid = couple.h_vap(T_evap) - couple.h_liq_refrig(T_cond)                  # kJ par kg de NH3
       debit = froid_kW / q_froid
       return {"riche": riche, "pauvre": pauvre, "circulation": circulation, "COP": q_froid / q_gen,
               "chaleur_kW": debit * q_gen, "rejet_kW": froid_kW + debit * q_gen, "solution_kg_s": debit * circulation}

   r = machine(T_gen=100, T_cond=30, T_abs=30, T_evap=-10)
   print(f"chaleur à fournir    {r['chaleur_kW']:.0f} kW à 100 °C   (COP {r['COP']:.2f})")
   print(f"chaleur à évacuer    {r['rejet_kW']:.0f} kW à 30 °C")
   print(f"solution à pomper    {r['solution_kg_s']:.2f} kg/s, soit {r['circulation']:.1f} kg par kg d'ammoniac")

Sortie réelle :

.. code-block:: text

   chaleur à fournir    173 kW à 100 °C   (COP 0.58)
   chaleur à évacuer    273 kW à 30 °C
   solution à pomper    0.56 kg/s, soit 6.2 kg par kg d'ammoniac

Le COP est le froid produit divisé par la chaleur fournie. La consommation de la pompe de solution est négligée.

``get_pair`` rend ici la classe ``NH3LiNO3Pair`` du module ``ThermodynamicCycles.AbsorptionChiller.WorkingPairs_NH3LiNO3``,
avec ``model="infante_ferreira_1984"``.

.. figure:: ../images/002_nh3_lino3_equilibre.svg
   :alt: Pression d'équilibre de la solution ammoniac-nitrate de lithium selon la température et la concentration, et fraction d'ammoniac à l'équilibre sous les pressions de l'exemple
   :align: center
   :width: 652px

   À gauche, pression d'équilibre de la solution selon sa température, pour 35 à 55 % d'ammoniac en masse ; les tirets
   rouges sont les pressions de l'exemple (291 kPa à −10 °C, 1 167 kPa à 30 °C). À droite, la fraction d'ammoniac à
   l'équilibre sous ces deux pressions, lue par ``w_rich``. À 30 °C sous 291 kPa, la solution riche contient 48,3 %
   d'ammoniac, la valeur 0,483 du cas « source à 70 °C ». La courbe haute pression la rejoint à 73 °C : c'est la source
   minimale de la variante 2. Sous 1 167 kPa, la bibliothèque ne trouve aucun équilibre à 30 °C et en dessous : elle refuse le calcul.

**Dans l'interface** : exemple « Absorption NH3-LiNO3 (Sun 1998 tab. 4 et 5) », menu **File > Exemples > 2 - Froid et
cryogenie**, décrit dans :doc:`../interface/scenes/absorption_nh3_lino3_sun_1998_tab_4_et_5`. Cette scène surestime le COP : voir
le premier piège.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Paramètre
     - Ce qu'il change
   * - ``T_gen``
     - Température de la solution dans le générateur. La source doit être plus chaude, de l'écart de l'échangeur.
   * - ``T_cond``, ``T_abs``
     - Températures de rejet. Elles dépendent de la tour ou de l'aéroréfrigérant.
   * - ``T_evap``
     - Température d'évaporation, plus basse que le froid livré.
   * - ``echangeur``
     - Efficacité de l'échangeur entre solution riche et solution pauvre.
   * - ``froid_kW``
     - Puissance frigorifique. Les autres puissances lui sont proportionnelles.

Variante : quelle source de chaleur ?
-------------------------------------

.. code-block:: python

   # variante 1 : température de la source de chaleur
   for T in (80, 90, 100, 110, 120):
       r = machine(T, 30, 30, -10)
       print(f"source {T:3d} °C   COP {r['COP']:.2f}   circulation {r['circulation']:4.1f}")

   # variante 2 : température minimale de la source, pour deux couples à l'ammoniac
   from scipy.optimize import brentq
   eau = get_pair("NH3-H2O")

   def source_minimale(paire, T_rejet, T_evap):
       riche = paire.w_rich(T_rejet, paire.P_evap(T_evap))
       return brentq(lambda T: paire.w_poor(T, paire.P_cond(T_rejet)) - riche, T_rejet + 5, 130)

   for T_evap in (5, -10, -20):
       print(f"froid {T_evap:3d} °C, rejet 30 °C : source au-dessus de {source_minimale(couple, 30, T_evap):.0f} °C (LiNO3), "
             f"{source_minimale(eau, 30, T_evap):.0f} °C (eau)")
   print(f"froid -10 °C, rejet 40 °C : source au-dessus de {source_minimale(couple, 40, -10):.0f} °C (LiNO3)")

Sortie réelle :

.. code-block:: text

   source  80 °C   COP 0.52   circulation 19.5
   source  90 °C   COP 0.57   circulation  8.9
   source 100 °C   COP 0.58   circulation  6.2
   source 110 °C   COP 0.57   circulation  5.0
   source 120 °C   COP 0.56   circulation  4.2
   froid   5 °C, rejet 30 °C : source au-dessus de 56 °C (LiNO3), 59 °C (eau)
   froid -10 °C, rejet 30 °C : source au-dessus de 73 °C (LiNO3), 77 °C (eau)
   froid -20 °C, rejet 30 °C : source au-dessus de 85 °C (LiNO3), 91 °C (eau)
   froid -10 °C, rejet 40 °C : source au-dessus de 95 °C (LiNO3)

* **Source** : le COP ne dépasse pas 0,58. Au-delà de 90 °C, une source plus chaude réduit surtout le débit de solution à
  pomper.
* **Source minimale** : à cette température, le froid produit est nul. Prévoyez 15 à 20 K de plus.
* **Rejet** : de 30 à 40 °C, la source minimale monte de 22 K. En été, la machine peut s'arrêter de produire.
* **Absorbant** : le nitrate de lithium accepte une source 3 à 6 K plus froide que l'eau.

Cas limites refusés
-------------------

.. code-block:: python

   def essai(nom, calcul):
       try:
           print(nom, ":", calcul())
       except Exception as exc:
           print(f"{nom} : {str(exc)[:110]}")

   essai("source à 70 °C", lambda: machine(70, 30, 30, -10))
   essai("source trop chaude", lambda: machine(138, 30, 25, -5))
   essai("pression impossible", lambda: couple.w_rich(25, 5000))
   essai("couple inconnu", lambda: get_pair("NH3-NaSCN"))

   # accepté à tort par la bibliothèque : générateur à 60 °C
   from ThermodynamicCycles.Desorber.Desorber import Object as Desorber
   generateur = Desorber()
   generateur.pair, generateur.T_gen_degC, generateur.P_cond_kPa = couple, 60.0, 1167.0
   generateur.Inlet.w_refrig, generateur.Inlet.F, generateur.Inlet.T = 0.5356, 1.0, 313.15
   generateur.calculate()
   print(f"Desorber à 60 °C : vapeur {generateur.mdot_refrig:.3f} kg/s")

Sortie réelle :

.. code-block:: text

   source à 70 °C : générateur trop froid : solution riche 0.483, pauvre 0.497
   source trop chaude : cristallisation : solution pauvre 0.275 à 48 °C
   pression impossible : NH3-LiNO3 (Infante Ferreira 1984) : aucun équilibre à 25.00 °C et 5000.00 kPa ((1-X)^3 = -0.1593 hors de [0, 1
   couple inconnu : couple inconnu 'NH3-NaSCN' (LiBr-H2O, NH3-H2O, NH3-LiNO3, NH3-LiNO3 (Infante Ferreira 1984))
   Desorber à 60 °C : vapeur -0.022 kg/s

Les deux premiers refus viennent de la fonction ``machine``, pas de la bibliothèque. Le composant ``Desorber`` accepte un
générateur trop froid et rend un débit de vapeur **négatif**. Vérifiez toujours que ``mdot_refrig`` est positif.

Pièges
------

* **Vapeur du générateur.** ``couple.h_vap(T_gen)`` donne la vapeur saturée à cette température, donc à 62 bar pour 100 °C.
  La vraie vapeur est surchauffée, à la pression du condenseur. ``Desorber`` et l'interface emploient ``h_vap`` : aux
  températures du contrôle, leur COP vaut 0,708 au lieu de 0,614.
  La fonction ``machine`` fait le calcul correct.
* **Nom du couple.** ``get_pair("NH3-LiNO3")``, sans la mention « Infante Ferreira 1984 », donne un modèle simplifié, faux
  en valeur : 12 % d'ammoniac dans la solution riche, pour 53,5 % publiés.
* **Cristallisation.** La bibliothèque ne la contrôle pas. ``machine`` applique l'équation (1) d'Infante Ferreira à la
  solution pauvre après l'échangeur, à partir de 27 °C ; plus bas, rien n'est contrôlé. Gardez une marge, aussi à l'arrêt.
* **Ammoniac.** Le fluide est toxique et sous pression. La réglementation du site peut décider avant le COP.

Contrôle : Sun 1998 et Infante Ferreira 1984
--------------------------------------------

.. code-block:: python

   # Sun 1998 : générateur 100 °C, condenseur 30 °C, absorbeur 25 °C, évaporateur -5 °C
   r = machine(100, 30, 25, -5)
   print(f"solution riche      {100 * r['riche']:.2f} %")
   print(f"solution pauvre     {100 * r['pauvre']:.2f} %")
   print(f"circulation         {r['circulation']:.2f}")
   print(f"h sortie absorbeur  {couple.h_sol(25, 0.5351):.2f} kJ/kg")
   print(f"h sortie générateur {couple.h_sol(100, 0.3849):.2f} kJ/kg")
   print(f"COP                 {r['COP']:.3f}")

   # Infante Ferreira 1984 : température de source donnant le meilleur COP, rejet à 30 °C
   for T_evap, debut in ((-10, 80), (-25, 100)):
       meilleur = max(range(debut, 131), key=lambda T: machine(T, 30, 30, T_evap)["COP"])
       print(f"optimum à {T_evap} °C   {meilleur} °C")

Sortie réelle :

.. code-block:: text

   solution riche      53.57 %
   solution pauvre     38.45 %
   circulation         4.07
   h sortie absorbeur  -139.11 kJ/kg
   h sortie générateur 103.45 kJ/kg
   COP                 0.614
   optimum à -10 °C   98 °C
   optimum à -25 °C   126 °C

.. admonition:: Validation : Sun 1998 et Infante Ferreira 1984
   :class: validation

   **Source** : D.-W. Sun, *Comparison of the performances of NH3-H2O, NH3-LiNO3 and NH3-NaSCN absorption refrigeration
   systems*, Energy Conversion and Management 39 (1998) 357-368, tables 4 et 5 p. 362-363. C. A. Infante Ferreira, Solar
   Energy 32 (1984) 231-236 : équations (1), (11), (16) à (18), et températures optimales p. 231.
   **Montage** : code ci-dessus, échangeur de solution à 80 %. Infante Ferreira ne précise pas, p. 231, l'échangeur de ses
   optimums.

   .. list-table::
      :header-rows: 1
      :widths: 40 20 20 20

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Solution riche
        - 53,51 %
        - 53,57 %
        - +0,06 point
      * - Solution pauvre
        - 38,49 %
        - 38,45 %
        - −0,04 point
      * - Circulation
        - 4,09
        - 4,07
        - −0,5 %
      * - h sortie absorbeur
        - −139,11 kJ/kg
        - −139,11 kJ/kg
        - 0
      * - h sortie générateur
        - 103,45 kJ/kg
        - 103,45 kJ/kg
        - 0
      * - COP
        - 0,6247
        - 0,614
        - −1,7 %
      * - Source optimale, froid à −10 °C
        - 90 °C
        - 98 °C
        - +8 K
      * - Source optimale, froid à −25 °C
        - 115 °C
        - 126 °C
        - +11 K

   **Ce que disent les chiffres.** Les solutions et la circulation sont retrouvées. L'accord sur le COP est en partie un
   hasard. Sun compte l'ammoniac et la solution depuis deux origines différentes, ce qui ajoute 199 kJ/kg à la chaleur du
   générateur. Il prend aussi la vapeur saturée, ce qui en retire environ 241. Les deux erreurs se compensent presque.
   Les optimums sont plus hauts que ceux publiés, mais la courbe est plate : à 90 °C, le COP est à 1 % de son maximum.

   **Conclusion.** Les propriétés de la solution sont validées. Sun emploie les mêmes équations : ce n'est pas une
   comparaison à des mesures. Le COP reste celui d'une machine idéale, sans pertes thermiques et à l'équilibre dans chaque
   échangeur. Une machine réelle fera moins.

Voir aussi
----------

- :doc:`froid_absorption` — bromure de lithium, ammoniac-eau, composants ``Absorber`` et ``Desorber`` ;
- :doc:`../interface/scenes/absorption_nh3_lino3_sun_1998_tab_4_et_5` — le cycle dans l'interface.
