Référence des imports
=====================

Cette page récapitule les **points d'entrée réels** de la bibliothèque — les
chemins d'import valides après ``pip install energysystemmodels`` — et renvoie
vers le chapitre détaillé de chaque module, où figurent des exemples exécutables
avec leurs sorties réelles.

.. note::
   Les modules s'importent **sans** préfixe ``energysystemmodels.`` : le nom
   d'import est celui du sous-paquet, par exemple
   ``from ThermodynamicCycles.Compressor import Compressor``.

Transfert de chaleur — ``HeatTransfer``
---------------------------------------

.. code-block:: python

   from HeatTransfer import CompositeWall, ParallelepipedicBody
   from HeatTransfer import PipeInsulationAnalysis, PlateHeatTransfer

Chaque composant s'instancie via ``.Object(...)`` puis ``.calculate()`` ;
résultats dans ``.df`` (et attributs comme ``R_total``, ``Q``, ``q_total``).
Détails : :doc:`001-heat_transfer/index` et :doc:`transfert_chaleur`.

Cycles thermodynamiques — ``ThermodynamicCycles``
-------------------------------------------------

.. code-block:: python

   from ThermodynamicCycles.Source import Source
   from ThermodynamicCycles.Sink import Sink
   from ThermodynamicCycles.Compressor import Compressor
   from ThermodynamicCycles.Compressor import ahri540    # cartes constructeur
   from ThermodynamicCycles.Turbine import Turbine
   from ThermodynamicCycles.Chiller import Object as Chiller
   from ThermodynamicCycles.HEX import TwoStreamEffectivenessNTUHEX
   from ThermodynamicCycles.HEX import TwoStreamLMTDInverseDesignHEX
   from ThermodynamicCycles.HEX import EchangeurCalandreDesignHEX
   from ThermodynamicCycles.HEX import ShellAndTubeDesignHEX   # même classe
   from ThermodynamicCycles.Combustion import NG_Heating_Value
   from ThermodynamicCycles.Connect import Fluid_connect
   from ThermodynamicCycles.FlashTank import FlashTankDynamique  # ballon physique
   from ThermodynamicCycles.FluidPort import humid_air  # air humide sous pression

Les composants s'assemblent par ``Fluid_connect(aval.Inlet, amont.Outlet)``.
Détails : :doc:`002-thermodynamic_cycles/index`.

.. note::
   ``EchangeurCalandreDesignHEX`` (alias ``ShellAndTubeDesignHEX``) calcule le
   ``UA`` et les deux pertes de charge à partir de la géométrie de l'appareil. Voir
   :doc:`002-thermodynamic_cycles/echangeur_calandre`. Pour un double tube :
   :doc:`002-thermodynamic_cycles/echangeur_double_tube`. Pour des plaques :
   :doc:`002-thermodynamic_cycles/echangeur_plaques`.

Hydraulique et aéraulique
-------------------------

.. code-block:: python

   from ThermodynamicCycles.Hydraulic import StraightPipe, TA_Valve
   from ThermodynamicCycles.Hydraulic import SteamTrap      # purgeur en ligne
   from ThermodynamicCycles.Hydraulic import SafetyReliefValve, SafetyReliefValveDesign          # soupape de sûreté
   from ThermodynamicCycles.Hydraulic import PressureReducingValve, PressureReducingValveDesign  # détendeur autonome
   from ThermodynamicCycles.Aeraulic import StraightPipe as AirDuct
   from ThermodynamicCycles.Aeraulic.FanPower import FanPower

Détails : :doc:`004-hydraulic/index` et :doc:`005-aeraulic/index`.

Traitement d'air — ``AHU``
--------------------------

.. code-block:: python

   from AHU.FreshAir import FreshAir
   from AHU.Coil import HeatingCoil, CoolingCoil
   from AHU.Humidification import Humidifier
   from AHU.air_humide import air_humide
   from AHU.GenericAHU.AirRecyclingAHU import Object as AirRecyclingAHU
   from AHU.GenericAHU.AirRecoveryAHU import Object as AirRecoveryAHU

