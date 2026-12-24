.. _electrical:

Modèles électriques
===================

Cette page répond à deux questions d'audit électrique, à partir des
seules données de **plaque signalétique** :

* **combien de condensateurs** poser au pied d'un moteur pour ramener son
  réactif sous la limite facturée, et ce qu'on gagne en courant et en pertes
  en ligne (``MotorPFCompensation``) ;
* **combien coûtent les pertes** d'un transformateur à son point de charge, et
  combien de transformateurs laisser en service
  (``TransformerEnergyBalance``).

Pour un moteur à charge partielle ou alimenté par un variateur de vitesse, voir
:doc:`moteur_variateur`. Pour estimer la charge d'un moteur en service avec un tachymètre ou une
pince, voir :doc:`charge_moteur_mesuree`. Pour chiffrer un variateur sur un ventilateur ou une
pompe, voir :doc:`debit_variable`. Pour le rendement minimal d'un moteur neuf IE2 ou IE3, voir
:doc:`rendement_moteur_ue`. Pour un câble, une batterie de condensateurs, une batterie de
secours ou un éclairage, voir :doc:`cables_batterie_eclairage`. Pour les pertes et le
refroidissement d'un alternateur, voir :doc:`alternateur`.

.. toctree::
   :maxdepth: 1

   moteur_variateur
   charge_moteur_mesuree
   debit_variable
   rendement_moteur_ue
   cables_batterie_eclairage
   alternateur

``MotorPFCompensation`` et ``TransformerEnergyBalance`` existent aussi dans l'interface ``PyqtSimulator`` : nœuds **Compensation d'un moteur** et
**Pertes de transformateur** (:doc:`../interface/noeuds`).

Les deux modèles, figure et fiche
---------------------------------

.. figure:: /images/schema_electrique_compensation.svg
   :width: 100%
   :alt: Compensation du facteur de puissance d'un moteur : la ligne, le moteur,
         la batterie de condensateurs en dérivation et le triangle P-Q-S avec la
         limite de facturation

   Schéma produit par ``docs/schemas_electrical.py``. Bleu : ce que l'auditeur
   relève (plaque) ; vert : ce que la bibliothèque calcule ; gris pointillé : la
   gamme normalisée de condensateurs, jamais une valeur continue.

.. figure:: /images/schema_electrique_transfo.svg
   :width: 100%
   :alt: Pertes d'un jeu de transformateurs : jeu de barres, appareils en
         parallèle, pertes fer et cuivre, charge de bascule

   Schéma produit par ``docs/schemas_electrical.py``. Avec ``n_installed``, la
   bibliothèque calcule la charge de bascule ``S*`` et le nombre économique
   d'appareils en service.

.. list-table::
   :widths: 26 34 40
   :header-rows: 1

   * - Modèle
     - Ce que la classe calcule
     - Ce qui reste à votre charge
   * - ``MotorPFCompensation(I, cos_phi, U=400, cos_phi_cible=None, gamme=...)``
     - ``P``, ``Q``, ``Q_limite`` (0,5·P), ``Qc_th`` (théorique),
       ``Qc`` (gamme du marché), ``Q_new`` (réactif restant), ``cos_phi_new``,
       ``I_new``, ``gain_I`` et ``gain_pertes`` (%), ``conforme``. Le tableau ``df``
       les nomme autrement : ``Qc_theorique_kVAr``, ``I_nouveau_A``…
     - Relever ``I`` et ``cos φ`` sur la plaque, choisir la tension et la gamme ;
       les harmoniques, la résonance avec le réseau et la tenue du condensateur
       ne sont pas modélisées
   * - ``TransformerEnergyBalance(S_n, P0, Pcc, Ucc, I0, S_ch, n, ...)``
     - ``taux_charge``, pertes actives (``P0`` + ``Pcc·(S_ch/(n·S_n))²``) et
       réactives (``I0`` + ``Ucc``), énergie perdue, coût si les prix sont donnés ;
       ``balance_transformers`` compare plusieurs cas ; ``n_installed`` donne le
       nombre économique en service
     - Données de plaque, durée sous tension, prix du kWh ; la tenue thermique en
       surcharge et le vieillissement ne sont pas évalués (surcharge = alerte)

Les installations photovoltaïques ont leurs propres modèles électriques (onduleur, batterie, réseau) :
voir :doc:`../009-pv-solaire/index`.

.. _electrical-motorpfcompensation:

Compensation d'un moteur
------------------------

``MotorPFCompensation`` dimensionne la batterie de condensateurs d'un moteur. Par
défaut, il vise la limite de facturation **algérienne** :math:`\tan\varphi \le 0{,}5`
(soit :math:`Q \le 0{,}5\,P`, même contexte que le tarif SONALGAZ du chapitre
:doc:`../010-achat-energie/index`) ; un ``cos φ`` cible peut la remplacer. Le
condensateur retenu est toujours une **valeur normalisée** du marché, jamais une
valeur continue.

Exemple
~~~~~~~

.. code-block:: python

   from Electrical.MotorPFCompensation import MotorPFCompensation

   # Moteur triphasé 400 V : 100 A nominal, cos φ = 0,75
   m = MotorPFCompensation(I=100, cos_phi=0.75, name="Pompe P1")
   m.calculate()
   print(m.df.T)
   print(m)

