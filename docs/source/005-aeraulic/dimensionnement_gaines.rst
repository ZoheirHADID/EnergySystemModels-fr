.. _dimensionnement_gaines:

Dimensionner et équilibrer un réseau de gaines
==============================================

**À quoi ça sert.** Vous avez les débits, les longueurs et le tracé. ``DuctSizing`` donne les diamètres et les
pertes de charge, ``Balancing`` le réglage des registres. Ce sont des fonctions : rien à raccorder.

Exemple
-------

.. code-block:: python

   from ThermodynamicCycles.Aeraulic import Balancing, DuctSizing

   M3H = 1 / 3600
   # Gaine principale qui dessert quatre locaux de 900 m3/h. sum_C : somme des coefficients de perte (coudes, tés, bouche)
   RESEAU = [
       dict(id="P1", parent=None, flow_m3_s=3600 * M3H, length_m=10, sum_C=0.5),
       dict(id="P2", parent="P1", flow_m3_s=2700 * M3H, length_m=8, sum_C=0.2),
       dict(id="P3", parent="P2", flow_m3_s=1800 * M3H, length_m=8, sum_C=0.2),
       dict(id="P4", parent="P3", flow_m3_s=900 * M3H, length_m=8, sum_C=0.2),
       dict(id="B1", parent="P1", flow_m3_s=900 * M3H, length_m=4, sum_C=2.0),
       dict(id="B2", parent="P2", flow_m3_s=900 * M3H, length_m=4, sum_C=2.0),
       dict(id="B3", parent="P3", flow_m3_s=900 * M3H, length_m=4, sum_C=2.0),
       dict(id="B4", parent="P4", flow_m3_s=900 * M3H, length_m=4, sum_C=2.0)]
   CHEMINS = {"local 1": ["P1", "B1"], "local 2": ["P1", "P2", "B2"], "local 3": ["P1", "P2", "P3", "B3"],
              "local 4": ["P1", "P2", "P3", "P4", "B4"]}

   gaines = DuctSizing.size_equal_friction(RESEAU, target_velocity=6)
   print(f"perte de conception : {gaines.attrs['j_design_pa_m']:.2f} Pa/m")
   for nom, g in gaines.iterrows():
       print(f"{nom} : {g.flow_m3_s * 3600:4.0f} m3/h, Ø {1000 * g.D_norm_m:3.0f} mm, {g.V_m_s:.1f} m/s, {g.j_pa_m:.2f} Pa/m, {g.delta_P_pa:4.1f} Pa")
   for nom, (pertes, desequilibre) in DuctSizing.system_unbalance(gaines, CHEMINS).items():
       print(f"{nom} : {pertes:.0f} Pa, déséquilibre {100 * desequilibre:.0f} %")

Sortie réelle :

.. code-block:: text

   perte de conception : 0.53 Pa/m
   P1 : 3600 m3/h, Ø 500 mm, 5.1 m/s, 0.53 Pa/m, 13.1 Pa
   P2 : 2700 m3/h, Ø 500 mm, 3.8 m/s, 0.31 Pa/m,  4.3 Pa
   P3 : 1800 m3/h, Ø 400 mm, 4.0 m/s, 0.44 Pa/m,  5.4 Pa
   P4 :  900 m3/h, Ø 315 mm, 3.2 m/s, 0.40 Pa/m,  4.4 Pa
   B1 :  900 m3/h, Ø 315 mm, 3.2 m/s, 0.40 Pa/m, 14.0 Pa
   B2 :  900 m3/h, Ø 315 mm, 3.2 m/s, 0.40 Pa/m, 14.0 Pa
   B3 :  900 m3/h, Ø 315 mm, 3.2 m/s, 0.40 Pa/m, 14.0 Pa
   B4 :  900 m3/h, Ø 315 mm, 3.2 m/s, 0.40 Pa/m, 14.0 Pa
   local 1 : 27 Pa, déséquilibre 34 %
   local 2 : 31 Pa, déséquilibre 24 %
   local 3 : 37 Pa, déséquilibre 11 %
   local 4 : 41 Pa, déséquilibre 0 %

