.. _analyse-fumees:

Analyse des fumées : Siegert, excès d'air, cohérence des mesures
================================================================

Pour exploiter le relevé d'un analyseur de combustion : saisissez la température des fumées, l'O₂ ou le CO₂, et le CO. Les
trois classes de chaudière donnent alors l'excès d'air, les pertes de Siegert et le rendement, et signalent les mesures qui
se contredisent. Les formules communes sont dans ``ThermodynamicCycles.Combustion.FlueGasAnalysis``.

Ces options s'ajoutent au bilan complet de :doc:`ng_boiler_efficiency`, :doc:`chaudiere_fioul` et :doc:`chaudiere_biomasse`.
Sans elles, le bilan ne change pas.

.. math::

   \text{pertes (\% du PCI)} = c \, \frac{T_{fumées} - T_{air}}{CO_2}

``T`` est en °C et ``CO2`` en % des fumées sèches. ``c`` dépend du combustible.

Choisir l'option
----------------

.. list-table::
   :header-rows: 1
   :widths: 40 34 26

   * - Votre besoin
     - À saisir
     - À lire
   * - Comparer au rendement affiché par l'analyseur
     - ``siegert_fuel``
     - ``siegert_loss_pct``, ``siegert_efficiency_pct``
   * - L'analyseur donne le CO₂, pas l'O₂
     - ``CO2_measured``, avec ``O2_measured=None``
     - ``excess_air_pct``
   * - Contrôler un relevé qui donne O₂ et CO₂
     - ``O2_measured`` et ``CO2_measured``
     - ``message``
   * - Contrôler un excès d'air relevé par ailleurs
     - ``excess_air_entered_pct``
     - ``message``
   * - Beaucoup de CO dans les fumées
     - le CO et ``CO_in_excess_air=True``
     - ``excess_air_pct``
   * - Chiffrer un réchauffeur d'air
     - ``air_temperature_C``
     - ``efficiency_fuel_LHV``

L'O₂ et le CO₂ se saisissent en **fraction** : 0,098 pour 9,8 %. Le CO₂ est toujours mesuré sur fumées sèches.

Pertes de Siegert et air préchauffé
-----------------------------------

.. code-block:: python

    from ThermodynamicCycles.Combustion import FlueGasAnalysis as F
    from ThermodynamicCycles.Combustion.NG_Boiler_Efficiency_EN1295X import NG_Boiler_Efficiency

    def chaudiere(gaz, **mesures):
        c = NG_Boiler_Efficiency(gaz, ng_flow_Nm3h=100, design_useful_heat_kW=1000, **mesures)
        c.calculate()
        return c

    # BREF 2009, p. 125 : fumées à 240 °C, CO2 9,8 %, air à 10 puis 30 °C
    for T_air in (10, 30):
        c = chaudiere({"CH4": 1.0}, flue_gas_temperature_C=240, O2_measured=None, CO2_measured=0.098,
                      ambient_temperature_C=10, air_temperature_C=T_air, siegert_fuel=F.GAZ_HAUT)
        print(f"air {T_air} °C : c {c.siegert_c:.4f}, pertes {c.siegert_loss_pct:.2f} %, "
              f"rendement de Siegert {c.siegert_efficiency_pct:.1f} %")
        print(f"   bilan complet : {c.efficiency_LHV:.1%} avec la chaleur de l'air, "
              f"{c.efficiency_fuel_LHV:.1%} sur le gaz seul")

Sortie réelle :

.. code-block:: text

   air 10 °C : c 0.4743, pertes 11.13 %, rendement de Siegert 88.9 %
      bilan complet : 88.6% avec la chaleur de l'air, 88.0% sur le gaz seul
   air 30 °C : c 0.4743, pertes 10.16 %, rendement de Siegert 89.8 %
      bilan complet : 88.6% avec la chaleur de l'air, 88.8% sur le gaz seul

Le BREF publie 11,1 % puis 10,2 % de pertes. Deux rendements du bilan complet se lisent côte à côte :

- ``efficiency_LHV`` divise par le PCI **plus** la chaleur de l'air et du combustible. Préchauffer l'air n'y apparaît
  presque pas ;
- ``efficiency_fuel_LHV`` divise par le PCI du seul combustible, celui que vous payez. Il gagne 0,8 point : prenez celui-ci
  pour chiffrer un réchauffeur d'air.

