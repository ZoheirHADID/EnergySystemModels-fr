.. _reseau_transitoire:

Réseau thermique transitoire — ``ReseauTransitoire``
====================================================

À quoi ça sert
--------------

``ReseauTransitoire`` calcule l'évolution des températures d'objets qui **stockent** de la chaleur. Utilisez-le pour
savoir :

* combien de temps une chambre froide tient pendant une panne ;
* en combien de temps une pièce chauffe dans un four ;
* à quelle vitesse un capteur réagit.

Vous décrivez des masses (J/K), reliées par des conductances (W/K). En régime établi, sans stockage, employez
:doc:`reseau_thermique`. Pour un bâtiment, employez :doc:`../003-batiment/buildingrc`, qui s'appuie sur le même calcul.

Exemple : une chambre froide en panne
-------------------------------------

La chambre est à 3 °C et il fait 30 °C dehors. Les produits ne doivent pas dépasser 8 °C.

.. code-block:: python

   from HeatTransfer.TransientNetwork import ReseauTransitoire

   def chambre(UA=30.0, produits_kg=2000.0):
       """Chambre froide : l'air relie les parois, les produits et la dalle."""
       r = ReseauTransitoire(nb_entrees=2)              # entrée 0 : T extérieure (°C), entrée 1 : puissance (W)
       air = r.noeud()                                  # sans masse : suit aussitôt le reste
       produits = r.noeud(produits_kg * 3600)           # masse x chaleur massique = J/K
       dalle = r.noeud(20 * 0.10 * 2300 * 880)          # 20 m² de béton, 10 cm
       r.borne(air, 0, UA)                              # parois et infiltrations (W/K)
       r.lien(air, produits, 480.0)                     # 8 W/m².K x 60 m² de surface de produits
       r.lien(air, dalle, 120.0)                        # 6 W/m².K x 20 m²
       r.flux(air, 1)                                   # puissance apportée à l'air
       return r

   def panne(reseau, T_ext=30.0, puissance=0.0, limite=8.0, duree_h=72):
       """Pas d'une heure ; rend l'heure où les produits dépassent la limite."""
       etat = [3.0, 3.0]                                # produits, dalle : nœuds avec masse seulement
       for heure in range(1, duree_h + 1):
           etat = reseau.avancer(etat, 3600, [T_ext, puissance])
           if etat[0] > limite:
               return heure, etat
       return None, etat

   etat = [3.0, 3.0]
   for heure in range(1, 25):
       etat = chambre().avancer(etat, 3600, [30.0, 0.0])
       if heure % 6 == 0:
           print(f"{heure:2d} h : produits {etat[0]:.1f} °C, dalle {etat[1]:.1f} °C")
   print("8 °C dépassés à l'heure", panne(chambre())[0])
   air, produits, dalle = chambre().temperatures(etat, [30.0, 0.0])     # tous les nœuds, même sans masse
   print(f"air à 24 h : {air:.1f} °C")

Sortie réelle :

.. code-block:: text

    6 h : produits 4.7 °C, dalle 4.0 °C
   12 h : produits 6.2 °C, dalle 5.2 °C
   18 h : produits 7.5 °C, dalle 6.4 °C
   24 h : produits 8.7 °C, dalle 7.6 °C
   8 °C dépassés à l'heure 21
   air à 24 h : 9.5 °C

``avancer`` rend les températures des nœuds **qui ont une masse**, dans l'ordre de leur création : ici les produits, puis
la dalle. L'air n'y figure pas : ``temperatures(etat, entrees)`` le déduit et rend **tous** les nœuds, dans l'ordre de leur
création.

.. figure:: ../images/001_chambre_froide_panne_temperatures.svg
   :alt: Températures des produits et de la dalle pendant 72 h de panne, et des produits pour cinq variantes
   :align: center
   :width: 652px

   À gauche, l'exemple prolongé à 72 h avec ``ReseauTransitoire`` : les produits passent 8 °C à la 21ᵉ heure
   (8,1 °C) et atteignent 16,3 °C à 72 h, la dalle 15,5 °C ; les points à 6, 12, 18 et 24 h redonnent la sortie
   ci-dessus. Les marqueurs refont le calcul avec ``ReseauRC`` et des capacités passées par
   ``CapaciteThermique(...).capacite_J_K`` : écart nul. À droite, les produits pour les variantes de la section
   suivante : 8 °C franchis à 12 h (moitié moins de produits), 16 h (éclairage), 42 h (isolation doublée) ; le groupe
   de secours de 700 W tient les produits à 4,8 °C à 72 h.

