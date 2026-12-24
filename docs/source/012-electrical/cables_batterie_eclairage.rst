Câbles, condensateurs, batterie de secours et éclairage
=======================================================

À quoi ça sert
--------------

Six classes et une fonction du paquet ``Electrical`` répondent aux questions courantes d'une
installation basse tension :

.. list-table::
   :header-rows: 1
   :widths: 60 40

   * - Votre question
     - Classe
   * - Quelles pertes et quelle chute de tension dans ce câble ?
     - ``Cable``
   * - Quelle section choisir ?
     - ``CableDesign``
   * - Quel courant ce câble supporte-t-il ?
     - ``intensites_admissibles``
   * - Combien de kvar installer, et où ?
     - ``CapacitorBankDesign``
   * - Combien de blocs de batterie pour cette autonomie ?
     - ``StationaryBatteryDesign``
   * - Quel éclairement et quelle consommation pour cet éclairage ?
     - ``Lighting``
   * - Combien de luminaires poser ?
     - ``LightingDesign``

Ces calculs servent au bilan énergétique et à l'avant-projet. Ils ne remplacent pas une
note de calcul NF C 15-100 : ni protection, ni court-circuit, ni échauffement.

Exemple : choisir un câble, puis chiffrer ses pertes
----------------------------------------------------

.. code-block:: python

   from Electrical.AdmissibleCurrent import intensites_admissibles
   from Electrical.Cable import Cable
   from Electrical.CableDesign import CableDesign

   # Choisir la section : 100 kW, cos phi 0,8, 200 m, 3 % de chute de tension au plus
   d = CableDesign()
   d.U_V, d.P_kW, d.cos_phi = 400.0, 100.0, 0.8
   d.longueur_m, d.dU_max_pct = 200.0, 3.0
   d.T_ame_degC, d.X_ohm_km = 70.0, 0.08
   # câble multiconducteur isolé PR sur chemin de câbles, air à 40 °C
   d.I_admissibles_A = intensites_admissibles("cuivre", "E", "PR", 3, T_degC=40)
   d.calculate()
   print(f"courant {d.courant_A:.0f} A, section calculée {d.section_calculee_mm2:.1f} mm², "
         f"retenue {d.section_mm2:.0f} mm²")
   print(f"chute de tension {d.dU_pct:.2f} %, pertes {d.pertes_W:.0f} W, intensité : {d.critere_intensite}")

   # Le même câble en service, 4 000 h par an
   c = Cable()
   c.U_V, c.P_kW, c.cos_phi = 400.0, 100.0, 0.8
   c.longueur_m, c.section_mm2 = 200.0, d.section_mm2
   c.T_ame_degC, c.X_ohm_km, c.heures_an = 70.0, 0.08, 4000.0
   c.calculate()
   print(f"pertes annuelles {c.pertes_kWh_an:.0f} kWh")

Sortie réelle :

.. code-block:: text

   courant 180 A, section calculée 114.6 mm², retenue 150 mm²
   chute de tension 2.60 %, pertes 2898 W, intensité : vérifié
   pertes annuelles 11591 kWh

La section est fixée ici par la chute de tension. Le 120 mm² suffirait, mais il manque au
tableau de résistances de la source : la classe passe à 150 mm². ``intensites_admissibles`` lit
les tables de la NF C 15-100 (voir plus bas) ; vous pouvez aussi donner la table du
fabricant, sous la forme ``{section: ampères}``.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 20 50

   * - Paramètre
     - Classe
     - Rôle
   * - ``P_kW`` ou ``I_A``
     - câbles
     - puissance transitée ou courant : l'un des deux
   * - ``systeme``, ``metal``
     - câbles
     - ``"triphase"``, ``"monophase"``, ``"continu"`` ; ``"cuivre"``, ``"aluminium"``
   * - ``longueur_m``
     - câbles
     - longueur aller seule
   * - ``T_ame_degC``
     - câbles
     - température de l'âme en service : obligatoire avec la table de résistances
   * - ``X_ohm_km``
     - câbles
     - réactance linéique ; 0 pour la négliger
   * - ``dU_max_pct``
     - ``CableDesign``
     - chute de tension admise
   * - ``departs``, ``tan_phi_vise``
     - condensateurs
     - liste ``{P_kW, Q_kvar, R_ohm}`` et tan φ visée au poste
   * - ``DoD``, ``C_bloc_Ah``
     - batterie
     - profondeur de décharge ; capacité d'un bloc **au régime du projet**
   * - ``UF`` ou ``table_UF``, ``MF``
     - éclairage
     - facteur d'utilisation du fabricant ; facteur de maintenance
   * - ``lumiere_du_jour``
     - ``Lighting``
     - ``"Non"`` (défaut) ou ``"Oui"`` : gradation selon la lumière du jour
   * - ``ville``, ou ``coefficient_a`` et ``coefficient_b``
     - ``Lighting``
     - climat : ville de la table de Krarti, ou vos coefficients
   * - ``transmission_vitrage``, ``surface_vitree_m2``
     - ``Lighting``
     - transmission lumineuse (0 à 1) et surface des vitrages
   * - ``surface_peripherie_m2``
     - ``Lighting``
     - surface au sol dont les lampes sont graduées

