.. _infiltration-tirage-thermique:

Infiltration par tirage thermique : ouvertures et grandes portes
================================================================

Pour chiffrer la chaleur perdue par une trappe de toiture, une cage d'escalier ou un quai ouvert : indiquez les deux
températures, la section et la hauteur. ``Building.StackInfiltration`` donne le débit d'air, la puissance perdue et, avec les
heures d'ouverture, l'énergie et le coût annuels.

.. math::

   Q = C_d\,A\,\sqrt{\frac{2\,g\,\Delta h\,|T_i - T_e|}{T}}, \qquad P = \rho\,Q\,c_p\,(T_i - T_e)

``T`` est la température **chaude**, en kelvins : en hiver, ``Q`` est alors l'air extérieur qui entre.

Deux configurations :

.. list-table::
   :header-rows: 1
   :widths: 24 76

   * - ``configuration``
     - Ce que le calcul suppose
   * - ``'deux ouvertures'``
     - Une ouverture basse, une haute, ``height`` entre les deux. ``Cd`` = 0,65. Sans ``area_other``, l'autre ouverture est
       supposée bien plus grande ; sinon les deux pertes de charge s'ajoutent.
   * - ``'grande porte'``
     - Une seule porte : l'air chaud sort en haut, l'air froid entre en bas. ``Cd`` = 0,40 + 0,0045 \|Ti − Te\|. 40 % de la
       section et 50 % de la hauteur sont efficaces.

Premier calcul : une cheminée et une porte de quai
--------------------------------------------------

.. code-block:: python

    from Building.StackInfiltration import Object as Tirage

    # Doty (2016), p. 575 du PDF : 4 ft², 30 ft, 30 °F dehors, 70 °F dedans
    cheminee = Tirage()
    cheminee.T_in_C, cheminee.T_out_C = 21.1111, -1.1111
    cheminee.area = 0.371612           # m²
    cheminee.height = 9.144            # m
    cheminee.calculate()
    print(f"Cheminée : {cheminee.Q_m3_h:.0f} m³/h, {cheminee.P_loss_kW:.1f} kW, {cheminee.dp_Pa:.1f} Pa")

    # Doty (2016), p. 579 du PDF : porte de 8 × 10 ft, 20 °F dehors, 60 °F dedans
    porte = Tirage()
    porte.configuration = "grande porte"
    porte.T_in_C, porte.T_out_C = 15.5556, -6.6667
    porte.area, porte.height = 7.432243, 3.048
    porte.calculate()
    print(f"Porte : {porte.Q_m3_h:.0f} m³/h, {porte.P_loss_kW:.1f} kW, Cd {porte.Cd_used:.2f}")

Sortie réelle :

.. code-block:: text

   Cheminée : 3200 m³/h, 25.8 kW, 8.8 Pa
   Porte : 8117 m³/h, 66.8 kW, Cd 0.50

Le livre publie 1 884 et 4 780 cfm, soit 3 201 et 8 121 m³/h.

Deux ouvertures de taille voisine
---------------------------------

Saisissez ``area_other`` dès que la seconde ouverture n'est pas bien plus grande que la première.

.. code-block:: python

    for autre in (None, 8 * 0.092903, 4 * 0.092903):
        cheminee.area_other = autre
        cheminee.calculate()
        texte = "bien plus grande" if autre is None else f"{autre:.2f} m²"
        print(f"Seconde ouverture {texte} : {cheminee.Q_m3_h:.0f} m³/h")

Sortie réelle :

.. code-block:: text

   Seconde ouverture bien plus grande : 3200 m³/h
   Seconde ouverture 0.74 m² : 2862 m³/h
   Seconde ouverture 0.37 m² : 2263 m³/h

Deux ouvertures égales laissent passer 1,41 fois moins d'air.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 32 18 50

   * - Attribut
     - Défaut
     - Rôle
   * - ``configuration``
     - deux ouvertures
     - ``'deux ouvertures'`` ou ``'grande porte'``
   * - ``T_in_C``, ``T_out_C``
     - vide
     - Températures intérieure et extérieure, en °C
   * - ``area``
     - vide
     - Section de l'ouverture qui freine, ou de la porte entière, en m²
   * - ``height``
     - vide
     - Hauteur entre les ouvertures, ou hauteur de la porte, en m
   * - ``area_other``
     - vide
     - Section de la seconde ouverture ; vide = bien plus grande. Refusée pour une grande porte
   * - ``Cd``
     - vide
     - Coefficient de débit ; vide = valeur de la configuration
   * - ``door_area_fraction``, ``door_height_fraction``
     - 0,40 et 0,50
     - Parts efficaces de la section et de la hauteur de la porte
   * - ``denominator``
     - T chaude
     - ``'T froide'`` si l'air chaud traverse la section qui freine (souche de cheminée)
   * - ``P_Pa``
     - 101 325 Pa
     - Pression atmosphérique ; à baisser en altitude
   * - ``hours``
     - vide
     - Heures d'ouverture par an ; vide = pas de bilan annuel
   * - ``heating_efficiency``
     - 1,0
     - Rendement (0,85) ou COP (3) du chauffage
   * - ``energy_price``
     - vide
     - Prix par kWh ; vide = coût non chiffré

