.. _detendeur_autonome:

Détendeur autonome (réducteur de pression)
==========================================

.. figure:: ../images/scene_detendeur_autonome_kv_et_laminage_isa_75_01_01_et_bref_2009.svg
   :alt: Scène PyqtSimulator : deux détendeurs autonomes, l'un sur du CO2, l'autre sur de la vapeur
   :align: center
   :width: 100%

   La scène livrée : le Kv nécessaire pour du CO₂, et le laminage de vapeur de 40 à 8 kg/cm².

À quoi ça sert
--------------

Un détendeur autonome tient une **pression aval** constante, sans énergie extérieure : poste de détente de vapeur, de gaz
ou d'air comprimé. Choisissez la classe selon votre question :

.. list-table::
   :header-rows: 1
   :widths: 40 34 26

   * - Question
     - Classe
     - Résultat principal
   * - Quel Kv faut-il acheter ?
     - ``PressureReducingValveDesign``
     - ``Kv_required``, ``Kvs``
   * - Le détendeur posé tient-il sa consigne ?
     - ``PressureReducingValve``
     - ``state``, ``load``, ``P_out``

Gaz et vapeur seulement. Pour un liquide, prenez :doc:`vanne_generique`.

Exemple : choisir un détendeur de vapeur
----------------------------------------

