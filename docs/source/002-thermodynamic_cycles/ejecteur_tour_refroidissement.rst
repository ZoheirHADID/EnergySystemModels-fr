.. _ejecteur_tour_refroidissement:

Éjecteur et tour de refroidissement
===================================

Ce chapitre documente deux composants du package ``ThermodynamicCycles`` :
l'**éjecteur** (``Ejector``), organe de recompression sans pièce mobile, et la
**tour de refroidissement humide** (``CoolingTower``) à contre-courant selon la
méthode de Merkel.

Éjecteur (Ejector)
------------------

Rôle
~~~~

L'éjecteur recomprime un flux secondaire basse pression en détendant un flux
primaire haute pression, sans pièce mobile. Le module ``Ejector`` est un
composant composite qui chaîne trois sous-composants :

* ``Nozzle`` — la **tuyère** détend le flux primaire (port_a, HP) jusqu'à la
  pression intermédiaire (= pression du secondaire) et l'accélère ;
* ``Mixing_Chamber`` — la **chambre de mélange** entraîne le flux secondaire
  (port_b, BP, au repos) dans le jet primaire ;
* ``Diffuser`` — le **diffuseur** convertit l'énergie cinétique du mélange en
  pression et le refoule (port_c, sortie recomprimée).

Schéma des connexions internes :

.. code-block:: text

    port_a (HP primaire) ---> Nozzle ---> Mixing_Chamber.primary
    port_b (BP secondaire) -----------> Mixing_Chamber.secondary
    Mixing_Chamber.outlet ---> Diffuser ---> port_c (sortie recomprimée)

Connecteurs
~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Connecteur
     - Type
     - Description
   * - ``Inlet_primary``
     - FluidPort
     - port_a — entrée haute pression (ex. détente du condenseur)
   * - ``Inlet_secondary``
     - FluidPort
     - port_b — entrée basse pression (ex. évaporateur) ; sa pression fixe la pression intermédiaire
   * - ``Outlet``
     - FluidPort
     - port_c — sortie recomprimée (vers le condenseur)

Équations réelles
~~~~~~~~~~~~~~~~~

**Tuyère (Nozzle)** — détente isentropique corrigée par le rendement
``epsilon_s`` ; le fluide primaire est supposé au repos à l'entrée :

.. math::

    S_a = S(P_a, h_a)
    \qquad
    h_{iso,b} = h(P_b, S_a)

.. math::

    v_1 = \sqrt{2\,\varepsilon_s\,(h_a - h_{iso,b})}
    \qquad
    h_b = h_a - \varepsilon_s\,(h_a - h_{iso,b})

.. math::

    \dot m_{primaire} = v_1 \, \rho_b \, A_{nozzle}

**Chambre de mélange (Mixing_Chamber)** — conservation de la quantité de
mouvement (pondérée par ``epsilon_m``) et de l'énergie, à la pression du
secondaire :

.. math::

    v_2 = \frac{\varepsilon_m \, \dot m_a \, v_1}{\dot m_a + \dot m_b}

.. math::

    h_2 = \frac{\dot m_a\,(h_a + \tfrac{1}{2} v_1^2) + \dot m_b\,h_b}
               {\dot m_a + \dot m_b} - \frac{1}{2} v_2^2

