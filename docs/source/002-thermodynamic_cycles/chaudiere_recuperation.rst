.. _chaudiere_recuperation:

Chaudière de récupération
=========================

.. figure:: ../images/scene_chaudiere_de_recuperation_dimensionnement_et_autre_regime_ganapathy_1991.svg
   :alt: Scène PyqtSimulator : une chaudière de récupération dimensionnée, puis calculée à un autre régime
   :align: center
   :width: 365px

   La scène livrée : la chaudière dimensionnée, puis la même chaudière avec d'autres gaz.

À quoi ça sert
--------------

Une chaudière de récupération produit de la vapeur avec les gaz chauds d'une turbine à gaz, d'un moteur ou d'un four. Les gaz
traversent un surchauffeur, un vaporiseur puis un économiseur. Choisissez la classe selon votre question :

.. list-table::
   :header-rows: 1
   :widths: 46 26 28

   * - Question
     - Classe
     - Résultat principal
   * - Combien de vapeur tirer de ces gaz, avec quelles surfaces ?
     - ``WasteHeatBoilerDesign``
     - ``steam_flow``, ``UA_evaporator``
   * - Que produit la chaudière existante quand les gaz changent ?
     - ``WasteHeatBoiler``
     - ``steam_flow``, ``T_gas_out``

Deux écarts de température fixent le dimensionnement :

* le **pincement** : gaz en sortie du vaporiseur moins saturation du ballon ;
* l'**approche** : saturation du ballon moins eau en sortie d'économiseur.

Exemple : dimensionner sur les gaz d'une turbine
------------------------------------------------

18,9 kg/s de gaz à 482 °C, vapeur à 32 bar et 343 °C :

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.WasteHeatBoiler import WasteHeatBoiler, WasteHeatBoilerDesign

   FUMEES = "HEOS::Nitrogen[0.75]&Oxygen[0.15]&Water[0.07]&CarbonDioxide[0.03]"   # fractions molaires

   def raccorder(ch, gaz_kg_s=18.9, gaz_C=482.0, ballon_bar=32.5, eau_C=115.6):
       """Gaz chauds à la pression atmosphérique ; eau alimentaire 1 bar au-dessus du ballon."""
       ch.FG_Inlet.fluid, ch.FG_Inlet.P, ch.FG_Inlet.F = FUMEES, 101325.0, gaz_kg_s
       ch.FG_Inlet.h = PropsSI("H", "P", 101325.0, "T", gaz_C + 273.15, FUMEES)
       ch.P_drum = ballon_bar * 1e5                      # pression ABSOLUE du ballon
       ch.Inlet.fluid, ch.Inlet.P = "Water", ch.P_drum + 1e5
       ch.Inlet.h = PropsSI("H", "P", ch.Inlet.P, "T", eau_C + 273.15, "Water")
       return ch

   d = raccorder(WasteHeatBoilerDesign.Object())
   d.pinch_design = 11.0                                 # pincement (K)
   d.approach_design = 5.5                               # approche (K)
   d.T_steam_design = 343.0 + 273.15                     # vapeur surchauffée à 343 °C
   d.dP_superheater = 0.48e5                             # perte de charge du surchauffeur (Pa)
   d.calculate()
   print(d.df.drop("Timestamp"))
   print(f"UA (kW/K) : surchauffeur {d.UA_superheater/1e3:.2f}, vaporiseur {d.UA_evaporator/1e3:.2f}, "
         f"économiseur {d.UA_economizer/1e3:.2f}")

Sortie réelle :

.. code-block:: text

                               WasteHeatBoilerDesign
   Vapeur produite (t/h)                    8.357893
   Température de vapeur (°C)                  343.0
   Eau alimentaire (t/h)                    8.525051
   Purge (t/h)                              0.167158
   Puissance récupérée (kW)              6078.637883
   Surchauffeur (kW)                      677.302396
   Vaporiseur (kW)                       4179.004328
   Économiseur (kW)                       1222.33116
   Gaz après surchauffeur (°C)            450.315539
   Gaz après vaporiseur (°C)              249.333923
   Gaz à la cheminée (°C)                 188.773089
   Pincement (K)                                11.0
   Approche (K)                                  5.5
   UA (kW/K) : surchauffeur 3.92, vaporiseur 61.52, économiseur 32.13

* **Vapeur produite** : 8,4 t/h pour 6,1 MW récupérés.
* **Cheminée** : 189 °C. C'est un **résultat** : on ne peut pas l'imposer avec un seul niveau de pression.
* **Eau alimentaire** : vapeur + purge. ``Inlet.F`` n'est pas lu.

