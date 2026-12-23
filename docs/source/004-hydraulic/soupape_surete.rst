.. _soupape_surete:

Soupape de sûreté
=================

.. figure:: ../images/scene_soupape_de_surete_vapeur_gaz_et_liquide_crosby_1997.svg
   :alt: Scène PyqtSimulator : trois soupapes de sûreté, vapeur, gaz naturel et liquide
   :align: center
   :width: 100%

   La scène livrée : à gauche les fluides à évacuer, à droite les soupapes et leurs résultats.

.. warning::

   **Pré-dimensionnement seulement.** Les équations viennent du manuel Crosby de 1997. Les normes API 520 et
   ISO 4126 ne sont pas détenues : ce calcul ne prouve pas la conformité à ces normes. Le choix final d'une
   soupape revient au constructeur ou à l'organisme de contrôle.

À quoi ça sert
--------------

Une soupape de sûreté s'ouvre quand la pression dépasse son **tarage** et évacue le débit en excès. Choisissez la
classe selon votre question :

.. list-table::
   :header-rows: 1
   :widths: 40 32 28

   * - Question
     - Classe
     - Résultat principal
   * - Quelle section faut-il pour évacuer ce débit ?
     - ``SafetyReliefValveDesign``
     - ``A_required``, ``orifice``
   * - Quel débit évacue la soupape déjà posée ?
     - ``SafetyReliefValve``
     - ``capacity``, ``coverage``

Les deux traitent la vapeur d'eau, un gaz ou un liquide. Un mélange liquide-vapeur est refusé.

Exemple : choisir la soupape d'une chaudière vapeur
---------------------------------------------------

