.. _debit-variable:

Ventilateur ou pompe à débit variable : registre, variateur, gain
=================================================================

Pour chiffrer le passage d'un registre, d'une vanne ou d'un débit constant à un variateur : relevez la puissance au débit
nominal et le nombre d'heures par an à chaque débit. ``Electrical.VariableFlowProfile`` donne la consommation avant, la
consommation après, l'économie et le temps de retour.

Il faut saisir :

- la **puissance au débit nominal**, sans organe de réglage. Puissance électrique mesurée : laissez ``motor_efficiency`` à 1.
  Puissance à l'arbre : donnez le rendement du moteur ;
- le **profil** : la liste des débits, en % du nominal, et la liste des heures par an de chaque palier ;
- le **réglage avant** et le **réglage après** ;
- le prix du kWh et l'investissement, si vous voulez le gain et le temps de retour.

.. math::

   E = \frac{P_{nominale}}{\eta_{moteur}} \sum_i h_i \, p(q_i)

.. math::

   \text{vitesse variable, similitude :}\quad p(q) = \frac{q \left[ s + (1 - s)\, q^2 \right]}{\eta_{variateur}}

``q`` est le débit relatif, ``h`` la durée du palier, ``p`` la puissance relative du réglage. ``s`` est la part de la
pression nominale qui ne dépend pas du débit : consigne de pression en gaine, hauteur géométrique d'une pompe. Avec
``s = 0``, on retrouve la loi du cube.

Choisir le réglage
------------------

.. list-table::
   :header-rows: 1
   :widths: 34 38 28

   * - ``mode_before``, ``mode_after``
     - Quand le choisir
     - Puissance relative
   * - ``débit constant``
     - Aucun réglage : l'appareil débite toujours le nominal
     - 100 %
   * - ``étranglement au refoulement``
     - Registre d'un ventilateur ou vanne d'une pompe
     - courbe publiée
   * - ``aubages d'entrée``
     - Ventilateur à aubages mobiles ; refusé pour une pompe
     - courbe publiée
   * - ``marche/arrêt``
     - L'appareil tourne à plein débit une partie du temps
     - égale au débit
   * - ``vitesse variable, similitude``
     - Variateur, quand vous connaissez la part de pression fixe
     - formule ci-dessus
   * - ``vitesse variable, courbe publiée``
     - Variateur, en première estimation ; pertes du variateur comprises
     - courbe publiée
   * - ``courbe saisie``
     - Vous avez la courbe du constructeur ou des mesures : le plus sûr
     - vos points

Deux sources de courbes, à choisir avec ``curve_source`` :

.. list-table::
   :header-rows: 1
   :widths: 22 40 38

   * - Source
     - Machines
     - Débits couverts
   * - ``Kreith 2007`` (défaut)
     - ventilateurs et pompes
     - 30 à 100 %
   * - ``Krarti 2011``
     - ventilateurs seulement
     - 40 à 100 %

La fonction ``power_ratio`` donne la puissance relative d'un réglage à un débit :

.. code-block:: python

    from Electrical import VariableFlowProfile as V

    print("ventilateur à 50 % du débit    Kreith  Krarti")
    for mode in V.MODES[:-1]:                         # tous, sauf la courbe saisie
        a, b = (V.power_ratio(mode, 50, source=source) for source in (V.KREITH, V.KRARTI))
        print(f"{mode:33s} {a:4.1f} %  {b:4.1f} %")

Sortie réelle :

.. code-block:: text

   ventilateur à 50 % du débit    Kreith  Krarti
   débit constant                    100.0 %  100.0 %
   étranglement au refoulement       74.0 %  82.5 %
   aubages d'entrée                  50.0 %  56.0 %
   marche/arrêt                      50.0 %  50.0 %
   vitesse variable, similitude      12.5 %  12.5 %
   vitesse variable, courbe publiée  22.0 %  26.0 %

Pour un même réglage, les deux sources s'écartent ici de 4 à 9 points. Ce sont des courbes types : avant d'investir, refaites
le calcul avec la courbe de votre appareil.

Premier calcul : quatre réglages pour un ventilateur
----------------------------------------------------

