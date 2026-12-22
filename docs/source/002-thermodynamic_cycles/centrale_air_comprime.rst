Centrale d'air comprimé — bilan
================================

À quoi ça sert
--------------

Le module ``ThermodynamicCycles.Compressor.compressed_air_plant`` fait le bilan
d'une centrale d'air comprimé autour de ses compresseurs :

- le **débit d'air libre** à aspirer pour fournir un débit normal (Nl/s, Nm³/h) ;
- le **débit de condensats** à évacuer, avant et après le sécheur ;
- la **chaleur dégagée dans la salle** et le **débit de ventilation** pour la limiter ;
- la **chaleur récupérable** sur l'eau de refroidissement ;
- le **travail isotherme**, référence pour juger une compression réelle.

Ce sont des bilans : ils ne remplacent pas la courbe d'un compresseur. La
compression elle-même reste celle de :doc:`compressor`, la taille du réservoir et
sa purge sont traitées dans :doc:`melangeur_flash_stockage`.

Exemple
-------

La centrale du chapitre 5 du *Compressed Air Manual* d'Atlas Copco (2015) :
besoin de 200 Nl/s, aspiration à 30 °C et 1 bar, 445 l/s aspirés à 60 %
d'humidité, service à 8 bar absolus, sécheur à 6 °C de point de rosée, 162 kW sur
l'arbre.

.. code-block:: python

   from ThermodynamicCycles.Compressor import compressed_air_plant as CA

   # Besoin : 200 Nl/s (0 °C, 1,013 bar) ; aspiration 30 °C, 1 bar
   q_fad = CA.free_air_delivery(200.0, 303.15, 1.00)
   print(f"air libre à aspirer : {q_fad:.1f} l/s")

   # Centrale de 445 l/s, air à 60 % d'humidité, 8 bar abs, sécheur à 6 °C de rosée
   f1, f2, f3 = CA.condensate_flow(445.0, 0.60, 303.15, 8.0, 279.15)
   print(f"eau aspirée {f1:.2f} g/s, restant dans l'air {f2:.2f} g/s, condensats {f3:.2f} g/s")

   # Salle : 162 kW sur l'arbre (94 % en chaleur), 175 kW au total, sécheur 14,1 kW, +10 K
   P, m, V = CA.room_heat_and_ventilation(162.0, 175.0, 14.1, 0.94, 10.0)
   print(f"chaleur dans la salle {P:.1f} kW -> ventilation {m:.2f} kg/s ({V:.1f} m3/s)")

   # Récupération : 70 % de l'arbre sur une boucle d'eau 60 -> 80 °C
   Q, m_eau = CA.waterborne_heat_recovery(162.0, 0.70, 60.0, 80.0)
   print(f"chaleur récupérée {Q:.1f} kW, débit d'eau {m_eau:.3f} kg/s")

Sortie réelle :

.. code-block:: text

   air libre à aspirer : 224.9 l/s
   eau aspirée 8.12 g/s, restant dans l'air 0.40 g/s, condensats 7.72 g/s
   chaleur dans la salle 179.4 kW -> ventilation 17.83 kg/s (15.0 m3/s)
   chaleur récupérée 113.4 kW, débit d'eau 1.353 kg/s

Les propriétés de l'air, de l'eau et de la vapeur saturante viennent de CoolProp.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Fonction
     - Entrées
   * - ``free_air_delivery(q_normal, T_inlet_K, p_inlet_bar)``
     - débit normal (unité conservée), température (K) et pression (bar abs) à
       l'aspiration ; conditions normales 0 °C et 1,013 bar modifiables
       (``T_normal_K``, ``p_normal_bar``).
   * - ``condensate_flow(q_fad_ls, relative_humidity, T_inlet_K, pressure_ratio, T_dewpoint_K)``
     - débit aspiré (l/s), humidité relative (0 à 1), température d'aspiration,
       rapport p service / p aspiration (absolues), point de rosée sous pression
       après séchage ; renvoie (eau aspirée, eau restante, condensats) en g/s.
   * - ``room_heat_and_ventilation(shaft_power_kW, package_power_kW, dryer_heat_kW, shaft_heat_fraction, delta_T_K)``
     - puissance sur l'arbre, puissance totale du groupe, chaleur du sécheur, part
       de l'arbre rejetée en chaleur (**donnée constructeur**, pas de défaut),
       échauffement admis de l'air de la salle ; renvoie (kW, kg/s, m³/s).
   * - ``waterborne_heat_recovery(shaft_power_kW, recovery_fraction, t_in_C, t_out_C)``
     - puissance sur l'arbre, part récupérable (**donnée constructeur**),
       températures d'entrée et de sortie de l'eau ; renvoie (kW, kg/s).
   * - ``isothermal_work(fluid, T_K, p1_Pa, p2_Pa)``
     - fluide CoolProp, température, pressions d'aspiration et de refoulement ;
       renvoie le travail réversible isotherme en J/kg.