Variante : une porte de quai ouverte 600 h par hiver, selon la température dehors, puis avec un rideau à lanières qui
laisse un quart de la section. Cette part est une valeur d'exemple.

.. code-block:: python

    # variante : coût d'une porte de 3 × 3 m, chauffage au gaz
    def quai(dehors, section):
        q = Tirage()
        q.configuration = "grande porte"
        q.T_in_C, q.T_out_C = 16, dehors
        q.area, q.height = section, 3.0
        q.hours, q.heating_efficiency, q.energy_price = 600, 0.85, 0.07
        q.calculate()
        return q

    for dehors in (0, 5, 10):
        nue, rideau = quai(dehors, 9.0), quai(dehors, 9.0 * 0.25)
        print(f"{dehors} °C dehors : {nue.P_loss_kW:.1f} kW, {nue.annual_energy:.0f} kWh/an, {nue.annual_cost:.0f} EUR/an ; "
              f"avec rideau {rideau.annual_cost:.0f} EUR/an")

Sortie réelle :

.. code-block:: text

   0 °C dehors : 45.1 kW, 31846 kWh/an, 2229 EUR/an ; avec rideau 557 EUR/an
   5 °C dehors : 24.1 kW, 16978 kWh/an, 1188 EUR/an ; avec rideau 297 EUR/an
   10 °C dehors : 9.0 kW, 6382 kWh/an, 447 EUR/an ; avec rideau 112 EUR/an

Limites
-------

- **Débit au moment de l'ouverture.** La température intérieure est imposée. Une porte laissée ouverte refroidit le local :
  sur plusieurs heures, le calcul majore la perte.
- **Ni vent, ni ventilation mécanique, ni cloisons.** Le vent peut dominer sur une porte exposée.
- **Chaleur sensible seule**, air sec. En climatisation, l'humidité de l'air entrant s'ajoute.
- **Été** : s'il fait plus chaud dehors, ``P_loss_kW`` devient négative. C'est un apport.
- **Section efficace de la porte.** Doty prend 40 % ; l'intégration du profil de vitesse donne un tiers.

Pour le besoin annuel du bâtiment entier, utilisez :doc:`avant_projet`.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Infiltration par tirage thermique » (843). Scène « Audit - tirage thermique et bain ouvert », dans
**Exemples > 10 - Audit, comptage et tarifs > Économies : chaleur et vapeur**.
Elle rejoue la cheminée, les deux ouvertures égales et la porte de quai à deux températures.

.. warning::

   Doty (p. 574 du PDF) dit sa formule valable pour deux ouvertures égales, avec **toute** la hauteur. L'ASHRAE ne compte que la
   hauteur jusqu'au plan neutre, soit la moitié. Pour deux ouvertures égales, le débit de Doty est 41 % trop fort :
   saisissez ``area_other``.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 52 16 16 16

   * - Cas
     - Calculé
     - Publié
     - Écart
   * - Doty, p. 575 : cheminée de 4 ft²
     - 1 883,6 cfm
     - 1 884 cfm
     - < 0,1 %
   * - Doty, p. 579 : porte, 60 °F dedans
     - 4 777 cfm
     - 4 780 cfm
     - −0,1 %
   * - Doty, p. 579 : porte, 40 °F dedans
     - 3 101 cfm
     - 3 100 cfm
     - < 0,1 %
   * - Doty, fig. 17-5 à 17-7, p. 576-577
     - 18 valeurs
     - 18 valeurs
     - 1 cfm/ft² au plus
   * - ASHRAE, fig. 8 : une ouverture doublée
     - +26,5 %
     - environ +26 % (lu)
     - lecture de courbe

- **S. Doty**, *Commercial Energy Auditing Reference Handbook*, 3e éd., The Fairmont Press, 2016,
  ch. 17, p. 574 à 579 du PDF.
- **ASHRAE**, *Handbook — Fundamentals*, 2021, ch. 16, p. 16.14, éq. 38 et 39, fig. 8.
- Test : ``test/Reference/test_vb164_mesures_audit.py``.

Voir aussi
----------

- :doc:`avant_projet` — besoin annuel, renouvellement d'air compris ;
- :doc:`../002-thermodynamic_cycles/cheminee_four_economiseur` — tirage d'une cheminée de fumées.
