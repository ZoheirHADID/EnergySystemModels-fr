.. _stockage-nodules:

Stockage par nodules : taille du groupe et volume de la cuve
============================================================

Vous voulez un groupe plus petit que la pointe, avec une cuve de nodules à changement de phase chargée hors des heures
d'appel ? Donnez les 24 puissances appelées de la journée type, les heures de charge et les trois températures du
glycol. ``ThermodynamicCycles.Tank.NoduleStorageDesign`` rend la puissance du groupe, l'énergie à stocker, le volume de
la cuve et la condition qui le fixe.

Le groupe charge la cuve pendant les heures de charge. Le reste du temps il alimente l'installation, à pleine puissance
dès que l'appel dépasse *P*\ :sub:`r`. Le bilan de la journée fixe *P*\ :sub:`r` :

.. math::

   Q_j = P_r \left( f \, t_{charge} + \sum_{direct} \min\!\left(1, \frac{P}{P_r}\right) \right), \qquad
   f = 1 - r \, (T_{direct} - T_{charge})

.. math::

   d = Q_{latent} + c_{liquide} \, (T_{direct} - T_{st}) + c_{solide} \, (T_{st} - T_m)

- ``f`` : part de la puissance que le groupe garde en charge, à évaporation plus basse ; ``r`` = ``derate`` ;
- ``d`` : densité de stockage, en kWh/m³ ; *T*\ :sub:`st` : changement de phase ; *T*\ :sub:`m` : moyenne du glycol en
  charge.

Le volume doit tenir trois conditions. ``volume_from`` nomme celle qui le fixe :

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - ``volume_from``
     - Condition
   * - ``énergie``
     - ``V >= Q_st / d`` : la cuve contient l'énergie à stocker
   * - ``échange en charge``
     - ``V × k_v charge × DTLM >= f P_r`` : la cuve absorbe toute la puissance du groupe en charge
   * - ``échange en décharge``
     - ``V × k_v décharge × DTLM + P_r >= P`` à toute heure : la cuve et le groupe couvrent la pointe

Premier calcul : une climatisation de 400 kW
--------------------------------------------

Donnez 24 valeurs : la première couvre de 0 h à 1 h.

.. code-block:: python

    from ThermodynamicCycles.Tank.NoduleStorageDesign import Object as StockageNodules

    # Desmons (2009), § 11.6 à 11.8 : climatisation, pointe de 400 kW, 2 200 kWh par jour
    cuve = StockageNodules()
    cuve.load = [0] * 8 + [50, 150, 250, 350, 400, 400, 300, 200, 100] + [0] * 7    # kW, 24 heures
    cuve.h_charge_start, cuve.h_charge_end = 17, 8      # charge de 17 h à 8 h
    cuve.T_direct, cuve.T_return = 5, 10                # glycol en production directe, °C
    cuve.T_charge = -6                                  # départ du groupe en charge, °C
    cuve.nodule = "AC.00"                               # changement de phase à 0 °C
    cuve.calculate()
    print(f"Énergie du jour : {cuve.E_day:.0f} kWh, pointe {cuve.P_peak / 1e3:.0f} kW")
    print(f"Groupe : {cuve.P_unit / 1e3:.1f} kW en direct, {cuve.P_unit_charge / 1e3:.1f} kW en charge (rapport {cuve.derating:.2f})")
    print(f"Énergie stockée : {cuve.E_stored:.0f} kWh, densité {cuve.density:.2f} kWh/m³")
    print(f"Volume de cuve : {cuve.V:.1f} m³, fixé par : {cuve.volume_from}")
    print(f"Échange : {cuve.P_ex_charge / 1e3:.1f} kW en charge, {cuve.P_ex_discharge / 1e3:.1f} kW en décharge")

Sortie réelle :

.. code-block:: text

   Énergie du jour : 2200 kWh, pointe 400 kW
   Groupe : 120.2 kW en direct, 80.6 kW en charge (rapport 0.67)
   Énergie stockée : 1208 kWh, densité 56.93 kWh/m³
   Volume de cuve : 21.2 m³, fixé par : énergie
   Échange : 100.1 kW en charge, 283.3 kW en décharge