Sortie réelle :

.. code-block:: text

                                0
   moteur                Pompe P1
   U_V                      400.0
   I_initial_A              100.0
   cos_phi_initial           0.75
   P_kW                    51.962
   Q_kVAr                  45.826
   Q_limite_kVAr           25.981
   Qc_theorique_kVAr       19.845
   Qc_normalise_kVAr           20
   gamme                 complete
   condensateurs_kVAr        [20]
   Q_residuel_kVAr         25.826
   cos_phi_nouveau         0.8955
   I_nouveau_A             83.753
   gain_courant_%           16.25
   gain_pertes_%            29.85
   compensation_requise      True
   conforme_Q_inf_0.5P       True
   <MotorPFCompensation Pompe P1 P=52.0kW Qc=20kVAr cos_phi 0.750->0.895>

Le moteur absorbe 52 kW et 45,8 kVAr ; la limite est 26 kVAr, il faut donc
retirer 19,8 kVAr, arrondis à la valeur normalisée **20 kVAr**. Le cos φ passe de
0,75 à 0,895, le courant de ligne baisse de 16 % et les **pertes Joule du câble
d'alimentation** de 30 %.

Équations
~~~~~~~~~

À partir du courant nominal :math:`I`, du facteur de puissance :math:`\cos\varphi`
et de la tension :math:`U` (avec :math:`\sqrt3` en triphasé, 1 en monophasé) :

.. math::

   P &= \sqrt3 \cdot U \cdot I \cdot \cos\varphi \;/\; 1000 \quad [\text{kW}] \\
   Q &= P \cdot \tan(\arccos\cos\varphi) \quad [\text{kVAr}] \\
   Q_\text{limite} &= 0{,}5 \cdot P \quad [\text{kVAr}]

L'objectif de réactif :math:`Q_\text{cible}` vaut
:math:`P\cdot\tan(\arccos\cos\varphi_\text{cible})` si un ``cos φ`` cible est
fourni, sinon :math:`Q_\text{limite}`. La compensation théorique, le réactif
résiduel, le nouveau facteur de puissance et le nouveau courant sont :

.. math::

   Q_{c,\text{th}} &= Q - Q_\text{cible} \\
   Q_\text{new} &= Q - Q_c \\
   \cos\varphi_\text{new} &= \frac{P}{\sqrt{P^2 + Q_\text{new}^2}} \\
   I_\text{new} &= \frac{P \cdot 1000}{\sqrt3 \cdot U \cdot \cos\varphi_\text{new}}

Les gains de courant et de pertes Joule, ainsi que la conformité, s'écrivent :

.. math::

   \text{gain}_I &= \frac{I - I_\text{new}}{I} \cdot 100 \quad [\%] \\
   \text{gain}_\text{pertes} &= \left(1 - \left(\frac{I_\text{new}}{I}\right)^2\right) \cdot 100 \quad [\%] \\
   \text{conforme} &\iff Q_\text{new} \le Q_\text{limite}

où :math:`Q_c` est la valeur normalisée retenue (première valeur de la gamme
supérieure ou égale à :math:`Q_{c,\text{th}}`, avec combinaison possible de
plusieurs condensateurs si :math:`Q_{c,\text{th}}` dépasse la plus grande unité).


Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :widths: 20 46 20 14
   :header-rows: 1

   * - Paramètre
     - Effet
     - Plage usuelle
     - Défaut
   * - ``I``
     - Courant nominal absorbé (plaque ou mesure pince), A
     - 5 à 500 A en BT
     - —
   * - ``cos_phi``
     - Facteur de puissance nominal ; doit être dans ]0, 1]
     - 0,70 à 0,90 (moteur asynchrone chargé)
     - —
   * - ``U``
     - Tension entre phases, V
     - 230, 400, 690
     - 400
   * - ``three_phase``
     - ``True`` : :math:`P = \sqrt3\,U I \cos\varphi` ; ``False`` : monophasé
     - —
     - ``True``
   * - ``cos_phi_cible``
     - Remplace la limite 0,5 P par un cos φ visé
     - 0,90 à 0,98
     - ``None``
   * - ``gamme``
     - Catalogue de condensateurs : ``"individuelle"`` (2,5 à 15 kVAr),
       ``"moyenne"`` (20 à 50), ``"batterie"`` (50 à 1000), ``"complete"``
       (union des trois)
     - selon le montage
     - ``"complete"``
   * - ``standard_values``
     - Votre propre catalogue (liste de kVAr), prioritaire sur ``gamme``
     - —
     - ``None``
   * - ``allow_combination``
     - Autorise plusieurs condensateurs si le besoin dépasse la plus grande unité
     - —
     - ``True``
   * - ``Qc_impose``
     - Teste une compensation imposée (kVAr), sans sélection normalisée
     - —
     - ``None``
   * - ``name``
     - Repère du moteur, repris dans ``df``
     - —
     - ``None``

Variante : cos φ 0,95 et tout un atelier
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On vise maintenant cos φ = 0,95 avec les seuls condensateurs individuels, puis on
traite quatre moteurs d'un coup avec ``compensate_motors`` (une ligne par moteur).

