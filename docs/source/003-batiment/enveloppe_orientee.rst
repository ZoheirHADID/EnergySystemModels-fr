.. _enveloppe_orientee:

Bâtiment décrit paroi par paroi
===============================

À quoi ça sert
--------------

Calculer les besoins annuels de chaud et de froid d'une zone en donnant **chaque paroi** : ses couches, son orientation, sa
couleur. On peut ainsi comparer une toiture claire à une toiture foncée, déplacer un vitrage ou ajouter des murs lourds.

Trois classes décrivent l'enveloppe, et ``BuildingRC`` fait le calcul :

* ``ParoiOrientee`` : mur, toiture ou dalle ;
* ``MasseInterne`` : mur ou plancher à l'intérieur de la zone, qui stocke la chaleur ;
* ``Fenetre`` : vitrage orienté.

Si toutes vos façades ont la même composition, :doc:`avant_projet` demande moins de saisie.

Exemple : un atelier en bardage
-------------------------------

.. code-block:: python

   import numpy as np
   import pandas as pd
   import pvlib
   from Building.BuildingRC import BuildingRC, Fenetre
   from Building.enveloppe import MasseInterne, ParoiOrientee
   from Building.meteo import TemperatureExterieure
   from HeatTransfer.CompositeWall import Object as CompositeWall

   # météo fabriquée pour l'exemple : remplacez-la par un fichier EPW (voir plus bas)
   heures = pd.date_range("2025-01-01", periods=8760, freq="h", tz="Etc/GMT-1")
   milieu = heures + pd.Timedelta(minutes=30)
   t_ext = np.array(TemperatureExterieure(0.5, 7.0, 15.0, 27.0).t_horaire_C)
   lieu = pvlib.location.Location(45.7, 4.9, "Etc/GMT-1", 200.0)
   ghi = 0.6 * lieu.get_clearsky(milieu, model="haurwitz")["ghi"].to_numpy()
   soleil = pvlib.irradiance.erbs(ghi, lieu.get_solarposition(milieu)["zenith"].to_numpy(), milieu.dayofyear)
   meteo = pd.DataFrame({"temp_air": t_ext, "ghi": ghi, "dni": np.asarray(soleil["dni"]), "dhi": np.asarray(soleil["dhi"]),
                         "ghi_infrared": 5.67e-8 * (t_ext + 273.15 - 12) ** 4}, index=heures)

   # matériau : conductivité W/m.K, capacité volumique J/m³.K (masse volumique x chaleur massique)
   TOLE, ISOLANT, BETON = (50.0, 7800 * 480), (0.035, 30 * 1000), (1.75, 2300 * 920)

   def couches(surface, *liste, he=25.0):
       """Couches de l'extérieur vers l'intérieur : (épaisseur en m, matériau). hi = convection seule."""
       mur = CompositeWall(he=he, hi=3.0, A=surface)
       for epaisseur, (conductivite, capacite) in liste:
           mur.add_layer(epaisseur, conductivity=conductivite, capacite_volumique=capacite)
       return mur

   def atelier(vitrage=180, toit=0.8, masses=None, climatise=True, fenetre=None):
       """Atelier de 200 m² en bardage, 20 m² de vitrage sur une façade (azimut : nord 0, est 90, sud 180, ouest 270)."""
       parois = [ParoiOrientee(couches(40 if azimut == vitrage else 60, (0.001, TOLE), (0.10, ISOLANT), (0.001, TOLE)),
                               azimut_deg=azimut, inclinaison_deg=90, absorptance=0.6, emissivite=0.9)
                 for azimut in (0, 90, 180, 270)]
       parois.append(ParoiOrientee(couches(200, (0.001, TOLE), (0.12, ISOLANT), (0.001, TOLE)),
                                   azimut_deg=0, inclinaison_deg=0, absorptance=toit, emissivite=0.9))
       parois.append(ParoiOrientee(couches(200, (0.10, ISOLANT), (0.15, BETON), he=1000.0),       # dalle, sol à 12 °C
                                   azimut_deg=0, inclinaison_deg=180, absorptance=0.0, temperature_imposee_C=12.0))
       zone = BuildingRC(volume_m3=800, t_ext_C=0.0, parois=parois, masses_internes=masses,
                         fenetres=[fenetre or Fenetre(20.0, 1.6, azimut_deg=vitrage, inclinaison_deg=90, facteur_g=0.6)],
                         debit_renouv_m3h=400, apports_internes_W=1000, t_consigne_C=19.0, t_consigne_froid_C=26.0,
                         h_rad_int_W_m2K=5.0, fraction_convective_solaire=0.0)
       zone.calculer_ensoleillement(meteo, 45.7, 4.9, 200.0, albedo=0.2, decalage_position_min=30, modele_ciel="perez")
       zone.simuler_annee(jours_prechauffage=30, froid_actif=None if climatise else [False] * 8760)
       return zone

   def ligne(nom, z):
       print(f"{nom:22s} chauffage {z.besoin_annuel_chauffage_kWh:6.0f} kWh, {z.puissance_max_chauffage_W / 1000:.1f} kW   "
             f"froid {z.besoin_annuel_froid_kWh:4.0f} kWh, {z.puissance_max_froid_W / 1000:.1f} kW")

   ligne("vitrage au sud", atelier())

