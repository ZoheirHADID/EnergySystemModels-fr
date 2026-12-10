.. _valve_3_voies:

Vanne 3 voies
=============

.. figure:: ../images/schema_valve_3_voies.svg
   :alt: Les trois montages de la vanne 3 voies (mélange, injection, répartition)
   :align: center
   :width: 100%

   Les trois montages, leurs ports et la loi de perte de charge par voie. Le
   mode change la topologie (2 entrées → 1 sortie, ou 1 entrée → 2 sorties) et
   donc les noms des ports ; les valeurs de Kvs se déduisent du DN.

La **vanne 3 voies** (``ThermodynamicCycles.Valve3Way``) modélise une vanne de
réglage hydraulique dans ses trois montages classiques. Un **seul modèle** couvre
les trois montages ; c'est le paramètre ``mounting`` (et le ``mode`` mixing /
diverting) qui fixe la topologie et le critère de dimensionnement.

Les trois montages
------------------

.. list-table::
   :header-rows: 1
   :widths: 22 26 52

   * - Montage
     - Topologie
     - Rôle
   * - **Mélange**
     - 2 entrées → 1 sortie
     - mélange une branche réseau (chaude) et un retour (froid) ; débit
       secondaire ~constant, débit primaire variable.
   * - **Injection**
     - 2 entrées → 1 sortie
     - injection d'un primaire dans une boucle secondaire (pompe dédiée) ;
       même topologie que le mélange, critère d'autorité propre.
   * - **Répartition / décharge**
     - 1 entrée → 2 sorties
     - répartit le débit entre le circuit récepteur (voie directe) et un
       bypass / décharge ; débit primaire constant.

Loi de perte de charge par voie
-------------------------------

La perte de charge suit la **loi Kv turbulente** appliquée à chaque voie :

.. math::

   Q_v = K_v \cdot \sqrt{\dfrac{\Delta P_v}{d}}
   \qquad\Longleftrightarrow\qquad
   \Delta P_v = \left(\dfrac{Q_v}{K_v}\right)^2 \cdot d

avec :math:`Q_v` en m³/h, :math:`\Delta P_v` en bar et :math:`d` la densité
relative à l'eau (:math:`\rho/1000`).

- **Voie directe (partie droite)** : :math:`K_{vs}` **déduit du DN** (voir plus bas).
- **Voie perpendiculaire (bypass)** : :math:`K_{vs,\text{bypass}}` distinct
  (par défaut égal à la voie directe).

Le :math:`K_v` varie avec l'ouverture :math:`x \in [0,1]` selon la
**caractéristique intrinsèque** :math:`K_v(x) = K_{vs}\cdot\varphi(x)` :

.. list-table::
   :header-rows: 1
   :widths: 40 40

   * - Caractéristique
     - Loi exacte
   * - linéaire
     - :math:`K_v = K_{vs}\,x`
   * - égal pourcentage (logarithmique)
     - :math:`K_v = K_{vs}\,R^{(x-1)}`
   * - parabolique (quadratique)
     - :math:`K_v = K_{vs}\,x^2`
   * - quick-opening
     - :math:`K_v = K_{vs}\,\sqrt{x}`

Pour une **courbe fabricant tabulée**, on charge les points via
``set_characteristic_table`` / ``load_characteristic_curve`` ; l'interpolation
peut être **semi-log** (``interp_mode='log'``), exacte pour les courbes
équipourcentage où :math:`\log(K_v)` est linéaire en :math:`x`.

Le Kv est déduit du DN (jamais saisi)
-------------------------------------

L'utilisateur ne saisit **pas** de :math:`K_v` : il choisit un **DN**, et le
:math:`K_{vs}` de la voie directe en est déduit (``resolve_kvs``). Table
générique par défaut :

.. list-table::
   :header-rows: 1

   * - DN
     - 08
     - 10
     - 15
     - 20
     - 25
     - 32
     - 40
     - 50
     - 65
     - 80
     - 100
   * - Kvs (m³/h)
     - 0,6
     - 1,5
     - 3
     - 5
     - 8
     - 12
     - 20
     - 30
     - 50
     - 80
     - 130

Un couple **DN + type de produit** pourra plus tard pointer vers une base de
données de vannes du commerce (hook ``PRODUCT_DB``).

