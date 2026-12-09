.. _general_valve:

Vanne générique (Kv)
====================

.. figure:: ../images/schema_generalvalve.svg
   :alt: Schéma de la vanne générique : Source, vanne, Sink
   :align: center
   :width: 100%

   Forme, ports et paramètres de ``GeneralValve`` ; la perte suit la définition du Kv.

À quoi ça sert
--------------

Chiffrer la perte de charge d'une vanne quand on ne connaît d'elle que ce que
donne le catalogue : son **Kvs**, le débit d'eau (m³/h) qui la traverse
grande ouverte sous 1 bar de perte. C'est le modèle à prendre pour une vanne 2
voies de régulation, une vanne de réglage quelconque ou tout organe dont le
constructeur publie un Kv. Il sait aussi, si on lui donne les données du
constructeur, détecter la cavitation et l'écoulement bloqué.

Ne vous en servez pas pour une vanne d'équilibrage IMI TA (:doc:`TA_valve`, qui
porte les tables Kv du fabricant) ni pour une vanne 3 voies
(:doc:`valve_3_voies`). Dans ``PyqtSimulator``, c'est le nœud **« Vanne
générique (Kv) »**.

Exemple minimal
---------------

La vanne reçoit son état de l'amont par ``Fluid_connect`` (voir
:doc:`../ports_connexions`).

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Hydraulic import GeneralValve
   from ThermodynamicCycles.Connect import Fluid_connect

   # Amont : eau à 20 °C, 10 bar, 0,5 kg/s (≈ 1,8 m3/h)
   SOURCE = Source.Object()
   SOURCE.fluid = "water"
   SOURCE.Pi_bar = 10.0       # bar
   SOURCE.Ti_degC = 20        # °C
   SOURCE.F = 0.5             # kg/s
   SOURCE.calculate()

   # Vanne DN25, Kvs = 4 m3/h, grande ouverte
   VANNE = GeneralValve.Object()
   Fluid_connect(VANNE.Inlet, SOURCE.Outlet)
   VANNE.Kvs = 4.0            # m3/h — donnée du constructeur
   VANNE.ouverture = 1.0      # FRACTION : 1.0 = 100 %
   VANNE.D_mm = 25            # mm
   VANNE.calculate()

   print(VANNE.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                 GeneralValve
   fluid                water
   Q (m³/h)             1.802
   Kv_eff (m³/h)          4.0
   Ouverture (%)        100.0
   ΔP (Pa)            20306.1
   P_in (Pa)        1000000.0
   P_out (Pa)        979694.0
   F_kgs                  0.5

Lecture : 1,802 m³/h dans un Kv de 4 donnent (1,802 / 4)² = 0,203 bar, soit
20 306 Pa. C'est la définition même du Kv, appliquée telle quelle.

.. figure:: ../images/004_generalvalve_courbe.svg
   :alt: Perte de charge de la vanne générique en fonction du débit
   :align: center
   :width: 80%

   Tracée par la méthode ``Plot()`` du modèle : la parabole ΔP = (Q/Kv)²·10⁵ et
   le point de fonctionnement de l'exemple.

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1
   :widths: 22 42 20 16

   * - Paramètre
     - Effet
     - Plage raisonnable
     - Source
   * - ``Kvs`` (m³/h)
     - Kv à pleine ouverture ; la perte varie comme 1/Kvs²
     - catalogue constructeur
     - IEC 60534
   * - ``ouverture`` (–)
     - **fraction de 0 à 1**, pas un pourcentage. ``set_opening(50)``, lui,
       prend des pourcents et recalcule
     - 0 à 1
     - —
   * - ``D_mm`` (mm)
     - diamètre nominal ; ne sert qu'à la vitesse, au Reynolds et au ζ exporté,
       **pas** à la perte de charge
     - DN de la vanne
     - —
   * - ``cv_curve``
     - loi d'ouverture Kv/Kvs = f(ouverture). Défaut : exponentielle
       ``exp(3,5·(x − 1))`` ; ``GeneralValve.Object._linear_curve`` pour une
       loi linéaire
     - —
     - **non tracée** (voir ci-dessous)
   * - ``F_L``, ``p_v``, ``p_c``
     - activent le contrôle de cavitation et d'écoulement bloqué (les trois
       sont nécessaires) ; ``F_LP``, ``F_P`` en présence de raccords
     - catalogue, propriétés du fluide
     - IEC 60534-2-1, Fisher CVH ch. 5
   * - ``zeta_model``
     - ``'legacy'`` (défaut) ou ``'iec'`` : ne change **que** le ζ exporté,
       jamais ΔP
     - —
     - Fisher CVH p. 113
   * - ``densite_relative``
     - ``False`` (défaut) ; ``True`` multiplie ΔP par ρ₁/ρ₀ (ρ₀ = 999,10 kg/m³)
     - ``True`` hors eau froide
     - ISA-75.01.01 éq. 1

