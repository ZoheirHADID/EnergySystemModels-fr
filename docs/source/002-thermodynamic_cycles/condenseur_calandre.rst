.. _condenseur_calandre:

Condenseur à calandre — ``CondensationCalandreDesign``
======================================================

À quoi ça sert
--------------

Dans un condenseur à eau, le fluide frigorigène condense dans la calandre, **autour** des tubes, et l'eau passe dans les
tubes. ``CondensationCalandreDesign`` estime le coefficient d'échange de cette condensation et la conductance ``UA``.
Utilisez-le en avant-projet, pour savoir si un faisceau de tubes est assez grand.

.. warning::

   Les formules ``shah_2009`` (par défaut) et ``cavallini_2006`` ont été établies pour une condensation **dans** un tube.
   La classe les applique à la calandre avec un diamètre équivalent : c'est un ordre de grandeur, et un avertissement le
   dit. Pour une calandre, prenez ``correlation="faisceau_kern"`` : voir la variante et le contrôle en fin de page.

Si le fluide condense dans les tubes, employez :doc:`echangeur_tubes_segmentes`. Sans condensation, employez
:doc:`echangeur_calandre`, qui décrit aussi les cotes du faisceau.

Exemple : condenseur de R-134a à 45 °C
--------------------------------------

.. code-block:: python

   import math
   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Connect import Fluid_connect
   from ThermodynamicCycles.HEX.CondensationCalandre import CondensationCalandreDesign
   from ThermodynamicCycles.HEX.ShellAndTubeDesignHEX import EchangeurCalandreDesignHEX
   from ThermodynamicCycles.Source import Source

   def eau(T_degC, debit):
       s = Source.Object()
       s.fluid, s.Ti_degC, s.Pi_bar, s.F = "water", T_degC, 3.0, debit
       s.calculate()
       return s.Outlet

   def faisceau(longueur=2.4, T_eau=30.0, debit_eau=3.0):
       """40 tubes lisses de 19 mm, en cuivre, dans une calandre de 219 mm."""
       geo = EchangeurCalandreDesignHEX(nb_tubes=40, d_ext=0.019, epaisseur_tube=0.001, L_tube=longueur,
                                        materiau="cuivre", E_h=1.0)       # 1,0 = tubes lisses
       Fluid_connect(geo.Tube_Inlet, eau(T_eau, debit_eau))
       Fluid_connect(geo.Shell_Inlet, eau(T_eau, 5.0))   # exigé par la classe, sans effet sur la suite
       geo.coefficients()                                # coefficient d'échange côté eau
       return geo

   def condenseur(geo, debit=0.40, T_cond=45.0, correlation="cavallini_2006", encrassement=0.0, colonne=None):
       P = PropsSI("P", "T", T_cond + 273.15, "Q", 0, "R134a")
       geo.fouling_resistance = encrassement             # m².K/W, compté dans U_global
       ecart = 5.0                                       # K entre vapeur et paroi : estimé, puis recalculé
       for _ in range(30):
           c = CondensationCalandreDesign(geo, "R134a", P, debit, x_entree=0.99, x_sortie=0.01,
                                          correlation=correlation, delta_T=ecart,
                                          nb_tubes_colonne=colonne).calculer()
           ecart = c.puissance / geo.A_echange / c.h_condensation
       return c

   def ligne(nom, c):
       # la surface suffit-elle ? UA disponible contre UA nécessaire (None : l'eau ne peut pas évacuer la puissance)
       necessaire = c.UA_requis or math.inf
       print(f"{nom:24s} {c.puissance / 1000:5.1f} kW à évacuer   h {c.h_condensation:4.0f} W/m².K   "
             f"UA {c.UA / 1000:.1f} kW/K pour {necessaire / 1000:.1f}   {'suffit' if c.UA >= necessaire else 'INSUFFISANT'}")

   ligne("2,4 m, 0,40 kg/s", condenseur(faisceau()))

Sortie réelle :

.. code-block:: text

   2,4 m, 0,40 kg/s          61.8 kW à évacuer   h 1407 W/m².K   UA 5.8 kW/K pour 5.0   suffit

**Comparez** ``UA`` **à** ``UA_requis``. ``puissance`` est la chaleur à évacuer pour condenser le débit demandé : elle ne dépend
pas de la surface. ``UA_requis`` est la conductance nécessaire pour l'évacuer vers l'eau des tubes ; ``surface_requise``
donne la surface correspondante. Un ``UA`` insuffisant est signalé dans ``avertissements``.