.. code-block:: python

   # variante : viser cos φ = 0,95 avec la seule gamme « individuelle », puis tout un atelier
   from Electrical.MotorPFCompensation import compensate_motors

   m95 = MotorPFCompensation(I=100, cos_phi=0.75, name="Pompe P1",
                             cos_phi_cible=0.95, gamme="individuelle")
   m95.calculate()
   print(m95)
   print("Condensateurs :", m95.Qc_units, "kVAr")

   atelier = compensate_motors([
       {"name": "Pompe P1",       "I": 100, "cos_phi": 0.75},
       {"name": "Ventilateur V2", "I": 32,  "cos_phi": 0.80, "gamme": "individuelle"},
       {"name": "Compresseur C3", "I": 410, "cos_phi": 0.82},
       {"name": "Broyeur B4",     "I": 60,  "cos_phi": 0.91},
   ])
   print(atelier[["moteur", "P_kW", "Qc_theorique_kVAr", "condensateurs_kVAr",
                  "cos_phi_nouveau", "gain_pertes_%", "conforme_Q_inf_0.5P"]].to_string(index=False))

Sortie réelle :

.. code-block:: text

   <MotorPFCompensation Pompe P1 P=52.0kW Qc=30.0kVAr cos_phi 0.750->0.957>
   Condensateurs : [15, 15] kVAr
           moteur    P_kW  Qc_theorique_kVAr condensateurs_kVAr  cos_phi_nouveau  gain_pertes_%  conforme_Q_inf_0.5P
         Pompe P1  51.962             19.845               [20]           0.8955          29.85                 True
   Ventilateur V2  17.736              4.434                [5]           0.9057          21.98                 True
   Compresseur C3 232.926             46.120               [50]           0.9003          17.05                 True
       Broyeur B4  37.828             -1.679                 []           0.9100           0.00                 True

Pour atteindre 0,95, il faut 30 kVAr ; la gamme individuelle s'arrêtant à
15 kVAr, le modèle **combine deux unités de 15**. Dans l'atelier, le broyeur
(cos φ 0,91) est déjà sous la limite : besoin théorique négatif, aucun
condensateur.

Contrôle sur un cas publié
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from Electrical.MotorPFCompensation import MotorPFCompensation

   # Usine de 385 kW sous 400 V : 855 A, cos φ 0,65, à ramener à 0,90
   usine = MotorPFCompensation(I=855, cos_phi=0.65, U=400, cos_phi_cible=0.90)
   usine.calculate()
   print(f"P (kW)                 : {usine.P:.1f}")
   print(f"Condensateurs (kvar)   : {usine.Qc_th:.1f}")

   # Les 264 kvar du livre, imposés
   pose = MotorPFCompensation(I=855, cos_phi=0.65, U=400, Qc_impose=264)
   pose.calculate()
   print(f"cos φ après            : {pose.cos_phi_new:.4f}")
   print(f"Courant après (A)      : {pose.I_new:.1f}")

Sortie réelle :

.. code-block:: text

   P (kW)                 : 385.0
   Condensateurs (kvar)   : 263.7
   cos φ après            : 0.9003
   Courant après (A)      : 617.3

.. admonition:: Validation — compensation d'une usine de 385 kW
   :class: validation

   **Source** : Hofmann, Schlabbach et Just, *Reactive Power Compensation — A Practical
   Guide*, Wiley, 2012, § 10.3, exemple 2, p. 119.

   **Montage** : le courant, la tension et le cos φ du livre sont les entrées ; code ci-dessus.

   .. list-table::
      :header-rows: 1
      :widths: 40 20 20 20

      * - Grandeur
        - Modèle
        - Publié
        - Écart
      * - P (kW)
        - 385.0
        - 385
        - nul
      * - Condensateurs (kvar)
        - 263.7
        - 264
        - −0,1 %
      * - cos φ après
        - 0.9003
        - 0,9
        - +0,0003
      * - Courant après (A)
        - 617.3
        - 618
        - −0,1 %

   **Ce que disent les chiffres** : les écarts viennent des arrondis du livre (tan φ à trois
   chiffres).

   **Conclusion** : le besoin en condensateurs et le courant sont validés. La gamme
   normalisée et la limite algérienne de 0,5 P ne sont pas contrôlées ici.

Pièges
~~~~~~

* ``conforme_Q_inf_0.5P`` juge **toujours** la limite algérienne 0,5 P, même quand
  ``cos_phi_cible`` est fourni.
* Avec ``Qc_impose``, rien ne garantit la conformité : ``Qc_impose=10`` sur la
  pompe donne cos φ 0,823 et ``conforme = False``.
* ``P`` est la puissance **électrique absorbée**, pas la puissance mécanique utile ;
  ``gain_pertes_%`` porte sur les pertes en ligne en amont du condensateur, pas
  sur le rendement du moteur.
* ``cos_phi`` hors de ]0, 1], ``I`` négatif ou ``gamme`` inconnue lèvent
  ``ValueError`` dès la création de l'objet.
* **Site avec photovoltaïque** : le cos φ au compteur baisse, les condensateurs sont à
  recalculer. Exemple chiffré : :ref:`pv_composants_chaine`.

