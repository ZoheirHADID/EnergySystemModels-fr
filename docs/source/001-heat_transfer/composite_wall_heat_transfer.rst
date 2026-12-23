Mur composite — CompositeWall
=============================

.. figure:: ../images/schema_mur_composite.svg
   :alt: Mur composite : couches, profil de température calculé, flux et résistances en série
   :width: 100%
   :align: center

   Simulation de l'exemple ci-dessous. Les couches s'empilent dans l'ordre des
   appels à ``add_layer`` : la première touche l'air extérieur (``Te``,
   ``he``), la dernière l'air intérieur (``Ti``, ``hi``). Profil de
   température, flux et résistances en série calculés par la bibliothèque :
   l'essentiel de l'écart se prend dans l'isolant.

Utilisation
-----------

.. code-block:: python

    from HeatTransfer import CompositeWall

    # Créer un mur composite
    wall = CompositeWall.Object(he=23, hi=8, Ti=20, Te=-10, A=10)

    # Ajouter des couches (de l'extérieur vers l'intérieur)
    wall.add_layer(thickness=0.20, material='Parpaings creux')
    wall.add_layer(thickness=0.05, material='Polystyrène')
    wall.add_layer(thickness=0.02, material='Plâtre')

    # Calculer le transfert
    wall.calculate()
    
    # Afficher les résultats
    print(f"Résistance totale: {wall.R_total:.3f} m².K/W")
    print(f"Flux thermique: {wall.Q:.2f} W")
    print(wall.df.to_string())   # tableau complet, sans colonnes masquées

Résultats ::

  Résistance totale: 2.018 m².K/W
  Flux thermique: 148.66 W
     Épaisseur (m)         Matériau  Conductivité (W/m.°C)  Résistance (m².°C/W)  Température entrée (°C)  Température sortie (°C)       Q (W)  A (m²)
  0            NaN    Air extérieur                    NaN              0.043478               -10.000000                -9.353644  148.661889      10
  1           0.20  Parpaings creux                   1.40              0.142857                -9.353644                -7.229903  148.661889      10
  2           0.05      Polystyrène                   0.03              1.666667                -7.229903                17.547079  148.661889      10
  3           0.02           Plâtre                   0.50              0.040000                17.547079                18.141726  148.661889      10
  4            NaN    Air intérieur                    NaN              0.125000                18.141726                20.000000  148.661889      10

Le calcul retourne :

- **Résistance thermique totale** (``R_total``) [m²·K/W]
- **Flux thermique** (``Q``) [W]
- **DataFrame détaillé** : Pour chaque couche

  - Épaisseur [m]
  - Matériau
  - Conductivité thermique [W/m·K]
  - Résistance thermique [m²·K/W]
  - Température entrée [°C]
  - Température sortie [°C]
  - Flux thermique [W]
  - Surface [m²]

Paramètres possibles
--------------------

**Matériaux disponibles** :

