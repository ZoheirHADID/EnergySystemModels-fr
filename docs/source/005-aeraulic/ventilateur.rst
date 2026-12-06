.. _fan_power:

Ventilateur de CTA — FanPower
=============================

Cette page documente ``ThermodynamicCycles.Aeraulic.FanPower``, le modèle qui
traduit une **perte de charge** en **électricité consommée**. Il ne trace pas de
courbe de ventilateur : il répond à la question du diagnostic, « combien coûte
la perte de charge de ce réseau, et donc combien rapporte le fait de la
réduire ? ».

.. figure:: ../images/schema_fanpower.svg
   :alt: FanPower — le débit et la perte de charge totale du réseau traversent
         trois rendements (ventilateur, transmission, moteur) et donnent la
         puissance électrique, le SFP et l'énergie annuelle
   :width: 100%
   :align: center

   Le réseau entre par la gauche (débit **et** perte de charge totale) ; les
   trois rendements le traduisent en puissance au compteur. La bande du bas
   rappelle l'erreur qui fausse l'audit : prendre la perte d'un seul composant
   au lieu de celle du réseau complet — un facteur 8 dans l'exemple.


À quoi ça sert
--------------

Un audit de ventilation se heurte toujours au même passage : on sait chiffrer un
``ΔP`` en pascals (les modèles ``Filter``, ``StraightPipe``, ``EdgedBend``… le
donnent), mais pas en euros. ``FanPower`` fait la conversion :

.. math::

   P_{élec} = \frac{Q_v \, \Delta P_{total}}{\eta_{ventilateur} \,
              \eta_{transmission} \, \eta_{moteur}}

.. note::

   ``ΔP_total`` est la pression **totale** du réseau — filtres, batteries,
   gaines, registres, boucles — et non la perte du seul composant étudié.
   C'est l'erreur qui fait conclure qu'un filtre plus fin coûte plus qu'il ne
   rapporte : la sensibilité vaut ``Qv/η`` par pascal de filtre, et le rapport
   au calcul naïf est ``ΔP_total/ΔP_filtre`` (800/100 = 8 dans l'exemple du
   guide).

Le SFP, grandeur du cahier des charges
--------------------------------------

.. math::

   \mathrm{SFP}[\mathrm{W/(m^3/s)}] = \frac{P_{élec}}{Q_v}

La puissance spécifique des ventilateurs sépare le choix de la machine de la
taille de l'installation : elle est publiée, jamais imposée. Un même réseau à
800 Pa donne **1 333 W/(m³/s)** à η = 0,60 et **941** à η = 0,85.

Exemple
-------

.. code-block:: python

   from ThermodynamicCycles.Aeraulic.FanPower import FanPower

   vent = FanPower()
   vent.qv_m3_s = 20000 / 3600        # 20 000 m3/h
   vent.delta_P_total = 850.0         # Pa, réseau complet
   vent.eta_fan = 0.60                # aubes inclinées vers l'arrière
   vent.calculate()

   print("P =", round(vent.P_electric_W / 1e3, 2), "kW")      # 7,87 kW
   print("SFP =", round(vent.SFP_W_per_m3s), "W/(m3/s)")      # 1417 W/(m3/s)
   print("E =", round(vent.energy_kWh_year), "kWh/an")        # 68 944 kWh/an

Sortie réelle :

.. code-block:: text

   P = 7.87 kW
   SFP = 1417 W/(m3/s)
   E = 68944 kWh/an

Ces trois nombres disent ce qu'une CTA de 20 000 m³/h coûte en ventilation :
**7,87 kW** et **68 944 kWh/an**. Passer le même réseau de 850 à 750 Pa
(cent pascals de moins sur les filtres) fait tomber la puissance à 6,94 kW et
l'énergie à 60 833 kWh/an — c'est le calcul qui décide d'un changement de
filtration.


Énergie annuelle, et le cas du variateur
----------------------------------------

``energy_kWh(heures)`` suppose un débit constant. Quand le débit est tenu par
**variation de vitesse**, ``energy_kWh_variateur(charge_moyenne)`` applique la
loi cubique ``P ∝ N³`` (à 80 % du débit, 51,2 % de la puissance) — hypothèse
déclarée : elle ne vaut pas si le débit est réduit par un registre
d'équilibrage, qui dissiperait la différence.

Ce que le modèle refuse de deviner
----------------------------------

* **aucune classe SFP** n'est codée en dur : la valeur est publiée, pas jugée ;
* **aucun rendement par technologie** n'est imposé : il se saisit (0,45 pour un
  ventilateur à courroie ancien, 0,60 à 0,70 pour un entraînement direct à
  moteur EC ; les plages par technologie sont dans le handbook, Table 6.3) ;