.. _electrical-transformerenergybalance:

Pertes d'un transformateur
--------------------------

``TransformerEnergyBalance`` chiffre les pertes fer (à vide, constantes) et cuivre
(en charge, au carré de la charge) d'un ou de :math:`n` transformateurs identiques,
en puissance, en énergie annuelle et — si on lui donne un prix — en coût, dans la
devise de son choix. Le modèle est celui des normes CEI et ne demande que la
plaque.

Exemple
~~~~~~~

Les valeurs de plaque ci-dessous sont celles d'un transformateur HTA/BT 1000 kVA
à huile courant ; remplacez-les par celles de votre plaque.

.. code-block:: python

   from Electrical.TransformerEnergyBalance import TransformerEnergyBalance

   # Transformateur HTA/BT 1000 kVA ; charge 780 kVA pendant 5280 h/an
   t = TransformerEnergyBalance(
       S_n=1000, P0=1.1, Pcc=10.5, Ucc=6.0, I0=1.1,
       S_ch=780, hours_load=5280, hours_noload=8760,
       cost_active=0.15, cost_reactive=0.02, currency="EUR", name="TR1",
   )
   t.calculate()
   print(t.df.T)
   print(t)

Sortie réelle :

.. code-block:: text

                                         0
   transformateur                      TR1
   n_transformateurs                     1
   S_n_kVA                          1000.0
   S_charge_kVA                      780.0
   taux_charge_%                      78.0
   surcharge                         False
   pertes_actives_vide_kW              1.1
   pertes_actives_charge_kW          6.388
   pertes_reactives_vide_kVar         11.0
   pertes_reactives_charge_kVar     36.504
   energie_active_perdue_kWh       43365.7
   energie_reactive_perdue_kVarh  289101.1
   cout_pertes_actives_EUR         6504.85
   cout_pertes_reactives_EUR       5782.02
   cout_pertes_total_EUR          12286.88
   <TransformerEnergyBalance TR1 n=1 S_n=1000.0kVA charge=78.0% dP=43366kWh dQ=289101kVarh>

À 78 % de charge, les pertes cuivre (6,4 kW) dépassent de loin les pertes fer
(1,1 kW) ; sur l'année, **43 366 kWh** sont perdus, soit 6 505 € à 0,15 €/kWh. Les
pertes fer courent 8760 h (le transformateur reste sous tension), les pertes
cuivre seulement les 5280 h en charge.

Équations
~~~~~~~~~

Avec :math:`n` le nombre de transformateurs identiques en parallèle et le rapport
de charge :math:`S_\text{ch}/S_n`, les pertes en puissance sont :

.. math::

   \Delta P_0 &= n \cdot P_0 \quad \text{(pertes fer, à vide)} \\
   \Delta P_\text{ch} &= \frac{1}{n} \cdot P_\text{cc} \cdot \left(\frac{S_\text{ch}}{S_n}\right)^2 \quad \text{(pertes cuivre, en charge)} \\
   \Delta Q_0 &= n \cdot \frac{I_0}{100} \cdot S_n \quad \text{(réactif à vide)} \\
   \Delta Q_\text{ch} &= \frac{1}{n} \cdot \frac{U_\text{cc}}{100} \cdot \frac{S_\text{ch}^2}{S_n} \quad \text{(réactif en charge)}

Le taux de charge par transformateur, les pertes d'énergie annuelles et les coûts
optionnels sont :

.. math::

   \tau_\text{charge} &= \frac{S_\text{ch}}{n \cdot S_n} \cdot 100 \quad [\%] \\
   \Delta E_P &= \Delta P_0 \cdot T_0 + \Delta P_\text{ch} \cdot T_\text{ch} \quad [\text{kWh}] \\
   \Delta E_Q &= \Delta Q_0 \cdot T_0 + \Delta Q_\text{ch} \cdot T_\text{ch} \quad [\text{kVarh}] \\
   C_{ea} &= \Delta E_P \cdot c_\text{active}, \quad C_{er} = \Delta E_Q \cdot c_\text{réactive}, \quad C_{et} = C_{ea} + C_{er}

avec :math:`T_0` les heures à vide et :math:`T_\text{ch}` les heures en charge
(8760 h/an par défaut). Le rendement en charge se déduit de ces pertes :
:math:`\eta = P_\text{utile} / (P_\text{utile} + \Delta P_0 + \Delta P_\text{ch})`,
les pertes cuivre :math:`\Delta P_\text{ch}` croissant avec le carré de la charge
tandis que les pertes fer :math:`\Delta P_0` restent constantes.


