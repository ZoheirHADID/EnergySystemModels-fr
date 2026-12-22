Sécheurs d'air comprimé et séchoir de produit
=============================================

À quoi ça sert
--------------

Choisissez d'abord selon ce que vous séchez :

- **vous séchez l'air comprimé** d'un réseau, pour éviter l'eau dans les conduites et
  les outils : prenez un sécheur de ``ThermodynamicCycles.AirDryer`` ;
- **vous séchez un produit** (feuille, poudre, granulé) avec de l'air chaud : prenez
  ``ThermodynamicCycles.ProcessDryer.ConvectiveDryer``.

Pour l'air comprimé, le point de rosée sous pression demandé décide du sécheur :

.. list-table::
   :header-rows: 1
   :widths: 34 26 40

   * - Point de rosée sous pression
     - Classe ISO 8573-1 (eau)
     - Classe à utiliser
   * - +3 °C, +7 °C, +10 °C
     - 4, 5, 6
     - ``RefrigeratedDryer`` : l'air est refroidi, l'eau condense.
   * - −20 °C, −40 °C, −70 °C
     - 3, 2, 1
     - ``AdsorptionDryer`` : l'eau est fixée sur un dessiccant, à régénérer.

Les trois classes font un **bilan** : puissances, débits, eau retirée. Elles ne
dimensionnent pas l'appareil. Pour le séchage par atomisation d'un liquide
(``SprayDryer``), voir :doc:`dessalement_evaporation`.

Exemple
-------

Sécher l'air comprimé
~~~~~~~~~~~~~~~~~~~~~

0,5 kg/s d'air sec, saturé à 35 °C sous 8 bar absolus. Le sécheur frigorifique vise
+3 °C ; le sécheur à adsorption vise −40 °C, avec ses quatre modes de régénération.

.. code-block:: python

   from AHU.air_humide import air_humide
   from ThermodynamicCycles.AirDryer import AdsorptionDryer, RefrigeratedDryer
   from ThermodynamicCycles.AirDryer.RefrigeratedDryer import etat_air

   P = 8e5                                                # Pa absolus, soit 7 bar effectifs
   w = air_humide.Air_w(T_db=35.0, RH=100, P=P)           # g/kg air sec, air saturé
   air = etat_air(35.0, w, P, 0.5)                        # °C, g/kg, Pa, kg/s d'air sec

   frigo = RefrigeratedDryer.Object()
   frigo.Inlet = air
   frigo.PDP_C = 3.0                                      # point de rosée sous pression
   frigo.calculate()

   print(f"débit traité : {frigo.F_FAD_ls:.0f} l/s d'air libre")
   print(f"frigorifique : classe {frigo.classe_iso8573}, {frigo.condensate_kg_h:.1f} kg/h de condensats")
   print(f"  évaporateur {frigo.Q_evap_kW:.1f} kW, récupérateur {frigo.Q_recup_kW:.1f} kW")
   print(f"  électricité {frigo.P_el_kW:.1f} kW, chaleur rejetée {frigo.Q_rejet_kW:.1f} kW")
   print(f"  sortie {frigo.T_out:.0f} °C, {frigo.RH_out:.0f} % HR, {frigo.Outlet.P / 1e5:.2f} bar")

   for mode in ("heatless", "heated_purge", "blower", "heat_of_compression"):
       ads = AdsorptionDryer.Object()
       ads.Inlet = air
       ads.PDP_C = -40.0
       ads.regeneration = mode
       ads.calculate()
       print(f"{mode:20s} classe {ads.classe_iso8573}, purge {ads.purge_FAD_ls:4.1f} l/s, "
             f"purge {ads.P_purge_kW:5.2f} kW + élec. {ads.P_el_kW:4.2f} kW = {ads.P_total_kW:5.2f} kW")

Sortie réelle :

.. code-block:: text

   débit traité : 421 l/s d'air libre
   frigorifique : classe 4, 6.9 kg/h de condensats
     évaporateur 12.4 kW, récupérateur 8.6 kW
     électricité 4.8 kW, chaleur rejetée 17.2 kW
     sortie 20 °C, 32 % HR, 7.91 bar
   heatless             classe 2, purge 73.6 l/s, purge 26.51 kW + élec. 0.00 kW = 26.51 kW
   heated_purge         classe 2, purge 33.7 l/s, purge 12.12 kW + élec. 7.76 kW = 19.88 kW
   blower               classe 2, purge  0.0 l/s, purge  0.00 kW + élec. 15.90 kW = 15.90 kW
   heat_of_compression  classe 2, purge  0.0 l/s, purge  0.00 kW + élec. 0.05 kW =  0.05 kW