* un rendement hors de ]0 ; 1], une pression totale nulle ou négative, un débit
  absent **lèvent** une erreur explicite plutôt que de produire un nombre.

Composition avec les autres modèles
-----------------------------------

``FanPower`` se compose avec les composants aérauliques du même paquet. Le plus
utile est le couple avec ``Filter`` : deux jeux de filtres à comparer sur une
même CTA. Attention à un piège documenté dans :doc:`filtre` — la section d'un
``Filter`` ne sert qu'à afficher la vitesse, la loi s'applique au débit qui
entre. Pour comparer deux paniers de cellules différentes, on donne donc à
chaque filtre son **débit spécifique** (débit total divisé par la surface de
média), et non le débit total.

Personnaliser
-------------

Les trois réglages qui comptent, et leur effet mesuré sur la même CTA de
20 000 m³/h à 850 Pa de réseau.

.. code-block:: python

    # variante : le rendement, la transmission, puis le variateur
    from ThermodynamicCycles.Aeraulic.FanPower import FanPower

    def essai(eta=0.60, transmission=1.00, charge=None):
        v = FanPower()
        v.qv_m3_s = 20000 / 3600
        v.delta_P_total = 850.0
        v.eta_fan = eta
        v.eta_transmission = transmission
        v.calculate()
        energie = (v.energy_kWh_year if charge is None
                   else v.energy_kWh_variateur(charge))
        return v.P_electric_W / 1e3, energie

    for etiquette, reglages in (
            ("aubes arriere, direct  ", {}),
            ("aubes avant (0,65)     ", {"eta": 0.65}),
            ("courroie (0,90)        ", {"transmission": 0.90}),
            ("arriere + variateur 80%", {"charge": 0.80})):
        puissance, energie = essai(**reglages)
        print("%s P = %5.2f kW   E = %6.0f kWh/an" % (etiquette, puissance, energie))

Sortie réelle :

.. code-block:: text

   aubes arriere, direct   P =  7.87 kW   E =  68944 kWh/an
   aubes avant (0,65)      P =  7.26 kW   E =  63641 kWh/an
   courroie (0,90)         P =  8.74 kW   E =  76605 kWh/an
   arriere + variateur 80% P =  7.87 kW   E =  35300 kWh/an

Deux enseignements. La **courroie** coûte 0,87 kW de plus qu'un accouplement
direct (11 %), et une machine à aubes avant 0,60 kW de moins qu'une à aubes
arrière. Le **variateur** à 80 % du débit divise l'énergie par deux (51,2 %),
mais il ne change pas la puissance au point nominal : c'est un gain d'heures,
pas un gain de rendement.

Table de personnalisation
-------------------------

.. list-table:: Les réglages du modèle et leur influence
   :header-rows: 1
   :widths: 30 22 48

   * - Attribut
     - Valeur usuelle
     - Effet mesuré
   * - ``eta_fan``
     - 0,60 à 0,85
     - proportionnel inverse : 0,60 → 7,87 kW ; 0,85 → 5,56 kW
   * - ``eta_transmission``
     - courroie 0,90 ; direct 1,00
     - +11 % de puissance en courroie
   * - ``eta_motor``
     - IE3 0,95 ; IE4 0,96
     - +5 % à 0,95 par rapport à 1,00 (8,28 kW contre 7,87)
   * - ``delta_P_total``
     - 500 à 1 500 Pa
     - linéaire : 850 → 750 Pa fait −0,93 kW
   * - ``hours_per_year``
     - 8 760 continu, 2 000 à 6 000 en usage
     - linéaire sur l'énergie seulement
   * - ``energy_kWh_variateur``
     - charge 0,5 à 1,0
     - cubique : 0,80 → 51,2 % de l'énergie


* ASHRAE Handbook — HVAC Systems and Equipment, ch. 21 (Fans) : ``P = Q ΔP / η``
  et loi cubique en variation de vitesse ;
* NF EN 13053 et EN 16798-3 : SFP comme critère de performance des CTA.


.. _ventilateur_classe:

La classe ``Fan`` : la courbe comme un objet
--------------------------------------------

**Module documenté :** ``ThermodynamicCycles.Aeraulic.Fan``.

Le nœud 703 (section suivante) est le **frontend** de cette classe : ce que l'IHM
saisit, ``Fan`` le calcule. Les deux sont donc à connaître, et c'est la même
physique.

**Ce qu'elle ajoute à ``FanPower``.** ``FanPower`` est un **bilan** : il prend un
débit et une pression et rend une puissance. ``Fan`` est un **modèle de machine** :
il porte la **courbe** (débit, pression, rendement), la **vitesse** et la **masse
volumique de référence**, et il sait répondre à des questions que le bilan ne pose
pas — que devient le point de fonctionnement si je change la vitesse, ou si l'air
entre à 60 °C au lieu de 20 ?

