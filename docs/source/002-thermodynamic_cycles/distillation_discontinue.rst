.. _distillation_discontinue:

Distillation discontinue : alambic et colonne à reflux
======================================================

.. figure:: ../images/scene_distillation_discontinue_rayleigh_et_reflux_seader_2011_korovessi_2006.svg
   :alt: Scène PyqtSimulator : distillations discontinues de Seader et de Korovessi
   :align: center
   :width: 385px

   La scène livrée : un alambic simple et deux conduites d'une colonne à reflux.

À quoi ça sert
--------------

On charge un bouilleur avec un mélange de deux liquides et on chauffe. Le constituant le plus volatil part le premier.
``BatchDistillation`` donne la quantité de distillat, sa pureté et la durée de l'opération. Trois conduites :

.. list-table::
   :header-rows: 1
   :widths: 26 40 34

   * - ``mode``
     - Appareil
     - Ce qui varie pendant l'opération
   * - ``'rayleigh'``
     - Alambic simple, sans colonne
     - La pureté baisse
   * - ``'reflux_constant'``
     - Colonne, reflux ``R`` fixe
     - La pureté baisse, plus lentement
   * - ``'distillat_constant'``
     - Colonne, pureté ``xD`` tenue
     - Le reflux monte

Le **reflux** est la quantité de liquide renvoyée en tête de colonne, divisée par la quantité soutirée.

Exemple : séparer 10 kmol de benzène et de toluène
--------------------------------------------------

Charge à 40 % de benzène, colonne de 8 étages théoriques (bouilleur compris), reflux 3. On arrête quand il reste 5 % de
benzène dans le bouilleur :

.. code-block:: python

   from Distillation import BatchDistillation

   def distiller(**reglages):
       b = BatchDistillation.Object()
       b.W0, b.x0 = 10e3, 0.40                     # charge (mol), fraction molaire du léger
       b.equilibrium = "raoult"                    # équilibre calculé à partir des corps purs
       b.light, b.heavy, b.P = "Benzene", "Toluene", 101325.0
       b.V = 2.0                                   # vapeur produite par le bouilleur (mol/s)
       b.stop, b.stop_value = "residu", 0.05       # fraction du léger à l'arrêt
       for nom, valeur in reglages.items():
           setattr(b, nom, valeur)
       b.calculate()
       return b

   b = distiller(mode="reflux_constant", N_stages=8, R=3.0)
   print(b.df.drop("Timestamp"))
   print(f"bouilleur : {b.T_start-273.15:.1f} °C au début, {b.T_end-273.15:.1f} °C à la fin")

Sortie réelle :

.. code-block:: text

                         BatchDistillation
   Conduite                reflux_constant
   Résidu (mol)                5331.696173
   Distillat (mol)             4668.303827
   x résidu                           0.05
   x distillat moyen              0.799737
   Récupération du léger          0.933354
   Reflux final                        3.0
   Durée (h)                      2.593502
   bouilleur : 95.1 °C au début, 108.3 °C à la fin

* **Distillat** : 4,67 kmol à 80 % de benzène en moyenne. 93 % du benzène est récupéré.
* **Durée** : 2,6 h pour 2 mol/s de vapeur. Elle est inversement proportionnelle à la puissance de chauffe.
* **Bouilleur** : il passe de 95 à 108 °C. Le fluide chauffant doit rester plus chaud que la température finale.

Choisir la conduite
-------------------

.. code-block:: python

   conduites = {
       "alambic simple": dict(mode="rayleigh"),
       "reflux 3": dict(mode="reflux_constant", N_stages=8, R=3.0),
       "reflux 5": dict(mode="reflux_constant", N_stages=8, R=5.0),
       "pureté tenue à 95 %": dict(mode="distillat_constant", N_stages=8, xD=0.95),
   }
   print("conduite              distillat   pureté   récupéré   durée")
   for nom, reglages in conduites.items():
       b = distiller(**reglages)
       print(f"{nom:20s} {b.D/1e3:6.2f} kmol {100*b.xD_mean:6.1f} % {100*b.recovery:8.1f} % {b.time/3600:6.2f} h")

Sortie réelle :

.. code-block:: text

   conduite              distillat   pureté   récupéré   durée
   alambic simple         8.97 kmol   44.0 %     98.7 %   1.25 h
   reflux 3               4.67 kmol   80.0 %     93.3 %   2.59 h
   reflux 5               4.08 kmol   90.8 %     92.6 %   3.40 h
   pureté tenue à 95 %    3.89 kmol   95.0 %     92.4 %   2.73 h

* L'alambic simple ne sépare presque rien ici : 44 % de benzène dans le distillat, pour 40 % dans la charge.
* Tenir la pureté donne le meilleur distillat, en à peine plus de temps que le reflux 3. Il faut pouvoir régler le reflux
  en continu.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 20 56

   * - Attribut
     - Défaut
     - Rôle
   * - ``W0``, ``x0``
     - à saisir
     - Charge (mol) et fraction molaire du constituant léger
   * - ``mode``
     - ``'rayleigh'``
     - Conduite, voir le tableau du haut de page
   * - ``N_stages``
     - ``None``
     - Étages théoriques, bouilleur compris ; exigé avec une colonne
   * - ``R``
     - ``None``
     - Reflux, pour ``'reflux_constant'``
   * - ``xD``
     - ``None``
     - Fraction molaire du distillat, pour ``'distillat_constant'``
   * - ``stop``, ``stop_value``
     - ``'residu'``, à saisir
     - Arrêt : fraction du léger dans le ``'residu'``, ``'part_distillee'`` ou ``'distillat_moyen'``
   * - ``V``
     - ``None``
     - Débit de vapeur (mol/s). Sans lui, la durée n'est pas calculée.
   * - ``equilibrium``
     - ``'volatilite'``
     - ``'volatilite'`` avec ``alpha`` constante, ou ``'raoult'`` avec ``light``, ``heavy`` et ``P``
   * - ``P``
     - ``101325.0``
     - Pression (Pa), pour ``'raoult'``