Paramètres à personnaliser
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :widths: 20 46 20 14
   :header-rows: 1

   * - Paramètre
     - Effet
     - Plage usuelle (1000 kVA)
     - Défaut
   * - ``S_n``
     - Puissance apparente nominale, kVA
     - 100 à 2500 (toutes tailles)
     - —
   * - ``P0``
     - Pertes à vide (fer), kW — plaque ou fiche constructeur
     - 0,7 à 1,7
     - —
   * - ``Pcc``
     - Pertes en charge à 75 °C et pleine charge (cuivre), kW
     - 8 à 13
     - —
   * - ``Ucc``
     - Tension de court-circuit, %
     - 4 à 6
     - —
   * - ``I0``
     - Courant à vide, % de l'intensité nominale
     - 0,5 à 2
     - —
   * - ``S_ch``
     - Charge **totale** du jeu de barres, kVA
     - —
     - —
   * - ``P_ch`` + ``cos_phi``
     - Alternative à ``S_ch`` : :math:`S_{ch} = P_{ch}/\cos\varphi`
     - —
     - ``None``
   * - ``n``
     - Nombre de transformateurs identiques couplés sur le même jeu de barres
     - 1 ou 2
     - 1
   * - ``hours_load``
     - Heures en charge par an (:math:`T_{ch}`)
     - 2000 à 8760
     - 8760
   * - ``hours_noload``
     - Heures sous tension par an (:math:`T_0`)
     - 8760 si jamais déconnecté
     - 8760
   * - ``cost_active`` / ``cost_reactive``
     - Prix moyen du kWh / du kVArh, en ``currency``
     - —
     - ``None``
   * - ``currency``
     - Libellé de devise, suffixe des colonnes de coût
     - ``"EUR"``, ``"DA"``…
     - ``""``
   * - ``U1n``, ``U2n``, ``f``, ``name``
     - Informatifs : tensions, fréquence, repère
     - —
     - ``None``
   * - ``on_overload``
     - Charge par transformateur > ``S_n`` : ``"warn"`` avertit
       (``TransformerOverloadWarning``), ``"raise"`` refuse (``ValueError``)
     - ``"warn"`` ou ``"raise"``
     - ``"warn"``
   * - ``n_installed``
     - Nombre de transformateurs identiques installés, au moins ``n`` : active l'étude
       du nombre économique (:ref:`electrical-nombre-economique`)
     - 2 à 4
     - ``None``

Variante : un ou deux transformateurs en service ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un poste à deux transformateurs peut en découpler un. La variante compare, à
faible et à forte charge, un transformateur seul et deux couplés. Le prix du kWh
est d'abord moyenné sur une grille à trois postes horaires avec
``average_energy_cost``.

.. code-block:: python

   # variante : la même charge sur deux transformateurs couplés, ou sur un seul ?
   from Electrical.TransformerEnergyBalance import balance_transformers, average_energy_cost

   # coût moyen du kWh à partir d'une grille à postes horaires (prix €/kWh, durée h/jour)
   c_kwh = average_energy_cost([(0.21, 8), (0.16, 8), (0.11, 8)])
   print(f"Coût moyen pondéré : {c_kwh:.4f} €/kWh")

   plaque = dict(S_n=1000, P0=1.1, Pcc=10.5, Ucc=6.0, I0=1.1,
                 hours_load=5280, hours_noload=8760, cost_active=c_kwh, currency="EUR")
   bilan = balance_transformers([
       {**plaque, "name": "1 Tr pour 300 kVA",  "S_ch": 300,  "n": 1},
       {**plaque, "name": "2 Tr pour 300 kVA",  "S_ch": 300,  "n": 2},
       {**plaque, "name": "1 Tr pour 1300 kVA", "S_ch": 1300, "n": 1},
       {**plaque, "name": "2 Tr pour 1300 kVA", "S_ch": 1300, "n": 2},
   ])
   print(bilan[["transformateur", "taux_charge_%", "pertes_actives_vide_kW",
                "pertes_actives_charge_kW", "energie_active_perdue_kWh",
                "cout_pertes_total_EUR"]].to_string(index=False))

Sortie réelle :

.. code-block:: text

   Coût moyen pondéré : 0.1600 €/kWh
       transformateur  taux_charge_%  pertes_actives_vide_kW  pertes_actives_charge_kW  energie_active_perdue_kWh  cout_pertes_total_EUR
    1 Tr pour 300 kVA           30.0                     1.1                     0.945                    14625.6                2340.10
    2 Tr pour 300 kVA           15.0                     2.2                     0.472                    21766.8                3482.69
   1 Tr pour 1300 kVA          130.0                     1.1                    17.745                   103329.6               16532.74
   2 Tr pour 1300 kVA           65.0                     2.2                     8.873                    66118.8               10579.01

**À 300 kVA, un seul transformateur perd moins** (14 626 contre 21 767 kWh/an) :
coupler le second double les pertes fer pour un gain cuivre négligeable. **À
1300 kVA, c'est l'inverse** : deux transformateurs divisent les pertes cuivre par
deux et économisent 37 000 kWh/an. Des formules ci-dessus se déduit la charge de
bascule entre :math:`n` et :math:`n+1` transformateurs,
:math:`S^* = S_n\sqrt{n(n+1)\,P_0/P_{cc}}`, soit 458 kVA pour des durées égales. L'option
``n_installed`` la calcule avec vos durées et vos prix : section suivante.

.. _electrical-nombre-economique:

Combien de transformateurs laisser en service ?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Donnez ``n_installed``, le nombre d'appareils **identiques** installés. ``n`` reste le nombre en service
aujourd'hui. Le calcul ajoute :

