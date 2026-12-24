.. _batiment_avant_projet:

Bâtiment en avant-projet — ``avant_projet.Batiment``
====================================================

À quoi ça sert
--------------

Vous connaissez les surfaces, les parois et la météo d'un bâtiment. ``Batiment`` en déduit les besoins
annuels de chauffage et de froid, et les puissances maximales. Utilisez-le pour :

* comparer des isolations, des vitrages ou des orientations ;
* estimer un besoin avant une étude thermique détaillée ;
* obtenir un profil horaire de besoin.

Le calcul est celui de :doc:`buildingrc`, heure par heure, avec une seule zone. ``Batiment`` en simplifie la
saisie.

Exemple : une maison de 100 m²
------------------------------

.. code-block:: python

   import numpy as np
   import pandas as pd
   import pvlib
   from Building.avant_projet import Batiment, resultats, simuler
   from Building.meteo import TemperatureExterieure

   # météo fabriquée pour l'exemple : remplacez-la par un fichier EPW (voir plus bas)
   site = {"latitude": 45.7, "longitude": 4.9, "altitude": 200.0}
   heures = pd.date_range("2025-01-01", periods=8760, freq="h", tz="Etc/GMT-1")
   milieu = heures + pd.Timedelta(minutes=30)
   t_ext = np.array(TemperatureExterieure(0.5, 7.0, 15.0, 27.0).t_horaire_C)   # min/max d'hiver, min/max d'été
   lieu = pvlib.location.Location(45.7, 4.9, "Etc/GMT-1", 200.0)
   zenith = lieu.get_solarposition(milieu)["zenith"].to_numpy()
   ghi = 0.6 * lieu.get_clearsky(milieu, model="haurwitz")["ghi"].to_numpy()   # 60 % du ciel clair
   soleil = pvlib.irradiance.erbs(ghi, zenith, milieu.dayofyear)
   meteo = pd.DataFrame({"temp_air": t_ext, "ghi": ghi, "dni": np.asarray(soleil["dni"]),
                         "dhi": np.asarray(soleil["dhi"]),
                         "ghi_infrared": 5.67e-8 * (t_ext + 273.15 - 12) ** 4}, index=heures)

   # couches de l'extérieur vers l'intérieur : épaisseur mm | conductivité | masse volumique | chaleur massique
   maison = Batiment(
       volume_m3=250.0,
       murs_m2={"N": 23.0, "E": 22.0, "S": 15.0, "O": 22.0},        # sans les fenêtres
       fenetres_m2={"N": 2.0, "E": 3.0, "S": 10.0, "O": 3.0},       # vitre + cadre
       couches_mur="140|0.035|20|1030 ; 200|1.75|2300|920",         # isolant extérieur, béton
       u_fenetre_W_m2K=1.3, g_fenetre=0.6, fraction_cadre=0.25,
       toiture_m2=100.0, couches_toiture="300|0.035|20|1030 ; 13|0.25|825|1000",
       plancher_m2=100.0, type_plancher="sur_sol",
       couches_plancher="120|0.035|30|1450 ; 60|1.4|2000|1000", t_sous_plancher_C=12.0,
       cloisons_m2=80.0, couches_cloisons="72|0.25|300|1000",
       mitoyens_m2=0.0, couches_mitoyens="200|1.75|2300|920",
       absorptance_ext=0.6, emissivite_ext=0.9, albedo_sol=0.2, absorptance_solaire_int=0.6,
       h_conv_ext_W_m2K=20.0, h_conv_int_mur_W_m2K=2.7, h_conv_int_horizontal_W_m2K=1.7, h_rad_int_W_m2K=5.0,
       debit_renouv_m3h=100.0, apports_internes_W=400.0, fraction_radiative_apports=0.5,
       t_consigne_chaud_C=20.0, t_consigne_froid_C=26.0)

   def ligne(nom, batiment, **options):
       r = resultats(simuler(batiment, meteo, site, **options))
       print(f"{nom:26s} chauffage {r['besoin_chauffage_kWh']:6.0f} kWh, {r['puissance_max_chauffage_W'] / 1000:4.1f} kW"
             f"   froid {r['besoin_froid_kWh']:5.0f} kWh, {r['puissance_max_froid_W'] / 1000:4.1f} kW")

   ligne("maison de 100 m²", maison)

Sortie réelle :