Le modèle prend ``v_3 = v_2`` et ``h_3 = h_2`` (pas de choc explicite, pertes
portées par ``epsilon_m`` ; récupération de l'énergie cinétique au diffuseur).

**Diffuseur (Diffuser)** — recompression, sortie supposée au repos :

.. math::

    h_b = h_a + \frac{v_3^2}{2}
    \qquad
    h_{es} = h_a + \varepsilon_d\,(h_b - h_a)

La pression de refoulement ``P_out`` est la racine de
:math:`h(P_{out}, S_a) = h_{es}` (résolue par ``brentq``).

**Indicateurs de l'éjecteur** — taux d'entraînement et taux de compression :

.. math::

    \text{entrainment\_ratio} = \frac{\dot m_{secondaire}}{\dot m_{primaire}}
    \qquad
    \text{compression\_ratio} = \frac{P_{out}}{P_{secondaire}}

Paramètres
~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Description
     - Unité / défaut
   * - ``epsilon_s``
     - Rendement isentropique de la tuyère
     - 0.7
   * - ``epsilon_m``
     - Rendement de la chambre de mélange
     - 0.8
   * - ``epsilon_d``
     - Rendement du diffuseur
     - 0.7
   * - ``A_nozzle``
     - Section de la tuyère
     - m², 1e-3
   * - ``mixing_model``
     - Modèle de mélange : ``constant_pressure`` ou ``constant_area`` (:ref:`option <ejector_constant_area>`)
     - ``constant_pressure``
   * - ``suction_pressure_factor``
     - Pression d'entrée du mélange / pression d'aspiration, lue par ``constant_area``
     - 0.98

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Ejector.Ejector import Object as Ejector
    from CoolProp.CoolProp import PropsSI

    fluid = 'R134a'
    ej = Ejector()

    # Flux primaire haute pression (ex. sortie condenseur)
    ej.Inlet_primary.fluid = fluid
    ej.Inlet_primary.P = 10e5                                     # Pa
    ej.Inlet_primary.h = PropsSI('H', 'P', 10e5, 'Q', 0, fluid)   # liquide saturé

    # Flux secondaire basse pression (ex. sortie évaporateur)
    ej.Inlet_secondary.fluid = fluid
    ej.Inlet_secondary.P = 3e5                                    # Pa (= pression intermédiaire)
    ej.Inlet_secondary.h = PropsSI('H', 'P', 3e5, 'Q', 1, fluid)  # vapeur saturée
    ej.Inlet_secondary.F = 0.05                                   # kg/s (débit secondaire)

    # Paramètres
    ej.epsilon_s = 0.7
    ej.epsilon_m = 0.8
    ej.epsilon_d = 0.7
    ej.A_nozzle = 1e-3

    ej.calculate()
    print(ej.df)
    print("Taux d'entraînement :", ej.entrainment_ratio)
    print("Taux de compression :", ej.compression_ratio)

Sortie ``ej.df`` (index) :

.. list-table::
   :header-rows: 1

   * - Index (``ej.df``)
     - Description
     - Unité
   * - ``fluid``
     - Fluide primaire
     - -
   * - ``m_primary``
     - Débit primaire (calculé par la tuyère)
     - kg/s
   * - ``m_secondary``
     - Débit secondaire (= ``Inlet_secondary.F``)
     - kg/s
   * - ``m_total``
     - Débit total refoulé
     - kg/s
   * - ``Pp_bar`` / ``Ps_bar`` / ``Pout_bar``
     - Pressions primaire / secondaire / sortie
     - bar
   * - ``entrainment_ratio``
     - Taux d'entraînement ``m_secondary / m_primary``
     - -
   * - ``compression_ratio``
     - Taux de compression ``Pout / Ps``
     - -


Les trois étages, un par un
~~~~~~~~~~~~~~~~~~~~~~~~~~~

``Ejector`` enchaîne trois modèles qui s'utilisent aussi seuls :
``ThermodynamicCycles.Ejector.Nozzle`` (tuyère),
``ThermodynamicCycles.Ejector.Mixing_Chamber`` (chambre de mélange) et
``ThermodynamicCycles.Ejector.Diffuser`` (diffuseur). Les prendre séparément
sert à **lire ce que fait chaque étage** — quelle vitesse sort de la tuyère,
combien le mélange la freine, combien de pression le diffuseur en récupère — ou
à remplacer un étage par un modèle à soi.

Le chaînage se fait **à la main** : ces trois modèles ne se relient pas par
``Fluid_connect``, car la grandeur qui passe d'un étage à l'autre est une
**vitesse** (``v_1`` puis ``v_3``), qu'aucun ``FluidPort`` ne transporte.

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Ejector.Nozzle import Object as Nozzle
    from ThermodynamicCycles.Ejector.Mixing_Chamber import Object as Mixing_Chamber
    from ThermodynamicCycles.Ejector.Diffuser import Object as Diffuser

    fluide = "R134a"
    P_cond, P_evap = 10e5, 3e5          # Pa : primaire HP, secondaire BP

    # 1. Tuyère : liquide saturé à 10 bar, détendu jusqu'à 3 bar
    tuyere = Nozzle()
    tuyere.Inlet.fluid = fluide
    tuyere.Inlet.P = P_cond
    tuyere.Inlet.h = PropsSI("H", "P", P_cond, "Q", 0, fluide)
    tuyere.Outlet.P = P_evap            # pression de sortie : À FOURNIR
    tuyere.epsilon_s = 0.7
    tuyere.A = 1e-5                     # m², col de 3,6 mm de diamètre
    tuyere.calculate()

    # 2. Chambre : le jet primaire entraîne 0,02 kg/s de vapeur saturée à 3 bar
    chambre = Mixing_Chamber()
    chambre.Inlet_primary.fluid = fluide
    chambre.Inlet_primary.h = tuyere.Outlet.h
    chambre.Inlet_primary.F = tuyere.Outlet.F
    chambre.Inlet_secondary.fluid = fluide
    chambre.Inlet_secondary.P = P_evap
    chambre.Inlet_secondary.h = PropsSI("H", "P", P_evap, "Q", 1, fluide)
    chambre.Inlet_secondary.F = 0.02
    chambre.v_1 = tuyere.v_1            # la vitesse ne passe pas par le port
    chambre.epsilon_m = 0.8
    chambre.calculate()

    # 3. Diffuseur : l'énergie cinétique du mélange devient de la pression
    diffuseur = Diffuser()
    diffuseur.Inlet.fluid = fluide
    diffuseur.Inlet.P = chambre.Outlet.P
    diffuseur.Inlet.h = chambre.Outlet.h
    diffuseur.Inlet.F = chambre.Outlet.F
    diffuseur.v_3 = chambre.v_3
    diffuseur.epsilon_d = 0.7
    diffuseur.calculate()

    print(f"Tuyère    : v1 = {tuyere.v_1:.1f} m/s, débit primaire = {tuyere.m_flow:.4f} kg/s, titre = {tuyere.x:.3f}")
    print(f"Chambre   : v2 = {chambre.v_2:.1f} m/s, débit total = {chambre.m_total:.4f} kg/s")
    print(f"Diffuseur : P sortie = {diffuseur.P_out / 1e5:.3f} bar")
    print(f"Entraînement = {chambre.Inlet_secondary.F / tuyere.m_flow:.3f} ; "
          f"compression = {diffuseur.P_out / P_evap:.3f}")
    print(f"T sorties : tuyère {tuyere.Outlet.T - 273.15:.2f} °C, "
          f"chambre {chambre.Outlet.T - 273.15:.2f} °C, "
          f"diffuseur {diffuseur.Outlet.T - 273.15:.2f} °C")

Sortie réelle :

.. code-block:: text

   Tuyère    : v1 = 76.0 m/s, débit primaire = 0.0416 kg/s, titre = 0.261
   Chambre   : v2 = 41.1 m/s, débit total = 0.0616 kg/s
   Diffuseur : P sortie = 3.176 bar
   Entraînement = 0.480 ; compression = 1.059
   T sorties : tuyère 0.67 °C, chambre 0.67 °C, diffuseur 2.26 °C

Le liquide saturé à 10 bar se vaporise à 26 % dans la tuyère et en sort à
76 m/s. En entraînant 0,02 kg/s de vapeur, le jet ralentit à 41 m/s ; le
diffuseur en tire 0,18 bar, soit un taux de compression de **1,059**. La section
``A`` de 1e-5 m² fixe le débit primaire à 0,0416 kg/s : c'est une sortie du
modèle, pas une donnée.

Paramètres à personnaliser (éjecteur)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 24 46 18 12

   * - Entrée
     - Effet
     - Plage usuelle
     - Unité
   * - ``Nozzle.A``
     - Section de sortie de la tuyère : fixe **le débit primaire** (le modèle
       le calcule, il ne se donne pas)
     - 1e-6 à 1e-3
     - m²
   * - ``Nozzle.Outlet.P``
     - Pression de fin de détente = pression du secondaire (évaporateur)
     - selon le cycle
     - Pa
   * - ``epsilon_s``
     - Rendement isentropique de la tuyère
     - 0,7 à 0,95
     - —
   * - ``Mixing_Chamber.Inlet_secondary.F``
     - Débit aspiré : plus il est grand, plus le jet est freiné
     - selon l'évaporateur
     - kg/s
   * - ``epsilon_m``
     - Part de la quantité de mouvement primaire conservée au mélange
     - 0,7 à 0,95
     - —
   * - ``epsilon_d``
     - Rendement du diffuseur (énergie cinétique → pression)
     - 0,7 à 0,9
     - —

Variante : aspirer deux fois plus de vapeur
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    # variante : débit secondaire 0,02 -> 0,04 kg/s, tout le reste identique
    chambre.Inlet_secondary.F = 0.04
    chambre.calculate()
    diffuseur.Inlet.h = chambre.Outlet.h
    diffuseur.Inlet.F = chambre.Outlet.F
    diffuseur.v_3 = chambre.v_3
    diffuseur.calculate()
    print(f"Chambre   : v2 = {chambre.v_2:.1f} m/s, débit total = {chambre.m_total:.4f} kg/s")
    print(f"Diffuseur : P sortie = {diffuseur.P_out / 1e5:.3f} bar")
    print(f"Entraînement = {chambre.Inlet_secondary.F / tuyere.m_flow:.3f} ; "
          f"compression = {diffuseur.P_out / P_evap:.3f}")

Sortie réelle :

.. code-block:: text

   Chambre   : v2 = 31.0 m/s, débit total = 0.0816 kg/s
   Diffuseur : P sortie = 3.080 bar
   Entraînement = 0.961 ; compression = 1.027

**Doubler le débit aspiré double le taux d'entraînement (0,48 → 0,96) et
divise le gain de pression par plus de deux** (+5,9 % → +2,7 %) : la même
quantité de mouvement primaire se répartit sur un débit plus grand. C'est le
compromis de tout éjecteur, entre débit aspiré et remontée de pression.

.. figure:: ../images/002_ejecteur_entrainement.svg
   :alt: Taux de compression de l'éjecteur en fonction du taux d'entraînement
   :align: center
   :width: 520px

   Même chaîne tuyère → chambre → diffuseur, débit aspiré de 0,005 à 0,08 kg/s (débit primaire
   fixé par la tuyère à 0,0416 kg/s). Repères : 0,02 kg/s (exemple, 0,48 et 1,059) et 0,04 kg/s
   (variante, 0,96 et 1,027). Le gain de pression tombe de +15,8 % à +1,0 % quand
   l'entraînement passe de 0,12 à 1,92. C'est la forme de courbe à demander au constructeur ;
   ses valeurs ne se comparent pas à celles d'un éjecteur supersonique (voir les pièges).

Pièges (éjecteur)
~~~~~~~~~~~~~~~~~

- **La pression de sortie de la tuyère se fournit** : ``Nozzle`` lit
  ``Outlet.P`` et ne le calcule pas ; laissé à ``None``, le calcul lève une
  ``ValueError`` qui nomme l'entrée manquante (« Outlet.P (pression aval) »)
  — c'était un ``TypeError`` brut de CoolProp jusqu'au 28/09/2026. Une pression
  aval supérieure ou égale à l'amont est refusée de même. Dans ``Ejector``,
  c'est ``Inlet_secondary.P`` qui la fixe.
- **La vitesse ne voyage pas par le port** : il faut recopier
  ``chambre.v_1 = tuyere.v_1`` puis ``diffuseur.v_3 = chambre.v_3``. Depuis le
  28/09/2026, ``Mixing_Chamber.v_1`` et ``Diffuser.v_3`` n'ont plus de valeur par
  défaut (100 m/s étaient utilisés en silence) : un oubli lève ``ValueError``.
  ``Ejector`` fait la recopie lui-même.
- **Températures des sorties** : les trois étages (et ``Ejector``) calculent
  désormais ``Outlet.T`` (``calculate_properties``) ; elle restait ``None``
  jusqu'au 28/09/2026. Dans le dôme, c'est la température de saturation.
- **Pas d'onde de choc** : le modèle prend ``v_3 = v_2`` (sa docstring le dit),
  les pertes du mélange sont toutes portées par ``epsilon_m``. Les taux de
  compression obtenus sont donc ceux d'un éjecteur **subsonique** idéalisé,
  modestes (quelques pour cent ici) ; ils ne se comparent pas à un catalogue
  d'éjecteurs supersoniques.
- **Plus de repli silencieux dans le diffuseur** : jusqu'au 28/09/2026, un échec
  de la recherche de ``P_out`` par ``brentq`` était avalé et ``P_out`` estimée
  par une formule incompressible
  (:math:`P_a + \rho\,\varepsilon_d\,v_3^2/2`), sans avertissement. Un échec
  lève maintenant ``RuntimeError`` (« pression de sortie introuvable »), avec la
  cause d'origine.

.. _ejector_constant_area:

Option ``mixing_model = 'constant_area'`` : mélange à section constante
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Prenez ``mixing_model = "constant_area"`` pour un éjecteur de cycle frigorifique diphasique, ou pour rejouer un cas de
Thermoptim. C'est le modèle de Li et Groll (2005) tel que Gicquel le reformule (éq. 7.9.9 à 7.9.16) :

- les **deux** flux se détendent jusqu'à :math:`P_b` = ``suction_pressure_factor`` × :math:`P_e`, sous la pression
  d'aspiration :math:`P_e`, avec le même rendement ``epsilon_s`` ;
- la chambre résout masse, quantité de mouvement et énergie sur la section de mélange, somme des deux sections de
  passage ; l'énergie cinétique du flux entraîné est comptée ;
- la pression de mélange est un résultat (``P_mix``) ; le diffuseur est inchangé.

``suction_pressure_factor`` (défaut 0,98) n'est pas mesurable : c'est la valeur de la figure 7.9.8, pas une valeur
universelle. ``A_nozzle`` est ici la section de sortie de la tuyère motrice à :math:`P_b`. Résultats ajoutés :
``P_mix`` (Pa), ``A_secondary`` et ``A_mix`` (m²).

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Ejector import Ejector


    def ejecteur_fig_7_9_8(modele):
        # Gicquel (2011), fig. 7.9.8 p. 268 : R134a, moteur 1,3503 kg/s à 12 bar et 41,33 °C,
        # entraîné 0,8 kg/s à 1 bar et -21,37 °C ; tuyères 0,9, frottement 1,0, diffuseur 0,8
        ej = Ejector.Object()
        ej.mixing_model = modele
        ej.suction_pressure_factor = 0.98                       # lu par 'constant_area' seulement
        ej.epsilon_s, ej.epsilon_m, ej.epsilon_d = 0.9, 1.0, 0.8
        ej.Inlet_primary.fluid = ej.Inlet_secondary.fluid = "R134a"
        ej.Inlet_primary.P, ej.Inlet_secondary.P = 12e5, 1e5
        ej.Inlet_primary.h = PropsSI("H", "P", 12e5, "T", 41.33 + 273.15, "R134a")
        ej.Inlet_secondary.h = PropsSI("H", "P", 1e5, "T", -21.37 + 273.15, "R134a")
        # le débit moteur vient de la section de tuyère : la régler pour 1,3503 kg/s
        ej.Inlet_secondary.F, ej.A_nozzle = 0.0, 1.0
        ej.calculate()
        ej.A_nozzle = 1.3503 / ej.nozzle.m_flow
        ej.Inlet_secondary.F = 0.8
        ej.calculate()
        return ej


    for modele in ("constant_pressure", "constant_area"):
        ej = ejecteur_fig_7_9_8(modele)
        titre = PropsSI("Q", "P", ej.Outlet.P, "H", ej.Outlet.h, "R134a")
        print(f"{modele:17s} : sortie {ej.Outlet.P / 1e5:.4f} bar, mélange {ej.P_mix / 1e5:.4f} bar, "
              f"{ej.Outlet.T - 273.15:.2f} °C, titre {titre:.4f}")
    print(f"Sections : tuyère motrice {ej.A_nozzle * 1e6:.1f} mm2, flux entraîné {ej.A_secondary * 1e6:.1f} mm2, "
          f"mélange {ej.A_mix * 1e6:.1f} mm2")
    print(f"Taux d'entraînement {ej.entrainment_ratio:.4f}, taux de compression {ej.compression_ratio:.4f}")

Sortie réelle :

.. code-block:: text

   constant_pressure : sortie 1.3186 bar, mélange 1.0000 bar, -20.15 °C, titre 0.6226
   constant_area     : sortie 1.2456 bar, mélange 1.2028 bar, -21.46 °C, titre 0.6279
   Sections : tuyère motrice 691.0 mm2, flux entraîné 6003.8 mm2, mélange 6694.8 mm2
   Taux d'entraînement 0.5925, taux de compression 1.2456

Le livre publie 1,247 bar en sortie. Le modèle par défaut, avec les mêmes rendements, rend 1,319 bar (+5,7 %) : il
mélange à la pression d'aspiration et néglige la quantité de mouvement du flux entraîné.

.. list-table:: Validation : Gicquel (2011), fig. 7.9.8 p. 268, R134a
   :header-rows: 1
   :widths: 40 20 20 20

   * - Grandeur
     - Publié
     - Calculé
     - Écart
   * - Pression de sortie
     - 1,247 bar
     - 1,2456 bar
     - −0,11 %
   * - Pression de mélange
     - 1,203 bar
     - 1,2028 bar
     - −0,02 %
   * - Température de sortie
     - −21,443 °C
     - −21,46 °C
     - −0,02 K
   * - Titre de sortie
     - 0,628 kg/kg
     - 0,6279 kg/kg
     - −0,0001
   * - Section de la tuyère motrice
     - 696,435 mm²
     - 691,0 mm²
     - −0,8 %
   * - Section du flux entraîné
     - 5 965,349 mm²
     - 6 003,8 mm²
     - +0,6 %

Les pressions d'entrée ne sont pas écrites sur la figure : elles se déduisent des rapports affichés (1 bar et 12 bar).
Le fluide n'y est pas nommé : R134a, dont CoolProp rend les deux enthalpies affichées à 0,15 kJ/kg près. Les sections
s'écartent plus que les pressions : elles portent le volume massique diphasique en sortie de tuyère.

**Écart connu, non corrigé : frottement inférieur à 1.** La figure 19.6.10 du même livre (p. 620 ; R123, 1 kg/s à
4,89 bar et 0,3 kg/s à 0,408 bar, tuyères et diffuseur 0,85, frottement 0,9) affiche 0,659 bar en sortie. La classe
multiplie la quantité de mouvement entrante par ``epsilon_m`` et rend 0,718 bar (+9 %). La manière dont Thermoptim
applique son frottement n'est pas publiée : ``epsilon_m`` < 1 n'est pas validé avec cette option.

**Limites.** Le débit entraîné reste une donnée : la classe ne calcule pas le taux d'entraînement. Elle ne vérifie pas
que la racine retenue (la plus haute s'il y en a deux, p. 267) est subsonique ; les équations de choc 7.9.17 à 7.9.19
ne sont pas codées. Refus : ``mixing_model`` inconnu, ``suction_pressure_factor`` hors de ]0, 1[.

- **R. Gicquel**, *Energy Systems: A New Approach to Engineering Thermodynamics*, 1re éd., CRC Press, 2011, § 7.9.3,
  éq. 7.9.9 à 7.9.16, p. 265 à 268, fig. 7.9.8, p. 268 ; fig. 19.6.10, p. 620.
- **D. Li, E. A. Groll**, *International Journal of Refrigeration*, vol. 28, 2005, p. 766 à 773.
- Tests : ``test/Reference/test_ejector_constant_area_gicquel_2011.py``.

**Dans PyqtSimulator.** Nœud « Éjecteur » (350). Choix « Modèle de mélange » : « Pression constante (historique) »
(défaut) ou « Section constante (Gicquel 2011) » ; champ « P entrée mélange / P aspiration (section constante) » ;
résultat « Pression de mélange (bar) ». Nœud « Chambre de mélange » (340) : même choix « Modèle de mélange », et champ
« Vitesse du flux entraîné (m/s), section constante », affiché avec la section constante.

Le défaut reste le calcul historique : ``mixing_model = "constant_pressure"``, inchangé au bit près ; il ne lit pas
``suction_pressure_factor``.


Tour de refroidissement (CoolingTower)
--------------------------------------

Rôle
~~~~

Tour de refroidissement humide à contre-courant modélisée par la **méthode de
Merkel** (ASHRAE Handbook — HVAC Systems and Equipment 2008, ch. 39).
L'intégrale de demande est évaluée par **quadrature de Chebyshev à 4 points**
(pratique CTI/ASHRAE). La psychrométrie réutilise la bibliothèque maison
``AHU.air_humide`` (pression de vapeur saturante Hyland-Wexler) ; les propriétés
de l'eau viennent de CoolProp.

Hypothèses de Merkel : nombre de Lewis = 1, résistance de film négligée, perte
par évaporation négligée dans le bilan enthalpique
(:math:`G\,dh = c_{p,eau}\,L\,dt`).

Deux modes de calcul :

* **DEMANDE** (dimensionnement) : ``To_degC`` (eau froide cible) imposé →
  calcule le ``KaV/L`` requis ;
* **RATING** (hors-conception) : ``tower_C`` imposé (caractéristique disponible)
  → résout ``To_degC`` par bissection.

Pour l'eau consommée (évaporation, purge, appoint et coût), voir :doc:`eau_tour_refroidissement`.
Pour arrêter le groupe froid par temps froid grâce à la tour, voir :doc:`free_cooling_eau`.

.. figure:: ../images/scene_tour_de_refroidissement_ashrae_2008_ch_39_ex_1.svg
   :alt: Trois sources d'eau chaude alimentant chacune une tour de refroidissement
   :align: center
   :width: 356px

   Le modèle dans l'interface, en mode demande : trois tours indépendantes, eau chaude à 32, 35 et
   38 °C, eau froide à 30 °C. L'air se saisit dans le nœud de la tour. Scène livrée
   :doc:`../interface/scenes/tour_de_refroidissement_ashrae_2008_ch_39_ex_1`.

Connecteurs
~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Connecteur
     - Type
     - Description
   * - ``Inlet``
     - FluidPort
     - Eau chaude (port_a, ``fluid='water'``, ``F`` débit kg/s)
   * - ``Outlet``
     - FluidPort
     - Eau froide (``F = Inlet.F - évaporation``)
   * - ``Air_Inlet``
     - FluidPort
     - Air humide entrant (état + débit d'air sec optionnels)
   * - ``Air_Outlet``
     - FluidPort
     - Air humide sortant (saturé, ``RH=1``)

Équations réelles
~~~~~~~~~~~~~~~~~

**Caractéristique de demande (KaV/L)** — nombre d'unités de transfert requis :

.. math::

    \frac{KaV}{L} = \int_{t_{froid}}^{t_{chaud}}
        \frac{c_{p,eau}\,dt}{h'(t) - h_{air}(t)}

où :math:`h'(t)` est l'enthalpie de l'air **saturé** à la température d'eau
:math:`t`, et le bilan de Merkel donne :

.. math::

    h_{air}(t) = h_{air,entrée} + \frac{L}{G}\,c_{p,eau}\,(t - t_{froid})

L'intégrale est approchée par les 4 points de Chebyshev
:math:`f \in \{0.1, 0.4, 0.6, 0.9\}` du range :

.. math::

    \frac{KaV}{L} = \frac{c_{p,eau}\,R}{4}
        \sum_{f} \frac{1}{h'(t_f) - h_{air}(t_f)},
    \quad t_f = t_{froid} + f\,R

**Caractéristique disponible (mode RATING)** :

.. math::

    \left(\frac{KaV}{L}\right)_{dispo} = C \left(\frac{L}{G}\right)^{n},
    \quad n \approx -0.6

**Range et approche** — les deux indicateurs clés de performance :

.. math::

    \text{Range} = t_{chaud} - t_{froid}
    \qquad
    \text{Approche} = t_{froid} - t_{bulbe\ humide}

**Bilan côté air** (sortie supposée saturée) :

.. math::

    h_{air,sortie} = h_{air,entrée} + \frac{L}{G}\,c_{p,eau}\,\text{Range}

**Bilan côté eau** — chaleur rejetée et évaporation :

.. math::

    \dot Q = \dot m_{eau}\,c_{p,eau}\,\text{Range}

L'évaporation vaut :math:`G\,(w_{sortie} - w_{entrée})` si le débit d'air sec est
connu, sinon :math:`\dot Q / h_{fg}`. Le débit d'eau froide est
:math:`\dot m_{Outlet} = \dot m_{Inlet} - \dot m_{évaporation}`.

Paramètres
~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Description
     - Unité / défaut
   * - ``T_air_in_degC``
     - Air entrant, bulbe sec (repli si ``Air_Inlet`` non porté)
     - degC, 25.0
   * - ``RH_in``
     - Humidité relative (FRACTION 0..1)
     - -, 0.5
   * - ``wet_bulb_degC``
     - Bulbe humide imposé (prioritaire si fourni)
     - degC, None
   * - ``LG``
     - Ratio L/G (kg eau / kg air sec), si pas de débit d'air
     - -, 1.0
   * - ``air_flow_dry_kgs``
     - Débit d'air sec G (alternative à ``Air_Inlet.F``)
     - kg/s, None
   * - ``To_degC``
     - Mode DEMANDE : eau froide cible
     - degC, None
   * - ``tower_C``
     - Mode RATING : constante de caractéristique disponible
     - -, None
   * - ``tower_n``
     - Mode RATING : exposant L/G (ASHRAE −0.55..−0.65)
     - -, -0.6

Exemple
~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.CoolingTower.CoolingTower import Object as CoolingTower

    ct = CoolingTower()

    # Eau chaude entrante
    ct.Inlet.fluid = 'water'
    ct.Inlet.T = 35 + 273.15      # K
    ct.Inlet.P = 101325.0         # Pa
    ct.Inlet.F = 10.0             # kg/s

    # Air d'entrée
    ct.T_air_in_degC = 25.0
    ct.RH_in = 0.5                # 50 %
    ct.LG = 1.2                   # L/G

    # Mode DEMANDE : eau froide cible
    ct.To_degC = 29.0

    ct.calculate()
    print(ct.df)

Pour le **mode RATING** (caractéristique de tour imposée), remplacer
``ct.To_degC`` par :

.. code-block:: python

    ct.To_degC = None
    ct.tower_C = 1.5
    ct.tower_n = -0.6
    ct.calculate()   # résout To_degC par bissection

Sortie ``ct.df`` (index) :

.. list-table::
   :header-rows: 1

   * - Index (``ct.df``)
     - Description
     - Unité
   * - ``T_eau_chaude_degC`` / ``T_eau_froide_degC``
     - Températures d'eau entrée / sortie
     - degC
   * - ``T_bulbe_humide_degC``
     - Bulbe humide de l'air entrant
     - degC
   * - ``Range_K``
     - Range (t_chaud − t_froid)
     - K
   * - ``Approche_K``
     - Approche (t_froid − t_bulbe humide)
     - K
   * - ``KaV_L``
     - Nombre d'unités de transfert
     - -
   * - ``L_sur_G``
     - Ratio L/G effectif
     - -
   * - ``Q_rejete_kW``
     - Chaleur rejetée par l'eau
     - kW
   * - ``Evaporation_kg_h``
     - Débit d'évaporation
     - kg/h
   * - ``T_air_sortie_degC``
     - Air sortant (saturé)
     - degC
   * - ``w_air_sortie_g_kg``
     - Humidité absolue de l'air sortant
     - g/kg

.. _tour_refroidissement_scene:

La scène livrée : trois taux de charge, un même approche
--------------------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Tour de refroidissement (ASHRAE 2008 ch. 39 ex. 1)**. Sept nœuds, mais **trois
tours** alimentées à trois températures d'entrée d'eau différentes — de quoi lire
le comportement d'une tour à charge partielle en une seule exécution.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 22 20 22 36

   * - Tour
     - Eau d'entrée
     - Ce qui est imposé
     - Ce qui est calculé
   * - Tour 1
     - **32 °C**
     - air 1,013 bar
     - KaV/L, sortie, approche, débit évaporé
   * - Tour 2
     - **35 °C**
     - idem
     - idem
   * - Tour 3
     - **38 °C**
     - idem
     - idem

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026) :

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   Tour 1  eau 32 °C  ->  kavl = 0.300   tout = 30.00 °C
                          range = 2.00 K  approach = 6.00 K
                          q = 10.031 kW   evap = 0.0030
   Tour 2  eau 35 °C  ->  kavl = 0.719   tout = 30.00 °C
                          range = 5.00 K  approach = 6.00 K
                          q = 25.076 kW   evap = 0.0076
   Tour 3  eau 38 °C  ->  kavl = 1.082   tout = 30.00 °C
                          range = 8.00 K  approach = 6.00 K
                          q = 40.121 kW   evap = 0.0123

**Ce que ça apprend, et c'est un résultat contre-intuitif.** Les trois tours
sortent **à la même température, 30,00 °C**, et avec le **même approche, 6,00 K**
— l'approche étant l'écart entre l'eau refroidie et l'air humide, elle ne dépend
que de l'air et de la tour, pas de la charge.

Ce qui change, c'est le **range** (l'écart entrée − sortie) : **2 / 5 / 8 K**. Et
donc la chaleur évacuée : **10,0 / 25,1 / 40,1 kW**. Or le KaV/L, qui mesure la
**capacité d'échange** de la tour, bondit de **0,300 à 1,082** — soit **×3,6**
alors que la chaleur évacuée ne fait que **×4**. Autrement dit : une tour ne
« s'adapte » pas linéairement à la charge, c'est son **KaV/L** qui doit suivre,
c'est-à-dire le débit d'air ou la surface d'échange.

**La conséquence pratique** : une tour qui doit évacuer 40 kW au lieu de 10 ne se
contente pas de « travailler plus » — il faut lui donner plus d'air (ventilateur
plus rapide) ou plus de surface (plus de packs). La scène le montre par le chiffre
qu'on ne regarde jamais : ``kavl``.

**L'évaporation** suit la charge : **0,30 / 0,76 / 1,23 %** du débit d'eau. C'est
l'eau qu'il faut **appoint** en permanence, et c'est ce qui distingue une tour
ouverte d'un aéroréfrigérant sec.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La scène **montre** trois charges sur la même tour, sans valeur publiée à
   confronter. La validation (Jaber & Webb 1989) est dans la section suivante.

.. _validation_tour_jaber_webb:

Rating et sizing : deux sens de lecture pour la même tour
----------------------------------------------------------

L'article donne **deux exercices de sens inverse**, et c'est ce qui en fait une
bonne validation : l'un part de l'appareil pour trouver la température, l'autre
part des températures pour trouver l'appareil.

**Le cas de rating** — on connaît l'appareil, on cherche l'eau froide. Eau à
**35 °C**, bulbe humide **20 °C**, rapport de débits **1**, caractéristique
K_m·A/m_w = **1,87**.

**Le cas de sizing** — on connaît les températures, on cherche l'appareil. Eau
**35 → 30 °C**, bulbe humide **25 °C**, rapport de débits **1**.

**Source** (relue) : H. Jaber, R. L. Webb, « Design of Cooling Towers by the
Effectiveness-NTU Method », *J. Heat Transfer* 111, 1989, **p. 841-842**
(« Sizing and Rating Calculations »).

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.CoolingTower import CoolingTower as CT

    # Jaber & Webb (1989), J. Heat Transfer 111, p. 841-842, tour à contre-courant, mw/ma = 1.
    def tour(T_eau, **reglages):
        t = CT.Object()
        t.Inlet.fluid, t.Inlet.P, t.Inlet.F = "water", 101325.0, 10.0
        t.Inlet.h = PropsSI("H", "T", T_eau + 273.15, "P", 101325.0, "water")
        t.Inlet.calculate_properties()
        for nom, valeur in reglages.items():
            setattr(t, nom, valeur)
        t.calculate()
        return t

    # Rating : KmA/mw = 1,87, eau 35 °C, bulbe humide 20 °C -> eau froide publiée 25 °C.
    r = tour(35.0, wet_bulb_degC=20.0, LG=1.0, tower_C=1.87)
    print(f"Rating : eau froide {35.0 - r.range_K:.3f} °C (publié 25)")

    # Sizing : eau 35 -> 30 °C, bulbe humide 25 °C -> KmA/mw publié 0,76 (LMED), 0,74 (e-NTU).
    s = tour(35.0, wet_bulb_degC=25.0, LG=1.0, To_degC=30.0)
    print(f"Sizing : KaV/L {s.KaV_L:.4f} (publié 0,76 et 0,74, un seul incrément)")

    for T, publie in [(35, 129.54), (30, 99.96), (25, 76.6), (20, 57.544)]:
        print(f"i_sat({T} °C) = {CT.saturated_air_enthalpy(T):.3f} kJ/kg (publié {publie})")

Sortie réelle :

.. code-block:: text

    Rating : eau froide 25.053 °C (publié 25)
    Sizing : KaV/L 0.7777 (publié 0,76 et 0,74, un seul incrément)
    i_sat(35 °C) = 129.073 kJ/kg (publié 129.54)
    i_sat(30 °C) = 99.735 kJ/kg (publié 99.96)
    i_sat(25 °C) = 76.309 kJ/kg (publié 76.6)
    i_sat(20 °C) = 57.421 kJ/kg (publié 57.544)

.. list-table:: Les deux cas de Jaber & Webb, contre le calcul
   :header-rows: 1
   :widths: 22 30 26 22

   * - Cas
     - Résultat publié
     - Résultat de la classe
     - Écart
   * - **Rating**
     - eau froide **25,0 °C**
     - **25,053 °C**
     - **+0,053 K**
   * - **Sizing**
     - K_m·A/m_w = **0,76** (LMED corrigé)
     - **0,7777**
     - **+2,32 %**
   * - Sizing, seconde valeur de l'article
     - 0,74 (ε-NTU à un incrément)
     - 0,7777
     - +5,09 %

**Pourquoi 2,3 % en sizing.** L'article calcule en **un seul incrément** et
donne deux valeurs pour le même cas (0,76 par la LMED corrigée, 0,74 par
l'ε-NTU). La classe intègre l'équation de Merkel par la quadrature de Tchebychev
à 4 points : elle est au-dessus des deux valeurs à un incrément.

**Le rating, lui, est juste à 0,05 K** — soit **0,21 %** de la température d'eau
froide, et **1,05 %** de l'approche (5,05 K). C'est le cas le plus direct : une
seule équation, aucune itération sur la caractéristique.

**Les quatre enthalpies d'air saturé**, lues dans les exemples de l'article :

.. list-table:: Enthalpie de l'air saturé, article contre classe
   :header-rows: 1
   :widths: 20 26 26 14 14

   * - Température
     - Article (kJ/kg)
     - Classe (kJ/kg)
     - Écart
     - Écart %
   * - 35 °C
     - 129,540
     - **129,073**
     - **−0,467**
     - **−0,36 %**
   * - 30 °C
     - 99,960
     - **99,735**
     - −0,225
     - −0,23 %
   * - 25 °C
     - 76,600
     - **76,309**
     - −0,291
     - −0,38 %
   * - 20 °C
     - 57,544
     - **57,421**
     - −0,123
     - −0,21 %

**Les quatre écarts ont le même signe, toujours négatif.** Ce n'est pas du bruit :
la classe utilise la psychrométrie d'ASHRAE (Hyland-Wexler), alors que l'article
ne précise **pas** la source de la sienne. Un écart systématique de 0,2 à 0,4 %
sur une grandeur psychrométrique est l'ordre de grandeur des différences entre
formulations (Hyland-Wexler contre Goff-Gratch, par exemple). Il est **documenté
comme tel** dans le test : ce n'est pas une erreur de la classe, c'est un choix de
tables.

.. admonition:: Validation : Jaber & Webb 1989, p. 841-842, relu
   :class: validation

   **Source** : Jaber & Webb, *J. Heat Transfer* 111, 1989. **Montage** :
   ``CoolingTower`` en rating (KmA/mw = 1,87) et en sizing (35 → 30 °C),
   mw/ma = 1.

   .. list-table::
      :header-rows: 1

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Rating
        - 25 °C
        - 25.053
        - +0,05 K
      * - Sizing
        - 0,76
        - 0.7777
        - +2,3 %

   **Conclusion.** Validé dans les deux sens (détail :
   :ref:`validation_tour_jaber_webb`). Enthalpies d'air saturé 0,2 à 0,4 % sous
   l'article (psychrométrie ASHRAE ; l'article ne cite pas la sienne).