.. figure:: ../images/002_condenseur_calandre_longueur.svg
   :alt: UA disponible et UA nécessaire, puis coefficient de condensation, selon la longueur des tubes du condenseur de R-134a
   :align: center
   :width: 652px

   Le condenseur de l'exemple, tubes de 1,2 à 3,6 m. À 2,4 m (trait gris), on retrouve la sortie : h = 1 407 W/m².K et
   UA de 5,8 kW/K pour 5,0 nécessaires ; à 1,2 m, 1 237 W/m².K et 2,6 kW/K, comme dans la variante. Le UA nécessaire ne
   dépend pas de la longueur, car la puissance reste 61,8 kW. À 2,1 m, le faisceau donne 4,95 kW/K pour 4,99 : la marge
   de l'exemple tient à environ 0,3 m de tube.

**Dans l'interface** : aucun nœud n'emploie cette classe.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 32 68

   * - Paramètre
     - Ce qu'il change
   * - ``geo``
     - Le faisceau : un ``EchangeurCalandreDesignHEX`` dont le côté eau est calculé.
   * - ``E_h`` (sur le faisceau)
     - Gain d'échange de tubes rainurés, **1,7 par défaut**. Mettez 1,0 pour des tubes lisses.
   * - ``fluide``, ``P_cond``
     - Fluide qui condense, et pression de condensation en Pa.
   * - ``debit_massique``
     - Débit de fluide à condenser (kg/s).
   * - ``x_entree``, ``x_sortie``
     - Part de vapeur à l'entrée et à la sortie, entre 0 et 1 exclus. Par défaut 0,9 et 0,1.
   * - ``correlation``
     - Autour d'un faisceau : ``"faisceau_kern"`` (conseillée), ``"faisceau_nusselt"`` (prudente) ou
       ``"faisceau_eissenberg"``. Dans un tube : ``"shah_2009"`` (défaut) ou ``"cavallini_2006"``.
   * - ``delta_T``
     - Écart entre la vapeur et la paroi (K), exigé par Cavallini et par les formules de faisceau. L'exemple le recalcule.
   * - ``nb_tubes_colonne``
     - Nombre de tubes superposés, lu sur le plan de perçage. Exigé par les formules de faisceau.

Variante : longueur, encrassement, températures
-----------------------------------------------

.. code-block:: python

   # variante : longueur, encrassement, température de condensation, débit, formule
   ligne("1,2 m", condenseur(faisceau(longueur=1.2)))
   ligne("encrassé", condenseur(faisceau(), encrassement=1.8e-4))
   ligne("condensation à 40 °C", condenseur(faisceau(), T_cond=40.0))
   ligne("0,60 kg/s", condenseur(faisceau(), debit=0.60))
   ligne("formule de Shah", condenseur(faisceau(), correlation="shah_2009"))
   ligne("Kern, 3 tubes superposés", condenseur(faisceau(), correlation="faisceau_kern", colonne=3))

Sortie réelle :

.. code-block:: text

   1,2 m                     61.8 kW à évacuer   h 1237 W/m².K   UA 2.6 kW/K pour 5.0   INSUFFISANT
   encrassé                  61.8 kW à évacuer   h 1407 W/m².K   UA 4.9 kW/K pour 5.0   INSUFFISANT
   condensation à 40 °C      63.9 kW à évacuer   h 1452 W/m².K   UA 5.9 kW/K pour 8.9   INSUFFISANT
   0,60 kg/s                 92.7 kW à évacuer   h 1502 W/m².K   UA 6.0 kW/K pour 8.5   INSUFFISANT
   formule de Shah           61.8 kW à évacuer   h 1331 W/m².K   UA 5.5 kW/K pour 5.0   suffit
   Kern, 3 tubes superposés  61.8 kW à évacuer   h 1456 W/m².K   UA 5.9 kW/K pour 5.0   suffit

* **Encrassement** : 1,8·10⁻⁴ m².K/W, valeur de Kakaç (p. 463) pour de l'eau de ville, suffit à annuler la marge.
* **Température de condensation** : condenser à 40 °C au lieu de 45 améliore le rendement du groupe, mais demande ici 78 %
  de ``UA`` en plus.