**Dans l'interface** : aucun nœud n'emploie directement cette classe.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Élément
     - Ce qu'il décrit
   * - ``ReseauTransitoire(nb_entrees)``
     - Nombre de grandeurs imposées : températures extérieures et puissances.
   * - ``noeud(capacite)``
     - Un objet, avec sa capacité en J/K (masse × chaleur massique) : un nombre ou une ``CapaciteThermique``. Sans valeur, le
       nœud n'a pas de masse.
   * - ``lien(i, j, g)``
     - Conductance entre deux nœuds, en W/K (coefficient d'échange × surface).
   * - ``borne(i, entree, g)``
     - Conductance entre un nœud et une température imposée, en W/K.
   * - ``flux(i, entree, coefficient)``
     - Puissance apportée à un nœud, en W. Négative, elle refroidit. Le coefficient sert à partager une puissance.
   * - ``avancer(etat, duree, entrees)``
     - Calcule l'état après ``duree`` secondes, avec des entrées constantes. Appelez-la en boucle si elles varient.
   * - ``temperatures(etat, entrees)``
     - Températures de tous les nœuds, y compris ceux qui n'ont pas de masse.
   * - ``fraction_tau``
     - Finesse du découpage interne, 0,1 par défaut, entre 0 (exclu) et 1. Plus petit : plus précis et plus lent.

Variante : tenir plus longtemps
-------------------------------

.. code-block:: python

   # variante : que faut-il pour tenir plus longtemps ?
   for nom, reseau, options in (
           ("cas de base", chambre(), {}),
           ("moitié moins de produits", chambre(produits_kg=1000), {}),
           ("parois deux fois plus isolantes", chambre(UA=15), {}),
           ("35 °C dehors", chambre(), dict(T_ext=35.0)),
           ("éclairage resté allumé, 200 W", chambre(), dict(puissance=200.0)),
           ("groupe de secours, 700 W de froid", chambre(), dict(puissance=-700.0))):
       heure, etat = panne(reseau, **options)
       print(f"{nom:34s}", f"8 °C dépassés à l'heure {heure}" if heure else f"tient 72 h, produits à {etat[0]:.1f} °C")

Sortie réelle :

.. code-block:: text

   cas de base                        8 °C dépassés à l'heure 21
   moitié moins de produits           8 °C dépassés à l'heure 12
   parois deux fois plus isolantes    8 °C dépassés à l'heure 42
   35 °C dehors                       8 °C dépassés à l'heure 17
   éclairage resté allumé, 200 W      8 °C dépassés à l'heure 16
   groupe de secours, 700 W de froid  tient 72 h, produits à 4.8 °C

* **Masse des produits** : une chambre à moitié vide tient 12 h au lieu de 21.
* **Isolation** : deux fois moins de pertes par les parois double la durée.
* **Secours** : 700 W suffisent. La chambre se stabilise à 30 − 700 / 30 = 6,7 °C.

Cas limites refusés
-------------------

.. code-block:: python

   def essai(nom, calcul):
       try:
           print(nom, ":", calcul())
       except ValueError as exc:
           print(f"{nom} : {exc}")

   def isole():
       r = ReseauTransitoire(1)
       a = r.noeud(1e6)
       r.noeud(1e6)                                     # relié à rien
       r.borne(a, 0, 50.0)
       return r

   def isole_sans_masse():
       r = chambre()
       r.noeud()                                        # sans masse et relié à rien
       return r

   essai("capacité négative", lambda: ReseauTransitoire(1).noeud(-1000))
   essai("durée nulle", lambda: chambre().avancer([3, 3], 0, [30, 0]))
   essai("nœud isolé", lambda: isole().avancer([20, 20], 3600, [0]))

   essai("nœud sans masse isolé", lambda: isole_sans_masse().avancer([3, 3], 3600, [30, 0]))
   essai("conductance négative", lambda: chambre().lien(0, 1, -10.0))

   # 30 jours de panne : le découpage doit rester entre 0 et 1
   for fraction in (0.1, 1.0, 3.0, -0.1):
       essai(f"fraction_tau {fraction}",
             lambda: f"produits {chambre().avancer([3, 3], 30 * 86400, [30, 0], fraction)[0]:.2f} °C")

Sortie réelle :

.. code-block:: text

   capacité négative : capacité négative : -1000.0 J/K
   durée nulle : pas de temps nul ou négatif
   nœud isolé : nœud capacitif sans fuite : constante de temps infinie (diagonale de S nulle ou négative)
   nœud sans masse isolé : nœud(s) sans masse isolé(s) : 3 ; les relier à une capacité ou à une borne
   conductance négative : conductance >= 0 requise, reçu -10.0 W/K
   fraction_tau 0.1 : produits 29.96 °C
   fraction_tau 1.0 : produits 29.97 °C
   fraction_tau 3.0 : fraction_tau doit être dans ]0 ; 1], reçu 3.0
   fraction_tau -0.1 : fraction_tau doit être dans ]0 ; 1], reçu -0.1

