.. _convection_vent:

Vent sur une paroi extérieure
=============================

À quoi ça sert
--------------

Le vent refroidit une paroi. On prend souvent un coefficient d'échange constant, 25 W/m².K. Cette page calcule ce
coefficient à partir du vent, de la rugosité et de l'exposition. C'est utile pour :

* une paroi **peu isolée** : tôle, simple vitrage, four, cuve ;
* une année de simulation avec le vent de la météo.

Pour une paroi bien isolée, gardez la valeur constante : l'exemple montre que le vent n'y change presque rien.

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Vous calculez
     - Employez
   * - une paroi, à un moment donné
     - ``ExteriorSurfaceConvection``, dans un réseau thermique (:doc:`reseau_thermique`)
   * - un bâtiment, sur une année
     - ``ConvectionDOE2``, dans :doc:`../003-batiment/buildingrc`

Exemple : tôle nue et bardage isolé
-----------------------------------

.. code-block:: python

   from HeatTransfer.ExteriorConvection import vitesse_locale
   from HeatTransfer.ThermalNetwork import (Convection, ExteriorSurfaceConvection, FixedTemperature, Heat_connect,
                                            Radiation, Resistance, ThermalNetwork)

   def paroi(vent_meteo, R=0.0001, surface=100.0, terrain="campagne_plate", rugosite="moyennement_lisse",
             abrite=False, inclinaison=90):
       """Perte (W/m²) d'une paroi entre 18 °C dedans et 0 °C dehors. R en m².K/W."""
       vent = float(vitesse_locale(vent_meteo, 3.0, terrain))      # vent ramené à 3 m du sol, sur le site
       dehors, dedans = FixedTemperature(0), FixedTemperature(18)
       air = ExteriorSurfaceConvection(surface, vent, rugosite, inclinaison, leeward=abrite)
       rayonnement = Radiation(0.9, surface)                       # vers un environnement à 0 °C
       mur, interieur = Resistance(R / surface), Convection(7.7, surface)
       Heat_connect(dehors.port, air.port_b)
       Heat_connect(dehors.port, rayonnement.port_b)
       Heat_connect(air.port_a, mur.port_a)
       Heat_connect(rayonnement.port_a, mur.port_a)
       Heat_connect(mur.port_b, interieur.port_a)
       Heat_connect(interieur.port_b, dedans.port)
       assert ThermalNetwork(dehors).solve().status == "converged"
       return dedans.Q_W / surface, float(air.h)

   print("vent météo     tôle nue              bardage isolé, R = 4")
   for vent in (0, 2, 4, 8):
       (q1, h1), (q2, h2) = paroi(vent), paroi(vent, R=4.0)
       print(f"{vent} m/s       {q1:5.1f} W/m² (h {h1:4.1f})     {q2:4.2f} W/m² (h {h2:4.1f})")

Sortie réelle :

.. code-block:: text

   vent météo     tôle nue              bardage isolé, R = 4
   0 m/s        66.6 W/m² (h  2.8)     4.17 W/m² (h  1.2)
   2 m/s        80.1 W/m² (h  6.2)     4.26 W/m² (h  5.9)
   4 m/s        92.0 W/m² (h 10.9)     4.29 W/m² (h 10.8)
   8 m/s       105.2 W/m² (h 20.0)     4.32 W/m² (h 20.1)

``h`` est la part du vent seule ; le rayonnement s'y ajoute.

De 0 à 8 m/s, la tôle nue perd 58 % de plus. Le bardage isolé ne perd que 4 % de plus : c'est l'isolant qui limite la
perte, pas l'air.

.. figure:: ../images/001_convection_vent_paroi.svg
   :alt: Coefficient d'échange du vent et hausse de la perte selon le vent météo, tôle nue et bardage isolé
   :align: center
   :width: 652px

   Même montage que l'exemple (``ExteriorSurfaceConvection`` côté air, ``Resistance`` pour le mur), vent météo de 0 à
   10 m/s. À gauche, le ``h`` du vent seul passe de 2,8 à 24,5 W/m².K ; à 4 m/s il vaut 10,9 W/m².K, valeur de l'exemple.
   À droite, la perte de la tôle nue monte de 58 % à 8 m/s et de 64 % à 10 m/s ; celle du bardage isolé de 4 % au plus.
   Dès 2 m/s, le ``h`` est presque le même pour les deux parois : c'est la résistance du mur qui décide de l'effet du
   vent.