Choisir le coefficient
----------------------

.. code-block:: python

    for combustible in F.SIEGERT:
        print(f"{combustible:40s} c = {F.siegert_coefficient(combustible, CO2_pct=10, T_gas_C=200):.3f}")

    # Barma 2017, p. 7 : deux chaudières, coefficient 0,53 saisi, air à 36 °C
    for T_fumees, CO2 in ((146, 10.6), (195, 5.38)):
        print(f"{T_fumees} °C, CO2 {CO2} % : {F.siegert_loss(0.53, T_fumees, 36, CO2):.1f} % de pertes")

Sortie réelle, à 200 °C et 10 % de CO₂ :

.. code-block:: text

   Anthracite                               c = 0.698
   Fioul lourd                              c = 0.613
   Petrol (BREF)                            c = 0.588
   Gaz naturel à bas pouvoir calorifique    c = 0.472
   Gaz naturel à haut pouvoir calorifique   c = 0.476
   146 °C, CO2 10.6 % : 5.5 % de pertes
   195 °C, CO2 5.38 % : 15.7 % de pertes

- **Gaz naturel de réseau** : prenez ``GAZ_HAUT``. Les deux gaz donnent la même perte à 1 % près.
- **Fioul lourd, anthracite** : ``FIOUL_LOURD``, ``ANTHRACITE``.
- **« Petrol »** : le BREF ne dit pas de quel produit il s'agit. La librairie garde son nom.
- **Bois ou autre combustible** : aucun coefficient publié ici. Donnez le vôtre avec ``siegert_fuel=F.SAISI`` et
  ``siegert_coefficient``, ou lisez le bilan complet : :doc:`chaudiere_biomasse`.

Excès d'air par le CO₂, et mesures qui se contredisent
------------------------------------------------------

.. code-block:: python

    GAZ = {"CH4": 0.90, "C2H6": 0.05, "N2": 0.03, "CO2": 0.02}

    c = chaudiere(GAZ, O2_measured=None, CO2_measured=0.084)
    print(f"CO2 8,4 % : excès d'air {c.excess_air_pct:.1f} %, CO2 maximal de ce gaz {c.CO2_max_pct:.1f} %")

    for mesures in (dict(O2_measured=0.03, CO2_measured=0.105),
                    dict(O2_measured=0.02, CO2_measured=0.14),
                    dict(O2_measured=None, CO2_measured=0.105, excess_air_entered_pct=38)):
        print("-", chaudiere(GAZ, **mesures).message or "mesures cohérentes")

Sortie réelle :

.. code-block:: text

   CO2 8,4 % : excès d'air 39.1 %, CO2 maximal de ce gaz 12.0 %
   - mesures cohérentes
   - CO2 et O2 mesurés se contredisent : avec O2 = 2 %, le CO2 devrait être 10,9 % et non 14 % (plus que le maximum du combustible, 12 %). Vérifier les mesures et la composition du combustible.
   - Excès d'air relevé et le CO2 mesuré se contredisent : avec 38 % d'excès d'air, le CO2 devrait être 8,47 % et non 10,5 % (13,2 % d'excès d'air).

Quand l'O₂ et le CO₂ sont saisis tous les deux, **l'O₂ fait foi** : le bilan ne prend pas le CO₂, il le compare. Siegert, lui,
utilise le CO₂ mesuré. Un écart de plus de 0,5 point donne un message ; réglez ce seuil avec ``CO2_tolerance``.

Un message veut dire qu'une des saisies est fausse. Vérifiez l'étalonnage, puis la composition du combustible. Une entrée d'air
avant la sonde ne donne **pas** de message : elle dilue l'O₂ et le CO₂ ensemble, et l'excès d'air lu est trop fort.

Corriger l'O₂ du CO
-------------------

Le CO n'a pas fini de brûler : une partie de l'O₂ mesuré lui était destinée. Sans correction, l'excès d'air est surestimé.

