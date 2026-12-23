.. _colonne_garnissage:

Colonne à garnissage : diamètre, hauteur, perte de charge
=========================================================

.. figure:: ../images/scene_colonne_a_garnissage_stichlmair_1989_trambouze_1999.svg
   :alt: Scène PyqtSimulator : colonnes à garnissage de Stichlmair et de Trambouze
   :align: center
   :width: 385px

   La scène livrée : une colonne existante, un diamètre et une hauteur calculés.

À quoi ça sert
--------------

Dans une colonne à garnissage, le gaz monte et le liquide descend à travers un lit d'anneaux, de selles ou de tôles
structurées. Elle sert à laver un gaz, à dégazer une eau ou à distiller. Choisissez la classe selon votre question :

.. list-table::
   :header-rows: 1
   :widths: 46 26 28

   * - Question
     - Classe
     - Résultat principal
   * - Quel diamètre pour mes débits ?
     - ``PackedColumnDesign``
     - ``D``, ``limited_by``
   * - Quelle hauteur de garnissage ?
     - ``PackedBedHeight``
     - ``H``, ``NTU``, ``HTU_used``
   * - Ma colonne existante est-elle proche de l'engorgement ? Combien perd le gaz ?
     - ``PackedColumn``
     - ``flood_fraction``, ``dP``

**Engorgement** : au-delà d'une certaine vitesse, le gaz empêche le liquide de descendre. La colonne ne fonctionne plus.

Exemple : le diamètre d'un laveur d'air
---------------------------------------

1,2 kg/s d'air à laver, 3 kg/s d'eau à 20 °C, anneaux Pall métalliques de 25 mm. On vise 70 % de l'engorgement :