- ``n_economic`` : le nombre à laisser sous tension pour la charge ``S_ch`` ;
- ``switching_loads`` : les charges, en kVA, où il faut coupler le deuxième appareil, puis le troisième ;
- ``dP_energy_saving`` et ``cost_saving`` : le gain annuel en passant de ``n`` à ``n_economic``.

.. math::

   S_{k \to k+1} = S_n \sqrt{k(k+1)\,\frac{a_0}{a_c}}, \qquad
   a_0 = \left(P_0\, c_a + \frac{I_0}{100} S_n\, c_r\right) T_0, \qquad
   a_c = \left(P_{cc}\, c_a + \frac{U_{cc}}{100} S_n\, c_r\right) T_{ch}

``c_a`` et ``c_r`` sont les prix du kWh et du kvarh. Sans prix du kWh, le critère est l'énergie active seule. Si le seuil
dépasse la puissance des appareils en service, le couplage est imposé plus tôt, à :math:`k \cdot S_n`.

.. code-block:: python

   from Electrical.TransformerEnergyBalance import TransformerEnergyBalance

   # trois transformateurs de 1000 kVA, tous sous tension aujourd'hui
   poste = dict(S_n=1000, P0=1.1, Pcc=10.5, Ucc=6.0, I0=1.1, n=3, n_installed=3,
                hours_load=8760, hours_noload=8760)
   for S_ch in (300, 700, 1300):
       t = TransformerEnergyBalance(S_ch=S_ch, **poste)
       t.calculate()
       print(f"{S_ch:4d} kVA : {t.n_economic} en service, {t.dP_energy_saving:.0f} kWh/an gagnés")
   print("Seuils de couplage (kVA) :", t.switching_loads)

   avec_prix = TransformerEnergyBalance(S_ch=700, cost_active=0.16, cost_reactive=0.02, currency="EUR", **poste)
   avec_prix.calculate()
   print("Avec les prix (kVA)      :", avec_prix.switching_loads)
   print(f"{avec_prix.message} Gain : {avec_prix.cost_saving:.0f} EUR/an")

Sortie réelle :

.. code-block:: text

    300 kVA : 1 en service, 13753 kWh/an gagnés
    700 kVA : 2 en service, 2124 kWh/an gagnés
   1300 kVA : 3 en service, 0 kWh/an gagnés
   Seuils de couplage (kVA) : [457.738, 792.825]
   Avec les prix (kVA)      : [524.404, 908.295]
   Nombre économique en service : 2 sur 3. Gain : 1409 EUR/an

Couplez le deuxième appareil à 458 kVA et le troisième à 793 kVA. Compter le réactif relève ici les seuils de 15 %.

**Limites.** Appareils identiques, charge constante pendant ``hours_load``. L'appareil arrêté est supposé hors tension.
La réserve en cas de panne, l'usure des disjoncteurs et l'appel de courant à la remise sous tension ne sont pas comptés :
vérifiez-les avant de découpler.

Vérifier la plaque : 100·Pcc/Sn contre Ucc
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La chute ohmique à pleine charge, ``u_R = 100·Pcc/S_n`` en %, est une partie de la tension de court-circuit :
:math:`U_{cc}^2 = u_R^2 + u_X^2`. Elle ne peut donc pas dépasser ``Ucc``. Sinon, une donnée est fausse, le plus souvent
``Pcc``. Le calcul continue, avec un ``TransformerImpedanceWarning`` et un texte dans ``message``.

Une seule donnée fausse peut inverser la conclusion. Cet exercice d'une formation d'audit (Algérie) donne
78,8 kW de pertes en charge pour 1000 kVA ; 10,5 kW est la valeur d'un appareil courant.

.. code-block:: python

   import warnings
   from Electrical.TransformerEnergyBalance import TransformerImpedanceWarning

   # 777,75 kVA sur un ou deux transformateurs de 1000 kVA ; prix en dinars
   cas = dict(S_n=1000, P0=2.7, Ucc=5.8, I0=2.7, S_ch=777.75, n_installed=2, hours_load=5280,
              hours_noload=8760, cost_active=2.78253, cost_reactive=0.4553, currency="DA")
   for Pcc in (78.8, 10.5):
       with warnings.catch_warnings(record=True) as alertes:
           warnings.simplefilter("always")
           couts = []
           for n in (1, 2):
               t = TransformerEnergyBalance(Pcc=Pcc, n=n, **cas)
               t.calculate()
               couts.append(t.Cet)
       alerte = any(issubclass(a.category, TransformerImpedanceWarning) for a in alertes)
       print(f"Pcc {Pcc} kW : {couts[0]:.0f} DA/an à un, {couts[1]:.0f} à deux ; économique : {t.n_economic}")
       print(f"   100·Pcc/Sn = {t.u_R:.2f} %, avertissement : {'oui' if alerte else 'non'}")

Sortie réelle :

.. code-block:: text

   Pcc 78.8 kW : 958135 DA/an à un, 739317 à deux ; économique : 2
      100·Pcc/Sn = 7.88 %, avertissement : oui
   Pcc 10.5 kW : 351154 DA/an à un, 435827 à deux ; économique : 1
      100·Pcc/Sn = 1.05 %, avertissement : non

Avec la donnée impossible, deux appareils semblent économiser 218 818 DA/an. Avec une plaque plausible, le second
coûte 84 673 DA/an de plus.