.. code-block:: text

   maison de 100 m²           chauffage   2454 kWh,  1.3 kW   froid   641 kWh,  1.0 kW

Ce sont des **besoins**, pas des consommations : divisez par le rendement ou le COP de l'installation.

**Avec une vraie météo**, remplacez le premier paragraphe du code par
``meteo, site = lire_meteo_epw("mon_fichier.epw")``, fonction du même module ``Building.avant_projet``. Le
format EPW est celui d'EnergyPlus.

**Profil horaire** : ``simuler`` rend la zone calculée. ``zone.q_chauffage_horaire_W`` contient la puissance de
chaque heure, négative pour le froid, et ``zone.t_zone_horaire_C`` la température.

.. figure:: ../images/003_avant_projet_profil_besoins.svg
   :alt: Besoins mensuels de chauffage et de froid de la maison, et monotone des puissances horaires
   :align: center
   :width: 652px

   Profil horaire de la maison de l'exemple, lu dans ``zone.q_chauffage_horaire_W``. À gauche, les besoins
   mensuels : chauffage d'octobre à avril, 683 kWh en janvier ; froid de mai à septembre, 246 kWh en juillet. À droite,
   les 8 760 puissances classées : 3 499 heures de chauffage, 1 331 de froid, le reste sans besoin. Les sommes redonnent
   les 2 454 et 641 kWh de la sortie, les extrémités ses 1,3 kW et 1,0 kW.

**Dans l'interface** : nœud « Volume de bâtiment », mode « Avant-projet orienté (météo EPW) », avec le
chemin du fichier.

Paramètres à personnaliser
--------------------------

Aucune donnée n'a de valeur par défaut. Les valeurs ci-dessous sont celles de l'exemple.

.. list-table::
   :header-rows: 1
   :widths: 34 20 46

   * - Paramètre
     - Exemple
     - Ce qu'il change
   * - ``murs_m2``, ``fenetres_m2``
     - par façade
     - Surfaces N, E, S, O. Les murs sont saisis **sans** les fenêtres.
   * - ``couches_*``
     - ``"140|0.035|20|1030 ; …"``
     - Couches de l'extérieur vers l'intérieur : mm, W/(m.K), kg/m³, J/(kg.K). Pour le plancher, du dessous
       vers la pièce.
   * - ``u_fenetre_W_m2K``, ``g_fenetre``
     - 1,3 et 0,6
     - Isolation et facteur solaire de la fenêtre.
   * - ``type_plancher``
     - ``"sur_sol"``
     - ``"sur_sol"`` : température imposée dessous. ``"sur_local"`` : local identique dessous.
       ``"intermediaire"`` : étage courant, sans toiture.
   * - ``cloisons_m2``, ``mitoyens_m2``
     - 80 et 0
     - Inertie intérieure, et murs partagés avec un local à la même température.
   * - ``debit_renouv_m3h``
     - 100
     - Air neuf et infiltrations, constants toute l'année. Avec une récupération de chaleur, saisissez le débit
       équivalent.
   * - ``apports_internes_W``
     - 400
     - Chaleur des occupants et des appareils, constante.
   * - ``t_consigne_chaud_C``, ``t_consigne_froid_C``
     - 20 et 26
     - Consignes de température d'air, constantes.
   * - ``h_conv_*``, ``h_rad_int_W_m2K``
     - 20 ; 2,7 ; 1,7 ; 5
     - Échanges en surface, en W/(m².K). Les valeurs de l'exemple sont celles des essais de la bibliothèque
       contre EnergyPlus.
   * - ``chauffage_actif``, ``froid_actif``
     - toute l'année
     - Options de ``simuler`` : une valeur vrai/faux par heure.

Variante : isolation, vitrage, consigne
---------------------------------------

