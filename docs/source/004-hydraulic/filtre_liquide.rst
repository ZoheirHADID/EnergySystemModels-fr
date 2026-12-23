.. _filtre_liquide:

Filtre et crépine sur liquide
=============================

.. figure:: ../images/scene_filtre_sur_liquide_propre_et_colmate_han_2008.svg
   :alt: Scène PyqtSimulator : une crépine propre, la même crépine bouchée à 80 %, et son dimensionnement
   :align: center
   :width: 344px

   La scène livrée : la crépine propre, la même crépine encrassée, puis le dimensionnement.

À quoi ça sert
--------------

Un filtre en Y, à panier ou à cartouche, ou une crépine d'aspiration, ajoute une perte de charge qui augmente quand il
s'encrasse. Choisissez la classe selon votre question :

.. list-table::
   :header-rows: 1
   :widths: 46 26 28

   * - Question
     - Classe
     - Résultat principal
   * - Quel Kv et quelle surface de toile faut-il ?
     - ``LiquidStrainerDesign``
     - ``Kv_required``, ``A_required``
   * - Combien perd mon filtre, propre et encrassé ? Quand le nettoyer ?
     - ``LiquidStrainer``
     - ``dP``, ``clogging_limit``, ``F_max``

Les deux traitent un liquide : eau, eau glycolée, ou tout fluide de CoolProp à l'état liquide.

Exemple : choisir le filtre d'un départ d'eau
---------------------------------------------

14 L/s d'eau dans une conduite DN 100. Le filtre propre ne doit pas perdre plus de 10 kPa. On le nettoie à 20 kPa,
quand 80 % des ouvertures sont bouchées :

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Hydraulic import LiquidStrainer, LiquidStrainerDesign

   def raccorder(f, L_s=14.0, T_C=27.0, P=3e5, fluide="Water"):
       """Débit d'eau (L/s) à l'entrée du filtre."""
       f.Inlet.fluid, f.Inlet.P = fluide, P
       f.Inlet.h = PropsSI("H", "P", P, "T", T_C + 273.15, fluide)
       f.Inlet.F = L_s / 1000 * PropsSI("D", "P", P, "T", T_C + 273.15, fluide)
       return f

   d = raccorder(LiquidStrainerDesign.Object())
   d.dP_clean_max = 10e3        # perte admise, filtre propre (Pa)
   d.dP_max = 20e3              # perte avant nettoyage (Pa)
   d.f_open = 0.5               # fraction ouverte de la toile
   d.clogging = 0.8             # part des ouvertures bouchées quand on nettoie
   d.D = 0.100                  # conduite DN 100
   d.calculate()
   print(d.df.drop("Timestamp"))

Sortie réelle :

.. code-block:: text

                                 LiquidStrainerDesign
   Débit (kg/s)                             13.952469
   Kv nécessaire (m3/h)                    159.179449
   Surface de toile (m2)                     0.028043
   Surface ouverte (m2)                      0.014022
   Surface ouverte / conduite                1.785281
   Vitesse devant la toile (m/s)             0.499231
   Perte propre admise (kPa)                     10.0
   Perte avant nettoyage (kPa)                   20.0

* **Kv nécessaire** : 159 m³/h, filtre propre. Prenez un filtre de Kv supérieur au catalogue.
* **Surface de toile** : 0,028 m² au moins. C'est la surface **totale** de la toile, pas sa surface ouverte.
* **Surface ouverte / conduite** : 1,8 fois la section du tube.

Suivre l'encrassement d'un filtre existant
------------------------------------------

Le filtre retenu a un Kv de 160 m³/h et 0,07 m² de toile :

.. code-block:: python

   def exploiter(**reglages):
       f = raccorder(LiquidStrainer.Object())
       f.Kv, f.D = 160.0, 0.100                       # catalogue du constructeur
       f.A_screen, f.f_open = 0.07, 0.5
       f.dP_max = 20e3
       for nom, valeur in reglages.items():
           setattr(f, nom, valeur)
       f.calculate()
       return f

   print("bouché   perte   part de l'encrassement   débit à 20 kPa   nettoyer")
   for bouche in (0.0, 0.4, 0.6, 0.8, 0.9):
       f = exploiter(clogging=bouche)
       print(f"{100*bouche:4.0f} %  {f.dP/1e3:5.1f} kPa  {f.dP_clogging/1e3:12.2f} kPa  "
             f"{f.F_max/f.rho*1000:14.1f} L/s      {'oui' if f.to_clean else 'non'}")
   print(f"colmatage à 20 kPa : {100*f.clogging_limit:.1f} % des ouvertures")

Sortie réelle :