9 750 kg/h de vapeur saturée à évacuer, tarage à 15,5 bar au-dessus de l'atmosphère :

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Hydraulic import SafetyReliefValve, SafetyReliefValveDesign

   def choisir(fluide, kg_h, T_C, tarage_bar, **reglages):
       """Section requise ; T_C = None : vapeur saturée. Le service est pris à 90 % du tarage."""
       s = SafetyReliefValveDesign.Object()
       P = 0.9 * tarage_bar * 1e5 + 101e3
       s.Inlet.fluid, s.Inlet.P, s.Inlet.F = fluide, P, kg_h / 3600
       s.Inlet.h = PropsSI("H", "P", P, "Q", 1, fluide) if T_C is None else PropsSI("H", "P", P, "T", T_C + 273, fluide)
       s.P_set = tarage_bar * 1e5                 # tarage, manométrique
       s.P_atm = 101e3
       for nom, valeur in reglages.items():
           setattr(s, nom, valeur)
       s.calculate()
       return s

   s = choisir("Water", 9750, None, 15.5)
   print(s.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                                      SafetyReliefValveDesign
   Phase                                               vapeur
   Pression de décharge (kPa abs)                      1806.0
   Section requise (mm2)                          1054.263566
   Orifice retenu                                       1 x K
   Section retenue (mm2)                               1186.0
   Débit des soupapes retenues (kg/h)            10968.319853
   Écoulement critique                                   True
   Correction de contre-pression                          1.0

* **Section requise** : 1 054 mm². L'orifice normalisé au-dessus est le **K**, 1 186 mm².
* **Pression de décharge** : tarage + 10 % + atmosphère. C'est là que le débit est calculé, pas au tarage.
* **Débit de l'orifice retenu** : plus grand que le débit demandé. Dimensionnez la tuyauterie de décharge sur
  ce débit-là.

Vérifier une soupape existante
------------------------------

Donnez la section, le tarage, et l'état du fluide **pendant la décharge** :

.. code-block:: python

   def existante(P_bar_abs, section_mm2=1186.0, tarage_bar=15.5, a_evacuer_kg_h=9750):
       v = SafetyReliefValve.Object()
       P = P_bar_abs * 1e5
       v.Inlet.fluid, v.Inlet.P, v.Inlet.h = "Water", P, PropsSI("H", "P", P, "Q", 1, "Water")
       v.Inlet.F = a_evacuer_kg_h / 3600          # débit à évacuer, pour coverage
       v.A_mm2, v.P_set, v.P_atm = section_mm2, tarage_bar * 1e5, 101e3
       v.calculate()
       return v

   for P, section in ((15.0, 1186.0), (18.06, 1186.0), (18.06, 830.0)):
       v = existante(P, section)
       print(f"{P:5.2f} bar abs, {section:4.0f} mm2 : {v.state}, {3600 * v.capacity:6.0f} kg/h, "
             f"{100 * v.coverage:3.0f} % du débit à évacuer")

Sortie réelle :

.. code-block:: text

   15.00 bar abs, 1186 mm2 : fermée,      0 kg/h,   0 % du débit à évacuer
   18.06 bar abs, 1186 mm2 : ouverte,  10968 kg/h, 112 % du débit à évacuer
   18.06 bar abs,  830 mm2 : ouverte,   7676 kg/h,  79 % du débit à évacuer

Sous le tarage, la soupape est fermée : débit nul. À pleine ouverture, l'orifice K couvre le besoin ; l'orifice J
(830 mm²) ne suffit pas.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 20 56

   * - Attribut
     - Défaut
     - Rôle
   * - ``Inlet``
     - à saisir
     - Fluide, pression absolue, enthalpie et débit. En dimensionnement : état de service et débit à évacuer. Pour
       une soupape existante : état **pendant la décharge**.
   * - ``P_set``
     - à saisir
     - Tarage, en Pa **manométriques**
   * - ``overpressure``
     - ``None``
     - Dimensionnement : surpression admise, part du tarage. ``None`` : 10 % (au moins 20,7 kPa), ou 16 % (au moins
       27,58 kPa) avec plusieurs soupapes. Moins de 10 % est refusé.
   * - ``n_valves``
     - ``1``
     - Dimensionnement : nombre de soupapes identiques
   * - ``T_relief_in``
     - ``None``
     - Dimensionnement : température de décharge en K ; ``None`` = température d'entrée
   * - ``A_mm2``
     - à saisir
     - Soupape existante : section effective, en mm²
   * - ``P_back_superimposed``
     - ``0``
     - Contre-pression permanente dans le collecteur, Pa manométriques
   * - ``P_back_built_up``
     - ``0``
     - Contre-pression créée par la décharge elle-même, Pa manométriques
   * - ``valve_type``
     - ``'conventionnelle'``
     - ``'conventionnelle'``, ``'equilibree'`` (soufflet) ou ``'pilotee'``
   * - ``K``, ``K_liquid``
     - ``0.975``, ``None``
     - Coefficients de décharge. Prenez la valeur certifiée du constructeur.
   * - ``F_comb``
     - ``1``
     - Facteur du disque de rupture en amont, 0,9 dans l'exemple de Crosby
   * - ``Kb``, ``Kw``, ``Kv``, ``Ksh``
     - ``None``
     - Corrections de contre-pression (gaz, liquide), de viscosité et de surchauffe. ``None`` : table ou 1.
   * - ``k_gas``, ``M_gas``, ``Z``, ``G_liquid``
     - ``None``
     - Données du fluide pour un mélange. ``None`` : lues dans CoolProp. ``M_gas`` en g/mol.
   * - ``P_atm``
     - ``101325``
     - Pression atmosphérique, Pa

Autres résultats : ``choked`` (écoulement critique, sans objet pour un liquide), ``P_relief``, ``T_relief``, ``T_out``,
``Kb_used``, ``Ksh_used``, ``Kn``, ``C_used``, ``Re``. ``Outlet`` porte la détente à enthalpie constante jusqu'à la
contre-pression.

Variantes : autres fluides, contre-pression, plusieurs soupapes
---------------------------------------------------------------

Les dix cas sont des exemples du manuel Crosby ; la dernière colonne est la section qu'il publie.

.. code-block:: python

   # variante : dix cas publiés
   GN = dict(k_gas=1.27, M_gas=19.0, Z=1.0)       # gaz naturel, table T7-7

   def liquide(l_min, densite, T_C, tarage_bar, **k):
       rho_eau = PropsSI("D", "T", 294.26, "P", 101325, "Water")
       return choisir("Water", l_min * 0.06 * densite * rho_eau, T_C, tarage_bar, G_liquid=densite, Kv=1.0, **k)

   CAS = [
       ("vapeur surchauffée, 400 °C", choisir("Water", 49200, 400, 36.7), 2751),
       ("vapeur à 190 bar", choisir("Water", 39900, None, 189.6), 322),
       ("gaz naturel", choisir("Methane", 2675, 50, 14.5, **GN), 255),
       ("gaz naturel, collecteur à 13,45 bar", choisir("Methane", 2675, 50, 14.5, P_back_superimposed=13.45e5, **GN), 335),
       ("gaz naturel, disque de rupture", choisir("Methane", 3350, 50, 14.5, F_comb=0.9, **GN), 355.4),
       ("air, deux soupapes", choisir("Air", 68038.9, 66, 13.79, n_valves=2), 5188),
       ("air, équilibrée, Kb lu", choisir("Air", 127, 60, 4.0, valve_type="equilibree",
                                          P_back_built_up=1.4e5, Kb=0.65), 46.42),
       ("liquide, équilibrée, Kw lu", liquide(475, 1.23, 16, 6.9, valve_type="equilibree",
                                              P_back_built_up=2.07e5, Kw=0.866), 412),
       ("liquide, contre-pression 2,4 bar", liquide(380, 0.96, 15, 14.5, P_back_superimposed=2.4e5), 160.8),
       ("liquide, soupape pilotée", liquide(475, 1.23, 16, 6.9, valve_type="pilotee", P_back_built_up=2.07e5), 273),
   ]
   print("cas                                   mm2   orifice  critique   publié")
   for nom, s, publie in CAS:
       print(f"{nom:36s} {s.A_required:6.1f}   {s.n_valves} x {s.orifice}   {str(s.choked):7s} {publie:7.1f}")

Sortie réelle :

.. code-block:: text

   cas                                   mm2   orifice  critique   publié
   vapeur surchauffée, 400 °C           2753.4   1 x N   True     2751.0
   vapeur à 190 bar                      321.8   1 x G   True      322.0
   gaz naturel                           255.1   1 x G   True      255.0
   gaz naturel, collecteur à 13,45 bar   335.1   1 x H   False     335.0
   gaz naturel, disque de rupture        354.9   1 x H   True      355.4
   air, deux soupapes                   5187.7   2 x N   True     5188.0
   air, équilibrée, Kb lu                 46.4   1 x D   True       46.4
   liquide, équilibrée, Kw lu            411.7   1 x H   None      412.0
   liquide, contre-pression 2,4 bar      160.8   1 x F   None      160.8
   liquide, soupape pilotée              272.7   1 x G   None      273.0

* **Contre-pression** : elle ne compte pas tant qu'elle reste sous 55 % de la pression de décharge (écoulement
  critique). À 85 %, la même décharge de gaz demande 335 mm² au lieu de 255, donc un orifice de plus.