Un groupe de 120 kW remplace 400 kW. Le livre publie 121 kW, 1 215 kWh et 21,4 m³ : il arrondit le temps de production
directe à 8,2 h et garde cet arrondi dans la suite. Les puissances sont rendues en watts, les énergies en kWh.

Quand l'échange fixe le volume
------------------------------

Une pointe courte demande peu d'énergie mais une forte puissance de décharge. La cuve grossit pour l'échange, pas pour
l'énergie.

.. code-block:: python

    # une pointe courte : peu d'énergie, forte puissance de décharge
    pointe = StockageNodules()
    pointe.load = [10] * 24
    pointe.load[13] = 900
    pointe.T_direct, pointe.T_return, pointe.T_charge = 5, 10, -6
    pointe.calculate()
    print(f"Groupe : {pointe.P_unit / 1e3:.1f} kW, énergie stockée {pointe.E_stored:.0f} kWh")
    print(f"Volume pour l'énergie seule : {pointe.E_stored / pointe.density:.1f} m³")
    print(f"Volume de cuve : {pointe.V:.1f} m³, fixé par : {pointe.volume_from}")
    print(f"Décharge {pointe.P_ex_discharge / 1e3:.1f} kW + groupe {pointe.P_unit / 1e3:.1f} kW = pointe {pointe.P_peak / 1e3:.0f} kW")

Sortie réelle :

.. code-block:: text

   Groupe : 95.0 kW, énergie stockée 805 kWh
   Volume pour l'énergie seule : 14.1 m³
   Volume de cuve : 60.3 m³, fixé par : échange en décharge
   Décharge 805.0 kW + groupe 95.0 kW = pointe 900 kW

La cuve est quatre fois plus grande que ce que l'énergie demande. Lisez toujours ``volume_from`` avant de retenir un
volume.

Choisir les nodules
-------------------

``NODULES`` contient la table du fabricant publiée par le livre. Le nom donne la température de changement de phase.

.. code-block:: python

    from ThermodynamicCycles.Tank.NoduleStorageDesign import NODULES

    for nom, (T_st, latent, c_solide, c_liquide, kv_charge, kv_decharge) in NODULES.items():
        print(f"{nom} : {T_st} °C, {latent} kWh/m³, {c_solide} et {c_liquide} kWh/m³/K, {kv_charge} et {kv_decharge} kW/m³/K")

Sortie réelle :

.. code-block:: text

   SN.33 : -33.0 °C, 44.6 kWh/m³, 0.7 et 1.08 kWh/m³/K, 1.6 et 2.2 kW/m³/K
   SN.29 : -28.9 °C, 39.3 kWh/m³, 0.8 et 1.15 kWh/m³/K, 1.6 et 2.2 kW/m³/K
   SN.26 : -26.2 °C, 47.6 kWh/m³, 0.85 et 1.2 kWh/m³/K, 1.6 et 2.2 kW/m³/K
   SN.21 : -21.3 °C, 39.4 kWh/m³, 0.7 et 1.09 kWh/m³/K, 1.6 et 2.2 kW/m³/K
   SN.18 : -18.3 °C, 47.5 kWh/m³, 0.9 et 1.24 kWh/m³/K, 1.6 et 2.2 kW/m³/K
   AN.15 : -15.4 °C, 46.4 kWh/m³, 0.7 et 1.12 kWh/m³/K, 1.15 et 1.85 kW/m³/K
   AN.12 : -11.7 °C, 47.7 kWh/m³, 0.75 et 1.09 kWh/m³/K, 1.15 et 1.85 kW/m³/K
   AN.10 : -10.4 °C, 49.9 kWh/m³, 0.7 et 1.07 kWh/m³/K, 1.15 et 1.85 kW/m³/K
   AN.06 : -5.5 °C, 44.6 kWh/m³, 0.75 et 1.1 kWh/m³/K, 1.15 et 1.85 kW/m³/K
   AN.03 : -2.6 °C, 48.3 kWh/m³, 0.8 et 1.2 kWh/m³/K, 1.15 et 1.85 kW/m³/K
   AC.00 : 0.0 °C, 48.4 kWh/m³, 0.7 et 1.1 kWh/m³/K, 1.15 et 1.85 kW/m³/K
   AC.27 : 27.0 °C, 44.5 kWh/m³, 0.86 et 1.04 kWh/m³/K, 1.15 et 1.85 kW/m³/K

