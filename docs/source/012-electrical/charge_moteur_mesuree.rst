.. _charge-moteur-mesuree:

Charge d'un moteur en service : glissement ou courant
=====================================================

Pour repérer un moteur surdimensionné sans le démonter : relevez la plaque, puis mesurez la vitesse au tachymètre ou le
courant à la pince. ``Electrical.MotorLoadEstimate`` donne le taux de charge, la puissance à l'arbre et, si vous avez
mesuré la puissance absorbée, le rendement.

.. math::

   \text{glissement :}\quad c = \frac{N_s - N}{N_s - N_n}\left(\frac{U}{U_n}\right)^2, \qquad
   \text{courant :}\quad c = \frac{2I - I_0}{2I_n - I_0}

.. math::

   P_{utile} = c \times P_n, \qquad \eta = \frac{P_{utile}}{P_{absorbée}}

``Ns`` est la vitesse de synchronisme, ``Nn`` la vitesse de la plaque, ``I0`` le courant à vide.

Choisissez selon vos mesures :

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Vous avez
     - Prenez
   * - un tachymètre
     - ``method = 'glissement'``
   * - une pince et un essai à vide
     - ``method = 'courant'``
   * - le rendement nominal et les pertes à vide
     - ``MotorPartLoad``, plus sûr : :doc:`moteur_variateur`

Premier calcul : deux moteurs d'atelier
---------------------------------------

.. code-block:: python

    from Electrical.MotorLoadEstimate import Object as ChargeMoteur

    # Desai (2015), exemple 11.1 : moteur de 25 hp, vitesse mesurée
    a = ChargeMoteur()
    a.P_nominal_kW = 25 * 0.746       # puissance à l'arbre, sur la plaque
    a.P_absorbee_kW = 18.0            # wattmètre
    a.N_sync_tr_min = 1500
    a.N_nominal_tr_min = 1475         # plaque
    a.N_tr_min = 1480                 # tachymètre
    a.calculate()
    print(f"Glissement : charge {a.charge_pct:.1f} %, utile {a.P_utile_kW:.2f} kW, rendement {a.rendement_pct:.2f} %")
    print(f"1 tr/min d'erreur = {a.sensibilite_pct:.0f} points de charge")

    # Desai (2015), exemple 11.2 : moteur de 20 hp, courant mesuré
    b = ChargeMoteur()
    b.method = "courant"
    b.P_nominal_kW = 20 * 0.746
    b.I_A, b.I_vide_A, b.I_nominal_A = 16.5, 9.3, 24.0
    b.calculate()
    print(f"Courant : charge {b.charge_pct:.1f} %, utile {b.P_utile_kW:.2f} kW")

Sortie réelle :

.. code-block:: text

   Glissement : charge 80.0 %, utile 14.92 kW, rendement 82.89 %
   1 tr/min d'erreur = 4 points de charge
   Courant : charge 61.2 %, utile 9.14 kW

Le livre publie 80 % et 82,88 % pour le premier moteur, 61,2 % pour le second.

Corriger la tension
-------------------

Sous une tension basse, le moteur glisse plus pour la même charge. Saisissez ``U_V`` et ``U_nominal_V`` ensemble. Le moteur
ci-dessous tourne à demi-charge sous 90 % de sa tension ; sa vitesse vient du circuit équivalent
(:doc:`moteur_variateur`).

.. code-block:: python

    from Electrical.InductionMotor import InductionMotorEquivalentCircuit

    def circuit(U, **point):
        m = InductionMotorEquivalentCircuit()
        m.U_V, m.f_Hz, m.paires_poles = U, 60.0, 2
        m.R1, m.X1, m.R2, m.X2, m.Xm, m.Rc = 0.2, 1.0, 0.3, 1.0, 40.0, 250.0
        m.P_mecaniques_kW = 2.5
        for nom, valeur in point.items():
            setattr(m, nom, valeur)
        m.calculate()
        return m

    nominal = circuit(440.0, glissement=0.04)
    reel = circuit(396.0, P_arbre_kW=nominal.P_utile_kW / 2)

    c = ChargeMoteur()
    c.P_nominal_kW = nominal.P_utile_kW
    c.N_sync_tr_min, c.N_nominal_tr_min, c.N_tr_min = 1800, nominal.N_tr_min, reel.N_tr_min
    c.calculate()
    print(f"Charge vraie 50 %, sans correction : {c.charge_pct:.1f} %")
    c.U_V, c.U_nominal_V = 396.0, 440.0
    c.calculate()
    print(f"Avec la tension mesurée : {c.charge_pct:.1f} %")

Sortie réelle :

