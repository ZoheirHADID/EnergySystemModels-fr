.. _echangeur_plaques:

Échangeur à plaques — ``PlateGeometry``
=======================================

À quoi ça sert
--------------

``PlateGeometry`` calcule la conductance ``UA`` et les pertes de charge d'un échangeur à plaques à chevrons, à partir
de ses **dimensions**. Utilisez-le pour :

* estimer le nombre de plaques nécessaire ;
* comparer des plaques à faible et à forte perte de charge ;
* chiffrer l'effet de l'encrassement.

``TwoStreamSteadyHEX`` (:doc:`echangeurs`) calcule ensuite les températures de sortie. Le modèle traite deux fluides
**sans changement d'état**, avec une seule passe de chaque côté.

Exemple : eau à 80 °C contre eau à 50 °C
----------------------------------------

.. code-block:: python

   from HeatTransfer.PlateVDI import PlateGeometry
   from ThermodynamicCycles.Connect import Fluid_connect
   from ThermodynamicCycles.HEX.TwoStreamSteadyHEX import TwoStreamSteadyHEX, fouling_resistance_from_area
   from ThermodynamicCycles.Source import Source

   def eau(T_degC, debit_kgs):
       s = Source.Object()
       s.fluid, s.Ti_degC, s.Pi_bar, s.F = "water", T_degC, 3.0, debit_kgs
       s.calculate()
       return s.Outlet

   def plaques(nombre=21, angle=60, amplitude=0.00125, onde=0.009):
       """Plaques inox de 0,5 mm, 30 cm de large et 80 cm de long."""
       return PlateGeometry(amplitude, onde, phi_deg=angle, width=0.3, length=0.8, n_plates=nombre,
                            wall_thickness=0.0005, lambda_wall=15.0)

   def echangeur(paquet, encrassement=0.0):
       ech = TwoStreamSteadyHEX(mode="ntu")             # contre-courant par défaut
       Fluid_connect(ech.Inlet1, eau(80, 2.0))          # primaire : 80 °C, 2 kg/s
       Fluid_connect(ech.Inlet2, eau(50, 3.0))          # secondaire : 50 °C, 3 kg/s
       ech.geometry = paquet                            # UA calculé, plus imposé
       ech.geometry_pressure_drop = True                # pertes de charge calculées aussi
       if encrassement:                                 # m².K/W, sur chaque face
           ech.R_f_hot = ech.R_f_cold = fouling_resistance_from_area(encrassement, paquet.area)
       ech.calculate()
       return ech

   def ligne(nom, e):
       print(f"{nom:20s} {e.geometry.area:4.1f} m²  UA {e.UA_eff / 1000:4.1f} kW/K  {e.Qth / 1000:5.1f} kW  "
             f"secondaire {e.Outlet2.T - 273.15:.1f} °C  pertes {e.P_drop / 1000:.1f} / {e.P_drop_2 / 1000:.1f} kPa")

   ligne("21 plaques, 60°", echangeur(plaques()))

Sortie réelle :

.. code-block:: text

   21 plaques, 60°       5.9 m²  UA 29.9 kW/K  219.5 kW  secondaire 67.5 °C  pertes 10.9 / 23.9 kPa

Les pertes de charge sont données dans l'ordre fluide 1 / fluide 2.

**Dans l'interface** : nœud « Échangeur ε-NUT », champ « Origine de UA », choix « Plaques à chevrons (géométrie, VDI
N6) ». L'amplitude, la longueur d'onde et l'épaisseur s'y saisissent en millimètres.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 74

   * - Paramètre
     - Ce qu'il change
   * - ``amplitude``
     - Amplitude de l'ondulation (m) : la **moitié** du jeu entre deux plaques.
   * - ``wavelength``
     - Longueur d'onde de l'ondulation (m). Le VDI conseille un rapport longueur d'onde / amplitude de 4 à 8.
   * - ``phi_deg``
     - Angle de l'ondulation par rapport à la **longueur** de la plaque. Grand angle : plus d'échange, plus de pertes. Si
       deux types de plaques alternent, prenez la moyenne des angles.
   * - ``width``, ``length``
     - Largeur et longueur utiles d'une plaque (m).
   * - ``n_plates``
     - Nombre de plaques qui **échangent** : le total moins les deux plaques d'extrémité.
   * - ``wall_thickness``, ``lambda_wall``
     - Épaisseur (m) et conductivité (W/m.K) de la plaque. Sans conductivité, la paroi est négligée.
   * - ``R_f_hot``, ``R_f_cold``
     - Encrassement, sur l'échangeur et non sur les plaques. Convertissez les valeurs en m².K/W avec
       ``fouling_resistance_from_area``, puis lisez ``UA_eff``.

Variante : angle, nombre de plaques, encrassement
-------------------------------------------------