* **Formule** : sur ce cas, Shah, Cavallini et Kern tiennent dans 9 %. L'accord tient au débit : voir le contrôle en
  fin de page.

Cas limites refusés
-------------------

.. code-block:: python

   geo = faisceau()
   P = PropsSI("P", "T", 318.15, "Q", 0, "R134a")
   for nom, options in (
           ("vapeur saturée, titre 1", dict(x_entree=1.0)),
           ("titre qui augmente", dict(x_entree=0.1, x_sortie=0.9)),
           ("formule inconnue", dict(correlation="nusselt")),
           ("Kern sans nombre de tubes", dict(correlation="faisceau_kern", delta_T=5.0)),
           ("Cavallini sans écart", dict(correlation="cavallini_2006")),
           ("Shah, faible débit", dict(debit_massique=0.10))):
       try:
           CondensationCalandreDesign(geo, "R134a", P, **{"debit_massique": 0.40, **options}).calculer()
           print(nom, ": accepté")
       except ValueError as exc:
           print(f"{nom} : {str(exc)[:95]}")

   # l'encrassement déclaré sur le faisceau compte dans U_global
   for R in (0.0, 1.8e-4):
       geo.fouling_resistance = R
       c = CondensationCalandreDesign(geo, "R134a", P, 0.40).calculer()
       print(f"fouling_resistance {R:.5f} : U {c.U_global:.0f} W/m².K")

Sortie réelle :

