Comptage et mesure — énergie, débit, incertitude
================================================

À quoi ça sert
--------------

Le paquet ``ThermodynamicCycles.Metering`` répond à quatre questions de comptage :

- **quelle énergie passe ?** ``ThermalEnergyMeter`` : débit, pression et
  températures donnent la puissance et l'énergie, en eau ou en vapeur, avec leur
  incertitude ;
- **quel débit donne ma pression différentielle ?** ``DifferentialPressureMeter`` :
  diaphragme, tuyère ou Venturi existant ;
- **quel orifice installer ?** ``DifferentialPressureMeterDesign`` : diamètre pour
  un débit maximal et une cellule donnés ;
- **de combien mon compteur vapeur se trompe-t-il ?** ``steam_metering`` : pression
  différente du réglage, vapeur humide ou surchauffée, défaut de la cellule.

``measurement_uncertainty`` propage les incertitudes de n'importe quelle formule de
mesure. Les coefficients des organes déprimogènes viennent de la bibliothèque
``fluids`` (ISO 5167).

Exemple : compter l'énergie d'une boucle d'eau chaude
-----------------------------------------------------

Départ à 80 °C, retour à 60 °C, 5 kg/s. Le débitmètre est donné à 1 %, chaque sonde
à 0,1 K. Saisissez des **incertitudes-types** (k = 1).

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Metering import ThermalEnergyMeter

   # Départ 80 °C, retour 60 °C, 5 kg/s, 3 bar abs, 1 h de comptage
   c = ThermalEnergyMeter.Object()
   for port, T in ((c.Inlet, 80.0), (c.Return, 60.0)):
       port.fluid = "Water"
       port.P = 3e5
       port.h = PropsSI("H", "P", 3e5, "T", T + 273.15, "Water")
   c.Inlet.F = 5.0
   c.duration_h = 1.0
   c.u_flow = 0.01      # débitmètre : 1 % (incertitude-type relative)
   c.u_T = 0.10         # sondes : 0,1 K (incertitude-type)
   c.calculate()

   print(f"puissance {c.Q_dot/1000:.1f} kW, énergie {c.energy_kWh:.1f} kWh")
   print(f"incertitude élargie (k = 2) : {c.U_Q/1000:.1f} kW, soit {100*c.U_Q_rel:.2f} %")
   for nom, part in c.uncertainty.contributions.items():
       print(f"  {nom:22s} {100*part:5.1f} % de la variance")

Sortie réelle :

.. code-block:: text

   puissance 419.0 kW, énergie 419.0 kWh
   incertitude élargie (k = 2) : 10.2 kW, soit 2.44 %
     débit                   66.9 % de la variance
     pression                 0.0 % de la variance
     sondes, part propre     33.1 % de la variance
     sondes, part commune     0.0 % de la variance

La valeur à retenir est 419 kW ± 2,4 %. Le débitmètre porte les deux tiers de
l'incertitude : c'est lui qu'il faut améliorer d'abord.

Exemple : choisir un diaphragme, puis l'exploiter
-------------------------------------------------

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Metering import DifferentialPressureMeter, DifferentialPressureMeterDesign

   def eau(port, F):
       port.fluid, port.P, port.F = "Water", 5e5, F
       port.h = PropsSI("H", "P", 5e5, "T", 293.15, "Water")

   # 1. Choisir l'orifice : conduite de 100 mm, 10 kg/s au maximum, cellule de 250 mbar
   d = DifferentialPressureMeterDesign.Object()
   eau(d.Inlet, 10.0)
   d.meter, d.D, d.dP_max = "diaphragme", 0.100, 25000.0
   d.calculate()
   print(f"orifice {1000*d.d:.2f} mm, beta {d.beta:.3f}")

   # 2. L'exploiter : 6,4 kPa lus sur la cellule
   m = DifferentialPressureMeter.Object()
   eau(m.Inlet, None)
   m.meter, m.mode, m.D, m.d, m.dP = "diaphragme", "debit", d.D, d.d, 6400.0
   m.calculate()
   print(f"débit {m.m_dot:.3f} kg/s, C {m.C:.4f}, Re {m.Re_D:.0f}, perte permanente {m.dP_permanent:.0f} Pa")

Sortie réelle :

.. code-block:: text

   orifice 53.33 mm, beta 0.533
   débit 5.075 kg/s, C 0.6093, Re 64526, perte permanente 4467 Pa

La cellule lit 26 % de sa pleine échelle pour 51 % du débit maximal : la pression
différentielle varie comme le carré du débit. La perte permanente (4 467 Pa) est
inférieure à la pression lue (6 400 Pa), car une partie se récupère en aval.

Paramètres à personnaliser
--------------------------

``ThermalEnergyMeter.Object`` — ports ``Inlet`` (aller, avec le débit) et ``Return``
(retour) :