Variante : en altitude, et la référence isotherme
-------------------------------------------------

.. code-block:: python

   from ThermodynamicCycles.Compressor import compressed_air_plant as CA

   # variante : même besoin à 2 500 m d'altitude (35 °C, 0,74 bar)
   print(f"{CA.free_air_delivery(200.0, 308.15, 0.74):.1f} l/s")
   # Compression réelle contre isotherme, 1 -> 8 bar, air à 20 °C
   w_iso = CA.isothermal_work("Air", 293.15, 1e5, 8e5) / 1e3
   print(f"travail isotherme {w_iso:.1f} kJ/kg")
   try:
       CA.condensate_flow(445.0, 0.10, 283.15, 1.0, 303.15)
   except ValueError as e:
       print("refusé :", e)

Sortie réelle :

.. code-block:: text

   308.9 l/s
   travail isotherme 174.8 kJ/kg
   refusé : condensate_flow : rosée après séchage plus humide que l'air aspiré (f2 13.5 > f1 0.419 g/s)

À 2 500 m, il faut aspirer 37 % d'air libre de plus pour le même débit normal.

Pièges
------

- **Débit normal et air libre ne sont pas le même débit.** Un compresseur est
  vendu en air libre aspiré (FAD) ; un besoin s'exprime souvent en Nl/s. Les
  confondre sous-dimensionne la centrale de 12 % à 30 °C, de plus en altitude.
- **Les parts de chaleur sont des données constructeur.** Le manuel cite
  « environ 94 % » de l'arbre en chaleur dans la salle et 70 % récupérable sur
  l'eau ; la bibliothèque n'en fixe aucune par défaut.
- **Pressions absolues.** Le rapport de pression des condensats se calcule en
  absolu : 7 bar effectifs à l'aspiration de 1 bar font un rapport de 8.
- **Une rosée impossible est refusée** : un sécheur ne peut pas rendre l'air plus
  humide qu'il n'est entré (cas limite ci-dessus).

Validation
----------

Atlas Copco, *Compressed Air Manual*, 8e éd. (2015), chapitre 5 (§ 5.3 à 5.7) et
§ 1.5.5 — test ``test/Reference/test_atlas_copco_2015_centrale_air.py`` de la
bibliothèque :

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Grandeur
     - Calculé
     - Publié
     - Écart
   * - Air libre pour 200 Nl/s, 30 °C, 1 bar
     - 224,85 l/s
     - 225
     - −0,1 %
   * - Même besoin à 2 500 m (35 °C, 0,74 bar)
     - 308,86 l/s
     - 309
     - −0,05 %
   * - Chaleur dans la salle
     - 179,38 kW
     - ≈ 180
     - le manuel arrondit
   * - Ventilation (+10 K)
     - 17,83 kg/s, 15,0 m³/s
     - 17,9, ≈ 15
     - le manuel divise 180 kW
   * - Chaleur récupérée, débit d'eau
     - 113,4 kW, 1,353 kg/s
     - 113, 1,35
     - < 0,4 %
   * - Eau aspirée
     - 8,12 g/s
     - 8,0
     - +1,5 %
   * - Compression isentropique / isotherme, 1 → 8 bar
     - 1,366
     - +37 %
     - —

L'écart sur l'eau aspirée vient de la table du manuel : 0,030078 g/l de vapeur
saturante à 30 °C, contre 0,030415 pour CoolProp. Il est déclaré dans le test.

Dans PyqtSimulator
------------------

Le nœud **Centrale d'air comprimé (bilan)** (famille des machines tournantes)
reprend ces cinq calculs. La scène *Centrale d'air comprime - bilan (Atlas Copco
2015 ch. 5)*, dans *File > Exemples > Composants et utilités*, rejoue l'exemple
ci-dessus et la variante en altitude : voir
:doc:`../interface/scenes/centrale_d_air_comprime_bilan_atlas_copco_2015_ch_5`.

Le même nœud est proposé dans le P&ID de la plateforme pour un compresseur
(classe IFC « IfcCompressor »).

Voir aussi
----------

- :doc:`compressor` — la compression elle-même (rendement, refoulement) ;
- :doc:`melangeur_flash_stockage` — volume du réservoir d'air comprimé, condensat
  et purge ;
- :doc:`../011-cee/industrie` — fiches CEE de l'air comprimé (sécheur,
  séquenceur, récupération de chaleur).