Autres résultats : ``xD_start`` et ``xD_end`` (pureté au début et à la fin), ``R_start`` et ``R_end``.

Variante : jusqu'où vider le bouilleur
--------------------------------------

.. code-block:: python

   # variante : pureté tenue à 95 %, arrêt de plus en plus tardif
   print("résidu   récupéré   reflux final    durée")
   for residu in (0.20, 0.10, 0.05, 0.02):
       b = distiller(mode="distillat_constant", N_stages=8, xD=0.95, stop_value=residu)
       print(f"{100*residu:4.0f} % {100*b.recovery:9.1f} % {b.R_end:13.1f} {b.time/3600:9.2f} h")

Sortie réelle :

.. code-block:: text

   résidu   récupéré   reflux final    durée
     20 %      63.3 %           3.8      1.26 h
     10 %      83.8 %           8.6      2.03 h
      5 %      92.4 %          21.1      2.73 h
      2 %      97.0 %         142.9      4.04 h

**Les derniers pour cent coûtent cher.** Passer de 5 à 2 % de résidu récupère 5 points de benzène de plus. L'opération
dure 1,3 h de plus et le reflux final est multiplié par sept. Beaucoup d'ateliers arrêtent plus tôt et recyclent le résidu
dans la charge suivante.

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("constituants inversés", dict(light="Toluene", heavy="Benzene")),
       ("résidu plus riche que la charge", dict(stop_value=0.5)),
       ("colonne trop courte", dict(mode="distillat_constant", N_stages=3, xD=0.99)),
       ("pureté moyenne impossible", dict(mode="reflux_constant", N_stages=8, R=3.0,
                                          stop="distillat_moyen", stop_value=0.9999)),
   ]
   for nom, reglages in essais:
       try:
           distiller(**reglages)
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   constituants inversés : Toluene bout au-dessus de Benzene : constituants inversés
   résidu plus riche que la charge : résidu à 0.5 : entre 0 et la charge 0.4 exigé
   colonne trop courte : distillat à 0.99 impossible au-dessus de xW = 0.4 avec 3 étages, même à reflux total
   pureté moyenne impossible : distillat moyen à 0.9999 impossible : 0.9917 au plus, au début

Pièges
------

* **Azéotropes** : ``'raoult'`` suppose un mélange idéal. Eau et éthanol, par exemple, donneraient un résultat faux sans
  avertissement.
* **Deux constituants seulement.** Un mélange de trois corps ou plus et les coupes successives ne sont pas traités.
* **Fractions molaires**, pas massiques. Convertissez les teneurs de votre laboratoire.
* **Le liquide retenu dans la colonne est négligé.** Sur une petite charge, la séparation réelle s'en écarte.
* **La mise en température n'est pas comptée** dans ``time``.

Dans PyqtSimulator
------------------

Le nœud **« Distillation discontinue »** (op 816) est autonome : il n'a ni entrée ni sortie à raccorder.

Scène livrée : :doc:`../interface/scenes/distillation_discontinue_rayleigh_et_reflux_seader_2011_korovessi_2006`.

.. admonition:: Validation : Seader 2011, Korovessi et Linninger 2006, Peters 2003
   :class: validation

   Valeurs reprises du test ``test/Reference/test_vb146_batch_distillation.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 56 18 14 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Alambic, résidu à 0,05 (Seader 2011, exemple 13.1, p. 474)
        - 6,52 kmol ; 9,35 h
        - 6,52 ; 9,35
        - 0
      * - Alambic, distillat moyen (Peters 2003, corrigé 15-4, p. 15:7)
        - 0,664
        - 0,664
        - 0
      * - Reflux constant, distillat moyen (Korovessi 2006, exemple 5.2, p. 115)
        - 0,9001
        - 0,9004
        - +0,03 %
      * - Distillat constant, reflux final (Korovessi 2006, exemple 5.3, p. 117)
        - 2,5926
        - 2,5944
        - +0,07 %

   **Écart déclaré** : l'exemple 13.4 de Seader (hexane et octane, p. 476), résolu sur un graphique, publie 22 kmol de
   distillat à 0,70 en 4,4 h ; la classe trouve 23,9 kmol à 0,646 en 4,78 h. La loi de Raoult remplace ici la courbe
   d'équilibre lue par l'auteur.

Voir aussi
----------

* :doc:`distillation` : colonne continue multiconstituant ;
* :doc:`separation` : méthode raccourcie pour une colonne continue ;
* :doc:`cuve_discontinue_agitation` : durée de chauffe d'une cuve ;
* :doc:`colonne_garnissage` : diamètre et hauteur de la colonne.