Sortie réelle :

.. code-block:: text

   vitrage au sud         chauffage   9593 kWh, 4.7 kW   froid  849 kWh, 2.4 kW

Ce sont des **besoins**, pas des consommations.

**Avec une vraie météo** : ``meteo, site = lire_meteo_epw("mon_fichier.epw")``, du module ``Building.avant_projet``. Reportez
la latitude, la longitude et l'altitude du site dans ``calculer_ensoleillement``.

**Dans l'interface** : nœud « Volume de bâtiment », mode « Avant-projet orienté (météo EPW) », avec la saisie simplifiée de
:doc:`avant_projet`.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Paramètre
     - Ce qu'il change
   * - ``azimut_deg``, ``inclinaison_deg``
     - Nord 0, est 90, sud 180, ouest 270. Toiture plate 0, mur 90, dalle 180.
   * - ``absorptance``
     - Part du soleil absorbée par la face extérieure, de 0 à 1 : sa couleur.
   * - ``emissivite``
     - Rayonnement vers le ciel. À 0, il est ignoré.
   * - ``temperature_imposee_C``
     - La face extérieure voit cette température : sol, local voisin.
   * - ``he``, ``hi`` du mur
     - Échanges extérieur et intérieur (W/m².K). ``hi`` : convection seule.
   * - ``deux_faces``
     - ``MasseInterne`` : ``True`` pour un mur entièrement dans la zone ; ``False`` pour un mur mitoyen, à décrire sur la
       moitié de son épaisseur.
   * - ``h_rad_int_W_m2K``
     - Rayonnement entre les faces intérieures.
   * - ``transmission_solaire``, ``modificateur_angle``
     - ``Fenetre`` : part de g transmise en rayonnement, table d'angle. Déduites de U et g par ``Building.vitrage``.
   * - ``fraction_convective_solaire``
     - Part du soleil entrant qui chauffe l'air tout de suite. Le reste chauffe les parois.
   * - ``jours_prechauffage``
     - Jours simulés avant le 1er janvier, pour mettre les murs en température.

Variante : orientation, couleur, inertie
----------------------------------------

.. code-block:: python

   # variante 1 : orientation du vitrage et couleur du toit
   ligne("vitrage au nord", atelier(vitrage=0))
   ligne("vitrage à l'ouest", atelier(vitrage=270))
   ligne("toit clair", atelier(toit=0.3))

   # variante 2 : 150 m² de murs intérieurs en béton de 20 cm
   refends = [MasseInterne(couches(150, (0.20, BETON), he=3.0), deux_faces=True)]
   ligne("murs intérieurs lourds", atelier(masses=refends))

   # sans climatisation : température la plus haute de l'année
   for nom, masses in (("léger", None), ("avec murs lourds", refends)):
       print(f"sans climatisation, {nom} : {max(atelier(masses=masses, climatise=False).t_zone_horaire_C):.1f} °C au plus chaud")

Sortie réelle :