.. code-block:: text

   Charge vraie 50 %, sans correction : 59.4 %
   Avec la tension mesurée : 48.1 %

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 32 14 54

   * - Attribut
     - Défaut
     - Rôle
   * - ``method``
     - glissement
     - ``'glissement'`` ou ``'courant'`` : la méthode retenue
   * - ``P_nominal_kW``
     - vide
     - Puissance à l'arbre de la plaque, en kW (1 hp = 0,746 kW)
   * - ``P_absorbee_kW``
     - vide
     - Puissance électrique mesurée, en kW ; vide = pas de rendement
   * - ``N_tr_min``, ``N_nominal_tr_min``, ``N_sync_tr_min``
     - vide
     - Vitesses mesurée, de plaque et de synchronisme (60 × fréquence / paires de pôles)
   * - ``U_V``, ``U_nominal_V``
     - vide
     - Tensions mesurée et nominale, à donner ensemble ; de 80 à 120 % de la nominale
   * - ``I_A``, ``I_vide_A``, ``I_nominal_A``
     - vide
     - Courants en charge, à vide et de plaque, en A

Si les deux jeux de mesures sont saisis, ``charge_glissement_pct`` et ``charge_courant_pct`` sont tous deux calculés.

Variante : les deux méthodes sur le même moteur, puis l'effet d'une plaque arrondie de 5 tr/min.

.. code-block:: python

    # variante : comparer les deux méthodes, puis changer la vitesse de plaque
    d = ChargeMoteur()
    d.P_nominal_kW = 18.5
    d.N_sync_tr_min, d.N_nominal_tr_min, d.N_tr_min = 1500, 1470, 1485
    d.I_A, d.I_vide_A, d.I_nominal_A = 22.0, 12.0, 35.0
    d.calculate()
    print(f"Glissement {d.charge_glissement_pct:.1f} %, courant {d.charge_courant_pct:.1f} %")
    for plaque in (1465, 1470, 1475):
        d.N_nominal_tr_min = plaque
        d.calculate()
        print(f"Plaque {plaque} tr/min : charge {d.charge_pct:.1f} %")

Sortie réelle :

.. code-block:: text

   Glissement 50.0 %, courant 55.2 %
   Plaque 1465 tr/min : charge 42.9 %
   Plaque 1470 tr/min : charge 50.0 %
   Plaque 1475 tr/min : charge 60.0 %

Limites
-------

- **Estimation, pas une mesure.** Jusqu'à 4 points d'écart dans les cas de validation, avec des mesures parfaites. Sous 50 %
  de charge, confirmez avec un wattmètre.
- **Moteur rebobiné : pas de glissement.** Sa vitesse nominale n'est plus celle de la plaque.
- **Méthode du courant : à partir de 5,6 kW** (7,5 hp). À faible charge, le courant est surtout magnétisant et varie peu.
- **Pas derrière un variateur.** La fréquence doit être celle de la plaque.
- **Mesures refusées** : vitesse au-dessus du synchronisme, courant en charge sous le courant à vide, puissance absorbée
  inférieure à la puissance utile estimée.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Charge d'un moteur (audit) » (841). Scène « Audit - charge d'un moteur et eau de tour », dans
**Exemples > 10 - Audit, comptage et tarifs > Économies : moteurs, pompes et électricité**.
Elle rejoue les deux exemples de Desai et le moteur d'Emadi à demi-charge.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 52 16 16 16

   * - Cas
     - Calculé
     - Référence
     - Écart
   * - Desai, exemple 11.1, p. 241 du PDF : charge
     - 80,0 %
     - 80 %
     - nul
   * - Même exemple : rendement
     - 82,89 %
     - 82,88 %
     - +0,01 point
   * - Desai, exemple 11.2, p. 242 du PDF : charge
     - 61,2 %
     - 61,2 %
     - < 0,1 point
   * - Emadi, tableau 4.3, p. 104 : courant à 3/4 de charge
     - 71,1 %
     - 75 %
     - −3,9 points
   * - Même moteur à 1/2 charge
     - 46,9 %
     - 50 %
     - −3,1 points
   * - Même moteur à 1/4 de charge
     - 26,5 %
     - 25 %
     - +1,5 point
   * - Circuit équivalent de Hughes et Drury, glissement à 1/2 charge
     - 47,2 %
     - 50 %
     - −2,8 points

- **S. Desai**, *Handbook of Energy Audit*, McGraw Hill Education (India), 2015, éq. 11.7 à 11.10.
- **A. Emadi**, *Energy-Efficient Electric Motors*, 3e éd., 2005, tableau 4.3.
- **A. Hughes et B. Drury**, *Electric Motors and Drives*, 4e éd., 2013, p. 187 du PDF : couple et carré de la tension.
- Test : ``test/Reference/test_vb164_mesures_audit.py``.

Les écarts d'Emadi et du circuit équivalent sont ceux de la méthode : les deux formules supposent une droite là où le
moteur suit une courbe.

Voir aussi
----------

- :doc:`moteur_variateur` — rendement à charge partielle et variateur ;
- :doc:`rendement_moteur_ue` — rendement minimal d'un moteur neuf, IE2 ou IE3 (Union européenne) ;
- :doc:`debit_variable` — gain d'un variateur sur un ventilateur ou une pompe ;
- :doc:`../010-achat-energie/remplacement_equipement` — chiffrer un moteur plus petit ou plus efficace.