**Dans l'interface** : aucun nœud n'emploie directement ces classes.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Paramètre
     - Ce qu'il change
   * - ``wind_speed``
     - Vent **à la hauteur de la paroi** (m/s). Partez du vent météo avec ``vitesse_locale``.
   * - ``vitesse_locale(vent, hauteur, terrain)``
     - Terrains : ``campagne_plate``, ``campagne_boisee``, ``ville``, ``ocean``, ``zone_urbaine_industrielle_foret``.
   * - ``roughness``
     - De ``tres_lisse`` (verre) à ``tres_rugueux``.
   * - ``tilt_deg``
     - 0 : face vers le haut ; 90 : mur ; 180 : face vers le bas.
   * - ``leeward``
     - ``True`` si la paroi est du côté abrité. ``ConvectionDOE2`` le déduit de la direction du vent.
   * - ``h_rad_ext_W_m2K``
     - ``ConvectionDOE2`` : part du rayonnement, ajoutée à celle du vent.
   * - ``pluie``, ``t_humide_C``
     - ``ConvectionDOE2`` : heures de pluie (0 ou 1) et température humide de l'air.

Avec un fichier météo EPW lu par ``pvlib``, ``ConvectionDOE2.depuis_epw(donnees, terrain, h_rad_ext_W_m2K)`` remplit les
séries.

Variante : exposition, puis une année complète
----------------------------------------------