.. code-block:: text

   vapeur saturée, titre 1 : les titres doivent etre dans ]0, 1[ : au-dela, la derniere goutte demande un calcul de zone dis
   titre qui augmente : un condenseur a un titre qui DECROIT : x_sortie (0.9) doit etre inferieur a x_entree (0.1)
   formule inconnue : correlation 'nusselt' inconnue ; disponibles : ['cavallini_2006', 'shah_2009', 'faisceau_eissen
   Kern sans nombre de tubes : faisceau_kern demande nb_tubes_colonne >= 1, nombre de tubes d'une colonne verticale lu sur le
   Cavallini sans écart : Cavallini (2006) demande l'ecart de temperature a la paroi (delta_T, en K) : sans lui, le regim
   Shah, faible débit : Shah (2009) p.892 : en tube horizontal, le regime II n'est recommande qu'a Re_GT > 35 000 (ici
   fouling_resistance 0.00000 : U 966 W/m².K
   fouling_resistance 0.00018 : U 823 W/m².K

Pièges
------

* **Encrassement : saisissez-le une seule fois**, dans ``geo.fouling_resistance``. ``U_global`` et ``UA`` le comptent ;
  ``U_propre`` donne la valeur sans encrassement.
* **Les tubes sont rainurés par défaut** (``E_h`` = 1,7). L'échange côté eau est surestimé si vos tubes sont lisses.
* **Ni désurchauffe ni sous-refroidissement.** La vapeur qui sort d'un compresseur est surchauffée : ajoutez cette chaleur.
* **Pas de perte de charge** côté fluide frigorigène.
* **Lisez c.avertissements** : la liste signale un calcul hors du domaine des formules.

Contrôle : Kakaç, condensation autour d'un faisceau
---------------------------------------------------

.. code-block:: python

   # Kakaç, exemples 8.1 et 8.3 : R-134a à 47 °C, paroi à 40 °C, tubes de 19 mm
   k, rho, rho_v, mu, latente = 0.068, 1117.3, 62.5, 1.72e-4, 154.6e3
   h1 = 0.728 * k / 0.019 * (rho * (rho - rho_v) * 9.81 * latente * 0.019 ** 3 / (mu * 7 * k)) ** 0.25
   print(f"un tube : publié 1620.8, recalculé {h1:.1f} W/m².K")
   print(f"faisceau en triangle, 3 tubes superposés : {h1 * 3 ** -0.25:.0f} à {h1 * (0.60 + 0.42 * 3 ** -0.25):.0f} W/m².K")

   geo = faisceau()
   P = PropsSI("P", "T", 320.15, "Q", 0, "R134a")
   for formule, publie in (("faisceau_kern", 1350), ("faisceau_nusselt", 1232), ("faisceau_eissenberg", 1490)):
       c = CondensationCalandreDesign(geo, "R134a", P, 0.40, correlation=formule, delta_T=7.0, nb_tubes_colonne=3).calculer()
       print(f"{formule} : publié {publie}, modèle {c.h_condensation:.0f} W/m².K, {100 * (c.h_condensation / publie - 1):+.1f} %")
   for debit in (0.2, 0.4, 1.0, 2.0):
       c = CondensationCalandreDesign(geo, "R134a", P, debit, x_entree=0.99, x_sortie=0.01,
                                      correlation="cavallini_2006", delta_T=7.0).calculer()
       print(f"Cavallini à {debit} kg/s : {c.h_condensation:.0f} W/m².K   "
             f"débit que ce faisceau condense avec 7 K : {debit * c.h_condensation * geo.A_echange * 7 / c.puissance:.2f} kg/s")

Sortie réelle :

.. code-block:: text

   un tube : publié 1620.8, recalculé 1620.8 W/m².K
   faisceau en triangle, 3 tubes superposés : 1232 à 1490 W/m².K
   faisceau_kern : publié 1350, modèle 1461 W/m².K, +8.2 %
   faisceau_nusselt : publié 1232, modèle 1333 W/m².K, +8.2 %
   faisceau_eissenberg : publié 1490, modèle 1613 W/m².K, +8.2 %
   Cavallini à 0.2 kg/s : 1250 W/m².K   débit que ce faisceau condense avec 7 K : 0.33 kg/s
   Cavallini à 0.4 kg/s : 1409 W/m².K   débit que ce faisceau condense avec 7 K : 0.37 kg/s
   Cavallini à 1.0 kg/s : 1880 W/m².K   débit que ce faisceau condense avec 7 K : 0.50 kg/s
   Cavallini à 2.0 kg/s : 2652 W/m².K   débit que ce faisceau condense avec 7 K : 0.70 kg/s

.. admonition:: Validation : Kakaç, Liu et Pramuanjaroenkij
   :class: validation

   **Source** : S. Kakaç, H. Liu, A. Pramuanjaroenkij, *Heat Exchangers: Selection, Rating, and Thermal Design*, 4ᵉ éd.,
   CRC Press, 2020, exemples 8.1 p. 266-267 et 8.3 p. 271-273.
   **Montage** : R-134a à 47 °C, paroi à 40 °C, tubes de 19 mm en triangle. L'ouvrage calcule une vapeur **au repos** autour
   de 41 tubes (3 superposés), avec trois formules. Le modèle est appliqué au faisceau de 40 tubes de cette page : avec
   les mêmes trois formules, puis avec Cavallini à plusieurs débits.

   .. list-table::
      :header-rows: 1
      :widths: 34 22 22 22

      * - Formule de faisceau
        - Kakaç (W/m².K)
        - Modèle (W/m².K)
        - Écart
      * - ``faisceau_kern``
        - 1 350
        - 1 461
        - +8,2 %
      * - ``faisceau_nusselt``
        - 1 232
        - 1 333
        - +8,2 %
      * - ``faisceau_eissenberg``
        - 1 490
        - 1 613
        - +8,2 %

   .. list-table::
      :header-rows: 1
      :widths: 34 33 33

      * - Débit condensé
        - Kakaç (W/m².K)
        - Cavallini (W/m².K)
      * - 0,2 kg/s
        - de 1 232 à 1 490
        - 1 250
      * - 0,4 kg/s
        - de 1 232 à 1 490
        - 1 409
      * - 1,0 kg/s
        - de 1 232 à 1 490
        - 1 880
      * - 2,0 kg/s
        - de 1 232 à 1 490
        - 2 652

   **Ce que disent les chiffres.** Les formules de faisceau sont celles de l'ouvrage. L'écart de 8,2 % vient des propriétés
   du R-134a : CoolProp donne un liquide moins visqueux et plus conducteur que les valeurs imprimées. Cavallini tombe dans
   la plage de l'ouvrage vers 0,4 kg/s, débit que ce faisceau condense avec 7 K d'écart. Au-delà, il monte avec le débit.

   **Conclusion.** Pour une calandre, prenez ``faisceau_kern``. Ces formules supposent une vapeur au repos, des tubes lisses
   et une vapeur pure. Une formule de tube peut tomber juste sur un cas, sans être validée dans une calandre. Confirmez le
   choix auprès du fabricant.

Voir aussi
----------

- :doc:`echangeur_calandre` — cotes du faisceau et échange sans condensation ;
- :doc:`echangeur_tubes_segmentes` — condensation dans les tubes ;
- :doc:`chiller` — groupe frigorifique complet.