Autorité et dimensionnement
---------------------------

La vanne est **correctement dimensionnée** quand sa perte de charge grande
ouverte est du même ordre que la perte de charge de la branche à débit variable,
soit une **autorité** :math:`a = \Delta P_{V100} / (\Delta P_{V100} + \Delta P_{\text{branche}}) \approx 0{,}5`
(plage acceptée par défaut : 0,3 à 0,7 ; ASHRAE conseille 0,25 à 0,5, :ref:`voir plus bas <vanne3v_debit_reel>`).
Le critère dépend du montage :

- **répartition / décharge** : :math:`\Delta P_{\text{vanne}} = \Delta P_{ls} + \Delta P_a`
- **mélange** : :math:`\Delta P_{\text{vanne}} \approx \Delta P_{lp} = \Delta P_e`
- **injection** : :math:`\Delta P_{\text{vanne}} \approx \Delta P_{\text{injection}}`

``check_sizing()`` renvoie l'autorité, un verdict
(*correcte* / *sous-dimensionnée* / *surdimensionnée*) et un **DN recommandé**.

Utilisation
-----------

.. important::

   **La vanne est un actionneur pur** : son ouverture ``alpha`` (0 à 1) est une
   **commande**, saisie à la main ou fournie par un régulateur externe (signal
   PID). La régulation interne sur une température de consigne
   (``control_mode = "temperature"``, ``T_target``) a été **retirée** de la
   bibliothèque ; ces attributs existent encore mais sont ignorés (voir les
   pièges). Le débit total d'un montage mélange est celui de la pompe
   secondaire, ``F_secondary``.

.. code-block:: python

    from CoolProp.CoolProp import PropsSI
    from ThermodynamicCycles.Valve3Way import Valve3Way

    def h(T_degC):
        return PropsSI("H", "T", T_degC + 273.15, "P", 3e5, "water")

    def melangeuse(alpha, caracteristique="equal_percentage", DN="DN50"):
        V = Valve3Way.Object(mode="mixing")    # montage mélange (2 -> 1)
        V.mounting = "melange"
        V.DN = DN                              # Kvs de la voie directe déduit du DN
        V.valve_characteristic = caracteristique
        V.rangeability = 50
        V.F_secondary = 2.0                    # kg/s imposés par la pompe secondaire
        V.alpha = alpha                        # COMMANDE d'ouverture (0 à 1)
        V.Inlet1.fluid, V.Inlet1.h = "water", h(80)   # voie directe : départ chaud
        V.Inlet2.fluid, V.Inlet2.h = "water", h(45)   # voie bypass : retour
        V.calculate()
        T_mel = PropsSI("T", "H", V.Outlet.h, "P", 3e5, "water") - 273.15
        return V, T_mel

    V, T = melangeuse(0.5)
    print(f"ouverture {V.opening:.1f} %, Kvs {V.Kvs:.0f}, chaud {V.Inlet1.F:.3f} kg/s, "
          f"retour {V.Inlet2.F:.3f} kg/s, départ {T:.1f} °C, dP {V.dp_valve_bar:.4f} bar")

Sortie réelle :

.. code-block:: text

   ouverture 50.0 %, Kvs 30, chaud 1.000 kg/s, retour 1.000 kg/s, départ 62.5 °C, dP 0.7200 bar