.. code-block:: text

   bouché   perte   part de l'encrassement   débit à 20 kPa   nettoyer
      0 %    9.9 kPa          0.00 kPa            19.9 L/s      non
     40 %   10.0 kPa          0.09 kPa            19.8 L/s      non
     60 %   10.2 kPa          0.31 kPa            19.6 L/s      non
     80 %   11.5 kPa          1.60 kPa            18.5 L/s      non
     90 %   17.1 kPa          7.19 kPa            15.1 L/s      non
   colmatage à 20 kPa : 91.5 % des ouvertures

**La perte de charge prévient tard.** À 80 % d'ouvertures bouchées, elle n'a monté que de 1,6 kPa. Entre 80 et 90 %, elle
monte de 5,6 kPa. Réglez l'alarme du manomètre différentiel sur la perte admise, et relevez la perte du filtre propre à la
mise en service : c'est la hausse qui compte.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 18 58

   * - Attribut
     - Défaut
     - Rôle
   * - ``Inlet``
     - à saisir
     - Fluide, pression (Pa), enthalpie (J/kg) et débit (kg/s)
   * - ``clean_loss``
     - ``'Kv'``
     - ``LiquidStrainer`` : perte du filtre propre par ``Kv``, par ``K`` et ``D``, ou par la ``'toile'`` seule
   * - ``Kv``
     - à saisir
     - Coefficient du constructeur, m³/h sous 1 bar
   * - ``K``, ``D``
     - ``None``
     - Coefficient de perte rapporté à la vitesse dans la conduite de diamètre ``D`` (m)
   * - ``A_screen``
     - ``None``
     - Surface totale de toile (m²), exigée dès que ``clogging`` dépasse 0
   * - ``f_open``
     - ``None``
     - Fraction ouverte de la toile propre, entre 0 et 1. ``perforated_free_area(n, d, A)`` la calcule pour une tôle percée.
   * - ``clogging``
     - ``0`` ; ``0.5``
     - Part des ouvertures bouchées. Filtre existant : 0 ; dimensionnement : 0,5, au moment du nettoyage.
   * - ``screen``
     - ``'grillage'``
     - ``'grillage'`` ou ``'tole_perforee'`` ; la tôle demande ``plate_l_over_d``, son épaisseur divisée par le diamètre des trous
   * - ``dP_max``
     - ``None``
     - Perte admise avant nettoyage (Pa). Elle donne ``F_max``, ``clogging_limit`` et ``to_clean``.
   * - ``dP_clean_max``
     - à saisir
     - Dimensionnement : perte admise du filtre propre (Pa)
   * - ``d_wire``
     - ``None``
     - Diamètre du fil (m) : corrige la perte à bas Reynolds. Vide : pas de correction.
   * - ``k0``
     - ``1.3``
     - État de surface du fil : 1 pour un fil neuf, 1,3 couramment

Autres résultats : ``dP_clean``, ``dP_clogging``, ``V_pipe``, ``V_screen``, ``zeta_screen``. ``Outlet`` porte la pression de
sortie, à enthalpie constante.

Variante : autre toile, autre liquide
-------------------------------------

.. code-block:: python

   # variante : tôle perforée au lieu d'un grillage, puis eau glycolée
   trous = LiquidStrainer.perforated_free_area(n=360, d=3.2e-3, A=73e-4)
   print(f"360 trous de 3,2 mm sur 73 cm² : {100*trous:.1f} % de surface ouverte")
   for nom, reglages in (
           ("grillage, f = 0,50", {}),
           ("grillage, f = 0,40", dict(f_open=trous)),
           ("tôle de 1 mm, trous de 3,2 mm", dict(screen="tole_perforee", f_open=trous, plate_l_over_d=1/3.2)),
           ("toile de 0,14 m²", dict(A_screen=0.14))):
       f = exploiter(clogging=0.8, **reglages)
       print(f"{nom:30s} zeta {f.zeta_screen:6.1f}   perte {f.dP/1e3:5.1f} kPa")

   g = raccorder(LiquidStrainer.Object(), T_C=5.0, fluide="INCOMP::MEG-30%")
   g.Kv = 160.0
   g.calculate()
   print(f"eau glycolée à 30 %, 5 °C, propre : {g.dP/1e3:.1f} kPa")

Sortie réelle :

.. code-block:: text

   360 trous de 3,2 mm sur 73 cm² : 39.7 % de surface ouverte
   grillage, f = 0,50             zeta   82.2   perte  11.5 kPa
   grillage, f = 0,40             zeta  135.9   perte  12.5 kPa
   tôle de 1 mm, trous de 3,2 mm  zeta  373.9   perte  17.2 kPa
   toile de 0,14 m²               zeta   82.2   perte  10.3 kPa
   eau glycolée à 30 %, 5 °C, propre : 10.4 kPa