.. code-block:: python

   # variante : on ne change que les données utiles
   from dataclasses import replace
   from Building.avant_projet import simuler_encadrement

   ligne("murs non isolés", replace(maison, couches_mur="200|1.75|2300|920"))
   ligne("isolant à l'intérieur", replace(maison, couches_mur="200|1.75|2300|920 ; 140|0.035|20|1030"))
   ligne("grandes baies au nord", replace(maison, murs_m2={"N": 15.0, "E": 22.0, "S": 23.0, "O": 22.0},
                                          fenetres_m2={"N": 10.0, "E": 3.0, "S": 2.0, "O": 3.0}))
   ligne("vitrage g = 0,3", replace(maison, g_fenetre=0.3))
   ligne("consigne de 19 °C", replace(maison, t_consigne_chaud_C=19.0))
   ligne("sans climatisation", maison, froid_actif=np.zeros(8760, dtype=bool))

   # sensibilité à l'échange extérieur : 20 puis 5 W/(m².K)
   _, bornes = simuler_encadrement(maison, meteo, site, h_conv_ext_autre_W_m2K=5.0)
   for cle in ("besoin_chauffage_kWh", "besoin_froid_kWh"):
       print(f"{cle} : de {bornes[cle][0]:.0f} à {bornes[cle][1]:.0f}")

Sortie réelle :

.. code-block:: text

   murs non isolés            chauffage  16159 kWh,  5.3 kW   froid     1 kWh,  0.2 kW
   isolant à l'intérieur      chauffage   2503 kWh,  1.4 kW   froid   735 kWh,  1.2 kW
   grandes baies au nord      chauffage   2996 kWh,  1.3 kW   froid   439 kWh,  0.9 kW
   vitrage g = 0,3            chauffage   3388 kWh,  1.3 kW   froid    15 kWh,  0.2 kW
   consigne de 19 °C          chauffage   2020 kWh,  1.2 kW   froid   641 kWh,  1.0 kW
   sans climatisation         chauffage   2454 kWh,  1.3 kW   froid     0 kWh, -0.0 kW
   besoin_chauffage_kWh : de 2454 à 2586
   besoin_froid_kWh : de 641 à 757

* **Isolation** : sans isolant dans les murs, le besoin de chauffage est multiplié par 6,6.
* **Position de l'isolant** : à l'intérieur, le béton n'amortit plus les variations ; le besoin de froid augmente de
  15 %.
* **Vitrage** : un facteur solaire de 0,3 supprime presque le froid, mais ajoute 38 % de chauffage.
* **Consigne** : un degré de moins retire 18 % du chauffage de cette maison bien isolée.
* **Échange extérieur** : il déplace le chauffage de 5 % et le froid de 18 %. Cet écart montre une sensibilité, pas
  une marge d'erreur.

Cas limites refusés
-------------------

.. code-block:: python

   for nom, donnees in (
           ("part de cadre en %", dict(fraction_cadre=25.0)),
           ("ouest noté W", dict(murs_m2={"W": 22.0})),
           ("consignes inversées", dict(t_consigne_chaud_C=27.0)),
           ("couche incomplète", dict(couches_mur="200|1.75|2300")),
           ("étage courant avec toiture", dict(type_plancher="intermediaire"))):
       try:
           simuler(replace(maison, **donnees), meteo, site)
           print(nom, ": accepté")
       except ValueError as exc:
           print(f"{nom} : {exc}")

   ligne("béton saisi en mètres", replace(maison, couches_mur="0.14|0.035|20|1030 ; 0.2|1.75|2300|920"))

Sortie réelle :