.. code-block:: text

   vitrage au nord        chauffage  11732 kWh, 4.8 kW   froid  325 kWh, 1.5 kW
   vitrage à l'ouest      chauffage  10954 kWh, 4.8 kW   froid  982 kWh, 2.9 kW
   toit clair             chauffage   9950 kWh, 4.7 kW   froid  480 kWh, 1.8 kW
   murs intérieurs lourds chauffage   9422 kWh, 4.6 kW   froid  480 kWh, 1.9 kW
   sans climatisation, léger : 29.2 °C au plus chaud
   sans climatisation, avec murs lourds : 27.8 °C au plus chaud

* **Vitrage** : au nord, le chauffage augmente de 22 %. À l'ouest, la pointe de froid est la plus forte.
* **Toit clair** : le besoin de froid baisse de 43 %, mais le chauffage augmente de 4 %. En kWh, les deux se compensent
  ici : l'intérêt dépend du climat et du prix de chaque énergie.
* **Murs lourds** : le froid baisse aussi de 43 %, et le chauffage de 2 %. Sans climatisation, ils retirent 1,4 K au plus
  chaud.

.. figure:: ../images/003_masse_interne_surface.svg
   :alt: Besoin de froid annuel et température maximale sans climatisation de l'atelier selon la surface de murs intérieurs en béton
   :align: center
   :width: 652px

   Atelier de l'exemple, vitrage au sud, avec 0 à 300 m² de murs intérieurs en béton de 20 cm (``MasseInterne``,
   ``deux_faces=True``). À gauche, le besoin de froid climatisé ; à droite, la température la plus haute sans
   climatisation. Les points à 0 et 150 m² redonnent la sortie : 849 kWh et 29,2 °C, 480 kWh et 27,8 °C. Les 50 premiers
   m² retirent 201 kWh, les 100 m² ajoutés au-delà de 200 m² seulement 56 kWh : le gain s'essouffle.

Cas limites refusés
-------------------

.. code-block:: python

   def essai(nom, calcul):
       try:
           print(nom, ":", calcul())
       except Exception as exc:
           print(f"{nom} : {str(exc)[:110]}")

   mur = couches(10, (0.10, ISOLANT))
   sans_masse = CompositeWall(he=25.0, hi=3.0, A=10.0)
   sans_masse.add_layer(0.10, conductivity=0.035)

   essai("azimut 360", lambda: ParoiOrientee(mur, 360, 90, 0.6))
   essai("absorptance en %", lambda: ParoiOrientee(mur, 0, 90, 60))
   essai("dalle au soleil", lambda: ParoiOrientee(mur, 0, 180, 0.6, temperature_imposee_C=12.0))
   essai("soleil non calculé", lambda: BuildingRC(100, 0.0, parois=[ParoiOrientee(mur, 0, 90, 0.6)]).simuler_annee(t_ext))
   essai("capacité oubliée", lambda: BuildingRC(100, 0.0, parois=[ParoiOrientee(sans_masse, 0, 90, 0.0)]).simuler_annee(t_ext))
   essai("calcul à un instant", lambda: BuildingRC(100, 0.0, parois=[ParoiOrientee(mur, 0, 90, 0.0)]).besoin_chauffage())

Sortie réelle :

