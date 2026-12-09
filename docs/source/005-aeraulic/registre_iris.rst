.. _iris_damper_air:

Registre iris — IrisDamper
==========================

.. figure:: ../images/schema_irisdamper_air.svg
   :alt: Schéma du registre iris : Source, IrisDamper, Sink, Kt et loi de perte de charge
   :align: center
   :width: 100%

   Forme, ports et raccordement ; paramètres sous leur nom de code, avec leur valeur par défaut.

À quoi ça sert
--------------

Chiffrer la perte de charge d'un **registre iris** de réglage, à partir du
coefficient ``Kt`` que donne l'abaque du fabricant pour la position de réglage :

.. math::

   Q_v\,[\mathrm{l/s}] = K_t \sqrt{\Delta P\,[\mathrm{Pa}]}
   \quad\Longrightarrow\quad
   \Delta P = \left(\frac{Q_v\,[\mathrm{l/s}]}{K_t}\right)^2

Le modèle ne calcule pas ``Kt`` : c'est une donnée d'entrée, liée à l'ouverture.
Sans abaque, ``use_kt_law = False`` bascule sur une loi classique
:math:`\Delta P = \xi \cdot \rho u^2 / 2` avec ``xi_manual`` (défaut 2,0). La loi
``Kt`` est notée dans le code comme « issue du cours » : aucune source publiée n'y
est citée.

Exemple minimal
---------------

100 l/s (360 m³/h) d'air à 20 °C traversent un registre iris Ø 200 mm réglé à
``Kt`` = 9,1. Le composant amont est une ``Source`` d'air (ports fluide
``FluidPort``, voir :doc:`../ports_connexions`).

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import IrisDamper
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Sink import Sink
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "air"
    SOURCE.Ti_degC = 20           # °C
    SOURCE.Pi_bar = 1.01325       # bar
    SOURCE.F_m3h = 360            # débit à régler [m³/h] = 100 l/s
    SOURCE.calculate()

    IRIS = IrisDamper()           # le paquet Aeraulic exporte la classe elle-même
    IRIS.d_hyd = 0.200            # diamètre du registre [m]
    IRIS.Kt = 9.1                 # coefficient du fabricant [l/s par √Pa], selon l'ouverture

    Fluid_connect(IRIS.Inlet, SOURCE.Outlet)
    IRIS.calculate()
    SINK = Sink.Object()
    Fluid_connect(SINK.Inlet, IRIS.Outlet)
    SINK.calculate()

    print(IRIS.df)

Sortie réelle :

.. code-block:: text

                                 IrisDamper
   Timestamp     2026-09-28 12:56:05.545883
   section (m2)                    0.031416
   rho (kg/m3)                     1.204575
   Qv (m3/s)                            0.1
   u (m/s)                         3.183099
   delta_P (Pa)                  120.758363
   P_in_Pa                         101325.0
   P_out_Pa                   101204.241637

La perte de charge ne dépend ici que du débit et de ``Kt`` :
(100 / 9,1)² = 120,76 Pa. Le diamètre ``d_hyd`` ne sert qu'à afficher la vitesse.

Ce qu'on personnalise
---------------------

.. list-table::
   :header-rows: 1

   * - Paramètre
     - Effet
     - Valeur / plage
   * - ``Kt``
     - Coefficient du registre à sa position de réglage : plus il est grand, plus le
       registre est ouvert et moins il freine
     - l/s par √Pa, lu sur l'abaque du fabricant ; défaut ``9.1`` ; strictement > 0
   * - ``use_kt_law``
     - Choix de la loi
     - ``True`` (défaut) : loi ``Kt`` ; ``False`` : loi ``xi_manual``
   * - ``xi_manual``
     - Coefficient de perte singulière, loi classique seulement
     - défaut ``2.0``
   * - ``d_hyd`` (ou ``a``, ``b``)
     - Section : vitesse affichée, et vitesse de la loi ``xi_manual``
     - m