Intensités admissibles : ``intensites_admissibles(metal, methode, isolant, conducteurs)``

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Méthode
     - Pose
   * - ``"B"``
     - sous conduit
   * - ``"C"``
     - sur une paroi
   * - ``"D"``
     - enterré (sol à 20 °C)
   * - ``"E"``
     - câble multiconducteur à l'air libre, chemin de câbles perforé
   * - ``"F"``
     - câbles monoconducteurs à l'air libre

L'isolant est ``"PVC"`` ou ``"PR"``. ``T_degC`` corrige la température (air à 30 °C sinon).
``facteur_pose`` reçoit votre correction de groupement : elle n'est pas calculée.

Variante : relever le cos φ
---------------------------

.. code-block:: python

   from Electrical.Cable import Cable

   # variante : le même câble quand le cos phi passe de 0,8 à 0,95
   for cos_phi in (0.80, 0.95):
       c = Cable()
       c.U_V, c.P_kW, c.cos_phi = 400.0, 100.0, cos_phi
       c.longueur_m, c.section_mm2 = 200.0, 150.0
       c.T_ame_degC, c.X_ohm_km = 70.0, 0.08
       c.calculate()
       print(f"cos phi {cos_phi:.2f} : {c.courant_A:.0f} A, {c.dU_pct:.2f} %, {c.pertes_W:.0f} W")

   c.T_ame_degC = None
   try:
       c.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   cos phi 0.80 : 180 A, 2.60 %, 2898 W
   cos phi 0.95 : 152 A, 2.18 %, 2055 W
   refusé : T_ame_degC exigée : la résistance dépend de la température de l'âme

Variante : où placer les condensateurs
--------------------------------------

.. code-block:: python

   from Electrical.CapacitorBankDesign import CapacitorBankDesign

   departs = [dict(P_kW=30, Q_kvar=30, R_ohm=0.1705), dict(P_kW=35, Q_kvar=46.5, R_ohm=0.0218),
              dict(P_kW=45, Q_kvar=42, R_ohm=0.0623), dict(P_kW=70, Q_kvar=75, R_ohm=0.0312)]

   # variante : une batterie au poste, ou des condensateurs répartis sur les départs
   for repartition in ("centralisee", "egale", "pertes_minimales"):
       b = CapacitorBankDesign()
       b.departs, b.tan_phi_vise, b.repartition = departs, 0.4, repartition
       b.calculate()
       q = ", ".join(f"{x:.1f}" for x in b.Qc_departs_kvar)
       print(f"{repartition:17s} {b.Qc_total_kvar:.1f} kvar [{q}], pertes du réactif {b.pertes_reactif_W:.0f} W")
   print(f"courant au poste : {b.I_avant_A:.0f} A avant, {b.I_apres_A:.0f} A après")

Sortie réelle :

.. code-block:: text

   centralisee       121.5 kvar [0.0, 0.0, 0.0, 0.0], pertes du réactif 3037 W
   egale             121.5 kvar [18.0, 32.5, 24.0, 47.0], pertes du réactif 459 W
   pertes_minimales  121.5 kvar [25.8, 13.4, 30.4, 51.9], pertes du réactif 325 W
   courant au poste : 381 A avant, 280 A après

La batterie centrale supprime le réactif facturé mais pas les pertes dans les départs.
Pour les réduire, répartissez. Pour vérifier le risque de résonance, donnez
``S_transformateur_kVA`` et ``ucc_pct``, puis lisez ``rang_resonance``.

Variante : batterie de secours
------------------------------

.. code-block:: python

   from Electrical.StationaryBatteryDesign import StationaryBatteryDesign

   b = StationaryBatteryDesign()
   b.energie_Wh, b.autonomie_h = 23910.0, 72.0      # 7 970 Wh par jour pendant 3 jours
   b.U_V, b.DoD = 48.0, 0.8
   b.U_bloc_V, b.C_bloc_Ah = 12.0, 220.0            # capacité au régime du projet
   b.calculate()
   print(f"{b.C_Ah:.0f} Ah exigés, courant {b.I_decharge_A:.1f} A")
   print(f"{b.n_serie} en série x {b.n_parallele} en parallèle = {b.n_blocs} blocs, "
         f"autonomie {b.autonomie_installee_h:.0f} h")

   b.DoD = None
   try:
       b.calculate()
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   623 Ah exigés, courant 6.9 A
   4 en série x 3 en parallèle = 12 blocs, autonomie 76 h
   refusé : DoD dans ]0 ; 1] exigé (reçu None)