Variante exécutée : le Kvs, puis l'ouverture.

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Hydraulic import GeneralValve
   from ThermodynamicCycles.Connect import Fluid_connect

   # variante : Kvs et ouverture
   print(" Kvs  ouverture   Kv_eff    dP (Pa)")
   for Kvs, ouverture in ((4.0, 1.0), (6.3, 1.0), (10.0, 1.0), (10.0, 0.75), (10.0, 0.5), (10.0, 0.25)):
       SOURCE = Source.Object()
       SOURCE.fluid = "water"; SOURCE.Pi_bar = 10.0; SOURCE.Ti_degC = 20; SOURCE.F = 0.5
       SOURCE.calculate()
       VANNE = GeneralValve.Object()
       Fluid_connect(VANNE.Inlet, SOURCE.Outlet)
       VANNE.Kvs = Kvs
       VANNE.ouverture = ouverture
       VANNE.calculate()
       print(f"{Kvs:4.1f}   {ouverture*100:5.0f} %   {VANNE.Kv_effective:6.3f}   {VANNE.delta_P:9.0f}")

Sortie réelle :

.. code-block:: text

    Kvs  ouverture   Kv_eff    dP (Pa)
    4.0     100 %    4.000       20306
    6.3     100 %    6.300        8186
   10.0     100 %   10.000        3249
   10.0      75 %    4.169       18697
   10.0      50 %    1.738      107591
   10.0      25 %    0.724      619144

Ce que ça dit : passer de Kvs 4 à Kvs 10 divise la perte par 6,25, le carré du
rapport. Et la loi d'ouverture est très raide : à mi-course, la vanne ne passe
plus que 17 % de son Kvs, et sa perte est multipliée par 33.

Éprouver le modèle
------------------

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Hydraulic import GeneralValve
   from ThermodynamicCycles.Connect import Fluid_connect

   def vanne(ouverture):
       SOURCE = Source.Object()
       SOURCE.fluid = "water"; SOURCE.Pi_bar = 10.0; SOURCE.Ti_degC = 20; SOURCE.F = 0.5
       SOURCE.calculate()
       V = GeneralValve.Object()
       Fluid_connect(V.Inlet, SOURCE.Outlet)
       V.Kvs = 10.0
       V.ouverture = ouverture
       return V

   # 1) Sans données de cavitation : à 10 % d'ouverture la perte de charge dépasse
   #    la pression amont, et le modèle refuse en le disant.
   V = vanne(0.10)
   try:
       V.calculate()
   except ValueError as e:
       print("refusé :", str(e).split(" -- ")[0])
       print("         dP =", round(V.delta_P), "Pa pour", round(V.Inlet.P), "Pa en amont")

   # 2) Avec F_L, p_v et p_c, le modèle détecte l'écoulement bloqué et plafonne dP.
   V = vanne(0.10)
   V.F_L = 0.9               # facteur de récupération de pression (constructeur)
   V.p_v = 2339.0            # Pa, pression de vapeur de l'eau à 20 °C
   V.p_c = 22.064e6          # Pa, pression critique de l'eau
   V.calculate()
   print("avec F_L : choked =", V.choked, "| état :", V.cavitation_state,
         "| dp_max =", round(V.dp_max), "Pa | dP retenu =", round(V.delta_P), "Pa")

   # 3) Un mode de calcul du zeta inconnu est refusé.
   V = vanne(1.0)
   V.zeta_model = "autre"
   try:
       V.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   refusé : GeneralValve : pression de sortie non physique (-769298 Pa)
            dP = 1769298 Pa pour 1000000 Pa en amont
   avec F_L : choked = True | état : cavitation | dp_max = 808187 Pa | dP retenu = 808187 Pa
   refusé : zeta_model inconnu : 'autre' (attendu 'legacy' ou 'iec')

Trois comportements à connaître :

* **sans** ``F_L``, ``p_v`` et ``p_c``, une perte de charge supérieure à la
  pression amont est **refusée** par une ``ValueError`` qui le dit (« pression de
  sortie non physique »), avant toute écriture sur le port aval. Jusqu'à la
  version de la bibliothèque du 28/09/2026, la pression négative partait vers
  CoolProp, qui échouait avec un message illisible ;
* **avec** ces trois données, l'écoulement bloqué est détecté (``choked``),
  la perte est plafonnée à ``dp_max`` et ``cavitation_state`` dit
  ``'aucune'``, ``'cavitation'`` ou ``'flashing'`` ;