Vous choisissez la **vitesse au départ**. Elle fixe le premier diamètre, donc la perte par mètre, que les autres
gaines ne dépassent pas. Le ventilateur doit vaincre le chemin le plus résistant : 41 Pa, plus la centrale
d'air et les bouches non comptées ici.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Réglage
     - Valeur à saisir
   * - ``id``, ``parent``
     - Nom de la gaine et de celle qui l'alimente. Gaine de départ en premier, puis de l'amont vers l'aval
   * - ``flow_m3_s``, ``length_m``
     - Débit en **m³/s** et longueur en m
   * - ``sum_C``
     - Somme des coefficients de perte des accessoires : :doc:`coude_aeraulique`, :doc:`te_aeraulique`
   * - ``target_velocity``
     - Vitesse au départ, en m/s. Repères : 5 à 8 en bâtiment public, 6 à 12 en industrie
       (``duct_sizes.velocity_range``)
   * - ``series``
     - ``"principal"`` (63, 80, 100… 1 250 mm), ``"both"`` pour ajouter les tailles intermédiaires, ou vos diamètres
       en mètres
   * - ``rho``, ``epsilon``
     - Masse volumique de l'air (1,2 kg/m³) et rugosité (0,00009 m)

Variante : vitesse et méthode
-----------------------------

.. code-block:: python

   # variante : vitesse au départ, méthode, énergie du ventilateur (rendement 0,60, 4 000 h/an)
   METHODES = {"perte constante": DuctSizing.size_equal_friction, "regain statique": DuctSizing.size_static_regain}
   for nom, methode in METHODES.items():
       for vitesse in (4, 6, 8):
           g = methode(RESEAU, target_velocity=vitesse)
           pertes_max = max(p for p, _ in DuctSizing.system_unbalance(g, CHEMINS).values())
           energie = pertes_max * RESEAU[0]["flow_m3_s"] / 0.60 * 4000 / 1000
           tole = 3.1416 * sum(g.D_norm_m * g.length_m)
           print(f"{nom}, {vitesse} m/s : {pertes_max:4.0f} Pa, {energie:4.0f} kWh/an, {tole:3.0f} m2 de tôle, "
                 f"P1 à P4 : {' / '.join(f'{1000 * d:.0f}' for d in g.D_norm_m[:4])} mm")

Sortie réelle :

.. code-block:: text

   perte constante, 4 m/s :   15 Pa,  100 kWh/an,  78 m2 de tôle, P1 à P4 : 630 / 630 / 500 / 400 mm
   perte constante, 6 m/s :   41 Pa,  275 kWh/an,  62 m2 de tôle, P1 à P4 : 500 / 500 / 400 / 315 mm
   perte constante, 8 m/s :  112 Pa,  750 kWh/an,  49 m2 de tôle, P1 à P4 : 400 / 400 / 315 / 250 mm
   regain statique, 4 m/s :   10 Pa,   67 kWh/an,  90 m2 de tôle, P1 à P4 : 630 / 630 / 630 / 500 mm
   regain statique, 6 m/s :   27 Pa,  180 kWh/an,  71 m2 de tôle, P1 à P4 : 500 / 500 / 500 / 400 mm
   regain statique, 8 m/s :   71 Pa,  474 kWh/an,  57 m2 de tôle, P1 à P4 : 400 / 400 / 400 / 315 mm

* **De 8 à 6 m/s : 63 % d'énergie en moins** pour un quart de tôle en plus.
* **Le regain statique** garde des gaines plus grosses en aval : moins de pression, plus de tôle.

Régler les registres
--------------------

