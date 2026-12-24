.. _fan_power:

Ventilateur de CTA — FanPower
=============================

Cette page documente ``ThermodynamicCycles.Aeraulic.FanPower``, le modèle qui
traduit une **perte de charge** en **électricité consommée**. Il ne trace pas de
courbe de ventilateur : il répond à la question du diagnostic, « combien coûte
la perte de charge de ce réseau, et donc combien rapporte le fait de la
réduire ? ».

.. figure:: ../images/schema_fanpower.svg
   :alt: FanPower — le débit et la perte de charge totale du réseau traversent
         trois rendements (ventilateur, transmission, moteur) et donnent la
         puissance électrique, le SFP et l'énergie annuelle
   :width: 100%
   :align: center

   Le réseau entre par la gauche (débit **et** perte de charge totale) ; les
   trois rendements le traduisent en puissance au compteur. La bande du bas
   rappelle quelle pression saisir : celle du réseau complet pour la
   consommation, les seuls pascals gagnés pour une économie.


À quoi ça sert
--------------

Un audit de ventilation se heurte toujours au même passage : on sait chiffrer un
``ΔP`` en pascals (les modèles ``Filter``, ``StraightPipe``, ``EdgedBend``… le
donnent), mais pas en euros. ``FanPower`` fait la conversion :

.. math::

   P_{élec} = \frac{Q_v \, \Delta P_{total}}{\eta_{ventilateur} \,
              \eta_{transmission} \, \eta_{moteur}}

.. note::

   Deux questions, deux pressions à saisir :

   * **combien consomme le ventilateur ?** La pression **totale** du réseau :
     filtres, batteries, gaines, registres, bouches ;
   * **combien rapporte un filtre moins résistant ?** La différence entre deux
     calculs complets, avant et après. À débit et rendement constants, elle ne
     dépend que des pascals gagnés : 100 Pa de moins valent autant sur un
     réseau à 400 Pa que sur un réseau à 850 Pa.

Le SFP, grandeur du cahier des charges
--------------------------------------

.. math::

   \mathrm{SFP}[\mathrm{W/(m^3/s)}] = \frac{P_{élec}}{Q_v}

La puissance spécifique des ventilateurs sépare le choix de la machine de la
taille de l'installation : elle est publiée, jamais imposée. Un même réseau à
800 Pa donne **1 333 W/(m³/s)** à η = 0,60 et **941** à η = 0,85.

Exemple
-------

.. code-block:: python

   from ThermodynamicCycles.Aeraulic.FanPower import FanPower

   vent = FanPower()
   vent.qv_m3_s = 20000 / 3600        # 20 000 m3/h
   vent.delta_P_total = 850.0         # Pa, réseau complet
   vent.eta_fan = 0.60                # rendement du ventilateur, sur sa fiche
   vent.calculate()

   print("P =", round(vent.P_electric_W / 1e3, 2), "kW")      # 7,87 kW
   print("SFP =", round(vent.SFP_W_per_m3s), "W/(m3/s)")      # 1417 W/(m3/s)
   print("E =", round(vent.energy_kWh_year), "kWh/an")        # 68 944 kWh/an

Sortie réelle :

.. code-block:: text

   P = 7.87 kW
   SFP = 1417 W/(m3/s)
   E = 68944 kWh/an

Ces trois nombres disent ce qu'une CTA de 20 000 m³/h coûte en ventilation :
**7,87 kW** et **68 944 kWh/an**. Passer le même réseau de 850 à 750 Pa
(cent pascals de moins sur les filtres) fait tomber la puissance à 6,94 kW et
l'énergie à 60 833 kWh/an — c'est le calcul qui décide d'un changement de
filtration.


Énergie annuelle, et le cas du variateur
----------------------------------------

``energy_kWh(heures)`` suppose un débit constant. Quand le débit est tenu par
**variation de vitesse**, ``energy_kWh_variateur(charge_moyenne)`` applique la
loi cubique ``P ∝ N³`` (à 80 % du débit, 51,2 % de la puissance) — hypothèse
déclarée : elle ne vaut pas si le débit est réduit par un registre
d'équilibrage, qui dissiperait la différence.