* un ``zeta_model`` inconnu est refusé de la même façon.

Signaux publiés par la vanne
----------------------------

Dans l'IHM, l'afficheur multi-signaux et les liaisons de signal lisent les
attributs du modèle sous la forme ``Nœud.attribut`` ; un régulateur (PID) pilote
la vanne par l'attribut ``ouverture``. La liste exacte se lit avec
``list_model_signals`` :

.. code-block:: python

    # à la suite : signaux publiés par la vanne VANNE de la variante (25 % d'ouverture)
    from ThermodynamicCycles.Signals.Signals import list_model_signals

    signaux = list_model_signals(VANNE)
    print(len(signaux), "attributs publiables")
    for nom in ["Q_m3_h", "Kv_effective", "delta_P", "ouverture", "Kvs"]:
        print(f"  {nom:13s} = {signaux[nom]:.4g}")

Sortie réelle :

.. code-block:: text

   24 attributs publiables
     Q_m3_h        = 1.803
     Kv_effective  = 0.7244
     delta_P       = 6.193e+05
     ouverture     = 0.25
     Kvs           = 10

``ouverture`` est une **fraction** (0 à 1) dans le modèle, alors que le champ du
nœud s'affiche en pourcentage : un PID borné 0–1 se branche donc directement,
sans facteur. ``delta_P`` est en Pa, ``Q_m3_h`` en m³/h. La scène
« Vannes 2 voies - débit variable » (:doc:`../interface/scenes`) en emploie
trois.

Limites connues
---------------

* **Par défaut, la densité du fluide n'entre pas dans ΔP.** Le code applique
  ΔP = (Q/Kv)²·10⁵ avec Q en m³/h. Régler ``densite_relative = True`` pour
  appliquer ρ₁/ρ₀ de la définition du Kv : sans elle, +2,8 % sur l'eau à 80 °C,
  **−4,4 %** sur un MEG à 30 %.
* **La loi d'ouverture n'a pas de source.** Le code le déclare lui-même : les
  constantes de la courbe exponentielle (3,5 et le plancher 0,001) ne viennent
  d'aucune référence identifiée. Pour un calcul d'autorité de vanne, fournissez
  la caractéristique du constructeur par ``cv_curve``.
* **« Fermée » n'est pas étanche** : à ``ouverture = 0``, le Kv vaut 0,1 % du
  Kvs.
* **Le ζ exporté en mode** ``'legacy'`` **est faux** dès que ``Kvs`` est modifié
  après la création de l'objet : il reste calculé sur le Kvs par défaut (10).
  Utilisez ``zeta_model = 'iec'`` si vous exploitez ζ. ΔP n'est pas concerné.

.. _validation_vanne_generique_isa:

Validation chiffrée : les exemples 1 et 2 de l'ISA-75.01.01
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Source.** ANSI/ISA-75.01.01-2002 (IEC 60534-2-1 Mod), *Flow Equations for
Sizing Control Valves*, pages relues le 08/12/2026 :

- **exemple 1, p. 55-56** — eau à 363 K (ρ₁ = 965,4 kg/m³, ρ₁/ρ₀ = 0,965),
  360 m³/h, P₁ = 680 kPa, ΔP = 460 kPa, F_L = 0,90 : non bloqué, **Kv = 165 m³/h**
  (éq. 1) ;
- **exemple 2, p. 57-58** — même eau, F_L = 0,60 : F_L²(P₁ − F_F·pv) =
  **221 kPa** < 460 kPa, bloqué, **Kv = 238 m³/h** (éq. 3).