**Les deux lois qu'il applique** (Mérigoux, BM 4 500, § 2 et § 3.4) :

* **similitude** pour le changement de vitesse : le débit varie comme
  :math:`N`, la pression comme :math:`N^2`, la puissance comme :math:`N^3` ;
* **correction de masse volumique** : à même débit volumique, la pression produite
  est proportionnelle à :math:`\rho`. C'est ce qui rend la courbe inutilisable
  telle quelle sur de l'air chaud.

**Validation** : ``test/ThermodynamicCycles/test_ventilateur_courbe.py``
(2026-12-02), sur l'exemple général du § 3.4 et les lois de similitude du § 2.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La classe porte la loi ; elle ne **valide** pas une courbe constructeur
   particulière. La scène livrée (section suivante) montre le point de
   fonctionnement sur un banc d'essai publié.



.. _ventilateur_scene:

La scène livrée : le banc d'essai de Mérigoux
---------------------------------------------

**Où la trouver.** Menu **Fichier > Exemples > 4 - Composants et utilités >
Ventilateur a courbe (Merigoux 1999 BM 4500)**. Trois nœuds seulement : une
entrée d'air, le ventilateur (op 703), une note. Le débit est **imposé**, donc la
courbe sert à lire la pression et la puissance au point imposé.

**Paramètres**, relevés dans le fichier livré :

.. list-table:: Paramètres de la scène
   :header-rows: 1
   :widths: 24 26 50

   * - Paramètre
     - Valeur
     - Sens
   * - ``qv``
     - **1,5 ; 2,78 ; 3,5** m³/s
     - les trois points de la courbe constructeur
   * - ``dp``
     - **1 100 ; 800 ; 550** Pa
     - la pression en chacun de ces trois points
   * - ``eta``
     - **0,80 ; 0,73 ; 0,62**
     - le rendement en chacun de ces trois points
   * - ``nref`` / ``rhoref``
     - **2 450 tr/min** / **1,128 kg/m³**
     - la vitesse et la masse volumique de référence
   * - ``n``
     - 2 450 tr/min
     - la vitesse de service (= référence ici)
   * - ``trans``
     - **0,05**
     - pertes de transmission (5 %)
   * - Entrée (10)
     - 3,1343 kg/s à **40 °C**, 1,01325 bar
     - de l'air chaud — d'où une **correction de masse volumique**

**Paramètres et valeurs de la scène livrée** (relevé du 06/12/2026) :

.. code-block:: text

   État : converged, point fixe constaté (la passe reproduit les mêmes valeurs)

   Entrée (10)              air 40,0 °C, 1,013 bar
   Ventilateur (703)
      qv  = 2.7800 m³/s    (le débit de la courbe)
      dp  = 799.6 Pa       (pour 800 Pa sur la courbe)
      eta = 0.730          (pour 0,73 sur la courbe)
      p   = 3.045 kW       (puissance à l'arbre)
      pm  = 3.205 kW       (puissance au moteur, pertes de transmission incluses)

**Ce que ça apprend.** Le point de fonctionnement retombe **exactement** sur la
courbe : 2,78 m³/s → **799,6 Pa** pour 800 annoncés, et **0,730** de rendement pour
0,73. L'interpolation sur les trois points est donc fidèle, et la géométrie du
nœud n'introduit pas d'erreur.

**La correction de masse volumique est ce qui compte ici.** L'air est à **40 °C**,
où ρ ≈ 1,13 kg/m³ contre 1,128 de référence — l'écart est faible, mais il existe.
Sur un réseau aéraulique réel où l'air peut atteindre 80 °C (ρ ≈ 1,0), une courbe
lue sans correction se trompe de **10 à 15 %** sur la pression. C'est pour cela
que la scène porte ``rhoref`` explicitement.

**Les deux puissances sont distinctes** : **3,045 kW** à l'arbre et **3,205 kW** au
moteur. L'écart de **0,160 kW** est exactement les 5 % de pertes de transmission
(3,045 / 0,95 = 3,205). Confondre les deux fait sous-dimensionner le moteur.

.. admonition:: Ce que cette section ne prétend pas
   :class: note

   La scène **montre** un point de fonctionnement sur une courbe. La validation
   porte sur l'intersection courbe / réseau et sur les lois de similitude
   (encadré ci-dessous).

.. admonition:: Validation : l'exemple publié
   :class: validation

   **Courbe constructeur du ventilateur** : le point de fonctionnement est l'intersection de la courbe et de la caractéristique du réseau, vérifié sur une courbe publiée.

   Source : **Courbe constructeur** (cf. ``test_ventilateur_courbe``) ; **ASHRAE Fundamentals 2021**, ch.21 pour la loi de réseau.