À mi-course, les deux voies d'une vanne égal pourcentage ont le même Kv : le
débit secondaire de 2 kg/s se partage moitié-moitié et le départ sort à
62,5 °C, moyenne de 80 et 45 °C.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 30 46

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``alpha``
     - ouverture commandée, 0 (voie directe fermée) à 1 (grande ouverte)
     - Répartit le débit entre voie directe et bypass, donc la température
       de départ en mélange.
   * - ``F_secondary``
     - débit de la pompe secondaire (kg/s), en mélange
     - Débit total de sortie ; sans lui, le modèle reprend ``Outlet.F`` puis
       ``Inlet1.F``.
   * - ``DN``
     - diamètre nominal ; le Kvs de la voie directe en est déduit (table
       ci-dessus)
     - Perte de charge et autorité.
   * - ``valve_characteristic``, ``rangeability``
     - ``"equal_percentage"``, ``"linear"``, ``"parabolic"``…, et R (50 par
       défaut)
     - Forme de la réponse à la commande (variante).
   * - ``design_flow_kg_s``, ``dp_control_branch_bar``
     - débit de dimensionnement et perte de la branche à débit variable
     - Nécessaires à ``check_sizing()`` ; sans ``design_flow_kg_s``, le calcul
       prend ``F_max`` (10 kg/s par défaut).
   * - ``authority_target``, ``authority_min``, ``authority_max``
     - autorité visée (0,5) et plage acceptée (0,3 à 0,7)
     - DN conseillé, et acceptation ou refus par ``check_sizing()``.
   * - ``Kvs_bypass``
     - Kvs de la voie d'équerre (m³/h), lu au catalogue ; vide, il vaut
       ``bypass_kvs_ratio`` × Kvs de la voie directe
     - Perte du bipasse seulement. En répartition, DN40 et 2 kg/s tout en
       bipasse : 0,13 bar par défaut, 0,36 bar avec 12 m³/h.
   * - ``F_min``, ``F_max``
     - plage de débit prévue (0,1 à 10 kg/s)
     - Hors plage, ``design_flow_violation`` passe à ``True`` et
       ``last_warning`` le dit. Le calcul continue.

Variante exécutée : commande d'ouverture et caractéristique
-----------------------------------------------------------

.. code-block:: python

    # variante : commande d'ouverture et caractéristique (à la suite)
    print("alpha   départ égal % (°C)   dP (bar)   départ linéaire (°C)   dP (bar)")
    for a in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
        ve, te = melangeuse(a, "equal_percentage")
        vl, tl = melangeuse(a, "linear")
        print(f" {a:3.1f}        {te:6.1f}          {ve.dp_valve_bar:7.3f}        "
              f"{tl:6.1f}            {vl.dp_valve_bar:7.3f}")

Sortie réelle :

.. code-block:: text

   alpha   départ égal % (°C)   dP (bar)   départ linéaire (°C)   dP (bar)
    0.0          45.7            0.055          45.0              0.058
    0.2          48.1            0.229          52.0              0.058
    0.4          56.0            0.620          59.0              0.058
    0.6          69.0            0.620          66.0              0.058
    0.8          77.0            0.229          73.0              0.058
    1.0          79.3            0.055          80.0              0.058

Lecture : la vanne linéaire déplace la température de départ de 7 K par
pas de 0,2 et garde une perte constante (Kv1 + Kv2 = Kvs). La vanne égal
pourcentage est peu sensible aux extrémités et très sensible à mi-course
(+13 K entre 0,4 et 0,6), et sa perte varie d'un facteur 11 sur la course.
Fermée (``alpha = 0``), elle laisse encore passer 1/R du Kvs : le départ ne
descend qu'à 45,7 °C.

Dimensionnement : l'autorité (check_sizing)
-------------------------------------------

.. code-block:: python

    # à la suite : vérification de l'autorité (check_sizing)
    for DN in ["DN15", "DN25", "DN50"]:
        V, _ = melangeuse(0.5, DN=DN)
        V.design_flow_kg_s = 2.0                 # débit de dimensionnement (sinon F_max)
        V.dp_control_branch_bar = 0.20           # perte de la branche à débit variable (bar)
        s = V.check_sizing()
        print(f"{DN}: dP grande ouverte {s['dp_valve_open_bar']:.3f} bar, a = {s['authority']:.2f}, "
              f"verdict « {s['verdict']} », DN conseillé {s['recommended_DN']}")
        print(f"      message : {s['message'][:58]}")

Sortie réelle :