Variante : le même débit, registre plus ouvert (``Kt`` = 14).

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import IrisDamper
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Sink import Sink
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "air"
    SOURCE.Ti_degC = 20           # °C
    SOURCE.Pi_bar = 1.01325       # bar
    SOURCE.F_m3h = 360            # débit à régler [m³/h] = 100 l/s
    SOURCE.calculate()

    IRIS = IrisDamper()           # le paquet Aeraulic exporte la classe elle-même
    IRIS.d_hyd = 0.200            # diamètre du registre [m]
    # variante : registre plus ouvert (Kt plus grand) pour le même débit
    IRIS.Kt = 14.0                # l/s par √Pa

    Fluid_connect(IRIS.Inlet, SOURCE.Outlet)
    IRIS.calculate()
    SINK = Sink.Object()
    Fluid_connect(SINK.Inlet, IRIS.Outlet)
    SINK.calculate()

    print(IRIS.df)

Sortie réelle :

.. code-block:: text

                                 IrisDamper
   Timestamp     2026-09-28 12:56:13.745644
   section (m2)                    0.031416
   rho (kg/m3)                     1.204575
   Qv (m3/s)                            0.1
   u (m/s)                         3.183099
   delta_P (Pa)                   51.020408
   P_in_Pa                         101325.0
   P_out_Pa                   101273.979592

Ouvrir le registre de ``Kt`` = 9,1 à 14 divise la perte de charge par
(14 / 9,1)² ≈ 2,4 : 51,0 Pa au lieu de 120,8 Pa pour le même débit.

Éprouver le modèle
------------------

Un ``Kt`` nul ou négatif n'a pas de sens physique : le modèle le refuse.

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import IrisDamper
    from ThermodynamicCycles.Source import Source
    from ThermodynamicCycles.Connect import Fluid_connect

    SOURCE = Source.Object()
    SOURCE.fluid = "air"; SOURCE.Ti_degC = 20; SOURCE.Pi_bar = 1.01325; SOURCE.F_m3h = 360
    SOURCE.calculate()

    IRIS = IrisDamper()
    IRIS.d_hyd = 0.200
    IRIS.Kt = 0                   # coefficient non renseigné
    Fluid_connect(IRIS.Inlet, SOURCE.Outlet)
    try:
        IRIS.calculate()
    except ValueError as e:
        print("refusé :", e)

Sortie réelle :

.. code-block:: text

   refusé : Kt doit etre > 0 en mode use_kt_law

Pour aller plus loin
--------------------

- :doc:`coude_aeraulique`, :doc:`te_aeraulique`, :doc:`perte_pression_lineaire` —
  même raccordement.

.. admonition:: Validation : Pithoud, cours BTS FED 2 (2019/20), p. 18, abaque IRIS 080, relu
   :class: validation

   **Montage** : registre IRIS 080 de STIK Industrie en position 1, Kt = 9,1,
   deux points lus sur l'abaque Δp_t(q_v).

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié (lu)
        - Modèle
        - Écart
      * - Δp_t à 70 l/s (Pa)
        - 60
        - 59.17
        - −1,4 %
      * - Δp_t à 50 l/s (Pa)
        - 30
        - 30.19
        - +0,6 %

   **Conclusion.** Loi Kt validée à la précision de lecture de l'abaque ; le
   ``Kt`` vaut pour ce registre et cette position seulement (détail
   ci-dessous). Test : ``test/ThermodynamicCycles/Aeraulic/test_irisdamper_pithoud_2019.py``.

Le cas publié, et pourquoi 9,1 est sourcé
------------------------------------------

La fiche constructeur citée plus haut est en réalité **un cours de BTS avec son
abaque**, et c'est elle qui donne au ``Kt`` par défaut son statut de donnée
sourcée.