- ``'Laine de verre'`` (λ = 0.034 W/m·K)
- ``'Liège expansé aggloméré au brai'`` (λ = 0.048 W/m·K)
- ``'Liège expansé pur'`` (λ = 0.043 W/m·K)
- ``'Parpaings creux'`` (λ = 1.4 W/m·K)
- ``'Pierre calcaire dure (marbre)'`` (λ = 2.9 W/m·K)
- ``'Pierre calcaire tendre'`` (λ = 0.95 W/m·K)
- ``'Pierre granit'`` (λ = 3.5 W/m·K)
- ``'Polystyrène expansé'`` (λ = 0.047 W/m·K)
- ``'Polystyrène'`` (λ = 0.03 W/m·K)
- ``'Polystyrène extrudé'`` (λ = 0.035 W/m·K)
- ``'Mousse de polyuréthane'`` (λ = 0.03 W/m·K)
- ``'Plâtre'`` (λ = 0.5 W/m·K)
- ``'Verre'`` (λ = 1.0 W/m·K)
- ``'Air'`` (Lame d'air avec résistance selon épaisseur)

**Épaisseurs lame d'air et résistances associées** :

- 5-7 mm : R = 0.11 m²·K/W
- 7-9 mm : R = 0.13 m²·K/W
- 9-11 mm : R = 0.14 m²·K/W
- >11 mm : R = 0.16 m²·K/W

Ces valeurs ne dépendent ni du sens de la chaleur ni d'une face réfléchissante : voir :ref:`paroi_lame_air`.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 26 50

   * - Paramètre
     - Valeurs essayées
     - Effet mesuré (mur de 10 m², −10 °C dehors, 20 °C dedans)
   * - ``thickness`` de l'isolant
     - 0,05 / 0,10 / 0,15 m
     - ``R_total`` 2,018 / 3,685 / 5,351 m²·K/W ; flux 148,7 / 81,4 / 56,1 W
   * - ``material``
     - nom de la base (liste ci-dessus)
     - fixe la conductivité ; un nom inconnu lève ``ValueError``
   * - ``conductivity``
     - 45,0 W/m·K (acier), couche de 0,20 m
     - ``R_total`` 0,173 m²·K/W ; flux 1 734,9 W : un mur sans isolant
   * - ``he``, ``hi``
     - 23 et 8 W/m²·K ici
     - résistances superficielles extérieure et intérieure (0,043 et 0,125)
   * - ``Ti``, ``Te``, ``A``
     - 20 °C, −10 °C, 10 m²
     - le flux est proportionnel à ``A`` et à l'écart ``Ti − Te``

Variante : doubler l'isolant
----------------------------

Même mur, mais l'épaisseur de polystyrène passe de 5 à 10 puis 15 cm : on lit la
résistance, le flux et la température de la face intérieure du mur.

.. code-block:: python

   # variante : épaisseur d'isolant 0,05 / 0,10 / 0,15 m
   from HeatTransfer import CompositeWall

   for ep in (0.05, 0.10, 0.15):
       w = CompositeWall.Object(he=23, hi=8, Ti=20, Te=-10, A=10)
       w.add_layer(thickness=0.20, material='Parpaings creux')
       w.add_layer(thickness=ep, material='Polystyrène')
       w.add_layer(thickness=0.02, material='Plâtre')
       w.calculate()
       print(ep, round(w.R_total, 3), round(w.Q, 2),
             round(w.df['Température sortie (°C)'].iloc[3], 2))

Sortie réelle :

.. code-block:: text

   0.05 2.018 148.66 18.14
   0.1 3.685 81.42 18.98
   0.15 5.351 56.06 19.3

Passer de 5 à 10 cm retire 45 % du flux ; le passage de 10 à 15 cm n'en retire
plus que 31 %, car chaque centimètre ajouté pèse moins sur une résistance déjà
élevée. La température de paroi intérieure se rapproche de ``Ti`` (18,1 °C, puis
19,0 °C, puis 19,3 °C), ce qui réduit le risque de paroi froide.

Fiche de lecture du modèle
--------------------------

* **Méthode** : résistances thermiques en série (Çengel & Ghajar, *Heat and
  Mass Transfer*, ch. 3) — ``1/he`` côté extérieur, ``e/λ`` par couche,
  ``1/hi`` côté intérieur ; températures d'interface de proche en proche. Le
  module reproduit les exemples 3-2 et 3-3 de l'ouvrage (vitrages).
* **Ordre des couches** : de l'**air extérieur** (côté ``Te``) vers
  l'intérieur (côté ``Ti``), dans l'ordre des appels à ``add_layer``.
* **Saisie compacte** : ``parse_layers("1|50 ; 100|0.04 ; 5|50")`` rend la
  liste ``(épaisseur m, λ ou None, matériau ou None)`` à passer à
  ``add_layer`` ; l'épaisseur est en **mm** dans la chaîne, la conductivité un
  nombre (W/m·K) ou un nom de ``Object.MATERIALS`` ; ``Air`` = lame d'air.
* **Synthèse** : ``summary(hours_per_year=…)`` rend ``heat_loss_kW``,
  ``U_W_m2K``, ``T_surface_ext_C`` (la peau, côté air extérieur),
  ``T_surface_int_C`` et ``heat_loss_MWh_per_year``.
* **Réserves écrites dans le code** : les conductivités de ``MATERIALS`` et la
  table des lames d'air n'ont pas de source citée ; pour un calcul engageant,
  saisissez les λ de vos fiches produit plutôt que les noms de matériaux.

Variante exécutée : isolation d'une enveloppe de chaudière
----------------------------------------------------------

Enveloppe de chaudière de 50 m² à 180 °C dans une chaufferie à 25 °C
(``he = 15``, ``hi = 20`` W/m²K) : tôle de 1 mm, laine (λ 0,04 W/m·K) d'épaisseur
variable, paroi acier de 5 mm, 6 000 h de fonctionnement par an.

.. code-block:: python

    # variante : épaisseur d'isolant d'une enveloppe de chaudière
    from HeatTransfer import CompositeWall
    from HeatTransfer.CompositeWall import parse_layers

    def enveloppe(e_laine_mm):
        paroi = CompositeWall.Object(he=15, hi=20, Ti=180, Te=25, A=50)
        # couches de l'air EXTÉRIEUR vers l'intérieur : tôle 1 mm, laine, acier 5 mm
        for epaisseur, lam, materiau in parse_layers(f"1|50 ; {e_laine_mm}|0.04 ; 5|50"):
            paroi.add_layer(epaisseur, conductivity=lam, material=materiau)
        paroi.calculate()
        return paroi, paroi.summary(hours_per_year=6000)

    print("laine (mm)    U (W/m2K)   pertes (kW)   MWh/an   peau (°C)")
    for e in [20, 50, 80, 100, 120, 150]:
        paroi, s = enveloppe(e)
        print(f"  {e:4d}         {s['U_W_m2K']:5.2f}        {s['heat_loss_kW']:5.1f}       "
              f"{s['heat_loss_MWh_per_year']:5.1f}     {s['T_surface_ext_C']:5.1f}")
    paroi, s = enveloppe(100)
    R_laine = paroi.layers[1]["resistance"]
    print(f"à 100 mm, la laine porte {R_laine:.2f} des {paroi.R_total:.3f} m2.K/W "
          f"({R_laine / paroi.R_total:.1%})")

Sortie réelle :

.. code-block:: text

   laine (mm)    U (W/m2K)   pertes (kW)   MWh/an   peau (°C)
       20          1.62         12.6        75.4      41.8
       50          0.73          5.7        34.0      32.6
       80          0.47          3.7        22.0      29.9
      100          0.38          3.0        17.8      28.9
      120          0.32          2.5        14.9      28.3
      150          0.26          2.0        12.0      27.7
   à 100 mm, la laine porte 2.50 des 2.617 m2.K/W (95.5%)

Lecture : passer de 20 à 50 mm économise 41 MWh/an ; de 100 à 150 mm, moins de
6 MWh/an — le rendement de chaque centimètre décroît vite. À 100 mm, l'isolant
porte 95,5 % de la résistance totale : tôles et échanges de surface ne pèsent
presque plus. La température de peau tombe sous 30 °C dès 80 mm.

Pièges du calcul enchaîné
-------------------------

.. code-block:: python

    # à la suite : ajouter une couche, puis relire la synthèse
    paroi, s = enveloppe(50)
    paroi.add_layer(0.050, conductivity=0.04)          # 50 mm de laine en plus
    print(f"couche ajoutée        : {paroi.summary()['heat_loss_kW']:.2f} kW")
    paroi.Ti = 90                                      # température changée à la main
    print(f"Ti changée, summary() : {paroi.summary()['heat_loss_kW']:.2f} kW (valeur périmée)")
    paroi.calculate()
    print(f"après calculate()     : {paroi.summary()['heat_loss_kW']:.2f} kW")
    try:
        parse_layers("100 laine")                        # séparateur « | » oublié
    except ValueError as erreur:
        print("Refusé :", erreur)

Sortie réelle :

.. code-block:: text

   couche ajoutée        : 2.96 kW
   Ti changée, summary() : 2.96 kW (valeur périmée)
   après calculate()     : 1.24 kW
   Refusé : Couche illisible : '100 laine' (attendu « epaisseur_mm|lambda_ou_materiau »)

* **Après un add_layer, summary() recalcule** : la synthèse tient compte de la
  nouvelle couche.
* **Après un changement d'attribut** (``Ti``, ``Te``, ``he``, ``hi``, ``A``),
  rappelez ``calculate()``, sinon la synthèse rend l'ancien flux.
* **parse_layers attend « épaisseur_mm|λ_ou_matériau »**, couches séparées par
  ``;`` : une ligne mal formée est refusée avec son texte.

Pièges d'usage
--------------

- **Le nom l'emporte sur la valeur.** Si ``material`` est fourni, ``conductivity``
  est ignoré, et un nom absent de la base lève ``ValueError``, même quand
  ``conductivity`` est renseigné. Pour un matériau hors base (acier, tôle, laine
  de roche…), ne passer que ``conductivity``.
- **Lame d'air.** ``material='Air'`` applique une résistance tabulée selon
  l'épaisseur (0,11 à 0,16 m²·K/W), et non une conduction.
- **Épaisseur pour une perte visée** : ``thickness_for_heat_loss`` la donne directement
  (:ref:`exemple <paroi_inertie>`). Elle ne modifie pas la paroi.
- **Ordre des couches.** La première couche ajoutée touche le milieu à ``Te``,
  la dernière celui à ``Ti``.

.. _paroi_lame_air:

Lame d'air : face réfléchissante et sens de la chaleur
------------------------------------------------------

**À quoi ça sert.** Chiffrer un isolant mince réfléchissant, ou une lame d'air en plafond ou en plancher.
``lame_air="cavite"`` calcule la convection et le rayonnement dans la lame, au lieu de lire la table.

.. code-block:: python

   from HeatTransfer import CompositeWall

   def paroi(lame_mm, emissivites, orientation="verticale", hauteur=1.5, lame_air="cavite"):
       """Parpaing, lame d'air, plaque de plâtre. 20 °C dedans, 0 °C dehors, 1 m²."""
       p = CompositeWall.Object(he=25, hi=7.7, Ti=20, Te=0, A=1)
       p.add_layer(0.20, conductivity=1.0)
       p.add_layer(lame_mm / 1000, material="Air", lame_air=lame_air, hauteur=hauteur,
                   emissivites=emissivites, orientation=orientation)
       p.add_layer(0.013, conductivity=0.25)
       p.calculate()
       return p

   table = paroi(40, None, lame_air="table")
   print(f"table par défaut           : R lame {table.layers[1]['resistance']:.2f} m2K/W, perte {table.Q:.1f} W/m2")
   for nom, emissivites in (("faces courantes (0,9 / 0,9)", (0.9, 0.9)), ("une face réfléchissante (0,05)", (0.9, 0.05))):
       p = paroi(40, emissivites)
       c = p.layers[1]
       print(f"{nom:31s}: R lame {c['resistance']:.2f} m2K/W, perte {p.Q:.1f} W/m2, "
             f"convection {c['h_conv']:.2f} + rayonnement {c['h_ray']:.2f} W/m2K")

Sortie réelle :

.. code-block:: text

   table par défaut           : R lame 0.16 m2K/W, perte 34.4 W/m2
   faces courantes (0,9 / 0,9)    : R lame 0.18 m2K/W, perte 33.2 W/m2, convection 1.30 + rayonnement 4.26 W/m2K
   une face réfléchissante (0,05) : R lame 0.56 m2K/W, perte 20.4 W/m2, convection 1.53 + rayonnement 0.26 W/m2K

Avec des faces courantes, les trois quarts de la chaleur passent par rayonnement. Une face
réfléchissante le supprime presque : la lame résiste trois fois plus. Elle vaut alors environ 2 cm d'isolant,
pas davantage.

.. list-table::
   :header-rows: 1
   :widths: 24 76

   * - Réglage
     - Valeur à saisir
   * - ``emissivites``
     - Émissivité des deux faces : 0,9 pour un matériau courant, 0,05 pour de l'aluminium propre.
       ``None`` : rayonnement **non compté**
   * - ``orientation``
     - ``verticale``, ``horizontale_flux_montant`` (plafond en hiver), ``horizontale_flux_descendant`` (plancher en hiver)
   * - ``hauteur``
     - Hauteur de la lame, en m. Obligatoire à la verticale

.. code-block:: python

   # variante : la même lame de 40 mm avec une face réfléchissante, selon le sens de la chaleur
   for nom, sens in (("mur", "verticale"), ("plafond, chaleur vers le haut", "horizontale_flux_montant"),
                     ("plancher, chaleur vers le bas", "horizontale_flux_descendant")):
       p = paroi(40, (0.9, 0.05), orientation=sens)
       print(f"{nom:30s}: R lame {p.layers[1]['resistance']:.2f} m2K/W, calcul {p.statut_cavites}")

   # cas refusés : vitrage courant de 16 mm, puis hauteur oubliée
   def vitrage(lame_mm, emissivites, hauteur=1.2):
       v = CompositeWall.Object(he=25, hi=7.7, Ti=20, Te=0, A=1)
       v.add_layer(0.004, conductivity=1.0)
       v.add_layer(lame_mm / 1000, material="Air", lame_air="cavite", hauteur=hauteur, emissivites=emissivites)
       v.add_layer(0.004, conductivity=1.0)
       v.calculate()
       return v

   for essai in (lambda: vitrage(16, (0.84, 0.84)), lambda: vitrage(6, (0.84, 0.84), hauteur=None)):
       try:
           essai()
       except ValueError as refus:
           print("refusé :", refus)

   # pour ces cas : lame_air="ashrae", résistances mesurées de la table 3 d'ASHRAE 2021 ; pas de hauteur à donner
   for nom, faces in (("verre ordinaire", (0.84, 0.84)), ("une face peu émissive", (0.84, 0.05))):
       v = CompositeWall.Object(he=25, hi=7.7, Ti=20, Te=0, A=1)
       v.add_layer(0.004, conductivity=1.0)
       v.add_layer(0.016, material="Air", lame_air="ashrae", emissivites=faces)
       v.add_layer(0.004, conductivity=1.0)
       v.calculate()
       print(f"vitrage 4/16/4, {nom:21s} : R lame {v.layers[1]['resistance']:.2f} m2K/W, U {1 / v.R_total:.2f} W/m2K")

   # cas refusé : derrière un isolant, l'écart entre les faces de la lame sort de la table
   p = CompositeWall.Object(he=25, hi=7.7, Ti=20, Te=0, A=1)
   p.add_layer(0.10, conductivity=0.035)
   p.add_layer(0.020, material="Air", lame_air="ashrae", emissivites=(0.9, 0.9))
   try:
       p.calculate()
   except ValueError as refus:
       print("refusé :", refus)

Sortie réelle :

.. code-block:: text

   mur                           : R lame 0.56 m2K/W, calcul converged
   plafond, chaleur vers le haut : R lame 0.38 m2K/W, calcul converged
   plancher, chaleur vers le bas : R lame 1.13 m2K/W, calcul converged
   refusé : lame d'air verticale : H/L = 75.0 > 40 et Ra·Pr/(0,2+Pr) = 4.17e+03 > 1e3, hors des éq. 9-52 à 9-55 (ElSherbiny et al. 1982, non détenu, couvrirait ce cas).
   refusé : lame d'air verticale en cavité : 'hauteur' requise (rapport d'aspect H/L des corrélations).
   vitrage 4/16/4, verre ordinaire       : R lame 0.19 m2K/W, U 2.75 W/m2K
   vitrage 4/16/4, une face peu émissive : R lame 0.47 m2K/W, U 1.54 W/m2K
   refusé : lame d'air ASHRAE : écart 1.055 K hors de la table 3 ([5,6 ; 12.37] K à 18.66 °C).