.. code-block:: python

    # Fumées de méthane construites à la main : 15 % d'excès d'air, 6 % du carbone sorti en CO
    O2_air, air, x = 0.2095, 1.15, 0.06
    O2, N2 = 2 * air - 2 + x / 2, 2 * air * (1 - O2_air) / O2_air      # moles par mole de CH4
    sec = 1 + O2 + N2                                                  # CO + CO2 = 1
    print(f"O2 {O2 / sec:.2%}, CO {1e6 * x / sec:.0f} ppm")

    for option in (False, True):
        c = chaudiere({"CH4": 1.0}, O2_measured=O2 / sec, CO_ppm=1e6 * x / sec, CO_in_excess_air=option)
        print(f"correction {option!s:5s} : excès d'air {c.excess_air_pct:.1f} %, perte par CO {c.CO_loss:.1f} kW")

    # Sans connaître le combustible : Kreider 2001, éq. 4.1.5, O2 3,2 % et N2 86,3 %
    print(f"Kreider : {100 * F.excess_air_orsat(O2_pct=3.2, N2_pct=86.3):.1f} % d'excès d'air")

Sortie réelle :

.. code-block:: text

   O2 3.30%, CO 5995 ppm
   correction False : excès d'air 16.7 %, perte par CO 21.3 kW
   correction True  : excès d'air 15.0 %, perte par CO 21.0 kW
   Kreider : 16.3 % d'excès d'air

Kreider publie 16,3 %. À 6 000 ppm de CO, la correction vaut 1,7 point. À 100 ppm, elle est négligeable : laissez l'option
fermée. L'option exige un O₂ mesuré sur fumées sèches.

Paramètres à personnaliser
--------------------------

Les mêmes pour les trois classes, sauf le CO :

.. list-table::
   :header-rows: 1
   :widths: 30 16 54

   * - Paramètre
     - Défaut
     - Rôle
   * - ``CO2_measured``
     - vide
     - CO₂ des fumées sèches, en fraction. Avec ``O2_measured=None``, il fixe l'excès d'air
   * - ``CO2_tolerance``
     - 0,005
     - Écart de CO₂ à partir duquel un message sort (0,005 = 0,5 point). Seuil au choix, sans source publiée
   * - ``excess_air_entered_pct``
     - vide
     - Excès d'air relevé par ailleurs, en %. Sert au contrôle seulement
   * - ``siegert_fuel``
     - ``Aucun``
     - Combustible du coefficient, ou ``Coefficient saisi``
   * - ``siegert_coefficient``
     - vide
     - Votre coefficient ; lu seulement avec ``Coefficient saisi``
   * - ``CO_in_excess_air``
     - ``False``
     - Corrige l'O₂, ou le CO₂ s'il est seul, du CO mesuré
   * - ``CO_ppm`` ou ``CO_mg_Nm3_dry``
     - 0
     - CO des fumées sèches : ppm pour le gaz et le fioul, mg/Nm³ pour le combustible solide

Résultats ajoutés : ``efficiency_fuel_LHV``, ``efficiency_fuel_HHV``, ``CO2_dry_pct``, ``CO2_max_pct``,
``excess_air_from_CO2_pct``, ``siegert_c``, ``siegert_loss_pct``, ``siegert_efficiency_pct`` et ``message``. Les deux
rendements sont des fractions, comme ``efficiency_LHV``.

Variante : l'écart entre Siegert et le bilan complet, pour quatre réglages d'une chaudière gaz.

.. code-block:: python

    # variante : vos relevés, gaz de réseau, toutes les températures de référence à 20 °C
    print("fumées   O2    Siegert   bilan complet")
    for T_fumees, O2 in ((120, 0.03), (180, 0.03), (180, 0.06), (240, 0.06)):
        c = chaudiere(GAZ, flue_gas_temperature_C=T_fumees, O2_measured=O2, siegert_fuel=F.GAZ_HAUT,
                      ambient_temperature_C=20, T_ref=20, ng_temperature_C=20)
        print(f"{T_fumees} °C  {O2:.0%}   {c.siegert_loss_pct:5.2f} %   {100 * c.flue_gas_loss / c.Q_ng_LHV:5.2f} %")

Sortie réelle :

.. code-block:: text

   fumées   O2    Siegert   bilan complet
   120 °C  3%    4.64 %    4.65 %
   180 °C  3%    7.43 %    7.48 %
   180 °C  6%    8.64 %    8.67 %
   240 °C  6%   11.88 %   11.99 %