Ne visez −40 °C que si l'usage l'exige : le sécheur sans chauffage (``heatless``)
consomme ici 26,5 kW, contre 4,8 kW pour le frigorifique. L'essentiel est de l'air
comprimé perdu en purge.

Sécher un produit
~~~~~~~~~~~~~~~~~

100 kg/h de feuille à 20 % d'eau, séchée à 1 % par 1 000 kg/h d'air chauffé à 170 °C
(Perry 2008, exemple 15).

.. code-block:: python

   from AHU.air_humide import air_humide
   from ThermodynamicCycles.ProcessDryer import ConvectiveDryer

   sechoir = ConvectiveDryer.Object()
   sechoir.mode = "temperature_sortie"                    # débit d'air connu
   sechoir.Inlet.w = 10.0                                 # g/kg air sec
   sechoir.Inlet.h = air_humide.Air_h(T_db=20.0, w=10.0)  # kJ/kg air sec
   sechoir.Inlet.F = 1000 / 3600                          # kg/s d'air humide
   sechoir.F_produit_kg_s = 100 / 3600
   sechoir.x_eau_in, sechoir.x_eau_out = 0.20, 0.01       # base humide
   sechoir.cp_solide_J_kgK = 2500.0
   sechoir.T_produit_in_degC, sechoir.T_produit_out_degC = 20.0, 90.0
   sechoir.T_air_sechoir_degC = 170.0
   sechoir.calculate()

   print(f"eau évaporée {sechoir.E_kg_s * 3600:.1f} kg/h, produit sorti {sechoir.F_produit_sec_kg_s * 3600:.1f} kg/h")
   print(f"air sorti à {sechoir.T_air_out_degC:.1f} °C, {sechoir.w_air_out_gkg:.1f} g/kg, {sechoir.RH_out_pct:.1f} % HR")
   print(f"réchauffeur {sechoir.Q_rechauffeur_kW:.1f} kW, soit {sechoir.consommation_kJ_kg:.0f} kJ/kg d'eau évaporée")

Sortie réelle :

.. code-block:: text

   eau évaporée 19.2 kg/h, produit sorti 80.8 kg/h
   air sorti à 106.5 °C, 29.4 g/kg, 3.6 % HR
   réchauffeur 42.3 kW, soit 7929 kJ/kg d'eau évaporée

L'air sort à 106 °C et presque sec : une grande part de la chaleur part au rejet. La
variante plus bas chiffre le recyclage.

Paramètres à personnaliser
--------------------------

Air d'entrée
~~~~~~~~~~~~

``Inlet`` est un port d'air humide (:doc:`../003-ahu_modules/composant_airport`). Pour
l'air comprimé, ``etat_air(T_C, w_gkg, P, F_dry)`` le construit : température (°C),
humidité absolue (g/kg d'air sec), pression **absolue** (Pa), débit d'air **sec** (kg/s).

``RefrigeratedDryer.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``PDP_C``
     - point de rosée sous pression visé (°C) ; défaut 3.
   * - ``T_out_C``
     - température de sortie de l'air réchauffé par le récupérateur (°C) ; défaut 20.
   * - ``eps_recup``
     - efficacité du récupérateur air/air, de 0 à 1. Renseignée, elle remplace
       ``T_out_C``.
   * - ``COP``
     - COP du groupe froid. Vide : 5,1 kW pour 450 l/s d'air libre (Atlas Copco 2015,
       p. 117), au prorata du débit.
   * - ``dP_bar``
     - perte de charge (bar) ; défaut 0,09.

``AdsorptionDryer.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Attribut
     - Rôle
   * - ``PDP_C``
     - point de rosée sous pression visé (°C) ; défaut −40.
   * - ``regeneration``
     - ``"heatless"`` : purge d'air sec, sans chauffage (défaut) ;
       ``"heated_purge"`` : purge chauffée ; ``"blower"`` : air ambiant chauffé et
       soufflé ; ``"heat_of_compression"`` : chaleur du compresseur, tambour rotatif.
   * - ``purge_fraction``
     - purge, en fraction de la capacité. Vide : 0,175 (``heatless``), 0,08
       (``heated_purge``), 0 pour les deux autres.
   * - ``F_nominal_kg_s``
     - capacité du sécheur, en air humide (kg/s). Vide : débit d'entrée.
   * - ``e_air_kWh_m3``
     - énergie pour comprimer 1 m³ d'air libre (kWh/m³) ; défaut 0,1.
   * - ``dP_bar``
     - perte de charge (bar) ; défaut 0, à renseigner.