**Dans PyqtSimulator et sur le site** : nœud « Pertes de transformateur » (702). Scène « Audit - transformateurs en parallele
et classe de moteur », dans **Exemples > 10 - Audit, comptage et tarifs > Économies : moteurs, pompes et électricité**.

.. list-table:: Validation (pages du PDF)
   :header-rows: 1
   :widths: 50 20 20 10

   * - Cas
     - Publié
     - Calculé
     - Écart
   * - Hughes 32.6, p. 683-684, 500 kVA, cos φ 0,8 : pertes à pleine charge et à demi-charge
     - 6,74 ; 3,86 kW
     - 6,74 ; 3,86 kW
     - nul
   * - Hughes 32.7, p. 685 : charge de rendement maximal (``S_max_efficiency``)
     - 433 kVA
     - 434,7 kVA
     - +0,4 %
   * - Hofmann, p. 49, 500 kVA, 300 kW : pertes à cos φ 0,7 et 1
     - 5 558 ; 3 310 W
     - 5 558 ; 3 310 W
     - nul
   * - Hofmann, p. 55, 2 500 kVA : ``u_R`` ; ``u_X``
     - 0,96 ; 5,92 %
     - 0,96 ; 5,92 %
     - nul
   * - Krarti 5.5, p. 127-128, 500 kVA, 99 → 99,5 % : économie pour 2 500 et 4 800 h
     - 5 710 ; 10 964 kWh/an
     - 5 710 ; 10 964 kWh/an
     - nul

Aucun de ces livres ne publie d'exemple chiffré du **seuil de couplage**. Il se déduit des pertes ; le test vérifie qu'à ce
seuil, ``k`` et ``k + 1`` appareils perdent autant.

- **E. Hughes et al.**, *Electrical and Electronic Technology*, 11e éd., Pearson, 2012, exemples 32.6 et 32.7.
- **W. Hofmann, J. Schlabbach et W. Just**, *Reactive Power Compensation*, Wiley, 2012, table 3.1.
- **M. Krarti**, *Energy Audit of Building Systems*, 2e éd., CRC Press, 2011, exemple 5.5.
- Test : ``test/Reference/test_vb164_transformateurs_moteurs.py``.

.. warning::

   Deux erreurs relevées dans les livres :

   - **Hughes, exemple 32.7** : 3,86 kW de pertes en charge au lieu de 3,84. C'est le total à demi-charge de l'exemple 32.6,
     recopié. Le reste de l'écart, de 433,4 à 433 kVA, est un arrondi.
   - **Hofmann, table 3.1, 160 kVA** : ``u_R`` imprimé 1,43 %. Les 2,35 kW de la même ligne donnent 1,47 %, la seule valeur
     qui redonne le ``u_X`` imprimé.

Contrôle sur des cas publiés
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from Electrical.TransformerEnergyBalance import TransformerEnergyBalance

   # Six transformateurs de 400 kVA : pertes à vide et en charge (W)
   appareils = {"D0Ck": (750, 4600), "C0Ck": (610, 4600), "B0Bk": (520, 3850),
                "A0Ck": (430, 4600), "A0Ak": (430, 3250), "A0+Ck*": (196, 4554)}
   charge = 0.1788          # charge équivalente sur l'année, déduite du seul D0Ck

   for nom, (P0, Pk) in appareils.items():
       plaque = dict(S_n=400, P0=P0 / 1000, Pcc=Pk / 1000, Ucc=4, I0=1)
       demi = TransformerEnergyBalance(S_ch=200, **plaque)
       demi.calculate()
       rendement = 100 * (1 - (demi.dP0_tot + demi.dPch_tot) / 200)      # cos φ = 1
       annee = TransformerEnergyBalance(S_ch=400 * charge, **plaque)
       annee.calculate()
       print(f"{nom:7s}: rendement à mi-charge {rendement:.2f} %, pertes {annee.dP_energy_active:.0f} kWh/an")

   # Puissance réactive à pleine charge de deux transformateurs (uk = 6 %)
   for S_n, I0 in ((400, 4.6), (250, 5.0)):
       t = TransformerEnergyBalance(S_n=S_n, P0=0, Pcc=0, Ucc=6, I0=I0, S_ch=S_n)
       t.calculate()
       print(f"Réactif {S_n} kVA : {t.dQ0_tot + t.dQch_tot:.1f} kvar")

Sortie réelle :

.. code-block:: text

   D0Ck   : rendement à mi-charge 99.05 %, pertes 7858 kWh/an
   C0Ck   : rendement à mi-charge 99.12 %, pertes 6632 kWh/an
   B0Bk   : rendement à mi-charge 99.26 %, pertes 5633 kWh/an
   A0Ck   : rendement à mi-charge 99.21 %, pertes 5055 kWh/an
   A0Ak   : rendement à mi-charge 99.38 %, pertes 4677 kWh/an
   A0+Ck* : rendement à mi-charge 99.33 %, pertes 2992 kWh/an
   Réactif 400 kVA : 42.4 kvar
   Réactif 250 kVA : 27.5 kvar