.. list-table::
   :header-rows: 1
   :widths: 24 14 62

   * - Paramètre
     - Défaut
     - Rôle
   * - ``duration_h``
     - 1
     - durée de comptage (h)
   * - ``principle``
     - ``'vitesse'``
     - ``'vitesse'`` (vortex, turbine), ``'deprimogene'`` ou ``'massique'`` : fixe
       l'effet de la masse volumique sur le débit affiché
   * - ``rho_spec``
     - vide
     - masse volumique de réglage (kg/m³) d'un compteur **non compensé** ; vide =
       compteur compensé
   * - ``u_flow``, ``u_T``
     - vide
     - incertitudes-types du débit (fraction) et d'une sonde (K), à donner ensemble
   * - ``u_P``
     - 0
     - incertitude-type de la pression aller (Pa) ; à renseigner en vapeur
   * - ``r_T``
     - 0
     - corrélation des deux sondes, de 0 (indépendantes) à 1 (biais commun)
   * - ``k``
     - 2
     - facteur d'élargissement

``DifferentialPressureMeter.Object`` et ``DifferentialPressureMeterDesign.Object`` :

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Paramètre
     - Rôle
   * - ``meter``
     - ``'diaphragme'``, ``'tuyere_long_rayon'``, ``'tuyere_isa_1932'``,
       ``'venturi_usine'`` ou ``'venturi_brut'``
   * - ``mode``
     - ``'debit'`` : ``dP`` mesurée → débit ; ``'dp'`` (défaut) : débit de
       ``Inlet.F`` → pression différentielle
   * - ``D``, ``d``
     - diamètres intérieurs de la conduite et du col (m) ; ``d`` est le résultat du
       dimensionnement
   * - ``dP``, ``dP_max``
     - pression différentielle mesurée ; pression au débit maximal (Pa)
   * - ``C_impose``
     - coefficient de décharge du certificat d'étalonnage ; vide = corrélation
   * - ``dP_permanent_impose``
     - perte de charge permanente (Pa), **obligatoire pour une tuyère**

Pour vos propres formules, ``measurement_uncertainty.standard_uncertainty`` convertit
une donnée d'appareil en incertitude-type : ``'classe'`` (± a, divisé par √3),
``'resolution'`` (pas, divisé par √12) ou ``'certificat'`` (U, divisé par k).

Variante : les erreurs d'un compteur, et un cas refusé
------------------------------------------------------

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Metering import steam_metering as SM
   from ThermodynamicCycles.Metering import DifferentialPressureMeter, ThermalEnergyMeter

   # Compteur réglé pour 6 bar effectifs, vapeur réelle à 5 bar effectifs
   rho = lambda bar_eff: PropsSI("D", "P", (bar_eff + 1.01325) * 1e5, "Q", 1, "Water")
   for principe in ("vitesse", "deprimogene"):
       print(f"{principe:12s} : {100*SM.density_error(rho(6), rho(5), principe):+.2f} %")

   # Vapeur surchauffée de 10 K à 5 bar abs, prise pour de la vapeur saturée
   for lu in ("temperature", "pression"):
       print(f"{lu} lue : {100*SM.superheat_error(5e5, 10.0, 'vitesse', lu):+.2f} %")

   # variante : mêmes sondes que l'exemple, écart de 5 K seulement, sondes appariées ou non
   for r in (0.0, 0.9):
       c = ThermalEnergyMeter.Object()
       for port, T in ((c.Inlet, 65.0), (c.Return, 60.0)):
           port.fluid, port.P = "Water", 3e5
           port.h = PropsSI("H", "P", 3e5, "T", T + 273.15, "Water")
       c.Inlet.F, c.u_flow, c.u_T, c.r_T = 5.0, 0.01, 0.10, r
       c.calculate()
       print(f"écart 5 K, corrélation {r} : {100*c.U_Q_rel:.2f} %")

   # cas limite : vapeur humide dans un diaphragme
   m = DifferentialPressureMeter.Object()
   m.Inlet.fluid, m.Inlet.P, m.Inlet.F = "Water", 5e5, 0.5
   m.Inlet.h = PropsSI("H", "P", 5e5, "Q", 0.95, "Water")
   m.D, m.d = 0.100, 0.060
   try:
       m.calculate()
   except DifferentialPressureMeter.TwoPhaseMeterError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   vitesse      : +15.66 %
   deprimogene  : +7.55 %
   temperature lue : +31.33 %
   pression lue : +2.89 %
   écart 5 K, corrélation 0.0 : 5.99 %
   écart 5 K, corrélation 0.9 : 2.68 %
   refusé : titre 0.950 : écoulement diphasique non traité

- Un vortex réglé pour 6 bar effectifs affiche 15,7 % de trop à 5 bar ; un organe
  déprimogène, deux fois moins (loi en racine).