.. code-block:: python

   from Separation import PackedBedHeight, PackedColumn, PackedColumnDesign

   def lavage(modele, **reglages):
       """Air à laver et eau, à 20 °C et pression ambiante."""
       modele.packing = "Pall metal 25 mm"
       modele.m_gas, modele.rho_gas, modele.mu_gas = 1.2, 1.20, 1.82e-5           # kg/s, kg/m3, Pa.s
       modele.m_liquid, modele.rho_liquid, modele.mu_liquid = 3.0, 998.0, 1.0e-3
       for nom, valeur in reglages.items():
           setattr(modele, nom, valeur)
       modele.calculate()
       return modele

   d = lavage(PackedColumnDesign.Object(), flood_fraction=0.70)
   print(d.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                          PackedColumnDesign
   Méthode                        stichlmair
   Diamètre (m)                     0.890524
   Section (m2)                     0.622846
   Vitesse du gaz (m/s)             1.605533
   Part de l'engorgement                 0.7
   Perte de charge (Pa/m)         683.645291
   Condition                     engorgement

* **Diamètre** : 0,89 m. Prenez la dimension commerciale supérieure, ici 1,0 m.
* **Perte de charge** : 684 Pa par mètre de garnissage. Le ventilateur doit la fournir en plus du réseau.

La hauteur
----------

L'air contient 1 % de polluant (fraction molaire) et doit en garder 0,05 %. L'eau entre propre. La pente d'équilibre
``m_eq`` et les hauteurs d'unité de transfert viennent du fournisseur de garnissage ou d'un essai :

.. code-block:: python

   h = PackedBedHeight.Object()
   h.method = "absorption"
   h.G_mol, h.L_mol = 1200 / 28.97, 3000 / 18.015        # débits molaires (mol/s)
   h.m_eq = 2.0                                          # équilibre y = m x
   h.y_in, h.y_out, h.x_in = 0.010, 0.0005, 0.0          # fractions molaires
   h.HTU_gas, h.HTU_liquid = 0.45, 0.30                  # films gazeux et liquide (m)
   h.safety_factor = 1.2
   h.calculate()
   print(h.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                        PackedBedHeight
   Méthode                   absorption
   Hauteur (m)                 3.371267
   HETP (m)                        None
   NUT                         4.688222
   HUT (m)                     0.599244
   Facteur d'absorption         2.01013

La hauteur, 3,4 m, vaut NUT × HUT × coefficient de sécurité. Le **facteur d'absorption** vaut 2 : le débit d'eau est le
double du minimum théorique d'une colonne infinie. S'il passe sous 1, la séparation devient vite impossible.

La colonne construite à d'autres débits
---------------------------------------

Colonne de 1,0 m de diamètre et de la hauteur calculée, débit d'air variable :

.. code-block:: python

   print("air         engorgement   perte de charge    rétention d'eau")
   for air in (0.6, 0.9, 1.2, 1.5, 1.8):
       c = lavage(PackedColumn.Object(), D=1.0, H=h.H, m_gas=air)
       print(f"{air:.1f} kg/s {100*c.flood_fraction:10.0f} % {c.dP:13.0f} Pa {100*c.holdup:14.1f} %")

Sortie réelle :

.. code-block:: text

   air         engorgement   perte de charge    rétention d'eau
   0.6 kg/s         26 %           322 Pa            4.2 %
   0.9 kg/s         39 %           721 Pa            4.2 %
   1.2 kg/s         52 %          1291 Pa            4.3 %
   1.5 kg/s         65 %          2058 Pa            4.5 %
   1.8 kg/s         77 %          3100 Pa            4.9 %

La perte de charge croît un peu plus vite que le carré du débit d'air : l'eau retenue occupe de plus en plus de place.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 28 18 54

   * - Attribut
     - Défaut
     - Rôle
   * - ``packing``
     - ``'Pall metal 25 mm'``
     - Garnissage, parmi 40. ``'personnalise'`` demande ``a_packing``, ``voidage``, ``C1``, ``C2`` et ``C3``.
   * - ``m_gas``, ``m_liquid``
     - à saisir
     - Débits (kg/s), si ``Gas_Inlet`` et ``Liquid_Inlet`` ne sont pas raccordés
   * - ``rho_gas``, ``mu_gas``, ``rho_liquid``
     - à saisir
     - Propriétés, calculées par CoolProp si l'entrée est raccordée
   * - ``mu_liquid``
     - ``None``
     - Viscosité du liquide (Pa·s) ; refus au-delà de 5 mPa·s
   * - ``D``, ``H``
     - à saisir
     - ``PackedColumn`` : diamètre et hauteur de garnissage (m)
   * - ``flood_fraction``
     - à saisir
     - ``PackedColumnDesign`` : part de l'engorgement visée. Trambouze (1999, p. 67) donne 0,75 à 0,80 comme usage.
   * - ``dP_max``
     - ``None``
     - ``PackedColumnDesign`` : perte de charge maximale (Pa/m) ; le diamètre est agrandi si besoin
   * - ``method`` (diamètre)
     - ``'stichlmair'``
     - ``'intalox'`` : garnissage métallique Intalox. Il demande ``intalox_size``, ``sigma`` et ``system_factor``.
   * - ``method`` (hauteur)
     - ``'HETP'``
     - ``'HETP'`` à partir de ``N_stages``, ``'absorption'`` ou ``'stripping'``
   * - ``HTU``, ou ``K_a`` et ``D``, ou ``HTU_gas`` et ``HTU_liquid``
     - ``None``
     - ``PackedBedHeight`` : une seule des trois façons de donner la hauteur d'unité de transfert
   * - ``safety_factor``
     - ``1.0``
     - ``PackedBedHeight`` : coefficient appliqué à la hauteur

Variante : autre garnissage, perte de charge limitée
----------------------------------------------------

.. code-block:: python

   # variante : quatre garnissages, puis une perte de charge maximale
   for garnissage in ("Pall metal 25 mm", "Mellapak 250Y metal", "Selle Intalox ceramique 25 mm",
                      "Raschig ceramique 30 mm"):
       d = lavage(PackedColumnDesign.Object(), flood_fraction=0.70, packing=garnissage)
       print(f"{garnissage:30s} diamètre {d.D:.2f} m   perte {d.dP_m:4.0f} Pa/m")

   d = lavage(PackedColumnDesign.Object(), flood_fraction=0.70, dP_max=250.0)
   print(f"250 Pa/m au plus : diamètre {d.D:.2f} m, {100*d.flood_actual:.0f} % de l'engorgement, "
         f"fixé par : {d.limited_by}")

Sortie réelle :

.. code-block:: text

   Pall metal 25 mm               diamètre 0.89 m   perte  684 Pa/m
   Mellapak 250Y metal            diamètre 0.69 m   perte  624 Pa/m
   Selle Intalox ceramique 25 mm  diamètre 0.91 m   perte  652 Pa/m
   Raschig ceramique 30 mm        diamètre 0.89 m   perte  698 Pa/m
   250 Pa/m au plus : diamètre 1.10 m, 41 % de l'engorgement, fixé par : perte de charge

* Le garnissage structuré (Mellapak) passe le même débit dans une colonne plus étroite de 0,2 m.
* Limiter la perte à 250 Pa/m demande 1,10 m au lieu de 0,89 m. Comparez le prix de la colonne à l'électricité du
  ventilateur.

Cas refusés
-----------

.. code-block:: python

   def trop_peu_d_eau():
       h.L_mol = 60.0
       h.calculate()

   essais = [
       ("trop d'air", lambda: lavage(PackedColumn.Object(), D=1.0, H=3.0, m_gas=4.0)),
       ("liquide visqueux", lambda: lavage(PackedColumn.Object(), D=1.0, H=3.0, mu_liquid=0.02)),
       ("trop peu d'eau", trop_peu_d_eau),
       ("engorgement visé oublié", lambda: lavage(PackedColumnDesign.Object())),
   ]
   for nom, essai in essais:
       try:
           essai()
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   trop d'air : colonne engorgée : gaz à 4.24 m/s, engorgement à 2.47 m/s
   liquide visqueux : viscosité du liquide 0.02 Pa.s : corrélation de rétention vérifiée jusqu'à 5 mPa.s
   trop peu d'eau : séparation impossible, même avec une hauteur infinie : débit du fluide de lavage ou de strippage insuffisant
   engorgement visé oublié : flood_fraction : valeur > 0 exigée (reçu None)

Pièges
------

* **Prenez les débits de la section la plus chargée**, souvent le bas de la colonne pour un laveur.
* **Le diamètre et la hauteur ne se parlent pas.** ``PackedBedHeight`` ne vérifie pas l'engorgement : passez toujours les
  trois classes.
* **Aucun transfert dans** ``PackedColumn``. Les fluides sortent avec leur composition et leur enthalpie d'entrée ; seul le
  gaz perd de la pression.
* **Solutions diluées seulement** pour ``'absorption'`` et ``'stripping'`` : débits molaires et pente d'équilibre constants.
* **La tension superficielle n'est pas prise en compte** par la méthode ``'stichlmair'``, établie sur air et eau.

Dans PyqtSimulator
------------------

Trois nœuds : **« Colonne à garnissage (existante) »** (op 813), **« Colonne à garnissage (diamètre) »** (op 814) et
**« Hauteur de garnissage (HETP, NUT) »** (op 815).

Scène livrée : :doc:`../interface/scenes/colonne_a_garnissage_stichlmair_1989_trambouze_1999`.

.. admonition:: Validation : Stichlmair 1989, Trambouze 1999, Seader 2011, Cussler 2009
   :class: validation

   Valeurs reprises du test ``test/Reference/test_vb146_packed_column.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 56 18 14 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Perte de charge arrosée, selles de Berl 25 mm (Stichlmair 1989, p. 27-28)
        - 539,81 Pa/m
        - 539,88 Pa/m
        - +0,01 %
      * - Vitesse d'engorgement, même cas
        - 0,64 m/s
        - 0,639 m/s
        - −0,2 %
      * - Diamètre, Intalox 25 mm (Trambouze 1999, p. 79)
        - 2,42 m
        - 2,423 m
        - +0,1 %
      * - Hauteur, 11 étages (Trambouze 1999, p. 80)
        - 6,36 m
        - 6,24 m
        - −1,9 %
      * - Hauteur d'absorption (Seader 2011, exemple 6.9, p. 235)
        - 15 ft
        - 14,98 ft
        - −0,1 %
      * - Absorption de CO₂ (Cussler 2009, exemple 10.3-1, p. 318)
        - 3,2 m
        - 3,19 m
        - −0,3 %

   L'écart de 1,9 % vient de la source, qui arrondit la HETP avant de multiplier.

   **Écart non validé** : l'exemple 10.2-1 de Cussler (p. 313) trouve 1,95 m par l'abaque généralisé avec des anneaux de
   Raschig de 1,5 pouce ; la classe donne 1,50 m avec l'anneau de 35 mm. Les deux méthodes ne concordent pas sur ce
   garnissage ancien : demandez les données du fournisseur.

Voir aussi
----------

* :doc:`separation` : nombre d'étages d'un absorbeur (``KremserCascade``) ;
* :doc:`distillation` : colonnes de distillation continues ;
* :doc:`separateurs_cyclones_filtres` : retenir les gouttes entraînées par le gaz.