``ConvectiveDryer.Object``
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Attribut
     - Rôle
   * - ``mode``
     - ``"debit"`` (défaut) : ``T_air_sortie_degC`` est imposée, le débit d'air est
       calculé ; ``"temperature_sortie"`` : ``Inlet.F`` est imposé, la température de
       sortie est calculée.
   * - ``F_produit_kg_s``
     - débit de produit **humide** en entrée (kg/s).
   * - ``x_eau_in``, ``x_eau_out``
     - teneur en eau en entrée et en sortie, **base humide** (0 à 1).
   * - ``cp_solide_J_kgK``
     - chaleur massique du solide **sec** (J/(kg·K)).
   * - ``T_produit_in_degC``, ``T_produit_out_degC``
     - températures du produit (°C).
   * - ``T_air_sechoir_degC``
     - température de l'air après le réchauffeur (°C).
   * - ``recyclage``
     - ``"taux"`` (défaut), avec ``taux_recyclage`` de 0 à moins de 1 ;
       ``"humidite"``, avec ``w_air_sechoir_gkg``, l'humidité voulue à l'entrée du
       séchoir (g/kg d'air sec).
   * - ``Q_pertes_W``
     - pertes thermiques du séchoir (W) ; défaut 0.

Variantes
---------

Air comprimé : données constructeur et charge partielle
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from AHU.air_humide import air_humide
   from ThermodynamicCycles.AirDryer import AdsorptionDryer, RefrigeratedDryer
   from ThermodynamicCycles.AirDryer.RefrigeratedDryer import etat_air

   P = 8e5
   w = air_humide.Air_w(T_db=35.0, RH=100, P=P)

   # variante : COP et efficacité du récupérateur donnés par le constructeur
   frigo = RefrigeratedDryer.Object()
   frigo.Inlet = etat_air(35.0, w, P, 0.5)
   frigo.COP, frigo.eps_recup = 3.0, 0.7
   frigo.calculate()
   print(f"COP 3, récupérateur 0,7 : sortie {frigo.T_out:.1f} °C, évaporateur {frigo.Q_evap_kW:.1f} kW, "
         f"électricité {frigo.P_el_kW:.1f} kW")

   # variante : sécheur à adsorption chargé à moitié
   ads = AdsorptionDryer.Object()
   ads.Inlet = etat_air(35.0, w, P, 0.25)                 # la moitié du débit
   ads.F_nominal_kg_s = 0.5 * (1 + w / 1000)              # capacité, en air humide
   ads.calculate()
   print(f"demi-charge : purge {ads.purge_FAD_ls:.1f} l/s sur {ads.F_FAD_ls:.0f} l/s traités, "
         f"soit {100 * ads.purge_FAD_ls / ads.F_FAD_ls:.0f} %")

   # Cas refusés
   try:
       frigo.Inlet = etat_air(2.0, 0.3, P, 0.5)           # air plus froid que la consigne
       frigo.calculate()
   except ValueError as e:
       print("refusé :", e)
   try:
       ads.Inlet = etat_air(35.0, w, P, 0.08)             # débit inférieur à la purge
       ads.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   COP 3, récupérateur 0,7 : sortie 25.4 °C, évaporateur 9.7 kW, électricité 3.2 kW
   demi-charge : purge 73.6 l/s sur 210 l/s traités, soit 35 %
   refusé : Sécheur frigorifique : air d'entrée à 2.0 °C, sous la PDP visée 3.0 °C
   refusé : Sécheur par adsorption : purge supérieure ou égale au débit traité

À demi-charge, la purge ne baisse pas : elle passe de 17,5 à 35 % du débit traité.
Renseignez ``F_nominal_kg_s`` dès que le sécheur est surdimensionné, sinon ce
gaspillage n'apparaît pas.

Produit : recycler l'air
~~~~~~~~~~~~~~~~~~~~~~~~

Le même séchoir, avec une sortie d'air imposée à 106 °C.

.. code-block:: python

   from AHU.air_humide import air_humide
   from ThermodynamicCycles.ProcessDryer import ConvectiveDryer


   def secher(**reglages):
       s = ConvectiveDryer.Object()                       # mode "debit" par défaut
       s.Inlet.w = 10.0
       s.Inlet.h = air_humide.Air_h(T_db=20.0, w=10.0)
       s.F_produit_kg_s, s.x_eau_in, s.x_eau_out = 100 / 3600, 0.20, 0.01
       s.cp_solide_J_kgK = 2500.0
       s.T_produit_in_degC, s.T_produit_out_degC = 20.0, 90.0
       s.T_air_sechoir_degC, s.T_air_sortie_degC = 170.0, 106.0
       for nom, valeur in reglages.items():
           setattr(s, nom, valeur)
       s.calculate()
       return s


   # variante : sortie d'air imposée à 106 °C, part d'air recyclée croissante
   for r in (0.0, 0.5, 0.7, 0.9):
       s = secher(taux_recyclage=r)
       print(f"recyclage {r:.0%} : air neuf {s.Ga_neuf_kg_s * 3600:4.0f} kg/h, sortie {s.w_air_out_gkg:5.1f} g/kg, "
             f"réchauffeur {s.Q_rechauffeur_kW:.1f} kW, {s.consommation_kJ_kg:.0f} kJ/kg")

   # Cas refusés
   for reglages in ({"taux_recyclage": 1.0},
                    {"T_air_sortie_degC": 175.0},
                    {"T_air_sechoir_degC": 80.0, "T_air_sortie_degC": 25.0}):
       try:
           secher(**reglages)
       except ValueError as e:
           print("refusé :", e)

Sortie réelle :

.. code-block:: text

   recyclage 0% : air neuf  982 kg/h, sortie  29.5 g/kg, réchauffeur 41.9 kW, 7866 kJ/kg
   recyclage 50% : air neuf  474 kg/h, sortie  50.5 g/kg, réchauffeur 29.5 kW, 5531 kJ/kg
   recyclage 70% : air neuf  270 kg/h, sortie  81.0 g/kg, réchauffeur 24.5 kW, 4597 kJ/kg
   recyclage 90% : air neuf   67 kg/h, sortie 297.0 g/kg, réchauffeur 19.5 kW, 3663 kJ/kg
   refusé : ConvectiveDryer : taux_recyclage = 1 ; sans air neuf (>= 1), l'eau évaporée ne sort pas.
   refusé : ConvectiveDryer : aucun débit d'air ne ferme le bilan entre 170.0 et 175.0 °C ; l'air doit se refroidir en cédant la chaleur du séchage.
   refusé : ConvectiveDryer : air de sortie au-delà de la saturation (25.0 °C, 27.6 g/kg) : augmenter le débit ou la température d'air, ou réduire le recyclage.

Recycler 70 % de l'air réduit ici la chaleur de 42 %. L'air du séchoir devient plus
humide, donc le séchage plus lent : vérifiez la durée avec le fournisseur, la classe
ne la calcule pas.

Pièges
------

- **Pression absolue.** 7 bar effectifs s'écrivent ``8e5`` Pa.
- **Point de rosée sous pression ou atmosphérique.** Ce ne sont pas les mêmes valeurs :
  +2 °C sous 8 bar absolus équivaut à environ −22 °C à la pression atmosphérique
  (``T_dp_atm``). Comparez les offres sur la même base.
- **Le point de rosée est supposé tenu.** Un sécheur sous-dimensionné ou un dessiccant
  usé ne se voit pas dans le résultat. ``classe_iso8573`` est la classe de la consigne.
- **Purge trop faible.** Sans chauffage, un avertissement s'affiche si la purge est
  inférieure à ``purge_min_fraction`` (12 % dans l'exemple) : le point de rosée ne serait
  pas tenu. Ce minimum suppose une purge à la température d'entrée ; une purge chauffée, à
  8 %, peut descendre dessous et n'est pas contrôlée.
- **Débit disponible.** Avec une purge, ``Outlet.F`` est inférieur au débit d'entrée.
  Le compresseur doit fournir les deux.
- **Chaleur de compression.** Les 0,05 kW affichés ne couvrent que l'entraînement du
  tambour. La classe ne vérifie pas que le compresseur fournit assez de chaleur.
- **Sécheur frigorifique à 0 °C ou moins** : la classe refuse, l'eau gèlerait dans
  l'évaporateur. Passez à l'adsorption.
- **Très bas points de rosée** : l'humidité absolue est arrondie. À −70 °C, ``w_out``
  vaut 0 et ``T_dp_atm`` reste vide.
- **Base humide.** Une teneur donnée en kg d'eau par kg de produit sec, X, se convertit
  par x = X / (1 + X).
- **Séchoir : ce qui n'est pas calculé.** Durée de séchage, longueur ou surface, eau
  liée au produit, puissance des ventilateurs.

Validation
----------

Tests ``test/ThermodynamicCycles/AirDryer/test_air_dryer_atlas_copco.py`` et
``test/Reference/test_perry_2008_secheur_convectif.py`` de la bibliothèque. Ouvrages :
Atlas Copco, *Compressed Air Manual*, 8e éd. (2015) ; Perry et Green, *Perry's Chemical
Engineers' Handbook*, 8e éd. (2008).

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Grandeur
     - Calculé
     - Publié
     - Écart
   * - Atlas Copco, § 5.4.1 p. 118 : condensats, frigorifique à +6 °C
     - 7,74 g/s
     - 7,6 g/s
     - +1,9 %
   * - Atlas Copco, § 2.4.1 p. 44 : +2 °C sous 7 bar effectifs, ramené à l'atmosphère
     - −21,5 °C
     - −23 °C
     - +1,5 K
   * - Atlas Copco, § 2.4.1 p. 44 : eau à retirer, 200 l/s
     - 9,95 kg/h
     - ≈ 10 l/h
     - −0,5 %
   * - Atlas Copco, § 5.3.5 p. 117 : chaleur rejetée, frigorifique
     - 22,9 kW
     - 14,1 kW
     - **+62 %**
   * - Perry, ex. 15 p. 12-26 à 12-28 : eau évaporée
     - 19,19 kg/h
     - 19,2 kg/h
     - < 0,1 %
   * - Même exemple, humidité de l'air sorti
     - 29,38 g/kg
     - 29,4 g/kg
     - < 0,1 %
   * - Même exemple, température de l'air sorti
     - 106,5 °C
     - 106 °C
     - +0,5 K
   * - Perry, ex. 6 p. 12-12 et 12-13 : air sec, séchoir à recyclage
     - 10 098 lb/h
     - 10 000 lb/h
     - +1,0 %
   * - Même exemple, débit volumique
     - 2 896 ft³/min
     - 2 850 ft³/min
     - +1,6 %
   * - Même exemple, part d'air rejetée
     - 0,2452
     - 0,247
     - −0,7 %
   * - Même exemple, réchauffeur
     - 143 980 Btu/h
     - 146 000 Btu/h
     - −1,4 %

D'où viennent les écarts :

- **Chaleur rejetée du sécheur frigorifique** : le manuel ne donne ni l'efficacité du
  récupérateur ni les conditions de référence de ses 14,1 kW. Le test suppose une
  entrée saturée à 40 °C et une sortie à 20 °C. Prenez la valeur du constructeur pour
  ventiler un local.
- **Condensats** : le manuel compte 0,4 g/s d'eau restant dans l'air, contre 0,36 g/s
  calculés, car il ne corrige pas le volume d'air de la température.
- **Perry, exemple 6** : la source lit ses humidités et ses enthalpies sur un diagramme.

Ce qui n'est pas validé :

- les puissances de l'évaporateur et du récupérateur du sécheur frigorifique : seuls
  leurs bilans sont vérifiés ;
- les purges et les énergies de l'adsorption : elles **reprennent** les ratios du manuel
  (p. 48-49), ce n'est pas une vérification indépendante ;
- la puissance du réchauffeur de l'exemple 15, et le gain du recyclage chiffré plus
  haut : ils découlent du bilan, sans valeur publiée comparée ;
- les normes ISO 8573-1 et ISO 7183 n'ont pas été consultées. Les classes viennent de
  leur reproduction par Atlas Copco (fig. 3:10, p. 73).

Dans PyqtSimulator
------------------

Trois nœuds reprennent ces classes : **Sécheur d'air frigorifique**, **Sécheur d'air à
adsorption** et **Séchoir convectif**. La scène *Secheur de feuille (Perry 2008 ex. 15)*,
dans *File > Exemples > Composants et utilités*, reprend l'exemple du séchage de produit.

Voir aussi
----------

- :doc:`centrale_air_comprime` — débit d'air libre, condensats et chaleur de la
  centrale ;
- :doc:`compressor` — la compression de l'air ;
- :doc:`dessalement_evaporation` — séchage par atomisation, évaporation ;
- :doc:`../003-ahu_modules/air_humide` — propriétés de l'air humide ;
- :doc:`../011-cee/industrie` — fiches CEE, dont le sécheur à adsorption.