Pour un profil à plusieurs débits, un registre, des aubages ou une consigne de pression en
gaine, utilisez ``VariableFlowProfile`` : :doc:`../012-electrical/debit_variable`.

.. _ventilateur_cout:

Le coût annuel, et ce que rapporte une amélioration
---------------------------------------------------

``cout_annuel(prix)`` multiplie l'énergie annuelle par le prix du kWh. Pour
chiffrer une économie, calculez deux coûts et faites la différence. Exemple :
20 000 m³/h, 850 Pa, 4 000 h par an, moteur à 0,93.

.. code-block:: python

   from ThermodynamicCycles.Aeraulic.FanPower import FanPower

   def ventilateur(pression, eta=0.60):
       v = FanPower()
       v.qv_m3_s = 20000 / 3600           # 20 000 m³/h
       v.delta_P_total = pression         # Pa, réseau complet
       v.eta_fan = eta
       v.eta_motor = 0.93
       v.hours_per_year = 4000            # h/an
       v.calculate()
       return v

   prix = 0.15                            # €/kWh, à remplacer par le vôtre
   reference = ventilateur(850).cout_annuel(prix)
   print(f"aujourd'hui                  {reference:5.0f} €/an")

   for nom, v in (("filtres : 100 Pa de moins", ventilateur(750)),
                  ("ventilateur à 0,70", ventilateur(850, eta=0.70))):
       cout = v.cout_annuel(prix)
       print(f"{nom:28s} {cout:5.0f} €/an   gain {reference - cout:4.0f} €/an")

   v = ventilateur(850)
   v.energy_kWh_variateur(0.80)           # d'abord l'énergie à 80 % du débit...
   cout = v.cout_annuel(prix)             # ... puis son coût
   print(f"{'variateur, 80 % du débit':28s} {cout:5.0f} €/an   gain {reference - cout:4.0f} €/an")

Sortie réelle :

.. code-block:: text

   aujourd'hui                   5078 €/an
   filtres : 100 Pa de moins     4480 €/an   gain  597 €/an
   ventilateur à 0,70            4352 €/an   gain  725 €/an
   variateur, 80 % du débit      2600 €/an   gain 2478 €/an

* Le **variateur** gagne le plus, à condition que le bâtiment accepte 80 % du
  débit. Le calcul suppose une pression proportionnelle au carré du débit : une
  consigne de pression fixe en gaine réduit le gain.
* Le gain du filtre ne compte que l'électricité. Retirez le surcoût d'achat des
  filtres.
* Pour le temps de retour et la VAN, reportez le gain annuel dans
  :doc:`../011-cee/rentabilite_projet`.

**Pièges et refus**, à la suite du bloc précédent :

.. code-block:: python

   v = ventilateur(850)
   v.delta_P_total = 750
   print(f"pression passée à 750 Pa           : {v.cout_annuel(prix):.0f} €/an")

   v.energy_kWh_variateur(0.80)
   print(f"variateur                          : {v.cout_annuel(prix):.0f} €/an")
   print(f"variateur, heures redonnées        : {v.cout_annuel(prix, 4000):.0f} €/an")

   v.calculate()
   print(f"calculate() : retour au plein débit : {v.cout_annuel(prix):.0f} €/an")

   for nom, essai in (("prix nul", lambda: v.cout_annuel(0)),
                      ("heures négatives", lambda: v.energy_kWh_variateur(0.80, -100)),
                      ("charge de 80 au lieu de 0,80", lambda: v.energy_kWh_variateur(80))):
       try:
           essai()
       except ValueError as e:
           print(f"refusé, {nom} : {e}")

Sortie réelle :

.. code-block:: text

   pression passée à 750 Pa           : 4480 €/an
   variateur                          : 2294 €/an
   variateur, heures redonnées        : 2294 €/an
   calculate() : retour au plein débit : 4480 €/an
   refusé, prix nul : prix_EUR_par_kWh doit etre > 0
   refusé, heures négatives : heures_par_an doit etre > 0 (recu -100)
   refusé, charge de 80 au lieu de 0,80 : charge_moyenne doit etre dans ]0 ; 1]