Les deux calculs s'accordent à 1,5 % près. Pour comparer, donnez la même température à l'air et à ``T_ref`` : Siegert compte
les pertes depuis l'air entrant, le bilan depuis ``T_ref``.

Limites
-------

- **Siegert ne compte que la chaleur sensible des fumées.** Ni CO, ni parois, ni condensation. Hors condensation, son rendement est donc
  plus haut que celui du bilan complet. Sous le point de rosée, un message le rappelle.
- **Correction du CO** : validée par un bilan construit à la main, pas par un cas publié. Le reste du bilan suppose toujours
  une combustion complète.
- **Défaut d'air** : refusé. L'excès d'air n'a alors pas de sens.
- **CO₂ seul au-dessus du maximum du combustible** : refusé. Avec un O₂ mesuré, il donne un message.
- **Coefficient d'un autre combustible** : accepté, mais signalé dans ``message``.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Chaudière GN » (510) : les options sont dans sa configuration. Scène « Audit - combustion, Siegert et exces d'air (BREF 2009) »,
dans **Exemples > 4 - Chaufferie, vapeur et combustion > Combustion et fours** : air à 10 puis 30 °C, mesures qui se
contredisent, CO mesuré.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 48 19 19 14

   * - Cas (pages du PDF)
     - Publié
     - Calculé
     - Écart
   * - BREF, p. 157 : pertes, air à 10 °C
     - 11,1 %
     - 11,13 %
     - +0,3 %
   * - Même chaudière, air à 30 °C
     - 10,2 %
     - 10,16 %
     - −0,4 %
   * - Barma, table 5, p. 7 : pertes à 146 °C
     - 5,5 %
     - 5,50 %
     - nul
   * - Barma, table 6, p. 7 : pertes à 195 °C
     - 16,2 %
     - 15,66 %
     - **−3,3 %**
   * - Kreider, Example 2, p. 211 : excès d'air par O₂ et N₂
     - 16,3 %
     - 16,34 %
     - +0,2 %
   * - Kreider, table 4.1.4, p. 212 : excès d'air du gaz naturel par le CO₂
     - 20 ; 40 ; 60 %
     - 19,5 ; 39,1 ; 58,7 %
     - −1,3 point au plus
   * - BEE, p. 20-22, fioul à 10 % de CO₂ : excès d'air
     - 55 %
     - 54,7 %
     - −0,3 point
   * - Correction du CO : bilan à la main, non publié
     - 15 %
     - 15,0 %
     - nul

- **Commission européenne**, *Reference Document on Best Available Techniques for Energy Efficiency* (BREF), 2009, éq. 3.4 et table 3.3, p. 125.
- **J. F. Kreider** (éd.), *Handbook of Heating, Ventilation, and Air Conditioning*, CRC Press, 2001, éq. 4.1.5 et table 4.1.4.
- **M. C. Barma et al.**, *A review on boilers energy use, energy savings, and emissions reductions*, Renewable and Sustainable Energy Reviews, 2017.
- **Bureau of Energy Efficiency** (Inde), *Energy Efficiency in Thermal Utilities*, 2016.
- Test : ``test/Reference/test_vb164_combustion_et_eclairage.py``.

.. warning::

   Trois points relevés dans les livres :

   - **Barma, table 6** : 16,2 % imprimés. Les données de la table donnent 15,7 %.
   - **Robertson 1981, p. 37 du PDF** : coefficient de 0,17 pour le fioul. Il est trois fois trop faible. Avec les fumées à
     320 °C et 11 % de CO₂ de la même page, il donnerait 4,6 % de pertes ; le coefficient du fioul lourd en donne 17,0.
   - **BREF, table 3.3** : « LCV » et « HCV » désignent deux gaz, pas une perte sur PCI et une perte sur PCS. Le texte ne le dit
     pas ; le bilan complet le confirme. Les pertes sont en % du **PCI** dans les deux cas.

Voir aussi
----------

- :doc:`ng_boiler_efficiency` : bilan complet d'une chaudière gaz, économiseur et condenseur ;
- :doc:`chaudiere_fioul` et :doc:`chaudiere_biomasse` : les mêmes options pour le fioul et le combustible solide ;
- :doc:`ng_heating_value` : PCI, PCS et composition d'un gaz ;
- :doc:`../010-achat-energie/remplacement_equipement` : économie annuelle d'un réglage de combustion.