Détails : :doc:`003-ahu_modules/index`.

Analyse Pinch — ``PinchAnalysis``
---------------------------------

Signature d'appel — ``df`` est votre tableau de flux, à construire avant :

.. code-block:: python

   from PinchAnalysis import PinchAnalysis

   pinch = PinchAnalysis.Object(df)   # df avec colonnes id, name, Ti, To, mCp, dTmin2
   pinch.Pinch_Temperature            # attributs réels : Heating_duty, Cooling_duty,
                                      # heat_recovery, df_hcc, df_ccc, df_combined

Détails : :doc:`006-pinch_analysis/index`.

Mesure & Vérification — ``IPMVP``
---------------------------------

.. code-block:: python

   from IPMVP.IPMVP import Mathematical_Models   # retourne un tuple de 9 éléments

Détails : :doc:`007-ipmvp/index`.

Météorologie
------------

.. code-block:: python

   from MeteoCiel.MeteoCiel_Scraping import MeteoCiel_histoScraping
   from MeteoCiel.DJU_costic import DJU_costic
   from OpenWeatherMap import OpenWeatherMap_call_location

Détails : :doc:`008-meteo/index`.

Photovoltaïque — ``PV``
-----------------------

.. code-block:: python

   from PV.ProductionElectriquePV import SolarSystem

Détails : :doc:`009-pv-solaire/index`.

Achat d'énergie — ``Facture``
-----------------------------

.. code-block:: python

   from Facture.TURPE import TurpeCalculator, input_Contrat, input_Tarif, input_Facture
   from Facture.SONALGAZ_Elec import Sonalgaz_Elec
   from Facture.SONALGAZ_gaz import Sonalgaz_Gaz
   from Facture.ATR_Transport_Distribution import ATR_calculation

Détails : :doc:`010-achat-energie/index`.

Certificats d'Économies d'Énergie — ``CEE``
-------------------------------------------

.. code-block:: python

   from CEE.CEE import calcul_CEE, list_fiches   # module de fonctions (pas de classe CEE)

Détails : :doc:`011-cee/index`.

Remonter à la source d'une valeur — ``ThermodynamicCycles.References``
-----------------------------------------------------------------------

Un modèle qui reprend une corrélation publiée porte sa ``citation`` : un objet
``Citation`` (chapitre, section, table, page, note) qui pointe vers une ``Source``
(clé, titre, auteur, édition, année, ``available`` = ouvrage détenu ou non).
``cite(clé, ...)`` fabrique une citation et refuse une clé inconnue.

.. code-block:: python

   from ThermodynamicCycles.References import cite, get_source, UnknownSourceError
   from Separation import KremserCascade

   res = KremserCascade(n_stages=6, vapeur_entrante={"C1": 160.0}, liquide_entrant={"huile": 164.17},
                        k_values={"C1": 6.65, "huile": 0.0001}).calculate()
   c = res.citation
   print(type(c).__name__, "->", type(c.source).__name__, c.source.key)
   print("page :", c.page, "| détenu :", c.source.available)

   print(cite("ashrae_fundamentals_2021", chapter=21, page=609))
   try:
       get_source("ashrae_2021")
   except UnknownSourceError:
       print("clé inconnue refusée")

Sortie réelle :

.. code-block:: text

   Citation -> Source seader_2011
   page : 186-188 | détenu : True
   ASHRAE Handbook-Fundamentals (2021 SI), ch.21, p.609
   clé inconnue refusée

Les deux classes sont définies dans ``ThermodynamicCycles.References.registry``
(``registry.Source``, ``registry.Citation``) et réexportées par
``ThermodynamicCycles.References``. ``list_sources()`` donne toutes les clés du
registre ; ``citation.as_dict()`` la même information en dictionnaire, pour un
rapport ou un export :