* Le coût suit toujours les réglages du moment. Avant la version 202612230630, il
  fallait relancer ``calculate()`` après un changement, et redonner les heures
  effaçait le gain du variateur : refaites ces chiffrages.
* ``calculate()`` et ``energy_kWh()`` **reviennent au débit constant**. Rappelez
  ensuite ``energy_kWh_variateur``.
* La charge du variateur est une fraction : 0,80, pas 80.

**Contrôle sur une valeur publiée** : le banc d'essai de Mérigoux (BM 4 500,
§ 3.4, p. 28-29).

.. code-block:: python

   v = FanPower()                         # Mérigoux, BM 4 500, § 3.4 : banc d'essai moteur
   v.qv_m3_s, v.delta_P_total, v.eta_fan = 2.78, 800, 0.73
   v.eta_transmission = 1 / 1.05          # le livre ajoute 5 % pour la transmission
   v.calculate()
   print(f"à l'arbre : {v.P_shaft_W / 1000:.2f} kW (publié 3, lu sur une figure)")
   print(f"au moteur : {v.P_electric_W / 1000:.2f} kW (publié 3,15)")

Sortie réelle :

.. code-block:: text

   à l'arbre : 3.05 kW (publié 3, lu sur une figure)
   au moteur : 3.20 kW (publié 3,15)


Ce que le modèle refuse de deviner
----------------------------------

* **aucune classe SFP** n'est codée en dur : la valeur est publiée, pas jugée ;
* **aucun rendement par technologie** n'est imposé : il se saisit (0,45 pour un
  ventilateur à courroie ancien, 0,60 à 0,70 pour un entraînement direct à
  moteur EC ; les plages par technologie sont dans le handbook, Table 6.3) ;
* un rendement hors de ]0 ; 1], une pression totale nulle ou négative, un débit
  absent **lèvent** une erreur explicite plutôt que de produire un nombre.

Composition avec les autres modèles
-----------------------------------

``FanPower`` se compose avec les composants aérauliques du même paquet. Le plus
utile est le couple avec ``Filter`` : deux jeux de filtres à comparer sur une
même CTA. Attention à un piège documenté dans :doc:`filtre` — la section d'un
``Filter`` ne sert qu'à afficher la vitesse, la loi s'applique au débit qui
entre. Pour comparer deux paniers de cellules différentes, on donne donc à
chaque filtre son **débit spécifique** (débit total divisé par la surface de
média), et non le débit total.

Personnaliser
-------------

Les trois réglages qui comptent, et leur effet mesuré sur la même CTA de
20 000 m³/h à 850 Pa de réseau.

.. code-block:: python

    # variante : le rendement, la transmission, puis le variateur
    from ThermodynamicCycles.Aeraulic.FanPower import FanPower

    def essai(eta=0.60, transmission=1.00, charge=None):
        v = FanPower()
        v.qv_m3_s = 20000 / 3600
        v.delta_P_total = 850.0
        v.eta_fan = eta
        v.eta_transmission = transmission
        v.calculate()
        energie = (v.energy_kWh_year if charge is None
                   else v.energy_kWh_variateur(charge))
        return v.P_electric_W / 1e3, energie

    for etiquette, reglages in (
            ("rendement 0,60, direct ", {}),
            ("rendement 0,65, direct ", {"eta": 0.65}),
            ("0,60, courroie (0,90)  ", {"transmission": 0.90}),
            ("0,60, variateur à 80 % ", {"charge": 0.80})):
        puissance, energie = essai(**reglages)
        print("%s P = %5.2f kW   E = %6.0f kWh/an" % (etiquette, puissance, energie))

Sortie réelle :

.. code-block:: text

   rendement 0,60, direct  P =  7.87 kW   E =  68944 kWh/an
   rendement 0,65, direct  P =  7.26 kW   E =  63641 kWh/an
   0,60, courroie (0,90)   P =  8.74 kW   E =  76605 kWh/an
   0,60, variateur à 80 %  P =  7.87 kW   E =  35300 kWh/an