* À surface ouverte égale, la tôle percée perd presque trois fois plus que le grillage (``zeta`` 374 contre 136).
* Doubler la surface de toile divise par quatre la part due à l'encrassement : 0,4 kPa au lieu de 1,6.
* L'eau glycolée change peu le résultat : avec un Kv, seule la masse volumique est corrigée, pas la viscosité.

Cas refusés
-----------

.. code-block:: python

   def vapeur():
       f = raccorder(LiquidStrainer.Object())
       f.Inlet.h, f.Kv = PropsSI("H", "P", 3e5, "Q", 1, "Water"), 160.0
       f.calculate()

   essais = [
       ("vapeur", vapeur),
       ("toile non décrite", lambda: exploiter(clogging=0.5, A_screen=None)),
       ("toile entièrement bouchée", lambda: exploiter(clogging=1.0)),
       ("perte trop forte", lambda: exploiter(Kv=20.0)),
       ("tôle sans épaisseur", lambda: exploiter(screen="tole_perforee")),
   ]
   for nom, essai in essais:
       try:
           essai()
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   vapeur : filtre sur liquide : état d'entrée 'gas' non traité
   toile non décrite : A_screen : valeur > 0 exigée (reçu None)
   toile entièrement bouchée : clogging : part des ouvertures bouchées entre 0 et 1 exclu exigée (reçu 1.0)
   perte trop forte : perte de charge 633 kPa supérieure à la pression d'entrée 300 kPa
   tôle sans épaisseur : plate_l_over_d : valeur > 0 exigée (reçu None)

Après un refus, les résultats sont vides : aucune ancienne valeur ne reste.

Pièges
------

* **Le colmatage est une hypothèse.** Le modèle bouche une part des ouvertures, réparties uniformément. Un dépôt localisé ou
  un gâteau de boue se comporte autrement. Recalez ``clogging`` sur une perte mesurée.
* **La durée entre deux nettoyages n'est pas calculée.** Elle dépend de la charge en particules de votre eau.
* **Le Kv du catalogue vaut pour le filtre propre**, avec la toile indiquée. Une toile plus fine a un Kv plus bas.
* **``clean_loss='toile'`` oublie le corps du filtre.** La perte est alors sous-estimée ; gardez ce choix pour une crépine nue.
* **Crépine d'aspiration de pompe** : retirez ``dP`` du NPSH disponible (:doc:`../002-thermodynamic_cycles/pompe`). Karassik
  (2008, p. 13.34) fait nettoyer une crépine provisoire d'aspiration dès 15 à 20 kPa.
* **Avec** ``d_wire``, la corrélation saute à Re = 50. Une perte admise qui tombe dans ce saut est refusée : retirez ``d_wire``.

Dans PyqtSimulator
------------------

Deux nœuds : **« Filtre sur liquide (existant) »** (op 785) et **« Filtre sur liquide (dimensionnement) »** (op 786), pré-remplis
avec la crépine de Han ci-dessous. Raccordez l'entrée à une source d'eau.

Scène livrée : :doc:`../interface/scenes/filtre_sur_liquide_propre_et_colmate_han_2008`.

.. admonition:: Validation : Han 2008, Idel'chik 2008, Spirax Sarco 2005
   :class: validation

   Valeurs reprises du test ``test/Reference/test_vb124_liquid_strainer.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 52 20 16 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Crépine K = 20, conduite de 10 cm, 14 L/s (Han 2008, p. 177)
        - 3,24 m d'eau
        - 3,240 m
        - 0
      * - Même cas à l'envers : Kv (Karassik 2008, éq. 22b p. 11.57)
        - 89,4 m³/h
        - 89,4 m³/h
        - 0
      * - ``zeta`` d'un grillage ouvert à 10 % (Idel'chik 2008, p. 598)
        - 82,0
        - 82,2
        - +0,2 %
      * - 360 trous de 3,2 mm sur 73 cm² (Spirax Sarco 2005, p. 12.4.10)
        - 40 %
        - 39,7 %
        - −0,3 point

   **Non validé** : la surface de toile du dimensionnement et la perte d'un filtre encrassé. Aucun exemple publié n'a été
   trouvé ; seul l'aller-retour entre les deux classes est vérifié.

Voir aussi
----------

* :doc:`grille_plaque` : perte d'une grille ou d'une plaque perforée dans une conduite ;
* :doc:`dimensionnement_vannes` : le Kv ;
* :doc:`../002-thermodynamic_cycles/separateurs_cyclones_filtres` : filtres à gaz et cyclones.