.. code-block:: python

    # Krarti (2011), exemple 7.2 : 35 hp à l'arbre, 3 500 h par an, aujourd'hui à débit constant
    def ventilateur(mode, investissement):
        v = V.Object()
        v.power_full_kW = 35 * 0.746             # puissance à l'arbre
        v.motor_efficiency = 0.90
        v.flow_pct = [100, 80, 60, 40]           # % du débit nominal
        v.hours = [350, 1400, 1400, 350]         # h/an de chaque palier
        v.mode_before, v.mode_after = V.CONSTANT, mode
        v.curve_source = V.KRARTI
        v.energy_price, v.investment, v.currency = 0.05, investissement, "$"
        v.calculate()
        return v

    print(f"Débit constant : {ventilateur(V.AUCUN, None).energy_before:.0f} kWh/an")
    for mode, prix in ((V.ETRANGLEMENT, 3500), (V.AUBAGES, 8000), (V.VITESSE_PUBLIEE, 9000), (V.SIMILITUDE, 9000)):
        v = ventilateur(mode, prix)
        print(f"{mode:33s} {v.energy_after:6.0f} kWh/an, gain {v.annual_gain:4.0f} $/an, retour {v.payback:.1f} ans")
    print(v.message)

Sortie réelle :

.. code-block:: text

   Débit constant : 101539 kWh/an
   étranglement au refoulement        92705 kWh/an, gain  442 $/an, retour 7.9 ans
   aubages d'entrée                   71788 kWh/an, gain 1488 $/an, retour 5.4 ans
   vitesse variable, courbe publiée   52394 kWh/an, gain 2457 $/an, retour 3.7 ans
   vitesse variable, similitude       40372 kWh/an, gain 3058 $/an, retour 2.9 ans
   Loi du cube : gain maximal, sans pression fixe. Sous 50 % du débit, le rendement baisse : gain surestimé.

Le livre publie 101 539 kWh/an à débit constant, puis 92 690, 71 832, 52 394 et 40 587 kWh/an. Ses temps de retour sont de
7,9, 5,4, 3,7 et 3,0 ans.

La dernière ligne est la loi du cube, sans pression fixe ni pertes de variateur. Ne la prenez pas pour un projet : elle
économise 12 022 kWh/an de plus que la courbe publiée du même variateur.

Pompe : saisir la part de pression fixe
---------------------------------------

Divisez la hauteur à débit nul par la hauteur au débit nominal, toutes deux lues sur la courbe du **réseau**. Pour un
ventilateur, divisez la consigne de pression en gaine par la pression totale nominale.

.. code-block:: python

    # Emadi (2005), p. 277-279 : pompe de 125 hp à 75 % du débit
    def pompe(part_fixe, rendement_variateur=1.0):
        p = V.Object()
        p.machine = V.POMPE
        p.power_full_kW = 100.81                 # puissance électrique au débit nominal
        p.flow_pct, p.hours = [75], [4000]
        p.mode_before, p.mode_after = V.ETRANGLEMENT, V.SIMILITUDE
        p.static_fraction, p.drive_efficiency = part_fixe, rendement_variateur
        p.calculate()
        return p

    s = 25.5 / 137                               # hauteurs en pieds : débit nul, débit nominal
    print(f"Vanne : {pompe(0).mean_power_before:.1f} kW")
    for titre, cas in (("loi du cube", pompe(0)), (f"part fixe {s:.3f}", pompe(s)),
                       ("et variateur à 0,95", pompe(s, 0.95))):
        print(f"{titre:20s} {cas.mean_power_after:4.1f} kW, économie {cas.savings_pct:.1f} %")

Sortie réelle :

.. code-block:: text

   Vanne : 86.7 kW
   loi du cube          42.5 kW, économie 50.9 %
   part fixe 0.186      48.7 kW, économie 43.8 %
   et variateur à 0,95  51.2 kW, économie 40.9 %

Le livre donne 48 % de la puissance nominale à ce débit, soit 48,4 kW. La loi du cube est 12 % trop basse. Si le rendement du variateur manque,
``vsd_efficiency_emadi`` donne une valeur type : :doc:`moteur_variateur`.

Saisir sa propre courbe
-----------------------

Choisissez ``courbe saisie`` et donnez les points {débit % : puissance %} dans ``curve_before`` ou ``curve_after``. La courbe
doit couvrir tous les débits du profil. Ici, les deux points viennent de ``FanPower`` (:doc:`../005-aeraulic/ventilateur`).

.. code-block:: python

    # Beggs (2009), exemple 14.3 : 2,06 m³/s sous 500 Pa, ramenés à 1,8 m³/s
    from ThermodynamicCycles.Aeraulic.FanPower import FanPower

    def puissance_W(debit, pression):
        f = FanPower()
        f.qv_m3_s, f.delta_P_total, f.eta_fan = debit, pression, 1.0     # puissance de l'air, comme le livre
        f.calculate()
        return f.P_electric_W

    nominal, registre = puissance_W(2.06, 500), puissance_W(1.8, 750)    # registre fermé : 750 Pa
    q = 100 * 1.8 / 2.06

    b = V.Object()
    b.power_full_kW = nominal / 1000
    b.flow_pct, b.hours = [q], [1000]
    b.mode_before, b.curve_before = V.SAISIE, {q: 100 * registre / nominal, 100: 100}
    b.mode_after = V.SIMILITUDE
    b.calculate()
    print(f"Registre {1000 * b.mean_power_before:.0f} W, vitesse réduite {1000 * b.mean_power_after:.1f} W, "
          f"économie {b.savings_pct:.1f} %")