.. code-block:: python

   # Réglage des registres de branche
   pertes = {nom: p for nom, (p, _) in DuctSizing.system_unbalance(gaines, CHEMINS).items()}
   a_ajouter = Balancing.required_register_losses(pertes)
   for (nom, dp), branche in zip(a_ajouter.items(), ("B1", "B2", "B3", "B4")):
       g = gaines.loc[branche]
       xi = Balancing.xi_from_added_loss(dp, rho=1.2, velocity_m_s=g.V_m_s)
       r = Balancing.register_setting_from_xi(xi, "CD9-1", D_over_Do=1.0)
       print(f"{nom} : {dp:4.1f} Pa à ajouter, coefficient {xi:.2f}, papillon à {r['position']:.0f}° ({r['status']})")

   debits = {nom: 900 * M3H for nom in pertes}
   for titre, registres in (("sans réglage", {}), ("registres réglés", a_ajouter)):
       v = Balancing.verify_balance(pertes, registres, target_flows_m3_s=debits)
       print(titre, ":", ", ".join(f"{q * 3600:.0f}" for q in v["flows_m3_s"].values()), "m3/h")
       for message in v["flags"]:
           print("  signalé :", message)

Sortie réelle :

.. code-block:: text

   local 1 : 14.2 Pa à ajouter, coefficient 2.29, papillon à 22° (ok)
   local 2 :  9.9 Pa à ajouter, coefficient 1.60, papillon à 19° (ok)
   local 3 :  4.4 Pa à ajouter, coefficient 0.72, papillon à 10° (ok)
   local 4 :  0.0 Pa à ajouter, coefficient 0.00, papillon à 0° (oversized)
   sans réglage : 1111, 1032, 953, 900 m3/h
     signalé : desequilibre initial de 34 % : au-dela de 30 %, ASHRAE recommande de reprendre les DIAMETRES plutot que d'ajouter des registres (Fundamentals 2021 SI, ch.21, p.21.19)
     signalé : branche 'local 1' : ecart de debit de +23.4 %, hors de la tolerance de +/-10 % (ANSI/ASHRAE Standard 111-2024)
     signalé : branche 'local 2' : ecart de debit de +14.7 %, hors de la tolerance de +/-10 % (ANSI/ASHRAE Standard 111-2024)
   registres réglés : 900, 900, 900, 900 m3/h
     signalé : desequilibre initial de 34 % : au-dela de 30 %, ASHRAE recommande de reprendre les DIAMETRES plutot que d'ajouter des registres (Fundamentals 2021 SI, ch.21, p.21.19)

* **Le local le plus proche prend trop d'air.** Son registre ajoute la perte qui manque.
* **Au-delà de 30 % de déséquilibre**, réduisez d'abord les branches proches, puis réglez.
* ``oversized`` : même grand ouvert, le registre freine plus que demandé. N'en mettez pas sur le chemin le plus résistant.
* **Débits « sans réglage » : ordre de grandeur.** Le calcul traite chaque chemin comme indépendant, alors que P1 est commune.
* **Locaux en surpression ou en dépression** : passez leurs pressions par ``room_pressures_pa``.
* Ce sont des préréglages. La mesure des débits sur site reste nécessaire.

Pièges et cas limites
---------------------

.. code-block:: python

   # raccordement terminal : diamètre de l'entrée de la boîte ou du diffuseur, donné par D_m
   def terminaux(**donnee):
       return [dict(s, terminal=True, **donnee) if s["id"].startswith("B") else s for s in RESEAU]

   g = DuctSizing.size_equal_friction(terminaux(D_m=0.250), target_velocity=6)
   print(f"terminal, D_m = 0,250 : B1 en Ø {1000 * g.D_norm_m['B1']:.0f} mm, {g.V_m_s['B1']:.1f} m/s, {g.delta_P_pa['B1']:.0f} Pa")

   # cas refusés : terminal sans diamètre, débit nul
   for nom, liste in (("terminal sans D_m", terminaux()), ("débit nul", [dict(id="P1", flow_m3_s=0, length_m=5)])):
       try:
           DuctSizing.size_equal_friction(liste, target_velocity=6)
       except ValueError as refus:
           print(f"refusé, {nom} : {refus}")

   # cas limite : vitesse impossible à tenir, signalée sans arrêter le calcul
   g = DuctSizing.size_equal_friction([dict(id="P1", flow_m3_s=20, length_m=5)], target_velocity=8)
   print(f"20 m3/s : Ø {1000 * g.D_norm_m['P1']:.0f} mm, {g.V_m_s['P1']:.1f} m/s ;", g.attrs["flags"][0])

   # cas refusé : registre inconnu
   try:
       Balancing.register_setting_from_xi(2.0, "papillon")
   except ValueError as refus:
       print("refusé :", refus)

   # dépoussiérage : la vitesse est un minimum, le diamètre est arrondi vers le bas
   g = DuctSizing.size_constant_velocity([dict(id="hotte", flow_m3_s=0.850, length_m=6)], transport_velocity=20, series="both")
   print(f"hotte à 850 l/s : Ø {1000 * g.D_norm_m['hotte']:.0f} mm, {g.V_m_s['hotte']:.1f} m/s")