* **Disque de rupture en amont** : il réduit le débit de la soupape de 10 % dans l'exemple de Crosby.
* **Deux soupapes** : la surpression admise passe à 16 %. Le second tarage n'est pas calculé.

Cas refusés
-----------

.. code-block:: python

   def eau_chaude():
       choisir("Water", 1000, 150, 8.0)

   essais = [
       ("eau à 150 °C", eau_chaude),
       ("contre-pression créée trop forte", lambda: choisir("Air", 100, 20, 8.0, P_back_built_up=1e5)),
       ("équilibrée, Kb non lu", lambda: choisir("Air", 100, 20, 8.0, valve_type="equilibree", P_back_built_up=2e5)),
       ("surpression de 3 %", lambda: choisir("Air", 100, 20, 8.0, overpressure=0.03)),
       ("débit trop grand", lambda: choisir("Air", 1e7, 20, 8.0)),
       ("levée partielle", lambda: existante(17.0)),
   ]
   for nom, essai in essais:
       try:
           essai()
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   eau à 150 °C : le liquide se vaporise à la contre-pression (101 kPa) : décharge diphasique non traitée (p. 7-25)
   contre-pression créée trop forte : contre-pression créée par la décharge à 12 % du tarage : au-delà de 10 %, une soupape équilibrée ou pilotée est exigée (p. 7-3)
   équilibrée, Kb non lu : soupape équilibrée, contre-pression à 25 % du tarage : lire Kb sur la courbe du constructeur (Crosby : figure F7-2) et le saisir
   surpression de 3 % : surpression de 3.0 % : les coefficients de la source valent à partir de 10 %
   débit trop grand : section requise de 1226839 mm2 par soupape : au-delà du plus grand orifice (T2, 17982 mm2) ; augmenter le nombre de soupapes
   levée partielle : entrée à 1599 kPa au-dessus de l'atmosphère, entre le tarage (1550) et la pleine ouverture (1705) : levée partielle, débit non donné par la source