.. admonition:: Validation — huit transformateurs publiés
   :class: validation

   **Sources** : Sumper et Baggini, *Electrical Energy Efficiency*, Wiley, 2012, table 3.6,
   p. 36 (six appareils de 400 kVA) ; Hofmann, Schlabbach et Just, *Reactive Power
   Compensation*, Wiley, 2012, p. 119-120 (réactif de deux appareils).

   **Montage** : code ci-dessus. Le livre ne donne pas la charge annuelle de sa table. Elle est
   déduite des 7 858 kWh du premier appareil (17,88 % de la puissance nominale), puis
   appliquée aux cinq autres. ``Ucc`` et ``I0`` n'agissent pas sur les pertes actives.

   .. list-table::
      :header-rows: 1
      :widths: 16 21 21 21 21

      * - Appareil
        - Rendement à mi-charge, modèle
        - Publié
        - Pertes, modèle (kWh/an)
        - Publié
      * - D0Ck
        - 99.05 %
        - 99,05 %
        - 7858
        - 7858
      * - C0Ck
        - 99.12 %
        - 99,12 %
        - 6632
        - 6632
      * - B0Bk
        - 99.26 %
        - 99,26 %
        - 5633
        - 5633
      * - A0Ck
        - 99.21 %
        - 99,21 %
        - 5055
        - 5055
      * - A0Ak
        - 99.38 %
        - 99,38 %
        - 4677
        - 4677
      * - A0+Ck*
        - 99.33 %
        - 99,33 %
        - 2992
        - 2992

   .. list-table::
      :header-rows: 1
      :widths: 40 20 20 20

      * - Puissance réactive à pleine charge
        - Modèle
        - Publié
        - Écart
      * - Réactif 400 kVA
        - 42.4
        - 41,2
        - +2,9 %
      * - Réactif 250 kVA
        - 27.5
        - 26,5
        - +3,8 %

   **Ce que disent les chiffres** : les pertes actives sont celles du livre, à l'arrondi près. Le
   réactif est un peu surestimé, car le modèle emploie toute la tension de court-circuit (6 %).
   Le livre n'en garde que la part réactive (5,7 et 5,6 %). Avec ``Ucc`` égal à cette part, le
   modèle redonne 41,2 et 26,5 kvar.

   **Conclusion** : pertes actives validées. Pertes réactives par excès de 3 à 4 % sur ces deux
   appareils. Les coûts et le seuil de couplage ne sont pas contrôlés par un cas publié.

Pièges
~~~~~~

* **Plaque impossible** : si ``100·Pcc/S_n`` dépasse ``Ucc``, un
  ``TransformerImpedanceWarning`` s'affiche mais le calcul continue. Corrigez ``Pcc``
  avant de lire les coûts.
* **Surcharge** : la ligne « 1 Tr pour 1300 kVA » (130 % de charge) est calculée,
  mais émet un ``TransformerOverloadWarning`` (sur la sortie d'erreur) et porte
  ``surcharge = True`` dans le bilan : les pertes cuivre y sont extrapolées au
  carré hors du régime assigné, et la tenue thermique n'est pas évaluée. Passez
  ``on_overload="raise"`` pour refuser toute surcharge (``ValueError``).
  (Avant le 28/09/2026, aucun message.)
* ``S_ch`` est la charge **totale** du jeu de barres, pas la charge par
  transformateur : le modèle la répartit sur ``n``.
* ``hours_noload`` compte les heures **sous tension** (pertes fer), pas les heures
  sans charge : laissez 8760 pour un transformateur jamais déconnecté.
* Sans ``cost_active`` ni ``cost_reactive``, les colonnes de coût valent ``None`` et
  s'intitulent ``cout_pertes_*`` sans suffixe de devise.
* ``average_energy_cost`` divise par ``period_hours`` (24 h) : si la somme des
  durées des postes ne vaut pas ``period_hours``, la fonction lève ``ValueError``
  (avant le 28/09/2026, la moyenne était faussée sans message).

**Ne prenez pas la charge moyenne de l'année.** Les pertes cuivre suivent le carré de la
charge : une charge irrégulière coûte plus cher que sa moyenne.

.. code-block:: python

   from Electrical.TransformerEnergyBalance import TransformerEnergyBalance

   # 600 kVA la moitié de l'année, rien le reste du temps : 300 kVA en moyenne
   plaque = dict(S_n=1000, P0=1.1, Pcc=10.5, Ucc=6.0, I0=1.1)
   for texte, S_ch, heures in (("charge moyenne", 300, 8760), ("charge réelle", 600, 4380)):
       t = TransformerEnergyBalance(S_ch=S_ch, hours_load=heures, **plaque)
       t.calculate()
       print(f"{texte:15s}: {t.dP_energy_active:.0f} kWh/an")

Sortie réelle :

.. code-block:: text

   charge moyenne : 17914 kWh/an
   charge réelle  : 26192 kWh/an

Découpez l'année en paliers de charge et additionnez leurs pertes cuivre ; comptez les pertes fer
une seule fois.

Pour aller plus loin
--------------------

* :doc:`../010-achat-energie/index` — facturation de l'énergie réactive et
  tarifs à postes horaires ;
* :doc:`../006-pinch_analysis/index` — valoriser la chaleur perdue par les
  transformateurs et moteurs.