* **Rendement** : cinq points de mieux économisent 0,61 kW (8 %).
* **Courroie** : elle coûte 0,87 kW de plus qu'un accouplement direct (11 %).
* **Variateur** : à 80 % du débit, l'énergie tombe à 51,2 %. La puissance
  affichée reste celle du débit nominal.

Le rendement se lit sur la fiche du ventilateur, au point de fonctionnement. À
défaut, les aubes couchées vers l'arrière « donnent le meilleur rendement »
(Mérigoux, Techniques de l'Ingénieur, BM 4 501) ; les aubes vers l'avant ont un
« mauvais rendement » (BM 4 500).

Table de personnalisation
-------------------------

.. list-table:: Les réglages du modèle et leur influence
   :header-rows: 1
   :widths: 30 22 48

   * - Attribut
     - Valeur usuelle
     - Effet mesuré
   * - ``eta_fan``
     - 0,60 à 0,85
     - proportionnel inverse : 0,60 → 7,87 kW ; 0,85 → 5,56 kW
   * - ``eta_transmission``
     - courroie 0,90 ; direct 1,00
     - +11 % de puissance en courroie
   * - ``eta_motor``
     - IE3 0,95 ; IE4 0,96
     - +5 % à 0,95 par rapport à 1,00 (8,28 kW contre 7,87)
   * - ``delta_P_total``
     - 500 à 1 500 Pa
     - linéaire : 850 → 750 Pa fait −0,93 kW
   * - ``hours_per_year``
     - 8 760 continu, 2 000 à 6 000 en usage
     - linéaire sur l'énergie seulement
   * - ``energy_kWh_variateur``
     - charge 0,5 à 1,0
     - cubique : 0,80 → 51,2 % de l'énergie
   * - ``cout_annuel(prix)``
     - prix du kWh en €, hors abonnement
     - proportionnel à l'énergie : voir :ref:`ventilateur_cout`

Sources de ``FanPower``
-----------------------

* ASHRAE Handbook — HVAC Systems and Equipment, ch. 21 (Fans) : ``P = Q ΔP / η``
  et loi cubique en variation de vitesse ;
* NF EN 13053 et EN 16798-3 : SFP comme critère de performance des CTA.


.. _ventilateur_classe:

La classe ``Fan`` : la courbe comme un objet
--------------------------------------------

**Module documenté :** ``ThermodynamicCycles.Aeraulic.Fan``.

Le nœud 703 (section suivante) est le **frontend** de cette classe : ce que l'IHM
saisit, ``Fan`` le calcule. Les deux sont donc à connaître, et c'est la même
physique.

**Ce qu'elle ajoute à ``FanPower``.** ``FanPower`` est un **bilan** : il prend un
débit et une pression et rend une puissance. ``Fan`` est un **modèle de machine** :
il porte la **courbe** (débit, pression, rendement), la **vitesse** et la **masse
volumique de référence**, et il sait répondre à des questions que le bilan ne pose
pas — que devient le point de fonctionnement si je change la vitesse, ou si l'air
entre à 60 °C au lieu de 20 ?

**Les deux lois qu'il applique** (Mérigoux, BM 4 500, § 2 et § 3.4) :

* **similitude** pour le changement de vitesse : le débit varie comme
  :math:`N`, la pression comme :math:`N^2`, la puissance comme :math:`N^3` ;
* **correction de masse volumique** : à même débit volumique, la pression produite
  est proportionnelle à :math:`\rho`. C'est ce qui rend la courbe inutilisable
  telle quelle sur de l'air chaud.

**Validation** : ``test/ThermodynamicCycles/test_ventilateur_courbe.py``
(2026-12-02), sur l'exemple général du § 3.4 et les lois de similitude du § 2.

Exemple exécuté : le point du banc d'essai
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La courbe ci-dessous passe par le point du § 3.4 de Mérigoux (2,78 m³/s,
800 Pa, η = 0,73 à 2 450 tr/min). Le débit-masse est **imposé par le port
d'aspiration** : la classe en déduit le débit-volume avec la masse volumique de
l'air aspiré, puis lit la courbe.

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Aeraulic import Fan

   def ventilateur(T_air_C=40.0, qv_m3s=2.78, N=2450.0):
       f = Fan.Object()
       # courbe constructeur relevée à 2 450 tr/min, air à 1,128 kg/m3
       f.qv_curve = [1.5, 2.78, 3.5]          # m3/s
       f.dp_curve = [1100.0, 800.0, 550.0]    # Pa, surpression totale
       f.eta_curve = [0.80, 0.73, 0.62]       # rendement interne
       f.N_ref, f.rho_ref, f.N = 2450.0, 1.128, N
       f.transmission_losses = 0.05           # courroie : 5 %
       T = T_air_C + 273.15
       rho = PropsSI('D', 'P', 101325.0, 'T', T, 'Air')
       f.Inlet.fluid, f.Inlet.P = 'Air', 101325.0
       f.Inlet.h = PropsSI('H', 'P', 101325.0, 'T', T, 'Air')
       f.Inlet.F = qv_m3s * rho               # débit-masse imposé par l'amont
       return f.calculate()

   f = ventilateur()
   print(f"rho aspiration : {f.rho_in:.4f} kg/m3")
   print(f"q_v            : {f.qv:.3f} m3/s")
   print(f"dp             : {f.dp:.1f} Pa")
   print(f"rendement      : {f.eta:.3f}")
   print(f"P arbre        : {f.P_shaft:.0f} W")
   print(f"P moteur       : {f.P_motor:.0f} W")
   print(f"T refoulement  : {PropsSI('T','P',f.Outlet.P,'H',f.Outlet.h,'Air')-273.15:.2f} C")

Sortie réelle :

.. code-block:: text

   rho aspiration : 1.1274 kg/m3
   q_v            : 2.780 m3/s
   dp             : 799.6 Pa
   rendement      : 0.730
   P arbre        : 3045 W
   P moteur       : 3205 W
   T refoulement  : 40.97 C

**Lecture.** L'air à 40 °C pèse 1,1274 kg/m³ selon CoolProp, contre 1,128 pour
la courbe : la surpression est donc ramenée de 800 à **799,6 Pa** (Δp ∝ ρ). La
puissance à l'arbre vaut q_v·Δp/η = **3 045 W** (« 3 kW » lus sur la Fig. 39 du
livre), **3 205 W** au moteur avec 5 % de transmission. Toute la puissance passe
à l'air : il sort à **40,97 °C**, soit près d'un kelvin d'échauffement — c'est
le terme qu'un bilan de CTA oublie quand il prend le ventilateur pour neutre.