.. code-block:: python

   from ThermodynamicCycles.References import list_sources

   cles = list_sources()
   non_detenues = [k for k in cles if not get_source(k).available]
   print(f"{len(cles)} sources, {len(non_detenues)} non détenues : {', '.join(non_detenues)}")

   print(cite("ashrae_fundamentals_2021", chapter=21, section="3.1 Friction Losses", page=609).as_dict())

   # Une source non détenue se cite sans erreur : seul `available` le dit
   c2 = cite("ashrae_dfdb_2016", page=1)
   print(c2, "| détenu :", c2.as_dict()["available"])

Sortie réelle :

.. code-block:: text

   233 sources, 5 non détenues : ashrae_dfdb_2016, imi_ta_fiches, iso_9906, miller_ifs, nf_en_1506
   {'source': 'ashrae_fundamentals_2021', 'title': 'ASHRAE Handbook-Fundamentals', 'edition': '2021 SI', 'chapter': '21', 'section': '3.1 Friction Losses', 'table': '', 'page': '609', 'note': '', 'available': True}
   ASHRAE Duct Fitting Database (2016), p.1 | détenu : False

.. figure:: images/api_registre_sources.svg
   :alt: Sources du registre bibliographique par décennie de publication, détenues ou non
   :align: center
   :width: 640px

   Les 233 sources du registre (``list_sources``, ``get_source``) par décennie de publication. Cinq
   n'ont pas d'année (``year = 0`` : formation interne, fiches IMI TA, IPMVP, ISO 9906, NF EN 1506) et
   ne sont pas tracées. Les cinq non détenues sont en orange.

.. admonition:: Validation
   :class: important

   Le registre ne calcule rien : ce qui se vérifie, c'est que chaque ouvrage
   cité existe là où il est déclaré. ``test/Core/test_registre_chemins_sources.py``
   (14 tests, relancés le 23/12/2026, tous verts) contrôle que les chemins
   résolvent depuis la racine ``ESM_BIBLIO_ROOT`` ; au tracé de la figure,
   211 des 211 chemins renseignés (233 sources) sont trouvés sur le disque.

Pièges :

* **Une source non détenue n'est pas refusée.** ``cite()`` ne contrôle que la clé.
  Un ouvrage absent de la bibliothèque (``available = False``) est déclaré pour
  dire d'où *viendrait* une valeur, pas pour la justifier : dans un rapport,
  filtrer sur ``as_dict()["available"]``.
* **``chapter`` et ``page`` deviennent du texte** (``'21'``, ``'609'``) : comparer
  à ``"609"``, pas à ``609``.
* **Une ``Source`` ne se modifie pas** : le registre se complète dans la
  bibliothèque, pas depuis un script. Les sources sont des ``dataclass`` figées, et
  une clé inconnue est refusée en listant les sources connues :

  .. code-block:: python

     from ThermodynamicCycles.References.registry import get_source

     source = get_source("moran_2003")
     print(source.key, "|", source.author, "|", source.year, "|", source.available)

     try:
         source.year = 2022
     except Exception as erreur:
         print(type(erreur).__module__, "|", type(erreur).__name__, "|", erreur)

     try:
         get_source("aucune_source")
     except KeyError as erreur:
         print(type(erreur).__module__, "|", type(erreur).__name__, "|", str(erreur)[:60], "...")

  Sortie réelle :

  .. code-block:: text

     moran_2003 | M. J. Moran, H. N. Shapiro, B. R. Munson, D. P. DeWitt | 2003 | True
     dataclasses | FrozenInstanceError | cannot assign to field 'year'
     ThermodynamicCycles.References.registry | UnknownSourceError | "source inconnue : 'aucune_source'. Sources connues : abbes_ ...

Paramètres à personnaliser : deux conventions d'appel
-----------------------------------------------------

Les points d'entrée ci-dessus ne se règlent pas tous de la même façon. Savoir
laquelle s'applique évite la première erreur.