.. code-block:: python

   # variante : changer l'angle, le nombre de plaques, l'encrassement
   ligne("21 plaques, 45°", echangeur(plaques(angle=45)))
   ligne("21 plaques, 30°", echangeur(plaques(angle=30)))
   ligne("41 plaques, 30°", echangeur(plaques(nombre=41, angle=30)))
   ligne("41 plaques, 60°", echangeur(plaques(nombre=41)))
   ligne("21 plaques encrassées", echangeur(plaques(), encrassement=5e-5))

Sortie réelle :

.. code-block:: text

   21 plaques, 45°       5.9 m²  UA 24.3 kW/K  208.7 kW  secondaire 66.6 °C  pertes 4.9 / 10.8 kPa
   21 plaques, 30°       5.9 m²  UA 18.4 kW/K  192.2 kW  secondaire 65.3 °C  pertes 2.4 / 5.3 kPa
   41 plaques, 30°      11.5 m²  UA 23.0 kW/K  205.8 kW  secondaire 66.4 °C  pertes 0.7 / 1.4 kPa
   41 plaques, 60°      11.5 m²  UA 38.6 kW/K  230.5 kW  secondaire 68.4 °C  pertes 3.0 / 6.6 kPa
   21 plaques encrassées  5.9 m²  UA 19.9 kW/K  196.9 kW  secondaire 65.7 °C  pertes 10.9 / 23.9 kPa

* **Angle** : de 30° à 60°, ``UA`` gagne 62 %, mais les pertes sont multipliées par 4,5.
* **Nombre de plaques** : doubler la surface à 60° n'ajoute que 29 % de ``UA``, car l'eau va deux fois moins vite.
* **Plaques souples** : 41 plaques à 30° échangent moins que 21 plaques à 60°.
* **Encrassement** : 5·10⁻⁵ m².K/W sur chaque face retire un tiers de ``UA`` et 10 % de la puissance.

Cas limites refusés
-------------------

.. code-block:: python

   for nom, options in (("angle de 95°", dict(angle=95)), ("aucune plaque", dict(nombre=0))):
       try:
           ligne(nom, echangeur(plaques(**options)))
       except ValueError as exc:
           print(f"{nom} : {exc}")

   # acceptés à tort
   ligne("cotes en mm", echangeur(plaques(amplitude=1.25, onde=9)))
   ligne("amplitude négative", echangeur(plaques(amplitude=-0.00125)))

Sortie réelle :