.. code-block:: text

   DN15: dP grande ouverte 5.760 bar, a = 0.97, verdict « surdimensionnee », DN conseillé DN40
         message : Autorite a=0.97 > 0.70 : vanne trop petite (DN/Kvs trop fa
   DN25: dP grande ouverte 0.810 bar, a = 0.80, verdict « surdimensionnee », DN conseillé DN40
         message : Autorite a=0.80 > 0.70 : vanne trop petite (DN/Kvs trop fa
   DN50: dP grande ouverte 0.058 bar, a = 0.22, verdict « sous-dimensionnee », DN conseillé DN40
         message : Autorite a=0.22 < 0.30 : vanne trop grande (DN/Kvs trop el

.. warning::

   **Le champ ``verdict`` est inversé par rapport au message.** Une autorité
   trop forte (vanne qui étrangle, DN15 et DN25) est étiquetée
   « surdimensionnee » alors que le message, juste, dit « vanne trop
   petite » ; et inversement pour le DN50. **Fiez-vous au message, à
   l'autorité et au DN conseillé** (DN40 ici : le DN dont le Kvs est le plus
   proche du Kvs visé), pas au mot du verdict. Défaut consigné dans ``BUGS_LIB.md``.

.. _vanne3v_debit_reel:

Débit réel selon l'autorité
---------------------------

La caractéristique du catalogue est mesurée à pression constante. Sur un réseau, la pression aux bornes de la vanne monte
quand elle se ferme : le débit baisse moins que prévu. ``installed_characteristic(x)`` donne ce débit réel, en fraction du
débit grande ouverte :

.. math::

   \frac{Q}{Q_{max}} = \frac{\varphi(x)}{\sqrt{a + (1-a)\,\varphi(x)^2}}

.. code-block:: python

    from ThermodynamicCycles.Valve3Way import Valve3Way

    def vanne(DN, loi):
        V = Valve3Way.Object(mode="mixing")
        V.DN, V.valve_characteristic = DN, loi
        V.design_flow_kg_s = 2.0                  # kg/s
        V.dp_control_branch_bar = 0.20            # perte de la branche à débit variable
        V.authority_min, V.authority_max = 0.25, 0.5     # plage conseillée par ASHRAE
        V.authority_target = 0.35
        return V

    print("DN     autorité  accepté   débit réel (%) à 25 / 50 / 75 % d'ouverture")
    for DN in ("DN32", "DN40", "DN50", "DN65"):
        for loi in ("linear", "equal_percentage"):
            V = vanne(DN, loi)
            s = V.check_sizing()
            q = [100 * V.installed_characteristic(x) for x in (0.25, 0.5, 0.75)]
            print(f"{DN}   {s['authority']:.2f}      {'oui' if s['ok'] else 'non'}       "
                  f"{q[0]:3.0f} / {q[1]:3.0f} / {q[2]:3.0f}   {loi}")
    print("DN conseillé :", s["recommended_DN"], f"(Kvs visé {s['recommended_Kvs']:.1f})")

Sortie réelle :

.. code-block:: text

    DN     autorité  accepté   débit réel (%) à 25 / 50 / 75 % d'ouverture
    DN32   0.64      non        31 /  58 /  82   linear
    DN32   0.64      non         7 /  18 /  45   equal_percentage
    DN40   0.39      oui        38 /  68 /  88   linear
    DN40   0.39      oui         8 /  22 /  54   equal_percentage
    DN50   0.22      non        48 /  77 /  92   linear
    DN50   0.22      non        11 /  29 /  65   equal_percentage
    DN65   0.09      non        64 /  88 /  97   linear
    DN65   0.09      non        17 /  42 /  80   equal_percentage
    DN conseillé : DN40 (Kvs visé 21.9)

* **Une vanne trop grande ne règle presque plus.** En DN65 linéaire, un quart d'ouverture donne déjà 64 % du débit.
* **L'égal pourcentage compense** une partie de cet effet : 17 % au même point.
* **La plage change le choix.** Le DN32 (0,64) est accepté par défaut, refusé avec la plage d'ASHRAE.
* **Appelez** ``check_sizing()`` **d'abord.** Sans autorité calculée, la méthode prend ``authority_target``, sans le dire.

Contrôle : les courbes d'ASHRAE
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    from ThermodynamicCycles.Valve3Way import Valve3Way

    # ASHRAE HVAC Systems and Equipment 2024 (SI), ch. 46, fig. 21 p. 46.10 : débit (%) relevé sur les courbes
    FIGURE = {0.10: (62.8, 82.5, 92.9, 98.5), 0.25: (42.3, 64.3, 80.6, 92.5),
              0.50: (32.2, 53.9, 72.7, 88.5), 1.00: (24.9, 44.9, 64.9, 84.9)}
    V = Valve3Way.Object(mode="mixing")           # caractéristique linéaire par défaut
    for a, lu in FIGURE.items():
        calcul = [100 * V.installed_characteristic(x, authority=a) for x in (0.25, 0.45, 0.65, 0.85)]
        ecart = max((c - f for c, f in zip(calcul, lu)), key=abs)
        print(f"a = {a:.2f}  modèle " + " ".join(f"{c:5.1f}" for c in calcul)
              + "   figure " + " ".join(f"{f:5.1f}" for f in lu) + f"   écart max {ecart:+.1f} points")

Sortie réelle :

.. code-block:: text

    a = 0.10  modèle  63.2  84.7  93.8  98.1   figure  62.8  82.5  92.9  98.5   écart max +2.2 points
    a = 0.25  modèle  45.9  71.0  86.3  95.5   figure  42.3  64.3  80.6  92.5   écart max +6.7 points
    a = 0.50  modèle  34.3  58.0  77.1  91.6   figure  32.2  53.9  72.7  88.5   écart max +4.4 points
    a = 1.00  modèle  25.0  45.0  65.0  85.0   figure  24.9  44.9  64.9  84.9   écart max +0.1 points

.. admonition:: Validation partielle : débit réel d'une vanne linéaire
   :class: validation

   **Source.** *ASHRAE Handbook — HVAC Systems and Equipment*, 2024 (SI), ch. 46 : plage d'autorité 0,25 à 0,5 p. 46.9 ;
   fig. 21 et 22 p. 46.10, courbes relevées au pixel.

   **Montage.** Vanne linéaire, quatre ouvertures, quatre autorités.

   .. list-table::
      :header-rows: 1

      * - Autorité
        - Figure, à 45 % d'ouverture
        - Modèle
        - Écart le plus grand des quatre ouvertures
      * - 0,10
        - 82,5 %
        - 84,7 %
        - +2,2 points
      * - 0,25
        - 64,3 %
        - 71,0 %
        - +6,7 points
      * - 0,50
        - 53,9 %
        - 58,0 %
        - +4,4 points
      * - 1,00
        - 44,9 %
        - 45,0 %
        - +0,1 point

   **Ce que disent les chiffres.** Le modèle et la figure montrent la même déformation. Aux autorités 0,25 et 0,5, le modèle
   donne un peu plus de débit. Le livre n'imprime pas la formule de ses courbes : l'écart n'est pas expliqué.

   **Conclusion.** Pour une vanne linéaire, comptez sur le débit réel à 7 points près. **L'égal pourcentage n'est pas
   validé** : la figure 22 part d'une autre courbe de catalogue que R = 50, et la formule appliquée à cette courbe ne
   redonne pas les autres. À 55 % d'ouverture et 0,1 d'autorité : 40 % calculés, 58 % lus.

.. _validation_vanne_3_voies_ashrae:

Validation chiffrée : le Kv d'ASHRAE HVAC Systems and Equipment 2024, ch. 46
----------------------------------------------------------------------------

**Source.** *ASHRAE Handbook — HVAC Systems and Equipment*, 2024 (SI), ch. 46
« Valves », p. 46.10, relue le 08/12/2026 :

- éq. (1) : Kv = Q·(SG / 0,01·Δp)^0,5, Q en m³/h, Δp en kPa, SG densité relative
  (1 pour l'eau) ;
- éq. (2) : vanne dimensionnée pour 6,9 kPa, débit 2,27 m³/h :
  Kv = 2,27 / (0,069)^0,5 = 2,27 / 0,263 = **8,63**.

**Montage.** Vanne 3 voies grande ouverte, eau à 20 °C, débit de dimensionnement
2,27 m³/h, perte de la branche à débit variable 0,069 bar. ``check_sizing`` vise
une autorité de 0,5, donc une perte de vanne égale à celle de la branche
(6,9 kPa) : son « Kvs recommandé » est le Kv de l'éq. (2).

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Valve3Way import Valve3Way

   # ASHRAE HVAC Systems and Equipment 2024 (SI), ch. 46, éq. (1)-(2) p. 46.10 :
   # Kv = Q (SG / 0,01 Δp)^0,5 ; 2,27 m3/h sous 6,9 kPa -> 2,27 / 0,263 = 8,63
   rho = PropsSI("D", "T", 293.15, "P", 2e5, "water")       # eau à 20 °C
   h20 = PropsSI("H", "T", 293.15, "P", 2e5, "water")
   debit = 2.27 * rho / 3600                                # kg/s

   V = Valve3Way.Object(mode="mixing")
   V.mounting = "melange"
   V.F_secondary = debit
   V.alpha = 1.0                                            # grande ouverte
   V.Inlet1.fluid, V.Inlet1.h = "water", h20
   V.Inlet2.fluid, V.Inlet2.h = "water", h20
   V.design_flow_kg_s = debit
   V.dp_control_branch_bar = 0.069                          # autorité visée 0,5 : ΔP vanne = ΔP branche
   V.calculate()
   s = V.check_sizing()
   kv_pub = 8.63
   print(f"Kvs recommandé {s['recommended_Kvs']:.3f} m3/h (publié {kv_pub}), "
         f"écart {(s['recommended_Kvs'] / kv_pub - 1) * 100:+.2f} %")
   print(f"Kv de l'éq. (2) avec SG = 1 et racine non arrondie : {2.27 / (0.01 * 6.9) ** 0.5:.3f}")

Sortie réelle :

.. code-block:: text

   Kvs recommandé 8.627 m3/h (publié 8.63), écart -0.04 %
   Kv de l'éq. (2) avec SG = 1 et racine non arrondie : 8.642

.. list-table:: Publié contre modèle
   :header-rows: 1
   :widths: 40 20 20 20

   * - Grandeur
     - Publié (éq. 2)
     - Modèle
     - Écart
   * - Kvs pour 2,27 m³/h sous 6,9 kPa (m³/h)
     - 8,63
     - **8,627**
     - **−0,04 %**

**Ce que les chiffres disent.** L'écart est celui de l'impression : l'ouvrage
arrondit la racine à 0,263 (8,63) ; la formule non arrondie donne 8,642 pour
SG = 1, et le modèle, qui prend la masse volumique réelle de l'eau à 20 °C,
tombe entre les deux. Le même cas est livré comme scène de l'IHM :
:doc:`../interface/scenes/vanne_3_voies_kv_ashrae_hvac_2024_ch_46`.

**Conclusion.** Le dimensionnement par le Kv de ``Valve3Way.check_sizing`` est
validé contre l'éq. (2) d'ASHRAE (−0,04 %). Le mot du ``verdict`` reste inversé
(voir l'avertissement plus haut) : ce cas ne le corrige pas.

Signaux publiés par la vanne 3 voies
------------------------------------

L'afficheur multi-signaux et un régulateur lisent ou écrivent les attributs du
modèle (``Nœud.attribut``) :

.. code-block:: python

    # à la suite : signaux publiés par la vanne 3 voies
    from ThermodynamicCycles.Signals.Signals import list_model_signals

    V5, _ = melangeuse(0.5)
    signaux = list_model_signals(V5)
    print(len(signaux), "attributs publiables")
    for nom in ["alpha", "opening", "Kvs", "dp_valve_bar", "F_secondary"]:
        print(f"  {nom:13s} = {signaux[nom]:.4g}")

Sortie réelle :

.. code-block:: text

   34 attributs publiables
     alpha         = 0.5
     opening       = 50
     Kvs           = 30
     dp_valve_bar  = 0.72
     F_secondary   = 2

``alpha`` est la **commande** (fraction 0 à 1) qu'un régulateur externe écrit ;
``opening`` la même grandeur en pourcentage, pour l'affichage. ``dp_valve_bar``
est en bar (pas en Pa). Les scènes « Montage en injection », « Montage en
mélange » et « Montage en répartition-décharge » (:doc:`../interface/scenes`)
emploient ce modèle.

Cas limites et pièges
---------------------

.. code-block:: python

    # à la suite : deux réglages qui ne font pas ce qu'on croit
    V, T = melangeuse(0.5)
    V.T_target = 70                               # ancienne consigne : ignorée
    V.calculate()
    print(f"T_target 70 °C : ouverture {V.opening:.1f} %, départ toujours "
          f"{PropsSI('T', 'H', V.Outlet.h, 'P', 3e5, 'water') - 273.15:.1f} °C")
    V.dp_control_branch_bar = 0.20                # design_flow_kg_s non saisi
    s = V.check_sizing()
    print(f"sans design_flow_kg_s : débit de calcul F_max = {V.F_max} kg/s, a = {s['authority']:.2f}")

Sortie réelle :

.. code-block:: text

   T_target 70 °C : ouverture 50.0 %, départ toujours 62.5 °C
   sans design_flow_kg_s : débit de calcul F_max = 10.0 kg/s, a = 0.88

* **T_target est ignoré** : régler une consigne ne change ni l'ouverture ni
  la température. Pour une boucle de régulation, faites calculer ``alpha``
  par un régulateur externe (:doc:`../013-simulation-temporelle/regulation_pid`).
* **check_sizing calcule au débit F_max** si ``design_flow_kg_s`` n'est pas
  saisi : 10 kg/s par défaut, cinq fois le débit réel de l'exemple, d'où une
  autorité fausse (0,88 au lieu de 0,22).
* **Le verdict de check_sizing est inversé** (avertissement ci-dessus).

.. note::
   Le mélange (débit et enthalpie) est calculé dans le modèle ; l'ouverture
   reste une commande. Voir aussi :ref:`propagation_pression` pour la
   propagation de la pression aval → amont.

.. _valve3way_scenes:

Les quatre montages livrés
--------------------------

Le module ne sert à rien sans savoir **quel montage** on réalise. Quatre scènes
livrées les couvrent, dans le menu **Fichier > Exemples > 3 - Hydraulique >
Vanne 3 voies**. Chacune est exécutée ici et ses débits sont relevés.

.. list-table:: Les quatre montages, et ce qu'ils changent
   :header-rows: 1
   :widths: 16 22 20 42

   * - Scène
     - Rôle de la vanne
     - Ce qu'on mesure
     - Résultat (relevé 10/12/2026)
   * - **Melange**
     - mitige deux entrées
     - primaire + bypass → secondaire
     - 2,01 + 1,94 = **3,95 m³/h**
   * - **Injection**
     - injecte dans un réseau à débit constant
     - le débit injecté seulement
     - **3,4** injectés pour **8,4** au secondaire
   * - **Repartition-decharge**
     - partage entre circuit et décharge
     - équilibre circuit / bypass
     - **6,4** au circuit, **3,2** en décharge
   * - **Grande ouverte**
     - tout passe par la voie directe
     - le cas limite, bypass fermé
     - **7,3** direct, **0,0** en bypass

Melange : deux entrées, une sortie
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

2,01 m³/h par la voie directe et 1,94 m³/h par le bypass donnent **3,95 m³/h** au
secondaire : la masse est conservée. Les capteurs arrondissent au dixième et
affichent 2,0, 1,9 et 4,0.

**Paramètres et valeurs de la scène livrée** (exécution hors IHM) :

.. code-block:: text

   État : converged, résidu max 2.9e-16 < tolérance 1e-08 (20 évaluations)

   Départ primaire (10)            t = 70 °C   p = 3,0 bar
   Aller primaire (530)            v = 0.4447 m/s  re = 43097
   Q primaire (voie directe) (670) display = 2.0 m³/h
   Q bypass (670)                  display = 1.9 m³/h
   Q secondaire (670)              display = 4.0 m³/h

Injection : le débit primaire est bridé
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

C'est le montage des chaufferies à **bouteille de découplage** : le réseau
secondaire tourne à son propre débit, la vanne n'injecte que le complément.

.. code-block:: text

   État : converged, résidu max 5.5e-16 < tolérance 1e-08 (31 évaluations)

   Retour chaudière (10)           t = 70 °C   p = 1,5 bar
   Pompe primaire (260)            pref = 3.1898 bar  P arbre = 0.317 kW
                                   hmt = 17.62 m     eta = 0.481  flowop = 3.250 m³/h
   Aller primaire (530)            v = 0.7184 m/s  dp = 1492.74 Pa
   Injection (530)                 v = 0.7486 m/s  dp = 807.01 Pa
   Pompe secondaire (260)          pref = 2.8897 bar  P arbre = 0.502 kW
                                   hmt = 14.70 m     eta = 0.654  flowop = 8.393 m³/h
   Émetteurs (530)                 v = 1.8553 m/s  re = 179812  dp = 55274.49 Pa
   Équilibrage émetteurs (520)     dp = 82170.55 Pa
   Q injecté (670)                 display = 3.4 m³/h
   Q secondaire (670)              display = 8.4 m³/h

**Ce que ça apprend.** Le primaire ne transporte que **3,4 m³/h** quand le
secondaire en fait **8,4** : la vanne n'injecte que **40 %** du débit, le reste
tourne en boucle dans le découplage. C'est exactement le principe du découplage
hydraulique — et c'est pourquoi la **pompe primaire est bien plus petite**
(flowop 3,25 m³/h) que la secondaire (8,39 m³/h).

Repartition-decharge : le circuit et son bypass
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Montage à **décharge** : la vanne envoie une partie vers le circuit utilisateur,
l'autre revient directement par le bypass. Deux vannes TA équilibrent les deux
branches.

.. code-block:: text

   État : converged, résidu max 2.9e-16 < tolérance 1e-08 (20 évaluations)

   Départ primaire (10)            t = 70 °C   p = 2,0 bar
   Pompe primaire (260)            pref = 3.3082 bar  P arbre = 0.534 kW
                                   hmt = 13.64 m     eta = 0.657  flowop = 9.657 m³/h
   Aller (530)                     v = 2.1347 m/s  re = 206883  dp = 12099.50 Pa
   Circuit utilisateur (530)       v = 1.4242 m/s  re = 138027  dp = 22090.50 Pa
   Équilibrage circuit (520)       dp = 24796.75 Pa  kv = 12.800  q = 6.443 m³/h
   Décharge bypass (530)           v = 0.7105 m/s  re = 68856   dp = 730.99 Pa
   Équilibrage décharge (520)      dp = 25883.05 Pa  kv = 6.250   q = 3.214 m³/h
   Retour (530)                    v = 2.1347 m/s  re = 206883  dp = 12099.50 Pa
   Q circuit (670)                 display = 6.4 m³/h

**Ce que ça apprend.** Le circuit prend **6,4 m³/h**, la décharge **3,2** — soit
**deux tiers / un tiers**. Les deux branches ont pourtant des TA très différentes
(Kv 12,8 contre 6,25) : c'est le **réglage** (3 tours contre 2) qui fixe le partage,
et le modèle le retrouve sans qu'on le lui impose.

Grande ouverte : le cas limite
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Bypass entièrement fermé, tout passe par la voie directe.

.. code-block:: text

   État : converged, résidu max 3.6e-16 < tolérance 1e-08 (17 évaluations)

   Départ primaire (10)            t = 70 °C   p = 3,0 bar
   Aller primaire (530)            v = 1.6068 m/s  re = 155715
   Q primaire (voie directe) (670) display = 7.3 m³/h
   Q bypass (670)                  display = 0.0 m³/h
   Q secondaire (670)              display = 7.3 m³/h

**Ce que ça apprend.** Le débit secondaire égale exactement le débit direct, et le
bypass affiche **0,0** : la vanne se comporte comme un simple tuyau. C'est le cas
de référence pour vérifier qu'une vanne grande ouverte **n'ajoute pas** de perte
parasite — et le débit y est **7,3 m³/h**, contre 4,0 en mélange : la vanne
étrangle bien, même à mi-course.

.. admonition:: Ce que ces sections ne prétendent pas
   :class: note

   Les quatre scènes **montrent** des montages. Elles ne **valident** pas la loi
   de la vanne : la validation porte sur le Kv et l'autorité (encadré ci-dessous).

.. admonition:: Validation : ASHRAE HVAC Systems and Equipment 2024, ch. 46, éq. (2), relue
   :class: validation

   **Source** : ASHRAE HVAC S&E 2024 (SI), ch. 46, p. 46.10, éq. (1)-(2) : 2,27 m³/h
   sous 6,9 kPa, Kv 8,63. **Montage** : vanne grande ouverte, eau à 20 °C,
   ``check_sizing`` avec une branche de 0,069 bar.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Kvs recommandé (m³/h)
        - 8,63
        - 8,627
        - −0,04 %

   **Conclusion.** Validé à l'arrondi de l'ouvrage (détail :
   :ref:`validation_vanne_3_voies_ashrae`). L'autorité est aussi vérifiée par
   ``test/ThermodynamicCycles/test_Valve3Way_authority.py``.