Même chaudière, autres gaz
--------------------------

``behaviour()`` recopie les conductances et les débits de référence dans un ``WasteHeatBoiler``. Raccordez les nouveaux gaz et
calculez :

.. code-block:: python

   print("gaz               vapeur           cheminée   pincement   approche")
   for debit, T in ((18.9, 482.0), (20.8, 449.0), (13.0, 482.0), (18.9, 400.0), (18.9, 557.0)):
       b = raccorder(d.behaviour(), gaz_kg_s=debit, gaz_C=T)
       try:
           b.calculate()
       except ValueError as e:
           print(f"{debit:4.1f} kg/s, {T:3.0f} °C   refusé : {str(e).split(' ;')[0]}")
           continue
       print(f"{debit:4.1f} kg/s, {T:3.0f} °C   {3.6*b.steam_flow:5.2f} t/h à {b.T_steam-273.15:3.0f} °C   "
             f"{b.T_gas_out-273.15:4.0f} °C   {b.pinch:6.1f} K   {b.approach:7.1f} K")

Sortie réelle :

.. code-block:: text

   gaz               vapeur           cheminée   pincement   approche
   18.9 kg/s, 482 °C    8.36 t/h à 343 °C    189 °C     11.0 K       5.5 K
   20.8 kg/s, 449 °C    8.03 t/h à 334 °C    194 °C     10.7 K       1.4 K
   13.0 kg/s, 482 °C    5.80 t/h à 348 °C    185 °C      7.2 K       5.9 K
   18.9 kg/s, 400 °C   refusé : économiseur vaporisant : l'eau atteint la saturation (238.3 °C) avant sa sortie, titre 0.034
   18.9 kg/s, 557 °C   10.63 t/h à 360 °C    181 °C     13.7 K      14.6 K

* **Moins de gaz** : la vapeur suit le débit de gaz (−31 % pour 31 % de gaz en moins). Le pincement se resserre, car la surface
  devient plus généreuse.
* **Gaz moins chauds** : l'approche fond. À 400 °C, l'eau bout dans l'économiseur et le calcul est refusé.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 16 54

   * - Attribut
     - Défaut
     - Rôle
   * - ``FG_Inlet``
     - à saisir
     - Gaz : fluide ou mélange CoolProp, pression, enthalpie, débit (kg/s)
   * - ``Inlet``
     - à saisir
     - Eau alimentaire : pression au moins égale à celle du ballon, enthalpie
   * - ``P_drum``
     - à saisir
     - Pression **absolue** du ballon (Pa)
   * - ``pinch_design``
     - à saisir
     - Dimensionnement : pincement (K). 6 à 17 K pour des gaz de turbine et des tubes à ailettes ; 72 à 83 K pour des gaz de
       650 à 980 °C et des tubes nus (Ganapathy 1991, p. 211)
   * - ``approach_design``
     - ``None``
     - Dimensionnement : approche (K), 6 à 22 K puis 22 à 39 K pour les mêmes cas. Vide : pas d'économiseur.
   * - ``T_steam_design``
     - ``None``
     - Dimensionnement : température de vapeur (K). Vide : vapeur saturée, pas de surchauffeur.
   * - ``UA_superheater``, ``UA_evaporator``, ``UA_economizer``
     - à saisir
     - Chaudière existante : conductances (W/K). Vide : pas de surchauffeur, pas d'économiseur.
   * - ``F_gas_ref``, ``F_steam_ref``
     - ``None``
     - Chaudière existante : débits (kg/s) pour lesquels les ``UA`` sont donnés. Vides : ``UA`` constants.
   * - ``gas_factor_superheater``, ``gas_factor_evaporator``, ``gas_factor_economizer``
     - ``None``
     - Chaudière existante : propriétés du gaz au régime de référence, remplies par ``behaviour()``
   * - ``blowdown_ratio``
     - ``0.02``
     - Purge continue, rapportée au débit de vapeur
   * - ``heat_loss``
     - ``0.01``
     - Pertes, rapportées à la chaleur cédée par le gaz
   * - ``dP_superheater``, ``dP_gas``
     - ``0``
     - Pertes de charge imposées (Pa)

Autres résultats : ``Q_superheater``, ``Q_evaporator``, ``Q_economizer``, ``Q_total``, ``Q_loss`` (W), ``T_steam``,
``T_gas_superheater``, ``T_gas_evaporator``, ``T_gas_out``, ``T_sat`` (K), ``pinch``, ``approach``. ``Outlet`` porte la vapeur,
``Outlet_blowdown`` la purge et ``FG_Outlet`` les gaz refroidis.