* **Le sens compte** : la même lame résiste trois fois plus en plancher qu'en plafond.
* **Vitrages courants refusés.** À la verticale, une lame de 12 à 30 mm est presque toujours hors du domaine des formules.
  Au-delà, la hauteur ne doit pas dépasser 40 fois l'épaisseur. Prenez alors ``lame_air="ashrae"``.
* **Domaine de** ``"ashrae"`` : lame de 143 mm au plus, −46 à 32 °C de moyenne, 5,6 à 16,7 K d'écart entre les faces selon la
  température. Elle connaît aussi les lames inclinées à 45° (``inclinee_45_flux_montant``, ``inclinee_45_flux_descendant``).
  Entre 13 et 90 mm, l'interpolation sur l'épaisseur est une hypothèse du modèle.
* **Face réfléchissante : préférez** ``"ashrae"``. ``"cavite"`` surestime alors la résistance, jusqu'à 34 % (contrôle ci-dessous).
* **La poussière et l'oxydation** font remonter l'émissivité. Ne retenez 0,05 que si la face reste propre.
* **Lame ventilée** : non traitée. L'air extérieur qui y circule annule l'essentiel du gain.

Contrôle sur des résistances mesurées
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from HeatTransfer.CompositeWall import h_lame_air_cavite

   # ASHRAE Fundamentals 2021, ch. 26, table 3 : lame de 40 mm, 10 °C de moyenne ; R pour 0,82 puis 0,05 d'émissivité équivalente
   TABLE = {("verticale", 5.6): (0.18, 0.62), ("verticale", 16.7): (0.16, 0.43),
            ("horizontale_flux_montant", 5.6): (0.16, 0.42), ("horizontale_flux_montant", 16.7): (0.14, 0.32),
            ("horizontale_flux_descendant", 5.6): (0.20, 1.04), ("horizontale_flux_descendant", 16.7): (0.20, 0.99)}
   for (sens, ecart), publies in TABLE.items():
       texte = f"{sens:28s} {ecart:4.1f} K :"
       for faces, publie in zip(((0.9, 0.9), (0.9, 0.05)), publies):
           h = h_lame_air_cavite(0.040, 10 + ecart / 2, 10 - ecart / 2, hauteur=1.5, emissivites=faces, orientation=sens)[0]
           texte += f"  {publie:.2f} / {1 / h:.2f} ({100 * (1 / h / publie - 1):+3.0f} %)"
       print(texte)

   # Çengel et Ghajar 2015, exemple 9-4 : vitrage 0,8 x 2 m, lame de 20 mm, faces à 12 et 2 °C, sans rayonnement
   h = h_lame_air_cavite(0.020, 12, 2, hauteur=0.8)[0]
   print(f"exemple 9-4 : 27.1 / {h * 1.6 * 10:.1f} W")