- Avec 5 K d'écart au lieu de 20, l'incertitude passe de 2,4 % à 6,0 %. Des sondes
  appariées la ramènent à 2,7 %.
- La vapeur humide est refusée dans un organe déprimogène : la corrélation ne vaut
  que pour un fluide monophasique.

Pièges
------

- **Incertitude-type et tolérance ne sont pas la même chose.** Un constructeur donne
  souvent « ± 1 % » : divisez par √3 (``standard_uncertainty(0.01, 'classe')``)
  avant de remplir ``u_flow``.
- **Vapeur : dites ce que lit le compteur.** Pour 10 K de surchauffe, un compteur de
  vitesse qui déduit la masse volumique de la température se trompe de 31 % ; s'il
  la déduit de la pression, de 3 %.
- **Conditions ISO 5167 non contrôlées.** Diamètre, rapport ``beta``, Reynolds et
  longueurs droites restent à vérifier par vous ; ``beta`` et ``Re_D`` sont publiés
  pour cela.
- **Condensats non rendus : non traités.** Le bilan suppose le même débit à l'aller
  et au retour.
- **Diamètre d'orifice calculé, non normalisé.** Arrondissez-le, puis relancez
  ``DifferentialPressureMeter`` avec la valeur percée.

Validation
----------

Test ``test/Reference/test_vb104_metering.py`` de la bibliothèque :

.. list-table::
   :header-rows: 1
   :widths: 44 26 14 16

   * - Cas
     - Source
     - Calculé
     - Publié
   * - Incertitude, six composantes (U)
     - Webster 1999, ch. 4, tab. 4.2
     - 0,4419
     - 0,442
   * - Incertitude, exemple 8 (U)
     - Neuilly 1999, PE 260, p. 17
     - 0,2538
     - 0,26
   * - Incertitude, exemple 10 (U)
     - Neuilly 1999, PE 260, p. 18
     - 0,7143
     - 0,72
   * - Vortex réglé à 5 bar eff., exploité à 4,2
     - Spirax Sarco 2005, p. 4.4.6 à 4.4.8
     - +14,42 %
     - +14,42 %
   * - Même cas, organe déprimogène
     - Spirax Sarco 2005, p. 4.4.6 à 4.4.8
     - +6,97 %
     - +6,96 %
   * - Diaphragme 600/300 mm, ΔP
     - Çengel et Cimbala 2013, corrigé, 8-113, p. 8-86
     - 40 244 Pa
     - 40 250 Pa
   * - Diaphragme, diamètre retrouvé
     - même problème, lu à l'envers
     - 29,999 cm
     - 30 cm
   * - Tuyère 30/15 mm, débit
     - Çengel et Cimbala 2013, corrigé, 8-116, p. 8-88
     - 0,4280 L/s
     - 0,4285 L/s
   * - Perte permanente d'un diaphragme, K
     - Crane TP-410 2009, ex. 7-12, p. 7-7
     - 5,838
     - 5,84
   * - Énergie, eau de 20 à 80 °C
     - Çengel et Ghajar 2015, ex. 11-4, p. 668
     - 301,2 kW
     - 301 kW
   * - Énergie, vapeur condensée à 30 °C
     - Çengel et Ghajar 2015, ex. 11-3, p. 667-668
     - 1 086,5 kW
     - 1 087 kW

Neuilly interpole sa table de Student, la bibliothèque la calcule exactement : d'où
l'écart de −2,4 % et −0,8 %. La figure 4.4.9 de Spirax Sarco (68 valeurs de vapeur
surchauffée) est retrouvée à 0,22 point près jusqu'à 10 K, et à 1,02 point à 50 K.

**Ce qui n'est pas validé :**

- le coefficient de détente ε des gaz et de la vapeur, repris de ``fluids`` sans
  exemple publié rejoué ;
- l'incertitude d'une chaîne complète débit + pression + température : elle est
  recoupée avec la formule analytique, pas avec un exemple publié ;
- les classes d'exactitude EN 1434 des compteurs d'énergie, absentes du modèle.

Dans PyqtSimulator
------------------

Trois nœuds reprennent ces classes : « Débitmètre à organe déprimogène », « Diaphragme
(dimensionnement) » et « Compteur d'énergie thermique ».

Pour un exemple prêt à calculer, ouvrez *File > Exemples > Composants et utilités >
Comptage - diaphragme et energie (Cengel 2013 et 2015)*.

Voir aussi
----------

- :doc:`capteur_signaux` — lire une grandeur dans une simulation ;
- :doc:`../004-hydraulic/orifice` — perte de charge d'un orifice dans un réseau ;
- :doc:`../007-ipmvp/index` — mesurer et vérifier des économies d'énergie.