Variantes : pincement, pression, approche
-----------------------------------------

.. code-block:: python

   # variante : pincement, pression du ballon et économiseur
   def dimensionner(pincement=11.0, approche=5.5, ballon_bar=32.5, vapeur_C=343.0):
       v = raccorder(WasteHeatBoilerDesign.Object(), ballon_bar=ballon_bar)
       v.pinch_design, v.approach_design = pincement, approche
       v.T_steam_design = None if vapeur_C is None else vapeur_C + 273.15
       v.calculate()
       return v

   print("cas                          vapeur   récupéré   cheminée   UA total")
   for nom, reglages in (
           ("pincement 6 K", dict(pincement=6.0)),
           ("pincement 11 K", {}),
           ("pincement 20 K", dict(pincement=20.0)),
           ("sans économiseur", dict(approche=None)),
           ("ballon à 10 bar, 343 °C", dict(ballon_bar=10.0)),
           ("ballon à 10 bar, saturée", dict(ballon_bar=10.0, vapeur_C=None))):
       v = dimensionner(**reglages)
       UA = (v.UA_superheater or 0) + v.UA_evaporator + (v.UA_economizer or 0)
       print(f"{nom:26s}  {3.6*v.steam_flow:5.2f} t/h  {v.Q_total/1e3:5.0f} kW   {v.T_gas_out-273.15:4.0f} °C   {UA/1e3:5.1f} kW/K")

   print("approche prévue   vapeur à 482 °C   vapeur à 400 °C   approche à 400 °C")
   for approche in (12.0, 16.0, 22.0):
       v = dimensionner(approche=approche)
       b = raccorder(v.behaviour(), gaz_C=400.0)
       b.calculate()
       print(f"{approche:9.0f} K {3.6*v.steam_flow:16.2f} t/h {3.6*b.steam_flow:12.2f} t/h {b.approach:13.1f} K")

Sortie réelle :

.. code-block:: text

   cas                          vapeur   récupéré   cheminée   UA total
   pincement 6 K                8.54 t/h   6206 kW    182 °C   117.7 kW/K
   pincement 11 K               8.36 t/h   6079 kW    189 °C    97.6 kW/K
   pincement 20 K               8.05 t/h   5850 kW    200 °C    76.9 kW/K
   sans économiseur             6.68 t/h   4856 kW    249 °C    65.3 kW/K
   ballon à 10 bar, 343 °C      9.03 t/h   6683 kW    159 °C    93.3 kW/K
   ballon à 10 bar, saturée    10.66 t/h   6799 kW    153 °C    98.7 kW/K
   approche prévue   vapeur à 482 °C   vapeur à 400 °C   approche à 400 °C
          12 K             8.24 t/h         5.68 t/h           0.9 K
          16 K             8.17 t/h         5.64 t/h           3.7 K
          22 K             8.06 t/h         5.58 t/h           8.3 K

* **Pincement** : passer de 11 à 6 K donne 2 % de vapeur en plus pour 21 % de conductance en plus. Comparez ce gain au prix
  de la surface.
* **Économiseur** : sans lui, la vapeur baisse de 20 % et la cheminée monte à 249 °C.
* **Pression** : à 10 bar, la même chaudière récupère 10 % de plus. Ne produisez pas à une pression plus haute que le besoin.
* **Approche** : prévoyez-la plus grande si les gaz peuvent refroidir. Avec 12 K au régime nominal, il ne reste
  que 0,9 K à 400 °C ; avec 22 K, il en reste 8.

Cas refusés
-----------

.. code-block:: python

   def gaz_froid():
       raccorder(d.behaviour(), gaz_C=230.0).calculate()

   def economiseur_trop_grand():
       b = raccorder(d.behaviour(), gaz_kg_s=11.3, gaz_C=327.0)
       b.UA_economizer *= 1.6
       b.calculate()

   essais = [
       ("gaz à 230 °C", gaz_froid),
       ("économiseur trop grand", economiseur_trop_grand),
       ("pincement nul", lambda: dimensionner(pincement=0.0)),
       ("vapeur à 500 °C", lambda: dimensionner(vapeur_C=500.0)),
       ("approche négative", lambda: dimensionner(approche=-1.0)),
   ]
   for nom, essai in essais:
       try:
           essai()
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   gaz à 230 °C : gaz à 230.0 °C, pas plus chaud que la saturation au ballon (238.3 °C) : pas de vapeur
   économiseur trop grand : économiseur vaporisant : l'eau atteint la saturation (238.3 °C) avant sa sortie, titre 0.250 ; augmenter l'approche au dimensionnement ou réduire UA_economizer
   pincement nul : pincement : valeur > 0 exigée (reçu 0.0) ; à 0, la surface serait infinie
   vapeur à 500 °C : croisement de températures au surchauffeur : gaz à 482.0 °C contre eau ou vapeur à 500.0 °C
   approche négative : économiseur vaporisant : approche négative (-1 K)