Sortie réelle (publié / modèle, faces courantes puis une face réfléchissante) :

.. code-block:: text

   verticale                     5.6 K :  0.18 / 0.18 ( +1 %)  0.62 / 0.65 ( +5 %)
   verticale                    16.7 K :  0.16 / 0.17 ( +6 %)  0.43 / 0.52 (+20 %)
   horizontale_flux_montant      5.6 K :  0.16 / 0.16 ( -1 %)  0.42 / 0.42 ( +1 %)
   horizontale_flux_montant     16.7 K :  0.14 / 0.15 ( +4 %)  0.32 / 0.34 ( +7 %)
   horizontale_flux_descendant   5.6 K :  0.20 / 0.21 ( +3 %)  1.04 / 1.13 ( +9 %)
   horizontale_flux_descendant  16.7 K :  0.20 / 0.21 ( +3 %)  0.99 / 1.13 (+14 %)
   exemple 9-4 : 27.1 / 27.7 W

.. admonition:: Validation : lames d'air, ASHRAE Fundamentals 2021 et Çengel et Ghajar 2015
   :class: validation

   **Sources.** *ASHRAE Handbook, Fundamentals* (SI) 2021, ch. 26, table 3, p. 26.14-26.15, établie sur les essais de
   Robinson et al. (1954). Çengel et Ghajar, *Heat and Mass Transfer*, 2015, exemple 9-4, p. 557-558.

   **Montage.** Lame de 40 mm à 10 °C de moyenne, 1,5 m de haut (hauteur supposée : la table n'en donne pas).

   .. list-table::
      :header-rows: 1

      * - Cas
        - Attendu (m²K/W)
        - Modèle
        - Écart
      * - Faces courantes, six cas
        - 0,14 à 0,20
        - 0,15 à 0,21
        - −1 à +6 %
      * - Face réfléchissante, écart de 5,6 K
        - 0,42 à 1,04
        - 0,42 à 1,13
        - +1 à +9 %
      * - Face réfléchissante, écart de 16,7 K
        - 0,32 à 0,99
        - 0,34 à 1,13
        - +7 à +20 %
      * - Exemple 9-4
        - 27,1 W
        - 27,7 W
        - +2,2 %

   **Ce que disent les chiffres.** Avec une face réfléchissante, la convection décide seule et le modèle la
   sous-estime : il **surestime l'isolation**, jusqu'à 20 % ici et davantage pour une lame de 90 mm.

   **Conclusion.** Bon pour des faces courantes. Pour un isolant réfléchissant, retenez la valeur de la
   table ASHRAE quand elle existe. Lames ventilées et inclinées non contrôlées.

.. _paroi_inertie:

Inertie : amortissement et déphasage d'une paroi
------------------------------------------------

**À quoi ça sert.** Comparer des murs de même U face à la chaleur d'une journée d'été. Donnez à chaque
couche sa capacité volumique ρ·cp ; ``reponse_frequentielle`` fait le reste.

.. code-block:: python

   import math
   import numpy as np
   from HeatTransfer import CompositeWall

   BETON = dict(thickness=0.20, conductivity=1.63, capacite_volumique=2300 * 1000)     # ρ·cp en J/(m³·K)
   ISOLANT = dict(thickness=0.14, conductivity=0.035, capacite_volumique=30 * 1030)
   TOLE = dict(thickness=0.001, conductivity=50, capacite_volumique=7800 * 480)

   def paroi(*couches):
       """Couches de l'EXTÉRIEUR vers l'intérieur."""
       p = CompositeWall.Object(he=25, hi=7.7, Ti=20, Te=0, A=1)
       for c in couches:
           p.add_layer(**c)
       p.calculate()
       return p

   def journee(p, periode_h=24):
       """Amortissement (-), déphasage (h) et admittance intérieure (W/m²K) pour un cycle d'une journée."""
       _, traversant, interieur = p.reponse_frequentielle([2 * math.pi / (periode_h * 3600)])[:, 0]
       retard = (-np.angle(-traversant)) % (2 * math.pi) * periode_h / (2 * math.pi)
       return abs(traversant) * p.R_total, retard, abs(interieur)

   MURS = {"béton isolé par l'extérieur": (ISOLANT, BETON), "béton isolé par l'intérieur": (BETON, ISOLANT),
           "bardage métallique isolé": (TOLE, ISOLANT, TOLE)}
   for nom, couches in MURS.items():
       p = paroi(*couches)
       f, retard, admittance = journee(p)
       print(f"{nom:28s} : U {1 / p.R_total:.3f} W/m2K, amortissement {f:.2f}, déphasage {retard:4.1f} h, "
             f"admittance intérieure {admittance:.2f} W/m2K")

Sortie réelle :

.. code-block:: text

   béton isolé par l'extérieur  : U 0.233 W/m2K, amortissement 0.17, déphasage  8.4 h, admittance intérieure 5.82 W/m2K
   béton isolé par l'intérieur  : U 0.233 W/m2K, amortissement 0.32, déphasage  7.5 h, admittance intérieure 0.27 W/m2K
   bardage métallique isolé     : U 0.240 W/m2K, amortissement 0.99, déphasage  1.0 h, admittance intérieure 0.44 W/m2K

* **Amortissement** : part de la variation extérieure qui traverse le mur. Plus il est bas, mieux c'est.
  À U égal, le bardage laisse passer 99 % de la pointe, une heure après ; le béton isolé par l'extérieur,
  17 %, huit heures après.
* **Admittance intérieure** : chaleur que le mur absorbe quand l'air de la pièce varie de 1 K. Le béton isolé
  par l'extérieur absorbe vingt fois plus que le même béton isolé par l'intérieur : sa masse reste
  au contact de la pièce.

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Réglage
     - Valeur à saisir
   * - ``capacite_volumique``
     - ρ·cp de la couche, en J/(m³·K). La bibliothèque n'en fournit aucune. ``0`` : couche sans masse
   * - ``periode_h`` (fonction de l'exemple)
     - 24 pour une journée, 168 pour une semaine
   * - ``he``, ``hi``
     - Échanges de surface, en W/(m²·K). Ils comptent dans l'amortissement

.. code-block:: python

   # variante : quelle épaisseur d'isolant pour perdre 4 W/m2 entre 20 et 0 °C ?
   p = paroi(ISOLANT, BETON)
   e = p.thickness_for_heat_loss(0, Q_target_W=4.0)                   # couche 0 = la première ajoutée ; A = 1 m2
   verif = paroi({**ISOLANT, "thickness": e}, BETON)
   f, retard, _ = journee(verif)
   print(f"isolant : {1000 * e:.0f} mm, perte {verif.Q:.2f} W/m2, amortissement {f:.2f}, déphasage {retard:.1f} h")

   # cas refusés
   for essai in (lambda: p.thickness_for_heat_loss(1, 1.0),           # avec le béton seul
                 lambda: journee(paroi(dict(thickness=0.20, conductivity=1.63)))):
       try:
           essai()
       except ValueError as refus:
           print("refusé :", refus)

Sortie réelle :

.. code-block:: text

   isolant : 165 mm, perte 4.00 W/m2, amortissement 0.16, déphasage 8.7 h
   refusé : Deperdition cible 1 W inatteignable pour la couche 1 dans [0 ; 1] m : Q va de 4.79631 W (e_min) a 4.18116 W (e_max) ; epaisseur requise 25.8031 m.
   refusé : regime dynamique : capacite volumique manquante pour la couche None (add_layer(..., capacite_volumique=rho*cp) ; 0 pour une couche sans masse)

* **Le soleil n'est pas compté.** Le calcul part d'une variation de température extérieure, pièce à température
  constante. Pour un bâtiment entier sur une année : :doc:`../003-batiment/enveloppe_orientee`.
* **N'employez pas** ``pas_de_temps`` **pour un mur isolé** : cette méthode met toute la masse à la température
  ``Ti``, isolant ou non entre les deux.

Contrôle sur un mur publié
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   # Wang & Xu 2006, tableau 1 : brique 105 mm, lame d'air 0,180 m2K/W, béton 100 mm
   mur = CompositeWall.Object(he=1 / 0.060, hi=1 / 0.120, Ti=20, Te=0, A=1)
   mur.add_layer(0.105, conductivity=0.84, capacite_volumique=1700 * 800)
   mur.add_layer(0.180, conductivity=1.0, capacite_volumique=0)       # lame d'air : R = 0,180, sans masse
   mur.add_layer(0.100, conductivity=1.63, capacite_volumique=2300 * 1000)
   mur.calculate()

   # Coefficients publiés (pas d'une heure), calculés par une autre méthode
   b = (0.000179, 0.013915, 0.043460, 0.018036, 0.001034, 0.000005)
   d = (1.0, -1.620834, 0.726131, -0.065025, 0.001594)
   U = sum(b) / sum(d)
   print(f"U : publié {U:.4f}, modèle {1 / mur.R_total:.4f} W/m2K")
   for periode in (168, 24, 12):
       z = np.exp(2j * math.pi / periode)
       publie = sum(x * z ** -k for k, x in enumerate(b)) / sum(x * z ** -k for k, x in enumerate(d))
       retard = (-np.angle(publie)) % (2 * math.pi) * periode / (2 * math.pi)
       f, r, _ = journee(mur, periode)
       print(f"cycle de {periode:3d} h : amortissement {abs(publie) / U:.4f} / {f:.4f}, déphasage {retard:.3f} / {r:.3f} h")

   r = mur.reduire_3r2c()
   for nom, publie in (("R1_m2K_W", 0.0929), ("C2_J_m2K", 122420), ("R3_m2K_W", 0.3111), ("C4_J_m2K", 250380),
                       ("R5_m2K_W", 0.1415)):
       print(f"{nom} : publié {publie:10.4f}, modèle {r[nom]:11.4f} ({100 * (r[nom] / publie - 1):+.1f} %)")

Sortie réelle (publié / modèle) :

.. code-block:: text

   U : publié 1.8303, modèle 1.8303 W/m2K
   cycle de 168 h : amortissement 0.9627 / 0.9629, déphasage 10.444 / 10.444 h
   cycle de  24 h : amortissement 0.4013 / 0.4036, déphasage 7.400 / 7.400 h
   cycle de  12 h : amortissement 0.1577 / 0.1614, déphasage 5.394 / 5.394 h
   R1_m2K_W : publié     0.0929, modèle      0.0945 (+1.7 %)
   C2_J_m2K : publié 122420.0000, modèle 124821.1653 (+2.0 %)
   R3_m2K_W : publié     0.3111, modèle      0.3112 (+0.0 %)
   C4_J_m2K : publié 250380.0000, modèle 247978.8347 (-1.0 %)
   R5_m2K_W : publié     0.1415, modèle      0.1407 (-0.6 %)

.. admonition:: Validation : Wang et Xu 2006, tableaux 1 et 2 p. 427, relus
   :class: validation

   **Source** : S. Wang et X. Xu, *Simplified building model for transient thermal performance estimation
   using GA-based parameter identification*, International Journal of Thermal Sciences 45 (2006) 419-432.
   **Montage** : mur brique, lame d'air, béton ; couches et coefficients du tableau 1, réduction à trois
   résistances et deux capacités du tableau 2.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Amortissement, cycle de 24 h
        - 0,4013
        - 0,4036
        - +0,6 %
      * - Déphasage, cycle de 24 h
        - 7,400 h
        - 7,400 h
        - 0
      * - Amortissement, cycle de 12 h
        - 0,1577
        - 0,1614
        - +2,3 %
      * - Réduction, cinq paramètres
        - tableau 2
        - 
        - −1,0 à +2,0 %

   **Ce que disent les chiffres.** L'amortissement et le déphasage publiés sont déduits ici des coefficients du
   tableau 1, prévus pour un pas d'une heure. L'écart d'amortissement grandit quand le cycle raccourcit, ce
   qu'un tel pas explique.

   **Conclusion.** Validé sur un mur lourd, contre un autre calcul et non contre une mesure. Les murs de l'exemple et
   l'admittance intérieure ne sont pas contrôlés.

Explication du modèle
----------------------

Ce modèle calcule le transfert thermique à travers un mur multicouche. 

Le calcul se base sur :

1. **Résistances en série** : Les résistances thermiques de chaque couche s'additionnent
2. **Convection aux surfaces** : Résistances convectives intérieure et extérieure
3. **Conduction dans les matériaux** : Résistance fonction de l'épaisseur et de la conductivité

Le modèle permet de :

- Calculer la résistance thermique totale
- Déterminer le flux thermique traversant le mur
- Obtenir le profil de température à travers les couches
- Analyser la contribution de chaque couche

Deux vitrages : la puissance et la température de peau
------------------------------------------------------

**Le montage**, identique aux deux exemples : une fenêtre de **0,8 × 1,5 m**
(1,2 m²), 20 °C à l'intérieur, **−10 °C** dehors, convection intérieure
h_i = 10 W/m²·K et extérieure h_e = 40 W/m²·K (rayonnement inclus, comme dans
l'énoncé).

**Exemple 3-2** — vitrage simple, verre de **8 mm** (k = 0,78 W/m·K).
**Exemple 3-3** — double vitrage **4/10/4 mm**, la lame d'air de 10 mm traitée en
**conduction pure** (k = 0,026 W/m·K), ce qui lui donne une résistance de
**0,385 m²·K/W**.

.. code-block:: python

   from HeatTransfer import CompositeWall

   # Çengel & Ghajar, Heat and Mass Transfer, 5e éd. SI (2015), ch. 3 :
   # fenêtre 0,8 × 1,5 m, 20 °C dedans, −10 °C dehors, h_i = 10, h_e = 40 W/m²·K.
   def fenetre(couches):
       mur = CompositeWall.Object(he=40, hi=10, Ti=20, Te=-10, A=0.8 * 1.5)
       for epaisseur, k in couches:
           mur.add_layer(thickness=epaisseur, conductivity=k)
       mur.calculate()
       t_peau = float(mur.df["Température entrée (°C)"].iloc[-1])   # face intérieure
       return mur.Q, t_peau

   q, t = fenetre([(0.008, 0.78)])                                   # ex. 3-2 : verre 8 mm
   print(f"ex3-2_Q_W      {q:.2f}   (publié 266)")
   print(f"ex3-2_Tpeau_C  {t:.2f}   (publié -2.2)")
   q, t = fenetre([(0.004, 0.78), (0.010, 0.026), (0.004, 0.78)])    # ex. 3-3 : 4/10/4 mm
   print(f"ex3-3_Q_W      {q:.2f}   (publié 69.2)")
   print(f"ex3-3_Tpeau_C  {t:.2f}   (publié 14.2)")

Sortie réelle :

.. code-block:: text

   ex3-2_Q_W      266.16   (publié 266)
   ex3-2_Tpeau_C  -2.18   (publié -2.2)
   ex3-3_Q_W      69.25   (publié 69.2)
   ex3-3_Tpeau_C  14.23   (publié 14.2)

.. list-table:: Exemples 3-2 et 3-3, contre le calcul
   :header-rows: 1
   :widths: 16 24 20 16 16

   * - Exemple
     - Grandeur
     - Publié
     - Calculé
     - Écart
   * - **3-2**
     - Puissance Q
     - 266 W
     - **266,16 W**
     - **+0,06 %**
   * - 3-2
     - Température de peau intérieure
     - −2,2 °C
     - **−2,18 °C**
     - **+0,02 K**
   * - **3-3**
     - Puissance Q
     - 69,2 W
     - **69,25 W**
     - **+0,07 %**
   * - 3-3
     - Température de peau intérieure
     - 14,2 °C
     - **14,23 °C**
     - **+0,03 K**

**Les quatre nombres sont justes**, puissance et température. Le module retrouve
les résistances en série, les résistances de surface et le profil de température
de proche en proche.

**Ce que le double vitrage gagne, et où.** La puissance passe de **266 W** à
**69,2 W**, soit **−74 %**. La peau intérieure monte de **−2,2 °C à 14,2 °C**, soit
**16,4 K** de mieux — c'est ce qui décide de la condensation et du confort près de
la vitre, bien plus que la facture de chauffage.

**L'écart de 0,06 % est du deuxième ordre**, et il a une cause identifiée : les
valeurs publiées sont arrondies à trois chiffres significatifs par le livre
(266 et 69,2), quand le calcul garde les décimales de k et des h.

**Conclusion.** La paroi plane est validée sur **deux cas** et **quatre grandeurs**
— la puissance et la température de peau de chaque vitrage — avec des écarts
inférieurs à **0,1 %** et **0,03 K**. C'est une validation de la chaîne complète :
résistances de surface, conductions en série, et remontée du profil jusqu'à la
dernière interface.

.. warning::

   **Ce que cette validation ne couvre pas.** L'exemple 3-3 idéalise la lame d'air
   en **conduction pure**. La table de lames du module, elle, donne une résistance
   nettement plus faible (0,14 au lieu de 0,385 m²·K/W) parce qu'une lame réelle
   transmet aussi par **rayonnement et convection**. Le sens de l'écart est
   physiquement juste, mais la table n'est pas sourcée : elle vient
   vraisemblablement d'EN ISO 6946, **non détenue**. Sur l'exemple 3-3, le calcul
   avec la lame tabulée donne **130,8 W** au lieu de 69,2 W — c'est un autre
   modèle, pas une erreur.

.. admonition:: Validation : Çengel & Ghajar 2015, ch. 3, ex. 3-2 et 3-3 p. 150-152, relus
   :class: validation

   **Montage** : fenêtre de 1,2 m², 20 / −10 °C, h_i = 10, h_e = 40 W/m²·K ;
   verre de 8 mm (3-2) ; double vitrage 4/10/4 mm, lame en conduction pure (3-3).

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - ex3-2_Q_W
        - 266
        - 266.16
        - +0,06 %
      * - ex3-2_Tpeau_C
        - −2,2
        - −2.18
        - +0,02 K
      * - ex3-3_Q_W
        - 69,2
        - 69.25
        - +0,07 %
      * - ex3-3_Tpeau_C
        - 14,2
        - 14.23
        - +0,03 K

   **Conclusion.** Paroi plane validée sur deux cas et quatre grandeurs (écarts
   dus à l'arrondi du livre à trois chiffres). La table des lames d'air et les
   conductivités des matériaux ne sont **pas** validées (source non détenue).