**Montage.** Le problème est pris à l'envers : on donne à la vanne le Kv publié
et le débit publié, et on lit la perte de charge (exemple 1) ou le débit
maximal admissible (exemple 2) qu'elle calcule.

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Hydraulic import GeneralValve
   from ThermodynamicCycles.Connect import Fluid_connect

   # ANSI/ISA-75.01.01-2002, exemples 1 (p. 55-56) et 2 (p. 57-58) :
   # eau à 363 K, rho1 = 965,4 kg/m3, 360 m3/h, P1 = 680 kPa abs
   def vanne(kv, fl, densite_relative=False):
       src = Source.Object()
       src.fluid = "water"
       src.Pi_bar = 6.80
       src.Ti_degC = 363 - 273.15
       src.F = 360 * 965.4 / 3600          # kg/s : le débit volumique publié
       src.calculate()
       v = GeneralValve.Object()
       Fluid_connect(v.Inlet, src.Outlet)
       v.Kvs = kv                           # le Kv publié par l'exemple
       v.ouverture = 1.0
       v.D_mm = 100
       v.F_L, v.p_v, v.p_c = fl, 70.1e3, 22120e3
       v.densite_relative = densite_relative   # True : dP x rho1/rho0 (ISA éq. 1)
       v.calculate()
       return v

   v1 = vanne(165.0, 0.90)
   print(f"Exemple 1 : Q = {v1.Q_m3_h:.1f} m3/h, rho = {v1.rho:.1f} kg/m3, "
         f"dP = {v1.delta_P / 1e3:.1f} kPa (publié 460), bloqué : {v1.choked}")
   v1d = vanne(165.0, 0.90, densite_relative=True)
   print(f"Exemple 1, densite_relative=True : dP = {v1d.delta_P / 1e3:.1f} kPa (publié 460)")
   v2 = vanne(238.0, 0.60)
   print(f"Exemple 2 : dp_max = {v2.dp_max / 1e3:.1f} kPa (publié 221), bloqué : {v2.choked}, "
         f"{v2.cavitation_state}, q_max = {v2.q_max:.1f} m3/h (publié 360)")

Sortie réelle :

.. code-block:: text

   Exemple 1 : Q = 359.9 m3/h, rho = 965.7 kg/m3, dP = 475.8 kPa (publié 460), bloqué : False
   Exemple 1, densite_relative=True : dP = 459.8 kPa (publié 460)
   Exemple 2 : dp_max = 221.0 kPa (publié 221), bloqué : True, cavitation, q_max = 360.0 m3/h (publié 360)

.. list-table:: Publié contre modèle
   :header-rows: 1
   :widths: 40 20 20 20

   * - Grandeur
     - Publié
     - Modèle
     - Écart
   * - ΔP à 360 m³/h, Kv 165 (ex. 1, kPa), défaut
     - 460
     - 475,8
     - +3,4 %
   * - Idem, ``densite_relative = True``
     - 460
     - **459,8**
     - **−0,04 %**
   * - ΔP max. avant blocage, F_L 0,60 (ex. 2, kPa)
     - 221
     - **221,0**
     - **0,0 %**
   * - Débit bloqué, Kv 238 (ex. 2, m³/h)
     - 360
     - **360,0**
     - **0,0 %**

**Ce que les chiffres disent.** Le dimensionnement en écoulement bloqué
(``F_L``, ``p_v``, ``p_c``) est **exact**. La perte de charge ordinaire l'est
avec ``densite_relative = True`` (bibliothèque 27a29a53) : ΔP = (Q/Kv)²·ρ₁/ρ₀,
ρ₀ = 999,10 kg/m³ (eau à 15 °C, ISA éq. 1). Le défaut omet ρ₁/ρ₀ : +3,4 % ici,
+0,08 % sur l'eau à 20 °C, +2,8 % à 80 °C, −4,4 % sur un MEG à 30 %. Il est
conservé au bit près pour les scènes enregistrées.

**Conclusion.** Validé avec ``densite_relative = True``. Le régler pour tout
calcul sur eau chaude ou glycolée.

Pour aller plus loin
--------------------

* :doc:`index` — toutes les formes hydrauliques.
* :doc:`TA_valve`, :doc:`valve_3_voies` — les vannes spécialisées.
* :doc:`propagation_pression` — comment la vanne reporte sa perte dans le
  réseau.