Variante : projet d'éclairage et rénovation
-------------------------------------------

.. code-block:: python

   from Electrical.Lighting import Lighting
   from Electrical.LightingDesign import LightingDesign

   # Projet : local de 15 x 9 m, 500 lx à maintenir
   p = LightingDesign()
   p.longueur_m, p.largeur_m, p.hauteur_utile_m = 15.0, 9.0, 2.2
   p.E_vise_lx, p.flux_luminaire_lm, p.MF = 500.0, 8000.0, 0.75
   p.table_UF = {1.0: 0.50, 1.25: 0.54, 1.5: 0.57, 2.0: 0.61, 2.5: 0.63, 3.0: 0.65}
   p.rapport_ecartement_max = 1.2
   p.calculate()
   print(f"{p.n_calcule:.1f} luminaires pour le flux, {p.n_luminaires} retenus, "
         f"écartement {p.ecartement_m:.2f} m, {p.E_lx:.0f} lx")

   # variante : rénovation, 500 luminaires, tubes de 40 W remplacés par des 32 W
   for puissance in (160.0, 128.0):
       e = Lighting()
       e.longueur_m, e.largeur_m, e.hauteur_utile_m = 100.0, 50.0, 2.0
       e.n_luminaires, e.flux_luminaire_lm, e.UF, e.MF = 500, 10000.0, 0.6, 0.8
       e.P_luminaire_W, e.heures_an = puissance, 2000.0
       e.calculate()
       print(f"{puissance:.0f} W : {e.P_W_m2:.1f} W/m², {e.energie_kWh_an:.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   17.8 luminaires pour le flux, 20 retenus, écartement 2.60 m, 562 lx
   160 W : 16.0 W/m², 160000 kWh/an
   128 W : 12.8 W/m², 128000 kWh/an

Le flux demanderait 18 luminaires ; l'écartement maximal du fabricant en impose 20.

Variante : gradation selon la lumière du jour
---------------------------------------------

Pour estimer ce que rapporte une gradation des lampes proches des vitrages, avant une étude d'éclairage. Passez
``lumiere_du_jour`` à ``"Oui"`` et saisissez :

- la **ville**, ou les coefficients ``a`` et ``b`` de votre climat ;
- la **transmission lumineuse** du vitrage, de 0 à 1 (fiche du vitrage) ;
- la **surface vitrée** ;
- la **surface au sol dont les lampes sont graduées**, celle que la lumière du jour atteint.

.. math::

   \text{économie (\%)} = b \left[1 - \exp\left(-a \, \tau \, \frac{A_{vitrée}}{A_{graduée}}\right)\right]
   \frac{A_{graduée}}{A_{éclairée}}

.. code-block:: python

   from Electrical.Lighting import LUMIERE_DU_JOUR, Lighting

   # Krarti (2011), exemple 5.4 : bureaux de 4 500 m² à Denver, 10 W/m², 2 000 h par an
   def bureaux(ville, surface_vitree=360.0, transmission=0.41):
       e = Lighting()
       e.longueur_m, e.largeur_m, e.hauteur_utile_m = 100.0, 45.0, 2.0
       e.n_luminaires, e.flux_luminaire_lm, e.UF, e.MF = 450, 10000.0, 0.6, 0.8
       e.P_luminaire_W, e.heures_an = 100.0, 2000.0
       e.lumiere_du_jour, e.ville = "Oui", ville
       e.transmission_vitrage, e.surface_vitree_m2 = transmission, surface_vitree
       e.surface_peripherie_m2 = 2100.0             # lampes graduées
       e.calculate()
       return e

   e = bureaux("Denver")
   print(f"Denver : {e.economie_jour_pct:.1f} %, {e.economie_jour_kWh_an:.0f} kWh/an, "
         f"reste {e.energie_apres_kWh_an:.0f} kWh/an")

   # variante : autre climat, deux fois plus de vitrage, vitrage plus clair
   for titre, cas in (("Francfort", bureaux("Frankfurt")), ("Tunis", bureaux("Tunis")),
                      ("Denver, 720 m² vitrés", bureaux("Denver", surface_vitree=720.0)),
                      ("Denver, transmission 0,70", bureaux("Denver", transmission=0.70))):
       print(f"{titre:26s} {cas.economie_jour_pct:.1f} %")
   print(len(LUMIERE_DU_JOUR), "villes")

Sortie réelle :

.. code-block:: text

   Denver : 25.3 %, 22753 kWh/an, reste 67247 kWh/an
   Francfort                  21.4 %
   Tunis                      28.7 %
   Denver, 720 m² vitrés      31.8 %
   Denver, transmission 0,70  30.7 %
   43 villes

Le livre publie 25,3 % et 22 753 kWh/an. Doubler le vitrage n'ajoute que 6,5 points : l'économie plafonne à ``b``, environ 70 %
de la zone graduée.

Limites de l'option :

- **Ville absente** : aucune ville de France dans la table. Prenez un climat proche, ou saisissez ``coefficient_a`` et
  ``coefficient_b`` avec ``ville = "Coefficients saisis"``.
- **Moyenne annuelle** pour une gradation continue. Ni orientation, ni masques, ni stores.
- **Éclairage seulement** : la baisse de chaleur des lampes, qui change le chauffage et la climatisation, n'est pas comptée.
- **Éclairement affiché** : toujours celui des lampes seules, à pleine puissance.

Pièges
------

- **Intensité admissible non vérifiée par défaut.** Sans ``I_admissibles_A``,
  ``critere_intensite`` vaut ``"non vérifié"`` : la section ne tient compte que de la
  chute de tension.
- **Sections absentes.** 70, 120, 185, 300 et 500 mm² manquent au tableau de résistances
  employé : ``CableDesign`` passe à la suivante. Pour elles, utilisez ``Cable`` avec
  ``R_ohm`` ou ``resistivite_ohm_m``.
- **Longueur aller seule.** Le retour est compté par la classe en monophasé et en
  continu.
- **Grosses sections.** À partir de 630 mm² en alternatif, ``majoration_ca`` est exigée.
- **Sans ``R_ohm``**, ``CapacitorBankDesign`` ne calcule pas les pertes en ligne et refuse
  ``"pertes_minimales"``.
- **Capacité de batterie au bon régime.** Déchargée en quelques minutes, une batterie rend
  bien moins que sa capacité nominale. Prenez la valeur du fabricant à votre régime.
- **Température et vieillissement** de la batterie ne sont pas comptés : réduisez
  ``C_bloc_Ah``.
- **Éclairement moyen seulement.** Ni uniformité, ni éblouissement.
- **Saisies de lumière du jour sans effet** tant que ``lumiere_du_jour`` vaut ``"Non"`` : ``message`` le signale.

Validation
----------

Tests ``test/Reference/test_vb110_electrique.py`` et ``test_vb164_combustion_et_eclairage.py`` (lumière du jour) de la
bibliothèque.

.. list-table::
   :header-rows: 1
   :widths: 38 30 16 16

   * - Cas publié
     - Grandeur
     - Calculé
     - Publié
   * - Ma et Bai 2018, ex. 7.1 p. 165-166
     - pertes du câble à 46,6 A
     - 1 302,9 W
     - 1 302,9 W
   * - idem
     - chute de tension
     - 19,6 V
     - 19,6 V
   * - Krarti 2011, ex. 5.6 p. 5-30
     - pertes
     - 197,6 W
     - 197,6 W
   * - Sumper et Baggini 2012, ex. 2
     - pertes du réactif, répartition optimale
     - 324,6 W
     - 324,57 W
   * - Abbes 2023, problème 4 p. 93
     - capacité ; blocs
     - 622,7 Ah ; 12
     - 623 Ah ; 12
   * - Zobaa et Bansal 2011, ex. 9.1
     - capacité ; blocs
     - 674,0 Ah ; 14
     - 674 Ah ; 14
   * - Beggs 2009, ex. 14.6 p. 307-309
     - luminaires
     - 20
     - 20
   * - Krarti 2011, ex. 5.3 p. 5-18
     - économie d'éclairage
     - 32 000 kWh/an
     - 32 000 kWh/an
   * - Krarti 2011, ex. 5.4 p. 121 du PDF
     - économie par la lumière du jour
     - 25,28 % ; 22 753 kWh/an
     - 25,3 % ; 22 753 kWh/an

**Non validé** : jeu de barres et batterie de secours de quelques minutes (aucun exemple
publié trouvé). Les intensités admissibles viennent d'un article de 1993 qui
reproduit la NF C 15-100 : confirmez-les sur l'édition en vigueur. Les normes EN 12464-1 et
EN 15193 ne sont pas dans la bibliothèque de référence : l'éclairement visé est votre donnée.

Dans PyqtSimulator
------------------

Six nœuds reprennent ces classes, préremplis avec les cas publiés : « Câble (pertes et chute
de tension) », « Section de câble », « Batterie de condensateurs (répartition) »,
« Batterie stationnaire (dimensionnement) », « Éclairage (installation existante) » et
« Éclairage (nombre de luminaires) ».

Lumière du jour : scène « Audit - lumiere du jour, moteur et ventilateurs (Krarti, Turner, Rossiter, Thumann) », dans
**Exemples > 10 - Audit, comptage et tarifs > Suivi et rentabilité**.

Voir aussi
----------

- :doc:`moteur_variateur` — moteurs à charge partielle et variateurs de vitesse.
