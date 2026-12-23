Réseau thermique — port de chaleur et résistances
=================================================

Un port de chaleur est le pendant thermique du port fluide : il porte la
**température de surface** et le **flux de chaleur** (positif quand il entre
dans le composant). On relie deux ports par ``Heat_connect``, comme on relie deux
fluides par ``Fluid_connect``. Des **éléments de résistance** à deux ports
(couche plane, couche cylindrique, convection, convection naturelle autour d'un
tube, rayonnement, résistance donnée) s'empilent en les reliant port à port, et
des **conditions aux limites** (température ou flux imposé) ferment le réseau.

Pourquoi un réseau, et pas un calcul de couche en couche : dans une résistance,
le flux vaut :math:`Q = (T_a - T_b)/R`, il dépend des deux extrémités à la fois.
Aucune couche ne connaît son flux sans les autres. ``ThermalNetwork`` résout donc
tout l'ensemble d'un coup : les températures des jonctions sont les inconnues, la
somme des flux est nulle à chaque jonction (comme la loi des nœuds en
hydraulique), et la méthode de Newton traite les éléments non linéaires
(rayonnement, convection naturelle). Le statut de convergence est **mesuré**.

Ce réseau est en régime établi. Pour des objets qui stockent de la chaleur, voir
:doc:`reseau_transitoire`. Pour une face exposée au vent, voir :doc:`convection_vent`.

Exemple : une paroi, dix mètres carrés
--------------------------------------

.. figure:: ../images/schema_reseau_thermique.svg
   :alt: Réseau thermique — cinq résistances en série entre l'air extérieur
         à -10 °C et l'air intérieur à 20 °C, avec les six températures de
         jonction et une déperdition de 91,50 W
   :width: 100%
   :align: center

   La paroi de l'exemple, résolue. Les **inconnues** sont les températures aux
   jonctions (les cercles) ; le **flux**, lui, est le même partout puisque les
   résistances sont en série. Le réseau trouve 91,50 W sur 10 m² en **une
   itération** : linéaire, il n'y a rien à itérer.

   Le saut de -8,29 à 18,62 °C à travers la laine de verre est l'effet
   recherché — c'est là que passe la chute de température.


.. code-block:: python

   from HeatTransfer.ThermalNetwork import (FixedTemperature, Convection, ConductionLayer,
                                            Heat_connect, ThermalNetwork)

   ext = FixedTemperature(-10)                    # air extérieur (°C)
   interieur = FixedTemperature(20)               # air intérieur (°C)
   couches = [Convection(23, 10),                 # h extérieur (W/m².K), aire (m²)
              ConductionLayer(0.20, 10, material="Parpaings creux"),
              ConductionLayer(0.10, 10, material="Laine de verre"),
              ConductionLayer(0.013, 10, material="Plâtre"),
              Convection(8, 10)]                  # h intérieur

   Heat_connect(ext.port, couches[0].port_a)
   for a, b in zip(couches, couches[1:]):
       Heat_connect(a.port_b, b.port_a)
   Heat_connect(couches[-1].port_b, interieur.port)

   reseau = ThermalNetwork(ext).solve()
   print(f"Statut : {reseau.status} ({reseau.iterations} itération)")
   print(f"Déperdition : {interieur.Q_W:.2f} W")
   for c in couches:
       print(f"  {type(c).__name__:16s} {c.Ta_degC:7.2f} -> {c.Tb_degC:7.2f} °C")

Sortie réelle :

.. code-block:: text

   Statut : converged (1 itération)
   Déperdition : 91.50 W
     Convection        -10.00 ->   -9.60 °C
     ConductionLayer    -9.60 ->   -8.29 °C
     ConductionLayer    -8.29 ->   18.62 °C
     ConductionLayer    18.62 ->   18.86 °C
     Convection         18.86 ->   20.00 °C