Après un refus, les résultats et les ports de sortie sont vides.

Pièges
------

* **Pression du ballon absolue.** Le manomètre lit environ 1 bar de moins.
* **Gaz en mélange.** Donnez les fractions **molaires** sur gaz humides. N'employez pas ``humid_gas_mixture`` : son cp est constant,
  8 % trop bas à 480 °C, ce qui fausse la vapeur produite.
* **Pas de brûleur.** Avec une postcombustion, saisissez les gaz **après** la flamme : température, débit et composition.
* **Point de rosée acide non contrôlé.** Si les gaz contiennent du soufre, vérifiez la température de cheminée et celle de l'eau
  alimentaire vous-même.
* **Conductance, pas surface.** ``UA`` est en W/K. Pour des m², divisez par le coefficient d'échange du constructeur.
* **Un seul niveau de pression**, sans désurchauffe ni soutirage de vapeur saturée.

Dans PyqtSimulator
------------------

Deux nœuds : **« Chaudière de récupération (existante) »** (op 791) et **« Chaudière de récupération (dimensionnement) »** (op 792),
pré-remplis avec l'exemple 1 de Ganapathy. Les raccords des gaz, de l'eau alimentaire et de la vapeur
sont dessinés au même point, à gauche du symbole. Après chaque liaison, vérifiez les températures d'entrée dans les résultats : les gaz
sont la première entrée, l'eau la seconde.

Scène livrée : :doc:`../interface/scenes/chaudiere_de_recuperation_dimensionnement_et_autre_regime_ganapathy_1991`.

.. admonition:: Validation : Ganapathy 1991 et 2003
   :class: validation

   **Source** : V. Ganapathy, *Waste Heat Boiler Deskbook*, 1991, ch. 4 p. 210 à 239 ; *Industrial Boilers and Heat Recovery Steam
   Generators*, 2003, Q8.34 et Q8.35a. Valeurs reprises du test ``test/Reference/test_vb125_waste_heat_boiler.py`` de la bibliothèque.

   .. list-table:: Débit de vapeur (lb/h) et température de cheminée (°F)
      :header-rows: 1
      :widths: 48 18 18 16

      * - Cas
        - Publié
        - Modèle
        - Écart sur la vapeur
      * - Dimensionnement, exemple 1 (fig. 4-2 p. 215)
        - 18 610 ; 372
        - 18 425 ; 372
        - −1,0 %
      * - Même chaudière, gaz à 840 °F (fig. 4-3 p. 219)
        - 17 822 ; 381
        - 17 685 ; 382
        - −0,8 %
      * - Même chaudière, postcombustion à 1 035 °F (fig. 4-4 p. 219)
        - 25 963 ; 362
        - 25 890 ; 362
        - −0,3 %
      * - Exemple 2, vapeur saturée (fig. 4-7 p. 232)
        - 22 779 ; 327
        - 22 547 ; 327
        - −1,0 %
      * - Exemple 2 avec feu, gaz à 1 289 °F
        - 40 029 ; 315
        - 39 967 ; 315
        - −0,2 %
      * - Exemple 2 avec feu, gaz à 1 714 °F
        - 60 128 ; 310
        - 60 245 ; 311
        - +0,2 %
      * - Exemple 3 (fig. 4-13 p. 239)
        - 80 085 ; 374
        - 79 540 ; 374
        - −0,7 %
      * - 2003, Q8.34, dimensionnement
        - 25 000 ; 299
        - 24 743 ; 300
        - −1,0 %
      * - 2003, Q8.35a, autre régime
        - 25 310 ; 301
        - 24 767 ; 301
        - −2,1 %

   **Ce que disent les chiffres.** Les températures de cheminée sont retrouvées à 1 °F près. La vapeur est un peu plus basse au
   dimensionnement, car la source prend un cp des fumées légèrement plus élevé. Dans Q8.35a, elle le garde constant : c'est le plus
   grand écart.

Voir aussi
----------

* :doc:`centrale_vapeur` : dégazeur, chaudière à combustible et condenseur ;
* :doc:`cheminee_four_economiseur` : économiseur sur les fumées d'une chaudière ;
* :doc:`melangeur_flash_stockage` : détendre la purge dans un ballon de flash ;
* :doc:`combustion_moteurs` : température des gaz d'une turbine ou d'un moteur.