Dans l'ordre : chaleur latente, capacités solide et liquide, coefficients d'échange en charge et en décharge. Tout est
rapporté au mètre cube de cuve. Pour un autre produit, mettez ``nodule = "autre"`` et saisissez ces six valeurs.

Énergie d'un matériau à changement de phase
-------------------------------------------

``latent_storage_energy`` fait le bilan d'un matériau quelconque entre deux températures qui encadrent la fusion. Le
résultat est par kilogramme ou par mètre cube, selon les unités données.

.. code-block:: python

    from ThermodynamicCycles.Tank.NoduleStorageDesign import latent_storage_energy

    # Demirel (2016), exemple 8.3 : 60 kg d'octadécane de 20 à 30 °C, fusion à 28 °C
    q = latent_storage_energy(20, 30, 28, 243, 1.8, 2.2)      # kJ/kg
    print(f"{q:.1f} kJ/kg, soit {60 * q:.0f} kJ pour 60 kg")

Sortie réelle :

.. code-block:: text

   261.8 kJ/kg, soit 15708 kJ pour 60 kg

Le livre publie 15 708 kJ.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 14 12 44

   * - Attribut
     - Unité
     - Défaut
     - Rôle
   * - ``load``
     - kW
     - vide
     - 24 puissances appelées, heure par heure ; la première couvre de 0 h à 1 h
   * - ``h_charge_start``, ``h_charge_end``
     - h
     - 17 ; 8
     - Heures de charge, entières ; la période peut passer minuit
   * - ``T_direct``
     - °C
     - vide
     - Départ du groupe en production directe
   * - ``T_return``
     - °C
     - vide
     - Retour des utilisations
   * - ``T_charge``
     - °C
     - vide
     - Départ du groupe en charge
   * - ``derate``
     - 1/K
     - 0,03
     - Baisse de puissance du groupe par degré de départ en moins
   * - ``nodule``
     - –
     - ``AC.00``
     - Un nom de la table, ou ``autre``
   * - ``T_st``
     - °C
     - vide
     - Changement de phase (``autre``)
   * - ``q_latent``
     - kWh/m³
     - vide
     - Chaleur latente (``autre``)
   * - ``c_solid``, ``c_liquid``
     - kWh/m³/K
     - vide
     - Capacités solide et liquide (``autre``)
   * - ``kv_charge``, ``kv_discharge``
     - kW/m³/K
     - vide
     - Coefficients d'échange en charge et en décharge (``autre``)

Il faut ``T_charge < T_st < T_direct < T_return``.

Résultats : ``V`` (m³), ``volume_from``, ``P_unit``, ``P_unit_charge``, ``P_ex_charge``, ``P_ex_discharge``, ``P_peak``
(W), ``E_day``, ``E_stored`` (kWh), ``density`` (kWh/m³), ``derating``.

Variante : un produit moins dense, puis trois départs de charge.

.. code-block:: python

    # variante : un autre produit, puis un départ de charge plus froid
    cuve.nodule = "autre"
    cuve.T_st, cuve.q_latent = 0.0, 40.0                # produit moins dense
    cuve.c_solid, cuve.c_liquid = 0.70, 1.10
    cuve.kv_charge, cuve.kv_discharge = 1.15, 1.85
    cuve.calculate()
    print(f"Autre produit, 40 kWh/m³ : {cuve.V:.1f} m³, fixé par : {cuve.volume_from}")
    cuve.nodule = "AC.00"
    for T_charge in (-4, -6, -8):
        cuve.T_charge = T_charge
        cuve.calculate()
        print(f"Charge à {T_charge} °C : groupe {cuve.P_unit / 1e3:.1f} kW, cuve {cuve.V:.1f} m³, fixé par : {cuve.volume_from}")
    cuve.T_charge = -2
    try:
        cuve.calculate()
    except ValueError as refus:
        print(refus)