Sortie réelle :

.. code-block:: text

   Registre 1350 W, vitesse réduite 687.2 W, économie 49.1 %

Le livre publie 1 350 W, 687,2 W et 49,1 %. Fermer le registre augmente ici la puissance, de 1 030 à 1 350 W : la pression
monte plus que le débit ne baisse. Aucune courbe publiée ne montre ce cas ; seule la courbe de votre appareil le donne.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 20 50

   * - Attribut
     - Défaut
     - Rôle
   * - ``power_full_kW``
     - vide
     - Puissance au débit nominal, sans organe de réglage, en kW
   * - ``motor_efficiency``
     - 1
     - Rendement du moteur, si la puissance est à l'arbre ; 1 = puissance électrique
   * - ``flow_pct``, ``hours``
     - vide
     - Débits (% du nominal) et heures par an : deux listes de même longueur, sans les heures d'arrêt
   * - ``machine``
     - ``ventilateur``
     - ``ventilateur`` ou ``pompe`` ; change la courbe publiée
   * - ``mode_before``
     - ``étranglement au refoulement``
     - Réglage actuel
   * - ``mode_after``
     - ``aucun``
     - Réglage projeté ; ``aucun`` = consommation actuelle seule
   * - ``curve_source``
     - ``Kreith 2007``
     - Source des courbes publiées
   * - ``static_fraction``
     - 0
     - Similitude : part de pression fixe, de 0 à 1
   * - ``drive_efficiency``
     - 1
     - Similitude : rendement du variateur
   * - ``curve_before``, ``curve_after``
     - vide
     - Courbe saisie : {débit % : puissance %}
   * - ``energy_price``, ``investment``
     - vide
     - Prix du kWh et investissement ; vides = non chiffrés
   * - ``currency``
     - vide
     - Libellé seulement : aucune conversion

Une saisie inutile au réglage choisi n'est pas prise en compte ; ``message`` le signale, sauf pour ``curve_source``.

Variante : une centrale d'air à registre, de 15 kW électriques. Le gain dépend de la consigne de pression en gaine.

.. code-block:: python

    # variante : votre profil, puis l'effet de la pression fixe sur le gain
    cta = V.Object()
    cta.power_full_kW = 15.0                         # wattmètre, registre ouvert
    cta.flow_pct = [100, 85, 70, 50]
    cta.hours = [300, 1200, 1500, 1000]
    cta.mode_before = V.ETRANGLEMENT
    cta.energy_price, cta.investment, cta.currency = 0.15, 6000, "EUR"     # valeurs d'exemple

    cta.mode_after = V.VITESSE_PUBLIEE
    cta.calculate()
    print(f"Aujourd'hui : {cta.energy_before:.0f} kWh/an, débit moyen {cta.mean_flow_pct:.0f} %")
    print(f"Courbe publiée : {cta.annual_gain:.0f} EUR/an, retour {cta.payback:.1f} ans")

    cta.mode_after, cta.drive_efficiency = V.SIMILITUDE, 0.95
    for part in (0.0, 0.2, 0.4, 0.6):
        cta.static_fraction = part
        cta.calculate()
        print(f"Pression fixe {part:.0%} : {cta.annual_gain:.0f} EUR/an, retour {cta.payback:.1f} ans")

Sortie réelle :

.. code-block:: text

   Aujourd'hui : 52815 kWh/an, débit moyen 72 %
   Courbe publiée : 3478 EUR/an, retour 1.7 ans
   Pression fixe 0% : 3952 EUR/an, retour 1.5 ans
   Pression fixe 20% : 3386 EUR/an, retour 1.8 ans
   Pression fixe 40% : 2821 EUR/an, retour 2.1 ans
   Pression fixe 60% : 2256 EUR/an, retour 2.7 ans

Une pression fixe de 60 % enlève 43 % du gain de la loi du cube. Relevez la consigne de pression en gaine avant d'annoncer un
temps de retour, et abaissez-la si le réseau le permet.

Limites
-------

- **Rendement constant de la machine et du moteur** dans la similitude. Sous 50 % du débit, la consommation réelle est plus
  forte : 13 % d'écart sur la pompe d'Emadi à 50 % du débit.
- **Courbes types.** Hors de leur plage de débit, le calcul est refusé.
- **Puissance nominale sans l'organe de réglage.** Les courbes de Kreith dépassent 100 % au débit nominal : elles comptent
  déjà la perte de l'organe ou du variateur.