Après 30 jours, les produits sont à la température extérieure. Au-dessus de 1, le calcul divergerait ; à 0 ou au-dessous, il
n'avancerait pas : ``avancer`` refuse ces valeurs.

Pièges
------

* **Le changement d'état n'est pas compté.** Des produits congelés qui fondent absorbent beaucoup plus de chaleur : ce
  modèle ne convient pas autour de 0 °C.
* **Un nœud a une seule température.** Découpez un objet épais ou isolant en tranches, comme la plaque du contrôle. Règle
  usuelle : un seul nœud suffit si h × L / k < 0,1, avec L le volume divisé par la surface d'échange.
* **constantes_de_temps_s() ne donne pas la durée de réchauffement.** Elle sert à régler le découpage. Ici, elle affiche
  17,5 et 11,6 h, alors que l'ensemble se réchauffe avec une constante de temps de 110 h.
* **Les nœuds sont numérotés à partir de 0**, dans l'ordre de leur création : le message « nœud(s) sans masse isolé(s) » donne
  ce numéro.
* **noeud() accepte une CapaciteThermique** aussi bien qu'un nombre en J/K :

  .. code-block:: python

     from HeatTransfer.TransientNetwork import CapaciteThermique, ReseauTransitoire

     r = ReseauTransitoire(1)
     print("indices :", r.noeud(CapaciteThermique(500.0)), r.noeud(500.0))
     print("capacités (J/K) :", r.capacites)

  Sortie réelle :

  .. code-block:: text

   indices : 0 1
   capacités (J/K) : [500.0, 500.0]
* **``Building.enveloppe.ReseauRC`` est l'ancien nom de cette classe.** Elle en hérite sans rien
  ajouter ; un script qui l'emploie donne les mêmes résultats.

  .. code-block:: python

     from Building.enveloppe import ReseauRC
     from HeatTransfer.TransientNetwork import ReseauTransitoire

     print(issubclass(ReseauRC, ReseauTransitoire), ReseauRC.__mro__[1].__name__)
     print("indice :", ReseauRC(0).noeud(500.0))

  Sortie réelle :

  .. code-block:: text

   True ReseauTransitoire
   indice : 0

Contrôle : Çengel et solution exacte
------------------------------------