Sortie réelle :

.. code-block:: text

   Autre produit, 40 kWh/m³ : 24.9 m³, fixé par : énergie
   Charge à -4 °C : groupe 114.2 kW, cuve 48.4 m³, fixé par : échange en charge
   Charge à -6 °C : groupe 120.2 kW, cuve 21.2 m³, fixé par : énergie
   Charge à -8 °C : groupe 126.9 kW, cuve 20.5 m³, fixé par : échange en décharge
   retour de la cuve à 2.0 °C en charge, au-dessus du changement de phase à 0.0 °C : abaisser T_charge

À −4 °C le groupe est plus petit, mais le glycol est trop proche de 0 °C : l'échange en charge impose une cuve plus de
deux fois plus grande. À −8 °C le groupe grossit et la cuve ne gagne presque rien. À −2 °C la charge est impossible :
refus.

Limites
-------

- **Une seule journée type**, à régimes de température constants.
- **Puissances d'échange constantes** : les ``k_v`` sont les moyennes du fabricant. En réalité l'échange baisse en fin
  de charge et en fin de décharge.
- **Ni pertes de cuve, ni surfusion.**
- **Pas de simulation heure par heure** d'une cuve donnée : la classe dimensionne, elle ne suit pas l'état de charge.
- **Appel pendant la charge** : il doit rester sous la puissance du groupe en charge, sinon refus (« déplacer la
  charge »).
- **Baisse de puissance du groupe linéaire** : ``derate`` par degré, 3 % par défaut. Prenez la valeur du constructeur.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Stockage par nodules (dimensionnement) » (838). Nœud autonome : ni entrée ni sortie. Il s'ouvre sur l'exemple de
Desmons.

Scène « Stockage par nodules - climatisation (Desmons 2009) », dans
**Exemples > 2 - Froid et pompes à chaleur > Aliments, chambres froides et stockage** : le nœud « Cuve de nodules
AC.00 » et la note de référence.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - Desmons 2009, § 11.6 à 11.8, p. 357 à 362 : énergie du jour
     - 2 200 kWh
     - 2 200 kWh
     - nul
   * - Même exemple : groupe en production directe
     - 121 kW
     - 120,2 kW
     - −0,6 %
   * - Même exemple : groupe en charge
     - 81 kW
     - 80,6 kW
     - −0,6 %
   * - Même exemple : énergie stockée
     - 1 215 kWh
     - 1 208 kWh
     - −0,6 %
   * - Même exemple : densité de stockage
     - 56,9 kWh/m³
     - 56,93 kWh/m³
     - arrondi
   * - Même exemple : volume de cuve
     - 21,4 m³
     - 21,2 m³
     - −0,8 %
   * - Même exemple : échange en charge
     - 100 kW
     - 100,1 kW
     - +0,1 %
   * - Même exemple : échange en décharge
     - 286 kW
     - 283,3 kW
     - −1,0 %
   * - Demirel 2016, exemple 8.3, p. 338 et 339 : 60 kg d'octadécane
     - 15 708 kJ
     - 15 708 kJ
     - nul

- **J. Desmons**, *Aide-mémoire de génie climatique*, 2e éd., Dunod, 2009, § 11.6 à 11.8, p. 357 à 362, et tableau 11.1,
  p. 346 (caractéristiques des nodules).
- **Y. Demirel**, *Energy: Production, Conversion, Storage, Conservation, and Coupling*, 2e éd., Springer, 2016, ch. 8,
  éq. 8.2, p. 330, et exemple 8.3, p. 338 et 339.
- Les écarts de 0,6 à 1,0 % viennent du livre : il arrondit le temps de production directe à 8,2 h et reporte cet
  arrondi.
- Tests : ``test/Reference/test_vb145_nodule_storage.py``.

Voir aussi
----------

- :doc:`stockage_glace` : stockage de glace, avec les coûts et quatre stratégies ;
- :doc:`ballon_stratifie` : stockage d'eau, sans changement d'état ;
- :doc:`chiller` : cycle et COP du groupe ;
- :doc:`chambre_froide` : charge frigorifique à couvrir.