.. code-block:: text

   angle de 95° : φ hors de ]0 ; 90[ degrés
   aucune plaque : plaques : n_plates >= 1, largeur et longueur > 0
   cotes en mm           5.9 m²  UA  0.0 kW/K    1.1 kW  secondaire 50.1 °C  pertes 0.0 / 0.0 kPa
   amplitude négative    5.9 m²  UA -43.8 kW/K  421.3 kW  secondaire 83.5 °C  pertes -11.0 / -23.8 kPa

Les deux dernières lignes devraient être refusées. Le défaut est signalé à la bibliothèque.

Pièges
------

* **L'angle n'a pas la même définition partout.** Ici, une plaque à 60° a plus de pertes qu'une plaque à 30°. Kakaç et
  ses coauteurs écrivent l'inverse (p. 415) : leur angle est compté autrement. Le VDI (p. 1515) prévient que les
  fabricants donnent aussi 90° − φ, ou 2φ. Demandez si la plaque est « dure » (fortes pertes) ou « souple ».
* **Les pertes des collecteurs ne sont pas comptées.** Ajoutez-les, surtout pour des plaques souples.
* **Les cotes sont en mètres.** Des millimètres donnent un échange presque nul, sans message.
* **Vérifiez la vitesse** : le VDI (p. 1520) juge économiques 0,2 à 0,8 m/s entre les plaques pour de l'eau.
* **Pas de condensation ni d'évaporation** : ce modèle ne convient pas à un évaporateur de pompe à chaleur.

Contrôle : deux exemples publiés
--------------------------------

.. code-block:: python

   from HeatTransfer.DoublePipe import FluidProps
   from HeatTransfer.PlateVDI import geometry, reynolds_from_hagen

   # 1. VDI Heat Atlas, chapitre N6, § 5 : eau à 40 °C, 0,1 bar de perte par mètre de plaque
   rho, mu = 992.0, 653e-6
   d_h = geometry(0.002, 0.0126)[2]
   hagen = rho * 0.1e5 * d_h ** 3 / mu ** 2
   for angle, w_publie, k_publie in ((60, 0.262, 3440), (45, 0.396, 3596), (30, 0.566, 3440)):
       w = reynolds_from_hagen(hagen, angle) * mu / (rho * d_h)
       g = PlateGeometry(0.002, 0.0126, angle, width=0.5, length=1.0, n_plates=19,
                         wall_thickness=0.00075, lambda_wall=15.0)
       f = FluidProps(w * rho * 10 * 2 * 0.002 * 0.5, rho, mu, 0.629, 4179.0)     # 10 canaux par fluide
       print(f"VDI {angle}° : vitesse {w_publie} publiée, {w:.3f} modèle (m/s) ; "
             f"k {k_publie} publié, {g.k(f, f):.0f} modèle (W/m².K)")

   # 2. Kakaç, exemple 11.1 : 105 plaques, 140 kg/s de chaque côté, 45°
   #    jeu de 3 mm, donc amplitude de 1,5 mm ; onde ajustée pour un facteur de surface de 1,255
   g = PlateGeometry(0.0015, 0.00864, 45, width=0.63, length=1.55, n_plates=103,
                     wall_thickness=0.0006, lambda_wall=17.5)
   chaud = FluidProps(140, 985, 5.09e-4, 0.645, 4183)
   froid = FluidProps(140, 995, 7.66e-4, 0.617, 4178)
   print(f"facteur de surface {g.Phi:.3f}, canaux {g.channels(1)} / {g.channels(2)}")
   for nom, publie, modele in (("h chaud", 32844, g.alpha(chaud, 1)), ("h froid", 27811, g.alpha(froid, 2)),
                               ("k propre", 9931.5, g.k(chaud, froid)),
                               ("perte chaud", 272087, g.pressure_drop(chaud, 1)),
                               ("perte froid", 291799, g.pressure_drop(froid, 2))):
       print(f"{nom:12s} publié {publie:8.0f}   modèle {modele:8.0f}   écart {100 * (modele / publie - 1):+.1f} %")

Sortie réelle :

.. code-block:: text

   VDI 60° : vitesse 0.262 publiée, 0.262 modèle (m/s) ; k 3440 publié, 3440 modèle (W/m².K)
   VDI 45° : vitesse 0.396 publiée, 0.396 modèle (m/s) ; k 3596 publié, 3596 modèle (W/m².K)
   VDI 30° : vitesse 0.566 publiée, 0.566 modèle (m/s) ; k 3440 publié, 3440 modèle (W/m².K)
   facteur de surface 1.255, canaux 52 / 52
   h chaud      publié    32844   modèle    27463   écart -16.4 %
   h froid      publié    27811   modèle    22656   écart -18.5 %
   k propre     publié     9932   modèle     8708   écart -12.3 %
   perte chaud  publié   272087   modèle   265734   écart -2.3 %
   perte froid  publié   291799   modèle   268063   écart -8.1 %

.. admonition:: Validation : VDI Heat Atlas et Kakaç
   :class: validation

   **Source** : *VDI Heat Atlas*, 2ᵉ éd., Springer, 2010, chapitre N6 (H. Martin), § 5 p. 1520 ; S. Kakaç, H. Liu,
   A. Pramuanjaroenkij, *Heat Exchangers: Selection, Rating, and Thermal Design*, 4ᵉ éd., CRC Press, 2020,
   exemple 11.1 p. 411-415.
   **Montage** : propriétés de l'eau imprimées dans chaque ouvrage, code ci-dessus. Pour Kakaç, la longueur d'onde n'est
   pas donnée : elle est déduite du facteur de surface de 1,255 employé dans son calcul.

   .. list-table::
      :header-rows: 1
      :widths: 22 18 18 18 24

      * - Cas
        - Publié
        - Modèle
        - Écart
        - Grandeur
      * - VDI 60°
        - 0.262
        - 0.262
        - 0,0 %
        - vitesse (m/s)
      * - VDI 45°
        - 0.396
        - 0.396
        - 0,0 %
        - vitesse (m/s)
      * - VDI 30°
        - 0.566
        - 0.566
        - 0,0 %
        - vitesse (m/s)
      * - VDI 60°
        - 3440
        - 3440
        - 0,0 %
        - k (W/m².K)
      * - VDI 45°
        - 3596
        - 3596
        - 0,0 %
        - k (W/m².K)
      * - h chaud
        - 32844
        - 27463
        - −16,4 %
        - Kakaç, W/m².K
      * - h froid
        - 27811
        - 22656
        - −18,5 %
        - Kakaç, W/m².K
      * - k propre
        - 9932
        - 8708
        - −12,3 %
        - Kakaç, W/m².K
      * - perte chaud
        - 272087
        - 265734
        - −2,3 %
        - Kakaç, Pa
      * - perte froid
        - 291799
        - 268063
        - −8,1 %
        - Kakaç, Pa

   **Ce que disent les chiffres.** L'exemple du VDI est retrouvé : le modèle emploie ses formules, ce contrôle vérifie
   donc leur programmation. Kakaç emploie d'autres formules : le modèle donne un coefficient global 12 % plus bas et des
   pertes 2 à 8 % plus basses. L'angle de 45° évite la différence de convention entre les deux ouvrages.

   **Conclusion.** Comptez une incertitude de l'ordre de 10 à 20 % sur l'échange, et confirmez le choix par le calcul du
   fabricant. Ni l'un ni l'autre exemple n'est une mesure. Les surfaces ne sont pas comparées : Kakaç retient
   110 m² annoncés par le fabricant.

Voir aussi
----------

- :doc:`echangeurs` — calcul des températures et autres façons de donner ``UA`` ;
- :doc:`echangeur_double_tube` et :doc:`echangeur_calandre` — autres géométries ;
- :doc:`echangeur_tubes_segmentes` — échangeur avec changement d'état.