.. code-block:: text

   part de cadre en % : fenetre : g, masque dans [0 ; 1], cadre dans [0 ; 1[
   ouest noté W : orientation inconnue : W (N, E, S, O)
   consignes inversées : consigne de froid (26.0 degC) inferieure a la consigne de chauffage (27.0 degC)
   couche incomplète : couche 1 : attendu « epaisseur_mm|lambda|rho|cp », recu '200|1.75|2300'
   étage courant avec toiture : plancher intermediaire : la dalle fait deja office de plafond ; une toiture impose 'sur_local' ou 'sur_sol'
   béton saisi en mètres      chauffage  24718 kWh,  8.0 kW   froid   243 kWh,  1.5 kW

La dernière ligne n'est pas refusée : une épaisseur saisie en mètres est lue en millimètres, et le mur n'isole
plus.

Pièges
------

* **Pas de volets ni de masques.** Le soleil entre toujours : le besoin de froid est surestimé si le bâtiment a des
  protections solaires.
* **Pas de réduit de nuit ni d'horaires d'occupation.** Pour un bureau, les consignes et les apports constants
  donnent un besoin trop éloigné de l'usage réel.
* **La puissance maximale n'est pas une puissance à installer.** Elle dépend de la météo choisie et ne compte pas
  la relance.
* **Froid sensible seulement** : la déshumidification n'est pas comptée.
* **Ponts thermiques absents** : ajoutez-les en majorant une conductivité ou une surface.
* **Météo horodatée en début d'heure.** Le calcul place le soleil 30 minutes plus tard, comme il faut pour un EPW.
  Une autre source peut demander un décalage.

Contrôle : bilan à la main, puis BESTEST
----------------------------------------

.. code-block:: python

   # -5 °C toute l'année, ni soleil ni apports ; échange intérieur par convection seule
   froid = pd.DataFrame({"temp_air": -5.0, "ghi": 0.0, "dni": 0.0, "dhi": 0.0}, index=heures)
   essai = replace(maison, apports_internes_W=0.0, emissivite_ext=0.0, h_conv_ext_W_m2K=25.0, h_rad_int_W_m2K=0.0)
   modele = resultats(simuler(essai, froid, site))["puissance_max_chauffage_W"]

   # à la main : somme des résistances de chaque paroi
   murs = 82 / (1 / 25 + 0.14 / 0.035 + 0.2 / 1.75 + 1 / 2.7)
   toit = 100 / (1 / 25 + 0.3 / 0.035 + 0.013 / 0.25 + 1 / 1.7)
   sol = 100 / (0.12 / 0.035 + 0.06 / 1.4 + 1 / 1.7)
   fenetres = 18 * 1.3
   air = 100 / 3600 * 1.204 * 1005
   main = 25 * (murs + toit + fenetres + air) + 8 * sol
   print(f"à la main {main:.0f} W, modèle {modele:.0f} W, écart {100 * (modele / main - 1):+.2f} %")

Sortie réelle :

.. code-block:: text

   à la main 2346 W, modèle 2346 W, écart -0.00 %

.. admonition:: Validation : bilan à la main et BESTEST
   :class: validation

   **Source** : R. Judkoff et J. Neymark, *IEA BESTEST*, NREL/TP-472-6231, 1995, partie III, p. 3-2 à 3-6 : fourchette
   des résultats de huit logiciels. Le rapport n'est pas dans la bibliothèque documentaire ; les fourchettes sont
   celles transcrites dans les tests d'EnergySystemModels.
   **Montage** : bilan à la main, code ci-dessus. BESTEST, montage de ``test/Building/test_avant_projet_bestest.py``
   (local de 48 m², météo de Denver), rejoué le 10/12/2026. Cette météo n'est pas distribuée avec la
   bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 40 34 26

      * - Cas
        - Attendu
        - Modèle
      * - Bilan à la main, −5 °C
        - 2 346 W
        - 2 346 W
      * - 600 léger, chauffage
        - 4,296 à 5,709 MWh
        - 4,898 MWh
      * - 600 léger, froid
        - 6,137 à 7,964 MWh
        - 6,844 MWh
      * - 600 léger, pointe de chauffage
        - 3,437 à 4,354 kW
        - 3,974 kW
      * - 600 léger, pointe de froid
        - 5,965 à 6,812 kW
        - 6,418 kW
      * - 900 lourd, chauffage
        - 1,170 à 2,041 MWh
        - 1,602 MWh
      * - 900 lourd, froid
        - 2,132 à 3,415 MWh
        - 2,731 MWh
      * - 900 lourd, pointe de chauffage
        - 2,850 à 3,797 kW
        - 3,518 kW
      * - 900 lourd, pointe de froid
        - 2,888 à 3,567 kW
        - 3,482 kW

   **Ce que disent les chiffres.** En régime permanent, le modèle retrouve la somme des déperditions. Les huit
   résultats BESTEST sont dans les fourchettes, en construction légère comme en construction lourde.

   **Conclusion.** Le calcul est validé pour une zone, des consignes constantes et des fenêtres au sud. Les
   cloisons, les murs mitoyens, les autres types de plancher et la maison de l'exemple n'ont pas de référence
   publiée ici.

Voir aussi
----------

- :doc:`enveloppe_orientee` — décrire chaque paroi séparément ;
- :doc:`buildingrc` — les équations et les réglages avancés ;
- :doc:`infiltration_tirage_thermique` — l'air perdu par une ouverture ou une grande porte ;
- :doc:`chauffage_degres_jours` — un bilan annuel de chauffage, sans calcul horaire ;
- :doc:`../008-meteo/index` — les données météo.