- **Ni vitesse minimale, ni énergie de démarrage, ni prime de puissance.** Pour la prime, voir
  :doc:`../010-achat-energie/facture_generique`.
- **Heures d'arrêt.** Ne les saisissez pas : un débit nul est refusé. Le total ne peut pas dépasser 8 784 h.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Débit variable (ventilateur, pompe) » (851). Scène « Audit - debit variable, ventilateur et pompe (Krarti et Beggs) »,
dans **Exemples > 10 - Audit, comptage et tarifs > Économies : moteurs, pompes et électricité** : les quatre réglages de
Krarti, le parking, le ventilateur de Beggs, la pompe d'Emadi et le ventilateur de Turner.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 46 20 20 14

   * - Cas (pages du PDF)
     - Publié
     - Calculé
     - Écart
   * - Krarti 7.2, p. 187-189 : débit constant
     - 101 539 kWh/an
     - 101 539
     - nul
   * - Même exemple : registre
     - 92 690 kWh/an
     - 92 705
     - < 0,1 %
   * - Même exemple : aubages d'entrée
     - 71 832 kWh/an
     - 71 788
     - −0,1 %
   * - Même exemple : variateur, courbe publiée
     - 52 394 kWh/an
     - 52 394
     - nul
   * - Même exemple : loi du cube
     - 40 587 kWh/an
     - 40 372
     - −0,5 %
   * - Beggs 14.3, p. 304-305 : registre, puis vitesse réduite
     - 1 350 ; 687,2 W
     - 1 350 ; 687,2 W
     - nul
   * - Emadi, p. 277-279, pompe : 75 % du débit, puissance relative
     - 48,0 %
     - 48,3 %
     - +0,6 %
   * - Même pompe : 50 % du débit
     - 22,4 %
     - 19,5 %
     - **−13 %**
   * - Même pompe avec une vanne : 75 et 50 % du débit
     - 92,65 ; 80,56 kW
     - 86,7 ; 71,6 kW
     - **−6 ; −11 %**
   * - Turner, p. 319, 100 hp : registre
     - 24 600 $/an
     - 23 454
     - −4,7 %
   * - Même ventilateur : aubages d'entrée
     - 19 600 $/an
     - 18 240
     - −6,9 %
   * - Même ventilateur : variateur
     - 13 900 $/an
     - 13 316
     - −4,2 %

- **M. Krarti**, *Energy Audit of Building Systems*, 2e éd., CRC Press, 2011, éq. 7.15 à 7.17 p. 186, table 7.6 p. 187.
- **F. Kreith et D. Y. Goswami**, *Handbook of Energy Efficiency and Renewable Energy*, CRC Press, 2007, p. 414 : courbes des ventilateurs et des pompes.
- **C. Beggs**, *Energy: Management, Supply and Conservation*, 2e éd., 2009, exemple 14.3.
- **A. Emadi**, *Energy-Efficient Electric Motors*, 3e éd., 2005, table 7.4. La part fixe de 0,186 est lue sur la figure 7.59.
- **W. Turner**, *Energy Management Handbook*, 5e éd., 2005, p. 319.
- Test : ``test/Reference/test_vb164_debits_et_recuperation.py``.

Pour Turner et pour la vanne d'Emadi, le calcul prend la courbe de Kreith. L'écart est donc celui de deux sources, pas une
erreur de calcul.

.. warning::

   Deux erreurs relevées dans le livre de Krarti :

   - **Exemple 7.1, p. 182** : l'économie imprimée, 33 728 kWh/an, est la consommation qui **reste** à 61 % du débit.
     L'économie est de 114 867 kWh/an. Le gain imprimé de 2 361 dollars est faux lui aussi : 8 041 dollars.
   - **Exemple 7.2, loi du cube** : le livre arrondit 0,216 à 0,22, puis se trompe dans la somme (13,99 hp au lieu de 13,94).
     Sans arrondi, on obtient 40 372 kWh/an, pas 40 587.

Voir aussi
----------

- :doc:`moteur_variateur` : rendement du moteur et du variateur à un point de marche ;
- :doc:`../005-aeraulic/ventilateur` : puissance d'un ventilateur à partir du débit et de la pression ;
- :doc:`../002-thermodynamic_cycles/pompe` : puissance à l'arbre d'une pompe ;
- :doc:`rendement_moteur_ue` : rendement minimal d'un moteur neuf, IE2 ou IE3 ;
- :doc:`charge_moteur_mesuree` : estimer la charge du moteur en place ;
- :doc:`../010-achat-energie/rentabilite_actions` : VAN et TRI de l'économie obtenue.