Sortie réelle :

.. code-block:: text

   terminal, D_m = 0,250 : B1 en Ø 250 mm, 5.1 m/s, 36 Pa
   refusé, terminal sans D_m : section 'B1' : raccordement terminal sans diametre. Donner D_m (m), l'entree de la boite VAV ou du diffuseur, ou choisir terminal_sizing='method' (dimensionne comme les autres sections)
   refusé, débit nul : section 'P1' : flow_m3_s doit etre > 0 (recu 0)
   20 m3/s : Ø 1250 mm, 16.3 m/s ; section initiale : meme le plus grand diametre de la serie depasse la vitesse cible
   refusé : registre 'papillon' inconnu : attendu 'iris' ou l'un de ['CD9-1', 'CR9-1', 'CR9-3', 'CR9-4'].
   hotte à 850 l/s : Ø 225 mm, 21.4 m/s

* **Un raccordement** ``terminal=True`` **prend le diamètre de la boîte ou du diffuseur** : saisissez ``D_m``, en mètres. Si vous
  ne le connaissez pas, ``terminal_sizing="method"`` dimensionne la branche comme les autres. Avant la version 202612230630,
  elle recevait le plus petit diamètre de la série, quel que soit le débit : refaites ces calculs.
* **Contrôlez toujours la colonne** ``V_m_s`` **et** ``attrs["flags"]`` : une vitesse intenable est signalée, pas refusée.
* **Le message « plus de 4,5 m »** de la colonne ``flags`` apparaît sur presque toutes les gaines. Il ne change pas le calcul.
* **Dépoussiérage** : employez ``size_constant_velocity``. Une gaine trop grosse laisse retomber les poussières.
* **``required_register_losses`` attend un dictionnaire nom → perte (Pa).** La classe ``BranchState`` (nom, ``delta_p_pa``)
  décrit une branche, mais aucune fonction ne la lit : convertissez une liste de branches en dictionnaire.

  .. code-block:: python

     from ThermodynamicCycles.Aeraulic import Balancing, BranchState

     branches = [BranchState("B1", 120.0), BranchState("B2", 95.0), BranchState("B3", 70.0)]
     try:
         Balancing.required_register_losses(branches)
     except AttributeError as err:
         print("liste refusée :", err)
     pertes = {b.name: b.delta_p_pa for b in branches}
     print(Balancing.required_register_losses(pertes))

  Sortie réelle :

  .. code-block:: text

     liste refusée : 'list' object has no attribute 'items'
     {'B1': 0.0, 'B2': 25.0, 'B3': 50.0}

  La branche la plus chargée (B1) garde son registre ouvert ; les autres reçoivent l'écart.

  .. figure:: ../images/005_registres_branches_equilibrage.svg
     :alt: Perte de charge de chaque branche et perte ajoutée par son registre
     :align: center
     :width: 520px

     Les trois ``BranchState`` de l'exemple, convertis en dictionnaire pour ``required_register_losses``. B1, la plus
     chargée avec 120 Pa, garde son registre ouvert ; B2 reçoit 25 Pa et B3 50 Pa, comme dans la sortie. Les trois
     branches finissent à 120 Pa : le registre égalise les pertes sur celle de la branche la plus chargée.

Contrôle sur l'exemple 8 d'ASHRAE
---------------------------------