**Ce qu'on peut changer.**

.. list-table:: Les réglages de ``Fan.Object``
   :header-rows: 1
   :widths: 24 22 54

   * - Attribut
     - Plage
     - Effet
   * - ``qv_curve``, ``dp_curve``, ``eta_curve``
     - ≥ 2 points, débits strictement croissants, η dans ]0 ; 1]
     - courbe constructeur, **interpolée linéairement** entre ses points
   * - ``N_ref``, ``rho_ref``
     - vitesse (tr/min) et masse volumique (kg/m³) de la courbe
     - à relever sur la fiche : sans eux, la transposition n'a pas de sens
   * - ``N``
     - tr/min (``None`` = ``N_ref``)
     - variateur : q_v ∝ N, Δp ∝ N², P ∝ N³
   * - ``transmission_losses``
     - [0 ; 1[ (0 = entraînement direct)
     - P moteur = P arbre / (1 − pertes)
   * - ``Inlet`` (T, P, F)
     - état de l'air aspiré
     - fixe le débit-volume **et** la masse volumique (air chaud : moins de Δp)

Variante exécutée : variateur, air chaud, et le réseau
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

À la suite du bloc précédent : même débit réduit par la vitesse, même débit sur
de l'air à 60 °C, puis le **point de fonctionnement** réel sur un réseau
quadratique Δp = k·q_v², celui qui passe par le point nominal.

.. code-block:: python

   for T, N in [(40, 2450), (40, 2000), (60, 2450)]:
       g = ventilateur(T_air_C=T, qv_m3s=2.78 * N / 2450, N=N)
       print(f"{T:3d} C {N:5.0f} tr/min : q_v {g.qv:.3f} m3/s  dp {g.dp:6.1f} Pa  P arbre {g.P_shaft:6.0f} W")

   k = 800.0 / 2.78 ** 2                       # Pa/(m3/s)^2
   for N in (2450.0, 2200.0, 2000.0):
       q, dp = f.operating_point(k, N=N)       # rho = rho_ref par défaut
       print(f"{N:5.0f} tr/min : q_v {q:.3f} m3/s  dp {dp:6.1f} Pa")
   q, dp = f.operating_point(k, N=2000.0, rho=f.rho_in)
   print(f"2000 tr/min, rho aspiration : q_v {q:.3f} m3/s  dp {dp:6.1f} Pa")

Sortie réelle :

.. code-block:: text

    40 C  2450 tr/min : q_v 2.780 m3/s  dp  799.6 Pa  P arbre   3045 W
    40 C  2000 tr/min : q_v 2.269 m3/s  dp  532.9 Pa  P arbre   1657 W
    60 C  2450 tr/min : q_v 2.780 m3/s  dp  751.5 Pa  P arbre   2862 W
    2450 tr/min : q_v 2.780 m3/s  dp  800.0 Pa
    2200 tr/min : q_v 2.496 m3/s  dp  645.1 Pa
    2000 tr/min : q_v 2.269 m3/s  dp  533.1 Pa
   2000 tr/min, rho aspiration : q_v 2.269 m3/s  dp  532.9 Pa

**Lecture.** Passer de 2 450 à 2 000 tr/min (− 18,4 %) fait tomber la puissance
à l'arbre de 3 045 à **1 657 W** (− 45,6 %, le cube de 0,816) : c'est le gain du
variateur sur un réseau sans pression statique. Sur de l'air à 60 °C, à même
débit-volume, le ventilateur produit **751,5 Pa** au lieu de 799,6 : la courbe
d'un constructeur relevée à 20 °C surestime la pression disponible sur un
extracteur d'air chaud. Sur le réseau, le point glisse sur la parabole : à
2 000 tr/min, 2,269 m³/s sous 533 Pa — le même débit que la boucle précédente,
ce qui est la similitude.

Cas limite refusé
~~~~~~~~~~~~~~~~~

.. code-block:: python

   try:
       ventilateur(qv_m3s=4.0)
   except Fan.FanCurveError as e:
       print("FanCurveError :", e)
   try:
       f.operating_point(1e5)
   except Fan.FanCurveError as e:
       print("FanCurveError :", e)

Sortie réelle :

.. code-block:: text

   FanCurveError : q_v = 4 m3/s hors de la courbe [1.5 ; 3.5] à 2450 tr/min
   FanCurveError : la courbe du ventilateur et celle du réseau ne se coupent pas sur [1.5 ; 3.5] m3/s

La classe **n'extrapole pas** la courbe : au-delà du dernier point relevé, elle
lève ``FanCurveError`` plutôt que de prolonger une droite que le constructeur n'a
pas mesurée. De même, un réseau trop résistant (k = 10⁵) ne coupe la courbe
nulle part : pas de point de fonctionnement inventé.

**Pièges.**

* ``operating_point`` calcule avec ``rho_ref`` **par défaut**, pas avec l'air
  aspiré : à 2 000 tr/min il rend 533,1 Pa, contre 532,9 Pa avec
  ``rho=f.rho_in``. L'écart est négligeable à 40 °C, il ne l'est plus sur un
  extracteur à 150 °C — passer ``rho`` explicitement.
* La surpression est **totale** et portée sur la pression du port : la pression
  dynamique n'est pas séparée.
* Le rendement est **invariant** avec la vitesse (similitude) : à très bas
  régime, le rendement réel chute et la puissance calculée est optimiste.
* Les trois points de la courbe ci-dessus sont ceux de l'exemple de validation,
  pas ceux d'un ventilateur du commerce : remplacer par la fiche constructeur.


.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La classe porte la loi ; elle ne **valide** pas une courbe constructeur
   particulière. La scène livrée (section suivante) montre le point de
   fonctionnement sur un banc d'essai publié.



.. _ventilateur_scene:

La scène livrée : le banc d'essai de Mérigoux
---------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Ventilateur a courbe (Merigoux 1999 BM 4500)**. Trois nœuds seulement : une
entrée d'air, le ventilateur (op 703), une note. Le débit est **imposé**, donc la
courbe sert à lire la pression et la puissance au point imposé.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 24 26 50

   * - Paramètre
     - Valeur
     - Sens
   * - ``qv``
     - **1,5 ; 2,78 ; 3,5** m³/s
     - les trois points de la courbe constructeur
   * - ``dp``
     - **1 100 ; 800 ; 550** Pa
     - la pression en chacun de ces trois points
   * - ``eta``
     - **0,80 ; 0,73 ; 0,62**
     - le rendement en chacun de ces trois points
   * - ``nref`` / ``rhoref``
     - **2 450 tr/min** / **1,128 kg/m³**
     - la vitesse et la masse volumique de référence
   * - ``n``
     - 2 450 tr/min
     - la vitesse de service (= référence ici)
   * - ``trans``
     - **0,05**
     - pertes de transmission (5 %)
   * - Entrée (10)
     - 3,1343 kg/s à **40 °C**, 1,01325 bar
     - de l'air chaud — d'où une **correction de masse volumique**

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026) :

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   Entrée (10)              air 40,0 °C, 1,013 bar
   Ventilateur (703)
      qv  = 2.7800 m³/s    (le débit de la courbe)
      dp  = 799.6 Pa       (pour 800 Pa sur la courbe)
      eta = 0.730          (pour 0,73 sur la courbe)
      p   = 3.045 kW       (puissance à l'arbre)
      pm  = 3.205 kW       (puissance au moteur, pertes de transmission incluses)

**Ce que ça apprend.** Le point de fonctionnement retombe **exactement** sur la
courbe : 2,78 m³/s → **799,6 Pa** pour 800 annoncés, et **0,730** de rendement pour
0,73. L'interpolation sur les trois points est donc fidèle, et la géométrie du
nœud n'introduit pas d'erreur.

**La correction de masse volumique est ce qui compte ici.** L'air est à **40 °C**,
où ρ ≈ 1,13 kg/m³ contre 1,128 de référence — l'écart est faible, mais il existe.
Sur un réseau aéraulique réel où l'air peut atteindre 80 °C (ρ ≈ 1,0), une courbe
lue sans correction se trompe de **10 à 15 %** sur la pression. C'est pour cela
que la scène porte ``rhoref`` explicitement.

**Les deux puissances sont distinctes** : **3,045 kW** à l'arbre et **3,205 kW** au
moteur. L'écart de **0,160 kW** est exactement les 5 % de pertes de transmission
(3,045 / 0,95 = 3,205). Confondre les deux fait sous-dimensionner le moteur.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La scène **montre** un point de fonctionnement sur une courbe. La validation
   porte sur l'intersection courbe / réseau et sur les lois de similitude
   (encadré ci-dessous).

.. admonition:: Validation : Mérigoux, Techniques de l'Ingénieur BM 4 500 (1999), § 3.4 p. 28-29, relu
   :class: validation

   **Montage** : banc d'essai moteur, air aspiré à 40 °C, q_v = 2,78 m³/s,
   Δp_t = 320 + 480 = 800 Pa (p. 28), point M de la Fig. 39 à 2 450 tr/min ;
   transmission « environ 5 % » (p. 29). Valeurs du modèle : sortie réelle de
   l'exemple exécuté ci-dessus.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - rendement
        - 0,73 (lu, point M)
        - 0.730
        - 0
      * - P arbre
        - 3 000 W (lu sur la Fig. 39)
        - 3045
        - +1,5 %
      * - P moteur
        - 3 150 W
        - 3205
        - +1,7 %

   **Conclusion.** Point de fonctionnement retrouvé à la précision de lecture de
   la Fig. 39. L'écart sur la puissance moteur vient aussi de la convention :
   le livre **ajoute** 5 % (3 + 0,15), le modèle **divise** par 0,95
   (P arbre / (1 − pertes)). Test :
   ``test/ThermodynamicCycles/Aeraulic/test_fan_power_merigoux_1999.py``.