.. code-block:: python

   import math
   import numpy as np
   from scipy.linalg import expm

   # 1. Çengel, exemple 4-1 : thermocouple, sphère de 1 mm
   d, rho, cp, h = 0.001, 8500, 320, 210
   r = ReseauTransitoire(1)
   r.borne(r.noeud(rho * cp * math.pi * d ** 3 / 6), 0, h * math.pi * d ** 2)
   tau = r.constantes_de_temps_s()[0]
   print(f"exposant b (1/s)    publié 0.462   modèle {1 / tau:.3f}")
   print(f"99 % atteints (s)   publié 10      modèle {math.log(100) * tau:.1f}")

   # 2. Çengel, exemple 4-4 : plaque de laiton de 4 cm, 7 min dans un four à 500 °C
   def plaque(n, fraction):
       e, k, c = 0.04 / n, 110.0, 8530 * 380.0          # n tranches, par m²
       r = ReseauTransitoire(1)
       t = [r.noeud(c * e) for _ in range(n)]
       for a, b in zip(t, t[1:]):
           r.lien(a, b, k / e)
       g = 1 / (1 / 120 + e / 2 / k)                    # convection, puis demi-tranche
       r.borne(t[0], 0, g)
       r.borne(t[-1], 0, g)
       x = r.avancer([20.0] * n, 420, [500.0], fraction)
       return 500 - g * (500 - x[0]) / 120              # température de surface

   r = ReseauTransitoire(1)
   r.borne(r.noeud(8530 * 380 * 0.04), 0, 2 * 120)      # plaque en un seul nœud, deux faces
   print(f"plaque, 1 nœud      publié 279     modèle {r.avancer([20.0], 420, [500.0], 0.001)[0]:.1f}")
   print(f"plaque, 8 tranches  publié 282     modèle {plaque(8, 0.1):.1f}")

   # 3. chambre froide : solution exacte du même réseau (exponentielle de matrice)
   r = chambre()
   S, F, masses = r.matrices()
   C = np.array([r.capacites[i] for i in masses])
   for heures in (6, 24):
       exact = 30 + expm(-S / C[:, None] * heures * 3600) @ np.array([-27.0, -27.0])
       print(f"produits à {heures:2d} h      exact {exact[0]:.2f}     modèle {r.avancer([3, 3], heures * 3600, [30, 0])[0]:.2f}"
             f"   fraction_tau 0.01 : {r.avancer([3, 3], heures * 3600, [30, 0], 0.01)[0]:.2f}")
   print("constantes par nœud (h) :", np.round(r.constantes_de_temps_s() / 3600, 1),
         " réseau entier (h) :", round(1 / min(np.linalg.eigvals(S / C[:, None]).real) / 3600))

Sortie réelle :

.. code-block:: text

   exposant b (1/s)    publié 0.462   modèle 0.463
   99 % atteints (s)   publié 10      modèle 9.9
   plaque, 1 nœud      publié 279     modèle 279.5
   plaque, 8 tranches  publié 282     modèle 279.8
   produits à  6 h      exact 4.68     modèle 4.70   fraction_tau 0.01 : 4.69
   produits à 24 h      exact 8.67     modèle 8.70   fraction_tau 0.01 : 8.67
   constantes par nœud (h) : [17.5 11.6]  réseau entier (h) : 110

.. admonition:: Validation : Çengel et Ghajar, et solution exacte
   :class: validation

   **Source** : Y. A. Çengel, A. J. Ghajar, *Heat and Mass Transfer*, 5ᵉ éd., McGraw-Hill, 2015, exemples 4-1
   p. 242-243 et 4-4 p. 257-259.
   **Montage** : un nœud pour le thermocouple ; un nœud, puis huit tranches, pour la plaque. La chambre froide est comparée
   à la solution exacte du même réseau, calculée par exponentielle de matrice.

   .. list-table::
      :header-rows: 1
      :widths: 28 16 16 16 24

      * - Cas
        - Attendu
        - Modèle
        - Écart
        - Référence
      * - exposant b (1/s)
        - 0.462
        - 0.463
        - +0,2 %
        - ex. 4-1 p. 243
      * - 99 % atteints (s)
        - 10
        - 9.9
        - −0,1 s
        - ex. 4-1 p. 243
      * - plaque, 1 nœud
        - 279
        - 279.5
        - +0,5 K
        - ex. 4-4 p. 259
      * - plaque, 8 tranches
        - 282
        - 279.8
        - −2,2 K
        - ex. 4-4 p. 258
      * - produits à 24 h
        - 8.67
        - 8.70
        - +0,03 K
        - solution exacte

   **Ce que disent les chiffres.** Les deux calculs à un nœud de l'ouvrage sont retrouvés à l'arrondi près. Les 282 °C sont
   lus sur un abaque, que l'ouvrage donne à quelques pour cent près. Le découpage par défaut ajoute 0,03 K sur la chambre
   froide.

   **Conclusion.** Le calcul est juste pour un réseau donné. Les valeurs de la chambre froide (échanges, surfaces, pertes)
   sont des hypothèses, non comparées à une mesure.

Voir aussi
----------

- :doc:`reseau_thermique` — régime établi ;
- :doc:`../003-batiment/buildingrc` — bâtiment complet ;
- :doc:`../013-simulation-temporelle/simulation_temporelle` — enchaîner des composants dans le temps.