2 000 kg/h de vapeur saturée à 10 bar absolus, à ramener à 4 bar :

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Hydraulic import PressureReducingValve, PressureReducingValveDesign

   def preparer(classe, fluide, kg_h, P1, P2, T_C=None, **reglages):
       """P1 et P2 en bar absolus ; T_C = None : vapeur saturée."""
       d = classe.Object()
       d.Inlet.fluid, d.Inlet.P, d.Inlet.F = fluide, P1 * 1e5, kg_h / 3600
       etat = ("Q", 1) if T_C is None else ("T", T_C + 273.15)
       d.Inlet.h = PropsSI("H", "P", P1 * 1e5, *etat, fluide)
       d.P_out_set = P2 * 1e5                     # pression aval, absolue
       for nom, valeur in reglages.items():
           setattr(d, nom, valeur)
       d.calculate()
       return d

   d = preparer(PressureReducingValveDesign, "Water", 2000, 10, 4,
                x_T=0.72,                         # donnée constructeur
                Kvs_list=[10, 16, 25, 40, 63])    # Kvs du catalogue (exemple)
   print(d.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                                PressureReducingValveDesign
   Pression amont (bar abs)                            10.0
   Pression aval (bar abs)                              4.0
   Débit (kg/h)                                      2000.0
   Kv nécessaire (m3/h)                           16.177113
   Kvs retenu (m3/h)                                     25
   Écoulement critique                                False
   Température aval (°C)                         160.868834
   Variation de température (K)                  -19.009174

Le Kvs retenu est le plus petit de la liste qui couvre le besoin. **Aucune marge n'est ajoutée** : prenez-la sur le débit
si votre besoin est incertain. En aval, la vapeur est surchauffée : elle a gardé son enthalpie.

Vérifier un détendeur existant
------------------------------

.. code-block:: python

   for debit in (500, 2000, 3100):
       v = preparer(PressureReducingValve, "Water", debit, 10, 4, x_T=0.72, Kvs=25.0)
       print(f"{debit} kg/h : {v.state}, {100 * v.load:3.0f} % du Kvs, aval {v.P_out / 1e5:.2f} bar, "
             f"maximum à la consigne {3600 * v.F_max:.0f} kg/h")

Sortie réelle :

.. code-block:: text

   500 kg/h : régulée,  16 % du Kvs, aval 4.00 bar, maximum à la consigne 3091 kg/h
   2000 kg/h : régulée,  65 % du Kvs, aval 4.00 bar, maximum à la consigne 3091 kg/h
   3100 kg/h : grande ouverte, 100 % du Kvs, aval 3.72 bar, maximum à la consigne 3091 kg/h

* **« régulée »** : la consigne est tenue. ``load`` est la part du Kvs utilisée.
* **« grande ouverte »** : le Kvs ne suffit plus, ou l'amont est sous la consigne. La pression aval est alors un
  **résultat**, plus basse que la consigne.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 20 18 62

   * - Attribut
     - Défaut
     - Rôle
   * - ``Inlet``
     - à saisir
     - Fluide, pression absolue, enthalpie et débit (kg/s)
   * - ``P_out_set``
     - à saisir
     - Pression aval voulue, en Pa **absolus**
   * - ``x_T``
     - à saisir
     - Rapport de pression critique, donnée du constructeur. Valeurs usuelles de l'ISA (table 2, p. 26) : 0,70 à 0,75 pour
       une vanne à soupape à cage, 0,72 pour un clapet profilé.
   * - ``Kvs``
     - à saisir
     - Détendeur existant : Kv à pleine ouverture, m³/h
   * - ``Kvs_list``
     - ``[]``
     - Dimensionnement : Kvs du catalogue ; vide = seul le Kv nécessaire est calculé
   * - ``F_P``
     - ``1``
     - Effet des réducteurs de part et d'autre du détendeur. S'il est inférieur à 1, donnez xTP au lieu de xT.
   * - ``k_gas``
     - ``None``
     - Rapport des chaleurs massiques ; ``None`` = CoolProp

Autres résultats : ``Cv_required``, ``Y`` (facteur de détente), ``choked`` (écoulement critique), ``T_out``, ``dT``, ``x_out``
(titre si la vapeur sort humide), ``F_max``.

Variantes : cas publiés et effet de la détente sur la température
-----------------------------------------------------------------

.. code-block:: python

   # variante : CO2, 3 800 m3/h (0 °C), 680 -> 310 kPa, 160 °C (ISA-75.01.01, exemple 3)
   co2 = 3800 / 22.414 * 44.01                    # kg/h
   sans = preparer(PressureReducingValveDesign, "CO2", co2, 6.8, 3.1, T_C=159.85, x_T=0.60, k_gas=1.30)
   avec = preparer(PressureReducingValveDesign, "CO2", co2, 6.8, 3.1, T_C=159.85, x_T=0.626, F_P=0.868, k_gas=1.30)
   print(f"ISA, sans raccords   : Kv {sans.Kv_required:.1f} (publié 62,7), Y {sans.Y:.3f}")
   print(f"ISA, avec réducteurs : Kv {avec.Kv_required:.1f} (publié 72,2), Y {avec.Y:.3f}")

   # vapeur, 125 000 lb/h, 500 -> 250 psig, 500 °F (Fisher 2001, problème 2)
   psi = 0.06894757
   f = preparer(PressureReducingValveDesign, "Water", 125000 * 0.45359237, 514.7 * psi, 264.7 * psi, T_C=260.0,
                x_T=0.67, F_P=0.95, k_gas=1.28)
   print(f"Fisher, problème 2   : Cv {f.Cv_required:.1f} (publié 176)")

   # vapeur, 45 t/h, 40 -> 8 kg/cm2, 350 °C (BREF Efficacité énergétique 2009)
   b = preparer(PressureReducingValve, "Water", 45000, 40 * 0.980665, 8 * 0.980665, T_C=350.0, x_T=0.72, Kvs=160.0)
   print(f"BREF 2009            : {b.T_out - 273.15:.1f} °C en aval (publié 319), {b.state}")

   # la détente change la température : 41 -> 5 bar, 20 °C
   for gaz in ("Nitrogen", "Methane", "CO2", "Hydrogen"):
       g = preparer(PressureReducingValveDesign, gaz, 1000, 41, 5, T_C=20.0, x_T=0.72)
       print(f"{gaz:8s} : {g.dT:+6.1f} K, critique {g.choked}")

Sortie réelle :

.. code-block:: text

   ISA, sans raccords   : Kv 62.8 (publié 62,7), Y 0.674
   ISA, avec réducteurs : Kv 71.0 (publié 72,2), Y 0.688
   Fisher, problème 2   : Cv 174.9 (publié 176)
   BREF 2009            : 318.0 °C en aval (publié 319), régulée
   Nitrogen :   -7.6 K, critique True
   Methane  :  -16.8 K, critique True
   CO2      :  -53.5 K, critique True
   Hydrogen :   +1.1 K, critique True

* **Avec des réducteurs**, il faut un Kv plus grand : 71 au lieu de 63.
* **Gaz détendus** : l'azote, le méthane et surtout le CO₂ se refroidissent. Vérifiez le risque de givre ou de condensation en
  aval. L'hydrogène se réchauffe un peu.

Cas refusés
-----------

.. code-block:: python

   air = dict(T_C=20.0, x_T=0.72)
   essais = [
       ("eau liquide", lambda: preparer(PressureReducingValveDesign, "Water", 1000, 8, 4, **air)),
       ("aval au-dessus de l'amont", lambda: preparer(PressureReducingValveDesign, "Air", 1000, 3, 4, **air)),
       ("x_T oublié", lambda: preparer(PressureReducingValveDesign, "Air", 1000, 8, 4, T_C=20.0)),
       ("catalogue trop petit", lambda: preparer(PressureReducingValveDesign, "Air", 1000, 8, 4, Kvs_list=[1, 2], **air)),
       ("débit au-delà du critique", lambda: preparer(PressureReducingValve, "Air", 3400, 8, 4, Kvs=20.0, **air)),
   ]
   for nom, essai in essais:
       try:
           essai()
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   eau liquide : liquide à l'entrée : détendeur de gaz ou de vapeur ; pour un liquide, GeneralValve ou le réducteur de pression du réseau (PRV)
   aval au-dessus de l'amont : pression aval voulue 4 bar >= pression amont 3 bar : rien à détendre
   x_T oublié : x_T : valeur > 0 exigée (reçu None)
   catalogue trop petit : Kv nécessaire 6.668 m3/h : au-delà du plus grand Kvs de la liste (2)
   débit au-delà du critique : débit demandé 0.9444 kg/s supérieur au débit critique du Kvs 20 (0.8674 kg/s)

Après un refus, les résultats sont vides.

Pièges
------

* **Pressions absolues.** ``P_out_set`` est absolue, comme ``Inlet.P``. Une consigne lue sur un manomètre se saisit avec
  1 bar de plus.
* **Baisser la pression aval ne fait pas toujours passer plus de débit.** Une fois l'écoulement critique (``choked``), le débit
  ne dépend plus que de l'amont.
* **Un détendeur trop gros règle mal.** À 10 % du Kvs, le clapet travaille près de son siège. Regardez ``load`` au débit
  minimal, pas seulement au maximal.
* **Statique idéale.** Le modèle tient la consigne exactement. Un détendeur réel laisse sa pression aval baisser un peu quand le
  débit augmente (statisme) et fuit un peu à débit nul : ni l'un ni l'autre n'est calculé, ni le bruit.
* **Protégez l'aval.** Si le détendeur reste ouvert, l'aval monte à la pression amont : prévoyez une
  :doc:`soupape de sûreté <soupape_surete>`.
* **Détendre n'économise pas d'énergie** : l'enthalpie est conservée. Une turbine à contre-pression récupère du travail sur la
  même chute.

Dans PyqtSimulator
------------------

Deux nœuds : **« Détendeur autonome (existant) »** (op 783) et **« Détendeur autonome (dimensionnement) »** (op 784),
pré-remplis avec les cas BREF et ISA. Scène livrée :
:doc:`../interface/scenes/detendeur_autonome_kv_et_laminage_isa_75_01_01_et_bref_2009`.

Dans un réseau d'eau, ce n'est pas le bon nœud : voir :doc:`vannes_regulation_reseau`.

.. admonition:: Validation : ISA-75.01.01, Fisher 2001 et BREF 2009
   :class: validation

   **Source** : ANSI/ISA-75.01.01-2002 (CEI 60534-2-1 modifiée), exemple 3 p. 59 à 64 ; Fisher, *Control Valve Handbook*,
   2001, ch. 5 p. 120 à 123 ; Commission européenne, BREF *Efficacité énergétique*, 2009, annexe 7.2 p. 339-340. Relus.
   **Montage** : code des variantes ci-dessus ; test de la bibliothèque ``test_detendeur_autonome.py``.

   .. list-table::
      :header-rows: 1
      :widths: 52 16 16 16

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - ISA, Kv sans raccords
        - 62,7
        - 62,8
        - +0,2 %
      * - ISA, Kv avec réducteurs
        - 72,2
        - 71,0
        - −1,7 %
      * - Fisher, problème 2, Cv
        - 176
        - 174,9
        - −0,6 %
      * - Fisher, problème 1 (gaz critique), trois Cv
        - 1 515 / 1 118 / 980
        - 1 517 / 1 119 / 980
        - +0,1 %
      * - BREF, température aval
        - 319 °C
        - 318,0 °C
        - −1,0 K

   **Ce que disent les chiffres.** L'écart de 1,7 % vient de la source : l'exemple garde Y = 0,674, calculé avec xT, alors que
   l'équation 32 avec xTP donne 0,688. Le problème 1 de Fisher est rejoué par la fonction d'écoulement seule, dans le test : le
   gaz naturel n'est pas un corps pur.

   **Conclusion.** Kv, écoulement critique et température aval validés pour un gaz ou une vapeur. Le statisme, le bruit et les
   très petits clapets ne sont pas traités.

Voir aussi
----------

* :doc:`dimensionnement_vannes` : les mêmes équations, fonction par fonction ;
* :doc:`soupape_surete` : protéger l'aval ;
* :doc:`../002-thermodynamic_cycles/index` : détente puis désurchauffe de vapeur.