C'est exactement le résultat de :doc:`composite_wall_heat_transfer` pour la même
paroi (91,50 W, mêmes températures d'interface) : un réseau linéaire se résout en
une itération. Les matériaux et la lame d'air (``material="Air"``) sont ceux de
``CompositeWall``.

Paramètres à personnaliser
--------------------------

Chaque élément porte deux ports de chaleur ``HeatPort`` (``port_a``, ``port_b``) ; une température
imposée n'en a qu'un (``port``). ``Heat_connect`` relie deux ports. Après ``solve()``, chaque port
donne sa température (``T`` en K, ``T_degC`` en °C) ; avant, ``T`` vaut ``None``.

.. list-table::
   :header-rows: 1
   :widths: 35 40 25

   * - Élément
     - Rôle
     - Paramètres
   * - ``ConductionLayer``
     - couche plane, R = e / (λ A)
     - ``thickness``, ``area``, ``conductivity`` ou ``material``
   * - ``CylindricalLayer``
     - tube, isolant : R = ln(d_ext/d_int) / (2 π λ L)
     - ``d_in``, ``d_out``, ``conductivity``, ``length``
   * - ``Convection``
     - échange à coefficient donné
     - ``h``, ``area``
   * - ``NaturalConvectionHorizontalCylinder``
     - convection naturelle autour d'un tube ; h dépend de la température de surface
     - ``diameter``, ``length`` (``beta``, ``g``, ``air_properties`` facultatifs ;
       ``RH`` ne sert qu'avec ``air_properties='ambiante'``)
   * - ``Radiation``
     - surface grise vers une grande enceinte, σ CODATA (``scipy``) ;
       Cengel & Ghajar 2015, éq. 13-37
     - ``emissivity``, ``area``
   * - ``RadiationExchange``
     - deux surfaces finies grises, diffuses, opaques formant une enceinte ;
       Cengel & Ghajar 2015, éq. 13-36 p. 788
     - ``emissivity_a``, ``area_a``, ``emissivity_b``, ``area_b``, ``view_factor``
   * - ``Resistance`` / ``SurfaceResistance``
     - résistance donnée (K/W) ou surfacique (m².K/W)
     - ``R_K_W`` ; ``R_m2K_W``, ``area``
   * - ``FixedTemperature`` / ``FixedHeatFlow``
     - ambiance, sol / source de chaleur
     - ``T_degC`` / ``Q_W`` (positif = entre dans le réseau)

.. figure:: ../images/001_reseau_thermique_ports_flux_impose.svg
   :alt: À gauche, températures lues aux ports de chaleur le long de la paroi de
         l'exemple ; à droite, température de la face intérieure en fonction d'un
         flux imposé sur cette face, pour deux résistances superficielles
   :align: center
   :width: 652px

   La paroi de l'exemple, films d'air écrits en ``SurfaceResistance`` (1/23 et
   1/8 m².K/W sur 10 m²). À gauche, la température lue à chaque ``HeatPort`` :
   on retrouve 91,50 W et -9,60 / -8,29 / 18,62 / 18,86 °C, comme avec ``Convection``.
   À droite, un ``FixedHeatFlow`` relié à la face intérieure (radiateur adossé,
   tache solaire) de 0 à 500 W : à 0 W la face est à 18,86 °C (l'exemple), à
   500 W à 24,87 °C ; avec R_si = 0,25 m².K/W, 17,80 °C puis 29,38 °C. L'apport
   repart presque tout vers la pièce : sur 500 W, la déperdition vers l'extérieur
   ne passe que de 91,50 à 110,57 W (88,14 à 124,87 W avec R_si = 0,25).

Variante : tuyau calorifugé
---------------------------

Film intérieur, acier et laine en série, puis convection naturelle et
rayonnement **en parallèle** vers l'air ambiant.

.. code-block:: python

   # variante : tuyau DN50 calorifugé (30 mm de laine), eau à 80 °C, 30 m
   from HeatTransfer.ThermalNetwork import (CylindricalLayer, Radiation,
                                            NaturalConvectionHorizontalCylinder)
   eau, air = FixedTemperature(80), FixedTemperature(20)
   film = Convection(3780.7, 0.1649 * 30)                     # h intérieur, aire intérieure
   tube = CylindricalLayer(0.0525, 0.0603, 50.0, 30)           # acier
   laine = CylindricalLayer(0.0603, 0.1203, 0.04, 30)          # isolant
   conv = NaturalConvectionHorizontalCylinder(0.1203, 30, RH=40)
   ray = Radiation(0.9, 3.1416 * 0.1203 * 30)
   for a, b in ((eau.port, film.port_a), (film.port_b, tube.port_a),
                (tube.port_b, laine.port_a)):
       Heat_connect(a, b)
   for x in (conv, ray):                                        # en parallèle
       Heat_connect(laine.port_b, x.port_a)
       Heat_connect(x.port_b, air.port)
   ThermalNetwork(eau).solve()
   print(f"Déperdition {eau.Q_W:.1f} W : convection {conv.Q_W:.1f} W, rayonnement {ray.Q_W:.1f} W")
   print(f"Surface de l'isolant {laine.Tb_degC:.2f} °C, h naturel {conv.h:.3f} W/m².K")

.. code-block:: text

   Déperdition 588.0 W : convection 221.0 W, rayonnement 366.9 W
   Surface de l'isolant 26.10 °C, h naturel 3.196 W/m².K

Les propriétés de l'air sont prises à la température de film
(``air_properties='film'``).

Avec les hypothèses de :doc:`pipe_insulation_analysis` (``g=9.81``, σ = 5,670373·10⁻⁸ et son propre coefficient de film), le réseau
retrouve ce modèle à 10⁻⁹ près sur cinq cas chauds, froids et proches de
l'ambiance (tests ``test/HeatTransfer/test_thermal_network.py``).

.. figure:: ../images/001_tuyau_calorifuge_epaisseur.svg
   :alt: Déperdition et température de surface d'un tuyau DN50 calorifugé selon l'épaisseur de laine
   :align: center
   :width: 652px

   Même réseau, épaisseur de laine de 5 à 100 mm (diamètre extérieur 60,3 mm + 2 × épaisseur ;
   ``CylindricalLayer`` prend des **diamètres**). Tirets : 30 mm, l'exemple. Passer de 30 à
   60 mm fait tomber la perte de 588 à 392 W ; au-delà, chaque centimètre gagne de moins en
   moins. Le rayonnement reste la plus grosse part : la surface de l'isolant, à 26 °C, n'est
   qu'à quelques degrés de l'air, où la convection naturelle est faible.

Rayonnement entre deux surfaces finies
--------------------------------------

Deux plaques parallèles à 800 K et 500 K, d'émissivités 0,2 et 0,7 (exemple
13-7 de Cengel & Ghajar) : résistances de surface et d'espace en série.

.. code-block:: python

   # rayonnement entre deux surfaces finies : plaques parallèles (Cengel Ex. 13-7)
   from HeatTransfer.ThermalNetwork import RadiationExchange
   chaude, froide = FixedTemperature(800 - 273.15), FixedTemperature(500 - 273.15)
   plaques = RadiationExchange(0.2, 1.0, 0.7, 1.0, view_factor=1.0)   # ε1, A1, ε2, A2, F12
   Heat_connect(chaude.port, plaques.port_a)
   Heat_connect(plaques.port_b, froide.port)
   ThermalNetwork(chaude).solve()
   print(f"Flux net : {plaques.Q_W:.0f} W par m² de plaque")

.. code-block:: text

   Flux net : 3626 W par m² de plaque

Le livre publie 3 625 W/m² avec σ arrondi à 5,67·10⁻⁸ ; avec ``sigma=5.67e-8``,
on retrouve sa valeur. Quand la surface 2 devient très grande, ``RadiationExchange``
rejoint ``Radiation`` (petit objet dans une grande enceinte).

.. figure:: ../images/001_rayonnement_emissivite.svg
   :alt: Flux radiatif net entre deux plaques parallèles selon l'émissivité de la plaque chaude
   :align: center
   :width: 520px

   Mêmes plaques (800 K et 500 K), émissivité de la plaque chaude de 0,05 à 1. Avec une plaque
   froide à 0,7, le flux suit presque l'émissivité chaude (3,6 kW/m² à 0,2 ; 13,8 kW/m² à 1).
   Avec une plaque froide à 0,2, il plafonne vers 3,9 kW/m² : la surface la moins émissive
   limite l'échange, et c'est elle qu'il faut regarder pour un écran ou un revêtement.

Variante : un élément à sa propre loi, ``ThermalElement``
---------------------------------------------------------

Une loi d'échange absente de la bibliothèque (essai, catalogue) s'ajoute en
héritant de ``ThermalElement`` : la méthode ``heat_flow(Ta, Tb)`` reçoit les
températures en K et rend le flux de ``port_a`` vers ``port_b`` (W) et ses deux
dérivées, dont le solveur de Newton a besoin.

.. code-block:: python

   from HeatTransfer.ThermalNetwork import (FixedTemperature, Convection, Heat_connect,
                                            ThermalElement, ThermalNetwork)

   class ContactNonLineaire(ThermalElement):
       """Q = C (Ta - Tb)^1,25 : loi d'échange donnée par un essai, hors bibliothèque."""
       def __init__(self, C):
           super().__init__()
           self.C = C

       def heat_flow(self, Ta, Tb):                 # Ta, Tb en K
           dT = Ta - Tb
           s = 1.0 if dT >= 0 else -1.0
           Q = s * self.C * abs(dT) ** 1.25
           dQ = 1.25 * self.C * abs(dT) ** 0.25      # dQ/dTa ; dQ/dTb = -dQ
           return Q, dQ, -dQ

   chaud, froid = FixedTemperature(80), FixedTemperature(20)
   contact, film = ContactNonLineaire(C=2.0), Convection(10, 1.0)
   Heat_connect(chaud.port, contact.port_a)
   Heat_connect(contact.port_b, film.port_a)
   Heat_connect(film.port_b, froid.port)

   r = ThermalNetwork(chaud).solve()
   print(f"Statut : {r.status} ({r.iterations} itérations)")
   print(f"Flux {contact.Q_W:.1f} W, interface {contact.Tb_degC:.2f} °C, R sécante {contact.R_K_W:.4f} K/W")

Sortie réelle :

.. code-block:: text

   Statut : converged (3 itérations)
   Flux 200.7 W, interface 40.07 °C, R sécante 0.1989 K/W

Contrôle à la main : film 10 W/K × (40,07 − 20) = 200,7 W ; contact
2 × 39,93^1,25 = 200,7 W. ``R_K_W`` rend, pour un élément non linéaire, la
résistance sécante au point résolu.

.. figure:: ../images/001_element_non_lineaire.svg
   :alt: Flux et résistance sécante d'un contact non linéaire selon la température de la source
   :align: center
   :width: 652px

   Même montage, source chaude de 30 à 150 °C. Tirets : 80 °C, l'exemple. La résistance
   sécante du contact baisse de 0,302 K/W (30 °C, 24,9 W) à 0,167 K/W (150 °C, 487,7 W) :
   une loi en écart à la puissance 1,25 conduit mieux quand l'écart grandit. Une résistance
   fixe relevée à un seul point ne vaut que pour ce point.

Pièges
------

* **Une température imposée par îlot au moins** : sans elle, le réseau est
  indéterminé et ``ThermalNetworkError`` le dit.
* **Deux températures imposées différentes sur la même jonction** : refus.
* **Sens du flux** : ``Q`` d'un port est positif quand la chaleur **entre** dans
  son composant ; ``FixedTemperature.Q_W`` est le flux **fourni** au réseau.
* **Rayonnement** : surface grise vers une grande enceinte à la température de
  l'autre port (pas de facteur de forme entre deux surfaces finies).

Dans PyqtSimulator
------------------

Les sockets de **chaleur** (orange) ne se relient qu'entre elles. Nœuds
**« Élément thermique »** (op 987, deux ports, type choisi dans la liste) et
**« Limite thermique »** (op 988, température ou flux imposé). Le **Tuyau
droit** gagne un troisième mode de déperdition, **« Port de chaleur »** : il
expose sa surface extérieure (fluide, film, acier et isolant inclus) et applique
au fluide la déperdition calculée par le réseau. Exemples livrés dans
*4 - Composants et utilites* : *Paroi composite en reseau thermique* et *Tuyau
calorifuge et reseau thermique*. Sans port de chaleur, le tuyau calcule
exactement comme avant.

Le **Ballon de stockage** (mélangé) a de même un choix « Déperdition » :
« Coefficient U × S » (défaut, inchangé) ou « Port de chaleur ». Le port est à
la température du ballon ; le réseau relié (paroi, isolant, convection,
ambiance) est ramené à son équivalent :math:`Q = G\,(T - T_{eq})`, obtenu en le
résolvant à deux températures au début du pas, puis passé au modèle du ballon,
qui n'est pas modifié. C'est exact pour un réseau linéaire : relié à une simple
convection (h = U, A = S), le ballon redonne le mode « Coefficient U × S » à
10⁻¹² près, y compris sur les 72 pas d'une simulation pilotée par fichier. Avec
du rayonnement ou de la convection naturelle, l'équivalent est **linéarisé au
début du pas**, et le nœud l'affiche.

.. admonition:: Validation : Çengel & Ghajar, exemples 9-2 et 13-7
   :class: validation

   **Source** : Çengel & Ghajar, *Heat and Mass Transfer*, 5ᵉ éd. SI (2015).
   **Montage** : convection naturelle d'une plaque 0,6 × 0,6 m à 90 °C (ex. 9-2,
   p. 546-547, propriétés de l'énoncé) ; rayonnement entre plaques parallèles (ex. 13-7).

   .. list-table::
      :header-rows: 1

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Plaque verticale, Q
        - 115,0 W
        - 114,6 W
        - −0,37 %
      * - Face chaude vers le haut, Q
        - 128,0 W
        - 128,4 W
        - +0,30 %
      * - Face chaude vers le bas, Q
        - 64,2 W
        - 64,2 W
        - −0,01 %
      * - Plaques parallèles, flux net
        - 3 625 W/m²
        - 3 626 W/m²
        - +0,03 % (σ)

   **Conclusion.** Validé. Vérifié par ``test/HeatTransfer/test_convection_naturelle_cengel.py``.

Trois orientations, quatre grandeurs par orientation
-----------------------------------------------------

**Montage.** Plaque mince de 0,6 × 0,6 m dans une pièce à 30 °C, une face à
90 °C, l'autre isolée. Le livre publie Ra, Nu, h et Q pour chaque orientation :
les quatre sont comparés.

Propriétés de l'air à T_f = 60 °C et 1 atm (Table A-15) : k = 0,02808 W/m·K,
Pr = 0,7202, ν = 1,896 × 10⁻⁵ m²/s, β = 1/333 K.

.. list-table:: Nombre de Rayleigh et de Nusselt
   :header-rows: 1
   :widths: 26 16 16 14 16 16 14

   * - Orientation
     - Ra publié
     - Ra calculé
     - Écart
     - Nu publié
     - Nu calculé
     - Écart
   * - **Verticale**
     - 7,649 × 10⁸
     - **7,649 × 10⁸**
     - **0,00 %**
     - 113,3
     - **113,345**
     - **+0,04 %**
   * - **Face chaude vers le haut**
     - 1,195 × 10⁷
     - **1,195 × 10⁷**
     - **+0,01 %**
     - 31,75
     - **31,750**
     - **0,00 %**
   * - **Face chaude vers le bas**
     - 1,195 × 10⁷
     - **1,195 × 10⁷**
     - **+0,01 %**
     - 15,87
     - **15,875**
     - **+0,03 %**

.. list-table:: Coefficient d'échange et puissance
   :header-rows: 1
   :widths: 26 18 18 14 18 18 14

   * - Orientation
     - h publié (W/m²·K)
     - h calculé
     - Écart
     - Q publié (W)
     - Q calculé
     - Écart
   * - **Verticale**
     - 5,302
     - **5,305**
     - **+0,05 %**
     - 115,0
     - **114,578**
     - **−0,37 %**
   * - **Face chaude vers le haut**
     - 5,944
     - **5,944**
     - **−0,01 %**
     - 128,0
     - **128,384**
     - **+0,30 %**
   * - **Face chaude vers le bas**
     - 2,971
     - **2,972**
     - **+0,03 %**
     - 64,2
     - **64,192**
     - **−0,01 %**

**Résultat.** Ra, Nu et h à mieux que 0,05 % ; Q à mieux que 0,4 %. L'écart sur Q
vient des arrondis du livre (115,0 W publié pour 114,6 W calculé).

**À retenir.**

- Le dessous évacue moitié moins que le dessus (64 W contre 128 W) : ne pas
  prendre un seul coefficient pour toutes les faces d'un équipement.
- Le rayonnement compte autant que la convection : sur une plaque noire (ε = 1),
  il vaut 182 W (discussion p. 547), plus que la convection de la face verticale
  (115 W). Les comparaisons ci-dessus sont faites sans rayonnement (``e = 0``) ;
  pour un bilan réel, ajouter ``Radiation``.