**Source** : Pithoud, *Mécanique des fluides — Ch. 2 Distribution de l'air*, cours
BTS FED 2 (2019/20), **p. 18**, abaque du **registre IRIS 080 de STIK Industrie**
en position 1.

**Le principe.** Un registre à iris suit une loi en racine, pas en carré comme une
vanne :

.. math::

   q_v \;[\text{l/s}] = K_t \sqrt{\Delta p_t \;[\text{Pa}]}
   \qquad\Longleftrightarrow\qquad
   \Delta p_t = \left(\frac{q_v}{K_t}\right)^2

**Deux points lus sur l'abaque**, et le ``Kt`` qu'ils impliquent :

.. list-table:: Abaque IRIS 080, position 1
   :header-rows: 1
   :widths: 20 20 26 18 16

   * - q_v (l/s)
     - Δp_t lu (Pa)
     - K_t = q_v / √Δp
     - Publié
     - Écart au K_t
   * - **70**
     - 60
     - 70 / √60 = **9,037**
     - ≈ 9,1
     - −0,7 %
   * - **50**
     - 30
     - 50 / √30 = **9,129**
     - ≈ 9,1
     - +0,3 %

Les deux lectures encadrent **9,1**, qui est donc bien la valeur de l'abaque — et
la valeur par défaut de ``Kt``.

**Et le modèle, avec ``Kt = 9,1``, redonne-t-il les points ?**

.. code-block:: python

    from ThermodynamicCycles.Aeraulic import IrisDamper

    # Pithoud, cours BTS FED 2 (2019/20), p. 18 : registre IRIS 080 de STIK Industrie,
    # position 1, abaque Δp_t(q_v) ; Kt = 70/√60 ≈ 50/√30 ≈ 9,1.
    for qv_l_s, dp_publie in [(70.0, 60.0), (50.0, 30.0)]:
        iris = IrisDamper()
        iris.d_hyd = 0.080                  # IRIS 080
        iris.Kt = 9.1                       # position 1
        iris.rho_override = 1.2
        iris.Inlet.F = qv_l_s / 1000 * 1.2  # kg/s
        iris.calculate()
        ecart = 100 * (iris.delta_P / dp_publie - 1)
        print(f"qv {qv_l_s:.0f} l/s : dP {iris.delta_P:.2f} Pa   (lu {dp_publie:.0f})   écart {ecart:+.2f} %")

Sortie réelle :

.. code-block:: text

   qv 70 l/s : dP 59.17 Pa   (lu 60)   écart -1.38 %
   qv 50 l/s : dP 30.19 Pa   (lu 30)   écart +0.63 %

**Les écarts changent de signe** d'un point à l'autre. Ce n'est pas une erreur de
modèle — 9,1 arrondit 9,037 et 9,129, et les deux erreurs ne peuvent pas être
absorbées par une seule valeur de ``Kt``. Ce sont les **incertitudes de lecture
d'un abaque**, et c'est précisément ce qui rend le cas honnête : un modèle qui
retrouverait les deux points exactement aurait probablement recopié la courbe
plutôt que d'en extraire une constante.

**Ce que ça change pour l'utilisateur.** ``Kt`` est un **paramètre constructeur** :
il vaut 9,1 pour un IRIS 080 en position 1, et **pas** pour un autre diamètre ni
une autre position. Changer ``Kt`` sans changer de référence, c'est habiller une
fiche produit d'un chiffre inventé.

.. note::

   **Ce qui n'est pas couvert.** La même page donne une table de ``Km`` — le
   coefficient de **mesure** (``q_v = Km √Δp_m``, pression différentielle au
   diaphragme). Ce n'est **pas** une perte de charge et le modèle ne l'utilise
   pas. Le mode ``xi`` (loi en carré) n'a pas de cas publié pour un iris :
   Danbon & Solliec 2000 et Huang & Kim 1996 portent sur des vannes papillon,
   Gan & Riffat 2000 sur des jonctions, Laws & Livesey 1978 sur des grilles.