.. code-block:: python

   # ASHRAE 2021, exemple 8 : air à 0,978 kg/m3, 15,2 m/s au départ, antennes de 200 mm
   def section(nom, parent, debit, longueur, C, par_diametre=None, terminal=False):
       return dict(id=nom, parent=parent, flow_m3_s=debit, length_m=longueur, sum_C=C, sum_C_by_D_mm=par_diametre, terminal=terminal)

   EXEMPLE = [section(2, 1, 1.52, 6, 0.06), section(4, 2, 1.14, 6, 0.14, {375: 0.13, 350: 0.14}),
              section(6, 4, 0.76, 6, 0.13, {350: 0.14, 325: 0.15, 300: 0.13}), section(8, 6, 0.38, 4.5, 0.14, {325: 0.20}),
              section(3, 2, 0.38, 1.5, 2.25, terminal=True), section(5, 4, 0.38, 1.5, 2.05, terminal=True),
              section(7, 6, 0.38, 1.5, 1.96, terminal=True), section(9, 8, 0.38, 3, 1.82, terminal=True)]
   TRAJETS = {"A": [2, 3], "B": [2, 4, 5], "C": [2, 4, 6, 7], "D": [2, 4, 6, 8, 9]}
   PUBLIE = {"perte constante": ((375, 350, 300, 225), (206, 223, 244, 269)),
             "regain statique": ((375, 350, 325, 250), (206, 223, 232, 252))}
   for nom, (diametres, pressions) in PUBLIE.items():
       g = METHODES[nom](EXEMPLE, 15.2, rho=0.978, epsilon=0.00012, series="ashrae_example8")
       calcul = [DuctSizing.path_total_pressure(g, t) + 1 for t in TRAJETS.values()]      # + 1 Pa : sortie du ventilateur
       print(f"{nom} : diamètres {[round(1000 * g.D_norm_m[k]) for k in (2, 4, 6, 8)]}, publiés {list(diametres)}")
       print("   pertes A à D :", ", ".join(f"{c:.0f} / {p} Pa ({100 * (c / p - 1):+.1f} %)" for c, p in zip(calcul, pressions)))

Sortie réelle :

.. code-block:: text

   perte constante : diamètres [375, 350, 300, 225], publiés [375, 350, 300, 225]
      pertes A à D : 203 / 206 Pa (-1.2 %), 219 / 223 Pa (-1.6 %), 241 / 244 Pa (-1.2 %), 266 / 269 Pa (-1.2 %)
   regain statique : diamètres [375, 350, 325, 250], publiés [375, 350, 325, 250]
      pertes A à D : 203 / 206 Pa (-1.2 %), 219 / 223 Pa (-1.6 %), 232 / 232 Pa (+0.1 %), 247 / 252 Pa (-1.8 %)

.. admonition:: Validation : ASHRAE Fundamentals 2021, ch. 21, exemple 8
   :class: validation

   **Source.** *ASHRAE Handbook, Fundamentals* (SI) 2021, ch. 21, tables 17 et 18, p. 21.29, relues.

   **Montage.** Gaine principale de quatre tronçons et quatre antennes de 200 mm, 15,2 m/s au départ.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Attendu
        - Modèle
        - Écart
      * - Diamètres, perte constante
        - 375 / 350 / 300 / 225 mm
        - 375 / 350 / 300 / 225 mm
        - 0
      * - Diamètres, regain statique
        - 375 / 350 / 325 / 250 mm
        - 375 / 350 / 325 / 250 mm
        - 0
      * - Chemin D, perte constante
        - 269 Pa
        - 266 Pa
        - −1,2 %
      * - Chemin D, regain statique
        - 252 Pa
        - 247 Pa
        - −1,8 %

   **Ce que disent les chiffres.** Les huit pertes de charge sont à 1,8 % près au plus. La rugosité, 0,12 mm, est donnée
   par l'énoncé (p. 21.23).

   **Conclusion.** Les deux méthodes choisissent les bons diamètres de la gaine principale. Les 200 mm des antennes ne prouvent
   rien : c'est une donnée de l'exemple. Le réglage des registres n'est pas contrôlé ici.

Voir aussi : :doc:`perte_pression_lineaire`, :doc:`registre_iris`, :doc:`registre_lames`, :doc:`ventilateur`.