* Sources citées par le code : IEC 60534-2-1 (dimensionnement des vannes de
  réglage) ; Fisher/Emerson, *Control Valve Handbook*, 2001, ch. 5 (Kv = 0,865 Cv,

.. _vanne_generique_scene:

La scène livrée : trois terminaux, une seule pompe
--------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 3 - Hydraulique > Regulation >
Vannes 2 voies - debit variable**. C'est le montage qu'on rencontre partout : une
pompe, un collecteur, **trois terminaux** équipés chacun d'une vanne deux voies et
d'une vanne d'équilibrage TA — et trois ouvertures différentes.

La scène compte **vingt-quatre nœuds**, dont trois vannes 933 et trois TA 520.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 22 22 18 38

   * - Nœud
     - Paramètre
     - Valeur
     - Ce qu'elle impose
   * - Bâche (10)
     - ``p``
     - **2,0 bar**
     - pression de retour (le retour est à 2,0 bar exactement à la sortie)
   * - Pompe (260)
     - ``pdis``
     - **5,0 bar**
     - refoulement visé ; la courbe règle le point de fonctionnement
   * - V2V terminal 1 (933)
     - ``kvs`` / ``d_mm`` / ``ouverture``
     - **16** / 40 mm / **100 %**
     - vanne grande ouverte
   * - V2V terminal 2 (933)
     - idem
     - 16 / 40 / **50 %**
     - mi-course
   * - V2V terminal 3 (933)
     - idem
     - 16 / 40 / **20 %**
     - presque fermée
   * - TA ×3 (520)
     - ``turns``
     - **3,0 tours** chacune
     - équilibrage identique sur les trois

.. warning::

   **L'ouverture d'une vanne 933 se saisit en `%`**, pas en fraction. Mettre
   ``0.5`` au lieu de ``50`` ne lève aucune erreur au chargement : le calcul part
   avec une ouverture quasi nulle et le résultat est faux. La classe
   ``GeneralValve.Object`` du Python, elle, attend bien une **fraction**
   (``V.ouverture = 0.5``). C'est la source d'erreur la plus fréquente sur ce nœud.

**Paramètres et valeurs de la scène livrée** (relevé d'interface du 06/12/2026,
exécution hors IHM : ``fileLoad`` puis ``simulate()``, nœud par nœud) :

.. code-block:: text

   État : converged, résidu max 6.7e-15 < tolérance 1e-08 (30 évaluations)

   Bâche (10)               p_eff = 2.000 bar
   Pompe (260)              pref = 4.7714 bar  q = 2.068 m³/h
                            hmt  = 28.31 m     eta = 0.715   flowop = 19.212 m³/h
   Départ DN65 (530)        v = 1.6083 m/s  re = 104191  dp = 12615.14 Pa

   V2V terminal 1 (100 %)   dp =  70632.99 Pa  pout = 3.2609 bar
   TA terminal 1            dp = 110364.05 Pa  kv = 12.800  q = 13.447 m³/h
   Capteur Q terminal 1     display = 13.4 m³/h

   V2V terminal 2 (50 %)    dp = 231482.16 Pa  pout = 2.2435 bar
   TA terminal 2            dp =  10922.12 Pa  kv = 12.800  q =  4.230 m³/h
   Capteur Q terminal 2     display = 4.2 m³/h

   V2V terminal 3 (20 %)    dp = 248878.86 Pa  pout = 2.1336 bar
   TA terminal 3            dp =   1438.00 Pa  kv = 12.800  q =  1.535 m³/h
   Capteur Q terminal 3     display = 1.5 m³/h

**Ce que ces chiffres disent — et pourquoi ce montage est un piège.** Les trois
vannes ont **le même Kvs** (16) et les trois TA sont **au même réglage**
(3 tours, Kv 12,8). Pourtant les débits sont **13,4 / 4,2 / 1,5 m³/h** : un rapport
de **9 pour 1** entre le terminal ouvert et le presque fermé. La cause est dans la
colonne ``dp`` des vannes : **70,6 kPa** au terminal 1, **248,9 kPa** au terminal 3.
Comme le débit varie en :math:`\\sqrt{\\Delta P}`, c'est la perte de charge qui
crée l'inégalité.

Et c'est là que le réglage des TA compte : avec **le même nombre de tours**, la TA
du terminal 3 ne perd que **1,4 kPa** (elle est en série avec une vanne très
fermée, donc peu de débit), alors que celle du terminal 1 perd **110,4 kPa**. Un
équilibrage correctif devrait **fermer** la TA du terminal 1 et **ouvrir** les
autres — la scène livrée montre justement l'état **avant** équilibrage, ce qui est
son intérêt pédagogique.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La scène **n'est pas** la validation : elle montre trois vannes dans un réseau.
   La validation porte sur le Kv d'une vanne seule (encadré ci-dessous).

  cavitation) ; Crane TP-410, éd. 2009, exemples 7-27 et 7-28.

.. admonition:: Validation : exemples 1 et 2 de l'ANSI/ISA-75.01.01-2002, relus
   :class: validation

   **Source** : ANSI/ISA-75.01.01-2002, exemples 1 (p. 55-56) et 2 (p. 57-58), eau
   à 363 K, 360 m³/h, Kv publié imposé à la vanne.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - ΔP non bloqué, Kv 165 (kPa), défaut
        - 460
        - 475,8
        - +3,4 %
      * - Idem, ``densite_relative = True``
        - 460
        - 459,8
        - −0,04 %
      * - ΔP max. avant blocage (kPa)
        - 221
        - 221,0
        - 0,0 %
      * - Débit bloqué, Kv 238 (m³/h)
        - 360
        - 360,0
        - 0,0 %

   **Conclusion.** Validé avec ``densite_relative = True`` ; le défaut omet ρ₁/ρ₀
   (+3,4 % ici) (détail : :ref:`validation_vanne_generique_isa`).