.. code-block:: text

   azimut 360 : azimut hors de [0 ; 360[ : 360
   absorptance en % : absorptance et emissivite dans [0 ; 1]
   dalle au soleil : temperature imposee : ni soleil ni ciel sur cette face (absorptance et emissivite a 0)
   soleil non calculé : ensoleillement absent pour l'orientation (azimut 0, inclinaison 90) : appeler calculer_ensoleillement()
   capacité oubliée : regime dynamique : capacite volumique manquante pour la couche None (add_layer(..., capacite_volumique=rho*cp)
   calcul à un instant : besoin_chauffage ne prend pas encore en charge l'enveloppe orientee (parois, masses_internes, fenetres) : util

Une couche sans masse se déclare avec ``capacite_volumique=0``. Avec des parois orientées, seul ``simuler_annee`` est
disponible.

.. _vitrage_u_g:

Vitrage connu par U et g seuls
------------------------------

Une fiche de fenêtre donne souvent U et le facteur solaire g, sans transmission directe ni table d'angle. Le module
``Building.vitrage`` les déduit de U et g par le modèle « Simple Window » d'EnergyPlus (Engineering Reference 26.2,
§ 7.7.4) :

* ``transmission_solaire_normale(U, g)`` : part de g qui traverse en rayonnement (éq. 7.141 à 7.144, p. 302). Le reste,
  g moins cette part, est la chaleur du verre rendue à la pièce ;
* ``modificateur_angle_vitrage(U, g)`` : table d'angle, tous les 10°, à donner à ``Fenetre.modificateur_angle``
  (éq. 7.151, table 7.5, figure 7.18, p. 303-305) ;
* ``resistance_vitrage_nu(U)`` : résistance du vitrage sans ses films d'hiver (éq. 7.134 à 7.138).

Même atelier, vitrage au sud, U = 1,4 et g = 0,6 (à la suite de l'exemple ci-dessus) :

.. code-block:: python

   from Building.vitrage import (transmission_solaire_normale, courbe_angulaire,
                                 modificateur_angle_vitrage, resistance_vitrage_nu)

   U, g = 1.4, 0.6                          # fiche du fabricant : U et g seuls
   tau = transmission_solaire_normale(U, g)
   angles, facteurs = modificateur_angle_vitrage(U, g)
   print(f"transmission directe {tau:.3f}, chaleur du verre restituée {g - tau:.3f}")
   print(f"courbe d'angle {courbe_angulaire(U, g)}, résistance du vitrage nu {resistance_vitrage_nu(U):.3f} m2.K/W")
   print("facteur d'angle :", "  ".join(f"{a:.0f}° {f:.2f}" for a, f in zip(angles, facteurs)))

   vitre = Fenetre(20.0, U, azimut_deg=180, inclinaison_deg=90, facteur_g=g,
                   modificateur_angle=(angles, facteurs), transmission_solaire=tau)
   ligne("U et g, sans angle", atelier(fenetre=Fenetre(20.0, U, azimut_deg=180, inclinaison_deg=90, facteur_g=g)))
   ligne("U et g, angle + verre", atelier(fenetre=vitre))

Sortie réelle :

.. code-block:: text

   transmission directe 0.524, chaleur du verre restituée 0.076
   courbe d'angle E, résistance du vitrage nu 0.539 m2.K/W
   facteur d'angle : 0° 1.00  10° 1.00  20° 0.99  30° 0.98  40° 0.97  50° 0.93  60° 0.82  70° 0.61  80° 0.31
   U et g, sans angle     chauffage   9376 kWh, 4.6 kW   froid  875 kWh, 2.4 kW
   U et g, angle + verre  chauffage   9731 kWh, 4.6 kW   froid  615 kWh, 2.1 kW

**Ce qu'il faut retenir.** Sans correction d'angle, tout g passe à toutes les incidences : le soleil d'été, haut sur
une façade sud, entre comme à midi en hiver. Avec la table d'angle et la part du verre, le besoin de froid baisse de
875 à 615 kWh (−30 %) et le chauffage monte de 4 %. Pour un bilan de froid ou un confort d'été, renseignez les deux.

Si le fabricant publie la transmission énergétique directe et la table d'angle, saisissez-les : elles priment sur ce
modèle.

**Cas refusés.** Seules les zones de la figure 7.18 à une seule courbe sont prises en charge. U = 1,6 et g = 0,6, un
double vitrage courant, tombent dans une zone interpolée :

.. code-block:: python

   for U, g in ((1.6, 0.6), (8.0, 0.6)):
       try:
           modificateur_angle_vitrage(U, g)
       except (NotImplementedError, ValueError) as e:
           print(type(e).__name__, ":", e)

Sortie réelle :

.. code-block:: text

   NotImplementedError : vitrage U = 1.6, g = 0.6 : zone interpolee de la figure 7.18, non prise en charge ; fournir la table d'angle du fabricant (Fenetre.modificateur_angle)
   ValueError : vitrage : U hors du domaine ]0 ; 7] W/m2.K : 8.0

Zones acceptées : U ≤ 1,42 avec g ≥ 0,45 ou g ≤ 0,35 ; U de 1,70 à 3,41 avec g ≥ 0,55 ; U de 4,54 à 7 avec g ≥ 0,65 ou
g ≤ 0,30. Hors de ces zones, donnez la table d'angle du fabricant. La transmission directe, elle, se calcule pour tout
U ≤ 7.

Pièges
------

* **Déduisez le vitrage du mur.** ``A`` est la surface opaque. Le modèle ne retire pas les fenêtres.
* **L'ordre des couches compte.** Elles vont de l'extérieur vers l'intérieur. Inversées, l'isolant passe devant le béton et
  l'inertie n'agit plus de la même façon.
* **Ne comptez pas deux fois le rayonnement intérieur.** Le ``hi`` usuel de 7,7 W/m².K le contient déjà. Avec
  ``h_rad_int_W_m2K``, donnez la convection seule, vers 3 W/m².K.
* **Surface d'un mur intérieur** : donnez celle d'une seule face. ``deux_faces=True`` compte l'autre.
* **Un U de 1,6 n'a pas de table d'angle calculée.** Voir :ref:`vitrage_u_g` : la zone est refusée, pas approchée.
* **Pas d'ombre portée.** Un brise-soleil se représente seulement par ``facteur_masque``, constant toute l'année.

Contrôle : ASHRAE et BESTEST
----------------------------

.. code-block:: python

   from Building.enveloppe import temperature_equivalente

   # mur vertical foncé : absorptance / he = 0,053 ; air à 33,3 °C ; 617 W/m² de soleil
   he = 17.0
   t = temperature_equivalente(33.3, he, 0.053 * he, 617.0, 0.0, 90.0)
   print(f"température équivalente {float(t):.1f} °C")

Sortie réelle :

.. code-block:: text

   température équivalente 66.0 °C

.. admonition:: Validation : ASHRAE 2021 et BESTEST, vitrages est et ouest
   :class: validation

   **Source** : *ASHRAE Handbook Fundamentals* (SI) 2021, ch. 18, p. 18.48-18.49, mur sud-ouest foncé à 15 h.
   R. Judkoff et J. Neymark, *IEA BESTEST*, NREL/TP-472-6231, 1995, partie III, p. 3-2 à 3-4 : fourchettes de plusieurs
   logiciels. Ce rapport n'est pas dans la bibliothèque documentaire ; les fourchettes sont celles transcrites dans les tests
   d'EnergySystemModels.
   **Montage** : ASHRAE, code ci-dessus. BESTEST, ``test/Building/validation_bestest.py``, rejoué le 10/12/2026 : local de
   48 m², 6 m² de vitrage à l'est et 6 m² à l'ouest, météo de Denver. Cette météo n'est pas distribuée avec la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 44 30 26

      * - Cas
        - Attendu
        - Modèle
      * - Mur ASHRAE, température équivalente
        - 66,0 °C
        - 66,0 °C
      * - 620 léger, chauffage
        - 4,613 à 5,944 MWh
        - 4,850 MWh
      * - 620 léger, froid
        - 3,417 à 5,004 MWh
        - 4,315 MWh
      * - 620 léger, pointe de chauffage
        - 3,591 à 4,379 kW
        - 3,835 kW
      * - 620 léger, pointe de froid
        - 3,634 à 5,096 kW
        - 3,939 kW
      * - 920 lourd, chauffage
        - 3,313 à 4,300 MWh
        - 3,442 MWh
      * - 920 lourd, froid
        - 1,840 à 3,092 MWh
        - 2,720 MWh
      * - 920 lourd, pointe de chauffage
        - 3,308 à 4,061 kW
        - 3,601 kW
      * - 920 lourd, pointe de froid
        - 2,385 à 3,505 kW
        - 2,968 kW

   **Ce que disent les chiffres.** La température vue par le mur ensoleillé est retrouvée. Les huit résultats BESTEST sont
   dans les fourchettes. Les cas 600 et 900, vitrés au sud, sont dans :doc:`avant_projet`.

   **Conclusion.** Les parois orientées et leur inertie sont validées sur une zone, à consignes constantes. Les murs
   intérieurs (``MasseInterne``) ne figurent pas dans ces cas, et l'atelier de l'exemple n'a pas de référence publiée.

Voir aussi
----------

- :doc:`avant_projet` — la même physique, avec une saisie plus courte ;
- :doc:`buildingrc` — les équations de la zone ;
- :doc:`../001-heat_transfer/convection_vent` — faire dépendre ``he`` du vent.