.. list-table::
   :header-rows: 1
   :widths: 30 36 34

   * - Famille
     - Comment on règle
     - Exemples
   * - Composants à ports (``ThermodynamicCycles``, ``ThermodynamicCycles.Hydraulic``)
     - ``Object()`` **sans argument**, puis attributs, ``Fluid_connect``,
       ``calculate()``
     - ``Source``, ``Compressor``, ``StraightPipe``, ``TA_Valve``
   * - Modèles à paramètres (``HeatTransfer``, ``PinchAnalysis``)
     - arguments **au constructeur** ``Object(...)``, puis ``calculate()``
     - ``PlateHeatTransfer.Object(orientation=…, Tp=…, Ta=…)``
   * - Fonctions (``CEE``, ``IPMVP``, ``Facture``…)
     - appel direct avec arguments nommés
     - ``calcul_CEE(fiche, …)``
   * - Solveur nodal (``Hydraulic.network``)
     - objet réseau, puis ``add_node`` / ``add_branch`` / ``solve()``
     - :doc:`004-hydraulic/resolution_circuit`

Variante exécutée : lire une signature sans ouvrir le code
----------------------------------------------------------

``inspect.signature`` donne les arguments acceptés et leurs valeurs par
défaut, y compris celles qui comptent (ici ``correlation='legacy'``, voir
:doc:`transfert_chaleur`).

.. code-block:: python

    # variante : lire la signature d'un point d'entrée sans ouvrir le code
    import inspect
    from HeatTransfer import PlateHeatTransfer
    from ThermodynamicCycles.Hydraulic.network import HydraulicNetwork
    from CEE.CEE import calcul_CEE

    for nom, objet in [("PlateHeatTransfer.Object", PlateHeatTransfer.Object),
                       ("HydraulicNetwork.add_node", HydraulicNetwork.add_node),
                       ("calcul_CEE", calcul_CEE)]:
        print(f"{nom}{inspect.signature(objet)}")

Sortie réelle :

.. code-block:: text

   PlateHeatTransfer.Object(orientation, Tp, Ta, W=None, L=None, H=None, Cp=1007, beta=0.0034, k=0.0261, mu=1.85e-05, rhoref=1.201, e=0.85, correlation='legacy')
   HydraulicNetwork.add_node(self, name, fixed_pressure=None, demand=0.0)
   calcul_CEE(fiche, return_details=False, date_engagement=None, bonification=None, parametres_bonification=None, **kwargs)

Cas limite refusé : un composant à ports réglé au constructeur
--------------------------------------------------------------

.. code-block:: python

    # à la suite : deux conventions selon la famille
    from ThermodynamicCycles.Source import Source

    print("Source.Object" + str(inspect.signature(Source.Object)))   # rien au constructeur
    s = Source.Object()
    print("réglages en attributs :", [a for a in ("fluid", "Ti_degC", "Pi_bar", "F") if hasattr(s, a)])
    try:
        Source.Object(fluid="water")                                   # pas d'argument accepté
    except TypeError as erreur:
        print("Refusé :", erreur)

Sortie réelle :

.. code-block:: text

   Source.Object()
   réglages en attributs : ['fluid', 'Ti_degC', 'Pi_bar', 'F']
   Refusé : Object.__init__() got an unexpected keyword argument 'fluid'

Pièges
------

* **Composant à ports : rien au constructeur.** ``Source.Object(fluid=…)`` est
  refusé ; on écrit ``s = Source.Object()`` puis ``s.fluid = "water"``.
* **Modèle à paramètres : tout au constructeur.** À l'inverse,
  ``PlateHeatTransfer.Object()`` sans ``orientation``, ``Tp``, ``Ta`` lève une
  ``TypeError``.
* **Les valeurs par défaut ne sont pas neutres** : lisez la signature avant un
  calcul (corrélation, émissivité, coefficients « legacy » de plusieurs
  modules hydrauliques).
* La vérification de l'installation (import de chaque famille) est dans
  :doc:`usage/section-6-autres`.