Après un refus, les résultats sont vides : aucune ancienne valeur ne reste.

Pièges
------

* **Manométrique ou absolu.** ``P_set`` et les contre-pressions sont **manométriques** ; ``Inlet.P`` et ``P_relief`` sont
  **absolus**. Saisir un tarage absolu donne une soupape trop petite.
* **Le débit à évacuer est votre donnée.** La classe ne dit pas d'où il vient : incendie, vanne bloquée, puissance de
  chaudière. Une erreur sur ce débit se retrouve telle quelle sur la section.
* **Section effective, pas section certifiée.** Les lettres D à T2 sont les sections effectives du manuel Crosby. Demandez
  au constructeur le débit certifié de son modèle.
* **Tuyauterie non calculée.** Les pertes à l'entrée et à la décharge, l'effort de réaction et le bruit sont à vérifier à
  part. Une perte trop forte à l'entrée fait battre la soupape.
* **Liquide visqueux** : ``Kv`` vaut 1 à partir de Re = 100 000. En dessous, le calcul est refusé ; lisez-le sur la figure
  F7-5 du manuel et saisissez-le.
* **Vapeur légèrement surchauffée** : entre la saturation et la première colonne de la table, ``Ksh`` est interpolé depuis 1.
  C'est un choix de la bibliothèque, non publié.

Dans PyqtSimulator
------------------

Deux nœuds : **« Soupape de sûreté (existante) »** (op 781) et **« Soupape de sûreté (dimensionnement) »** (op 782). Ils
sont pré-remplis avec l'exemple de vapeur ci-dessus. Raccordez l'entrée à une source qui porte le débit à évacuer.

Scène livrée : :doc:`../interface/scenes/soupape_de_surete_vapeur_gaz_et_liquide_crosby_1997`.

.. admonition:: Validation : exemples de Crosby 1997
   :class: validation

   **Source** : Crosby, *Pressure Relief Valve Engineering Handbook*, TP-V300, 1997, ch. 6 p. 6-3 à 6-10 et ch. 7
   p. 7-10, relus. Complément : Smith et Zappe, *Valve Selection Handbook*, 2004, ch. 7 p. 273 à 283.
   **Montage** : codes ci-dessus ; test de la bibliothèque ``test_soupape_de_surete.py``.

   .. list-table::
      :header-rows: 1
      :widths: 52 18 18 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Vapeur saturée, 1 550 kPa (p. 6-6, ex. 1)
        - 1 054 mm², K
        - 1 054 mm², K
        - 0
      * - Vapeur surchauffée, 400 °C (p. 6-6, ex. 2)
        - 2 751 mm², N
        - 2 753 mm², N
        - +0,1 %
      * - Gaz naturel, contre-pression de 85 % (p. 6-4, ex. 2)
        - 335 mm², H
        - 335 mm², H
        - 0
      * - Air sous 138 kPa (p. 6-4, ex. 3)
        - 106 mm², E
        - 105,6 mm², E
        - −0,4 %
      * - Liquide, soupape équilibrée (p. 6-7, ex. 1)
        - 412 mm², H
        - 411,7 mm², H
        - −0,1 %
      * - Débit d'une soupape G, gaz naturel (p. 7-10)
        - 7 502 lb/h
        - 7 503 lb/h
        - 0

   **Ce que disent les chiffres.** Les treize sections publiées sont retrouvées à 0,5 % près et les treize orifices sont
   les mêmes. Contrôle indépendant de Crosby, par la tuyère isentropique en gaz réel : −0,3 % pour l'air à 17 bar,
   +2,3 % pour la vapeur à 18 bar. En écoulement non critique, la table de Crosby est plus favorable que la
   tuyère : +4 % à 80 % de contre-pression.

   **Conclusion.** Les équations de Crosby sont fidèlement reproduites. La conformité à API 520 ou à ISO 4126 n'est pas
   vérifiée, faute de détenir ces normes.

Voir aussi
----------

* :doc:`detendeur_autonome` : tenir une pression aval ; la soupape protège l'aval si le détendeur reste ouvert ;
* :doc:`dimensionnement_vannes` : Kv, écoulement critique d'une vanne de régulation ;
* :doc:`perte_pression_lineaire` : pertes de la tuyauterie de décharge.