.. code-block:: python

   # variante 1 : la même tôle nue, vent météo de 4 m/s
   for nom, options in (("référence", {}), ("en ville", dict(terrain="ville")), ("côté abrité", dict(abrite=True)),
                        ("surface rugueuse", dict(rugosite="rugueux"))):
       q, h = paroi(4, **options)
       print(f"{nom:18s} h {h:4.1f} W/m².K   perte {q:.1f} W/m²")

   # variante 2 : une année, dans un bâtiment
   import math
   import numpy as np
   from Building.BuildingRC import BuildingRC
   from Building.convection_exterieure import ConvectionDOE2
   from Building.enveloppe import ParoiOrientee
   from HeatTransfer.CompositeWall import Object as CompositeWall

   T_ext = np.array([10 + 10 * math.sin(2 * math.pi * (h / 8760 - 0.25)) for h in range(8760)])

   def annee(isolant_m, vent=None, pluie=0.0):
       """Besoin de chauffage (kWh/an), quatre murs de 60 m². Sans vent : coefficient constant de 25 W/m².K."""
       murs = []
       for azimut in (0, 90, 180, 270):
           mur = CompositeWall(he=25.0, hi=7.7, Ti=18, Te=0, A=60.0)
           mur.add_layer(thickness=isolant_m, conductivity=0.04, capacite_volumique=5e4)
           murs.append(ParoiOrientee(mur=mur, azimut_deg=azimut, inclinaison_deg=90.0, absorptance=0.0, emissivite=0.0,
                                     rugosite="moyennement_lisse", hauteur_centre_m=3.0))
       convection = None if vent is None else ConvectionDOE2(
           vitesse_vent_m_s=np.full(8760, vent), direction_vent_deg=np.full(8760, 270.0), pluie=np.zeros(8760) + pluie,
           t_humide_C=T_ext - 2, terrain="campagne_plate", h_rad_ext_W_m2K=5.0)
       zone = BuildingRC(volume_m3=1200, t_ext_C=0.0, debit_renouv_m3h=0.0, t_consigne_C=18.0, parois=murs,
                         convection_exterieure=convection)
       return zone.simuler_annee(t_ext_horaire_C=T_ext)

   for isolant in (0.01, 0.10):
       print(f"isolant {isolant * 100:.0f} cm : constant {annee(isolant):.0f}   "
             f"vent 2 m/s {annee(isolant, 2.0):.0f}   vent 8 m/s {annee(isolant, 8.0):.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   référence          h 10.9 W/m².K   perte 92.0 W/m²
   en ville           h  4.9 W/m².K   perte 75.7 W/m²
   côté abrité        h  8.6 W/m².K   perte 86.9 W/m²
   surface rugueuse   h 15.0 W/m².K   perte 99.0 W/m²
   isolant 1 cm : constant 41416   vent 2 m/s 36876   vent 8 m/s 41050 kWh/an
   isolant 10 cm : constant 6512   vent 2 m/s 6386   vent 8 m/s 6503 kWh/an

* **Site** : en ville, le vent est freiné et la tôle perd 18 % de moins qu'en terrain plat.
* **Année, mur peu isolé** : par vent faible, le coefficient constant surestime le besoin de 12 %.
* **Année, mur isolé** : l'écart ne dépasse pas 2 %.

.. figure:: ../images/001_convection_vent_annee.svg
   :alt: Écart du besoin annuel de chauffage calculé avec ConvectionDOE2 au besoin calculé avec 25 W/m².K, selon le vent
   :align: center
   :width: 520px

   Fonction ``annee`` de la variante 2 (``ConvectionDOE2``, quatre ``ParoiOrientee`` de 60 m²), vent d'ouest constant
   de 0 à 8 m/s. Avec 1 cm d'isolant, le besoin passe de 33 258 kWh/an sans vent à 41 050 kWh/an à 8 m/s ; à 2 m/s,
   36 876 kWh/an, soit 11 % sous les 41 416 kWh/an du coefficient constant (qui surestime donc de 12 %). Avec 10 cm,
   l'écart reste entre −4,4 % (sans vent) et −0,1 % (8 m/s). Avec les 5 W/m².K de rayonnement, il faut environ 8 m/s
   de vent (``h`` 20,0 dans l'exemple) pour atteindre 25 W/m².K : le coefficient constant majore le besoin dès que le
   vent faiblit.

Cas limites refusés
-------------------

.. code-block:: python

   def essai(nom, calcul):
       try:
           print(nom, ":", calcul())
       except Exception as exc:
           print(f"{nom} : {str(exc)[:105]}")

   essai("rugosité inconnue", lambda: paroi(4, rugosite="béton"))
   essai("terrain inconnu", lambda: paroi(4, terrain="montagne"))
   essai("vent négatif", lambda: paroi(-4))
   essai("donnée manquante (999)", lambda: annee(0.10, vent=999.0))

   # accepté à tort : même durée de pluie, deux façons de l'écrire
   une_heure_sur_dix = (np.arange(8760) % 10 == 0) * 1.0
   print(f"sec {annee(0.10, 4.0):.0f}   une heure sur dix {annee(0.10, 4.0, une_heure_sur_dix):.0f}   "
         f"10 % de chaque heure {annee(0.10, 4.0, 0.1):.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   rugosité inconnue : Convection extérieure : rugosité 'béton' inconnue (tres_rugueux, rugueux, moyennement_rugueux, moyennemen
   terrain inconnu : terrain 'montagne' inconnu (campagne_plate, campagne_boisee, ville, ocean, zone_urbaine_industrielle_fore
   vent négatif : Convection extérieure : aire > 0, vent >= 0, inclinaison dans [0 ; 180].
   donnée manquante (999) : vitesse du vent hors de [0 ; 99] m/s (999 = donnee manquante en EPW)
   sec 6449   une heure sur dix 6597   10 % de chaque heure 7778 kWh/an

Pour la même durée de pluie, « 10 % de chaque heure » compte neuf fois plus de pertes supplémentaires que « une heure sur
dix ». Donnez **0 ou 1** pour chaque heure, jamais une fraction. Le défaut est signalé à la bibliothèque.

Pièges
------

* **Ne donnez pas le vent météo à la paroi.** Il est mesuré à 10 m, en terrain dégagé. En ville, à 3 m du sol, il en reste
  moins d'un tiers.
* **Ne comptez pas deux fois le rayonnement.** Les 25 W/m².K usuels le contiennent ; le ``h`` de cette page, non.
* **La rugosité est un réglage fragile.** Mirsadeghi et ses coauteurs (p. 143) jugent le modèle DOE-2 « moins conseillé » à
  cause de ce multiplicateur, d'effet inconnu (traduction).
* **Bâtiments bas.** Les essais d'origine portent sur des fenêtres d'un bâtiment bas. Toitures et immeubles sortent de ce
  domaine.

Contrôle : essais MoWiTT et autres formules
-------------------------------------------

.. code-block:: python

   from HeatTransfer.ExteriorConvection import h_cibs, h_doe2, h_mcadams, h_naturelle

   # vitre verticale 5 K plus chaude que l'air, centre à 3 m, terrain plat
   # essais MoWiTT : h = racine[(0,84 x 5^(1/3))² + (a V^b)²], V = vent à 10 m
   print("vent      au vent : essais  modèle      abrité : essais  modèle      McAdams   CIBS")
   for V in (2, 4, 8):
       essais = [((0.84 * 5 ** (1 / 3)) ** 2 + (a * V ** b) ** 2) ** 0.5 for a, b in ((2.38, 0.89), (2.86, 0.617))]
       local = float(vitesse_locale(V, 3.0, "campagne_plate"))
       modele = [h_doe2(h_naturelle(5, 0, 90), local, "tres_lisse", abrite) for abrite in (False, True)]
       print(f"{V} m/s {essais[0]:18.1f} {modele[0]:7.1f} {essais[1]:20.1f} {modele[1]:7.1f} "
             f"{h_mcadams(local, 'lisse'):12.1f} {h_cibs(local):6.1f}")

Sortie réelle :

.. code-block:: text

   vent      au vent : essais  modèle      abrité : essais  modèle      McAdams   CIBS
   2 m/s                4.6     5.7                  4.6     5.4         12.2   12.7
   4 m/s                8.3     9.9                  6.9     7.9         18.8   19.7
   8 m/s               15.2    18.0                 10.4    11.8         31.8   33.5

.. admonition:: Validation : essais MoWiTT, d'après Mirsadeghi et coauteurs
   :class: validation

   **Source** : M. Mirsadeghi, D. Cóstola, B. Blocken, J. L. M. Hensen, *Review of external convective heat transfer
   coefficient models in building energy simulation programs*, Applied Thermal Engineering 56 (2013) 134-151, éq. 30 et
   table 9 p. 141. Le modèle suit la documentation d'EnergyPlus 26.2, *Engineering Reference*, table 3.9 p. 103.
   **Montage** : vitre verticale, 5 K d'écart. L'article emploie le vent à 10 m et ses coefficients d'origine. Le modèle emploie
   le vent local et les coefficients d'EnergyPlus.

   .. list-table::
      :header-rows: 1
      :widths: 16 14 14 14 14 14 14

      * - Vent météo
        - Essais, au vent
        - Modèle
        - Écart
        - Essais, abrité
        - Modèle
        - Écart
      * - 2 m/s
        - 4.6
        - 5.7
        - +22 %
        - 4.6
        - 5.4
        - +17 %
      * - 4 m/s
        - 8.3
        - 9.9
        - +19 %
        - 6.9
        - 7.9
        - +14 %
      * - 8 m/s
        - 15.2
        - 18.0
        - +18 %
        - 10.4
        - 11.8
        - +13 %

   **Ce que disent les chiffres.** Le modèle donne 13 à 22 % de plus que la formule tirée des essais. McAdams et CIBS, deux
   formules plus anciennes, donnent 1,8 à 2,2 fois la valeur du modèle au vent.

   **Conclusion.** L'incertitude sur ce coefficient est forte, quelle que soit la formule. L'article relève jusqu'à 30 %
   d'écart sur le besoin de froid annuel d'un bâtiment simple (p. 149). La comparaison porte sur une formule ajustée aux
   essais, pas sur les mesures elles-mêmes. Rugosité, toitures et pluie ne sont pas contrôlées.

Voir aussi
----------

- :doc:`reseau_thermique` — assembler les couches d'une paroi ;
- :doc:`composite_wall_heat_transfer` — paroi avec coefficients constants ;
- :doc:`../003-batiment/buildingrc` — bâtiment complet.
