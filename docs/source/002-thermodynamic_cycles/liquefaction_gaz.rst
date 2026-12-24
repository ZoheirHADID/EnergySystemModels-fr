.. _liquefaction_gaz:

Liquéfaction des gaz : cycles de Linde et de Claude
===================================================

.. figure:: ../images/scene_liquefaction_de_l_azote_claude_kapitza_venkatarathnam_2008.svg
   :alt: Scène PyqtSimulator : liquéfaction de l'azote par un cycle de Claude
   :align: center
   :width: 385px

   La scène livrée : le cycle de Claude publié par Venkatarathnam.

À quoi ça sert
--------------

``GasLiquefier`` calcule un liquéfacteur d'azote, d'air, d'oxygène, d'argon ou de méthane : part du gaz liquéfiée,
électricité par kilogramme de liquide et rendement. Deux cycles :

* ``'linde_hampson'`` : compression, échangeur, vanne. Simple, mais gourmand ;
* ``'claude'`` : une partie du gaz se détend dans une turbine, qui fait l'essentiel du froid.

Exemple : 36 kg/h d'azote liquide par le cycle de Linde
-------------------------------------------------------

Azote à 25 °C et pression atmosphérique, comprimé à 200 bar en quatre étages de rendement 0,80. L'échangeur laisse 3 K
d'écart au bout chaud :

.. code-block:: python

   from CoolProp.CoolProp import PropsSI
   from ThermodynamicCycles.Liquefaction import GasLiquefier

   def liquefier(fluide="Nitrogen", F=0.01, T_C=25.0, P=101325.0, **reglages):
       c = GasLiquefier.Object()
       c.Inlet.fluid, c.Inlet.P, c.Inlet.F = fluide, P, F            # F : gaz à liquéfier (kg/s)
       c.Inlet.h = PropsSI("H", "P", P, "T", T_C + 273.15, fluide)
       c.P_high, c.dT_warm = 200e5, 3.0
       for nom, valeur in reglages.items():
           setattr(c, nom, valeur)
       c.calculate()
       return c

   compresseur = dict(compression="etagee", n_stages=4, eta_stage=0.80)
   c = liquefier(**compresseur)
   print(c.df.drop("Timestamp"))
   print(f"{c.w_liquid/3.6e6:.2f} kWh par kg de liquide, {c.W_net/1e3:.0f} kW au compresseur")

Sortie réelle :

.. code-block:: text

                                  GasLiquefier
   Cycle                         linde_hampson
   Fluide                             Nitrogen
   Fraction liquéfiée                 0.068774
   Débit comprimé (kg/s)              0.145403
   Travail net (kJ/kg comprimé)       718.5677
   Travail net (kJ/kg liquéfié)   10448.221822
   Minimum réversible (kJ/kg)       761.647892
   Rendement exergétique              0.072897
   Avant la vanne (K)               164.999866
   Titre après la vanne               0.931226
   2.90 kWh par kg de liquide, 104 kW au compresseur

* **Fraction liquéfiée** : 6,9 %. Le compresseur traite donc 14,5 kg de gaz pour 1 kg de liquide.
* **Rendement exergétique** : 7 %. Le cycle consomme quatorze fois le minimum réversible.

Quelle haute pression ?
-----------------------

.. code-block:: python

   print("pression   liquéfié   électricité")
   for bar in (100, 150, 200, 300, 400):
       c = liquefier(P_high=bar*1e5, **compresseur)
       print(f"{bar:4d} bar {100*c.y:8.1f} % {c.w_liquid/3.6e6:9.2f} kWh/kg")

Sortie réelle :

.. code-block:: text

   pression   liquéfié   électricité
    100 bar      3.8 %      4.37 kWh/kg
    150 bar      5.6 %      3.34 kWh/kg
    200 bar      6.9 %      2.90 kWh/kg
    300 bar      8.4 %      2.63 kWh/kg
    400 bar      8.7 %      2.70 kWh/kg

L'électricité baisse jusque vers 300 bar, puis remonte. Entre 200 et 300 bar, le gain est de 9 %.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 22 54

   * - Attribut
     - Défaut
     - Rôle
   * - ``Inlet``
     - à saisir
     - Gaz à liquéfier : fluide, pression, enthalpie et débit. Ce débit est aussi celui du liquide produit.
   * - ``cycle``
     - ``'linde_hampson'``
     - ``'linde_hampson'`` ou ``'claude'``
   * - ``P_high``
     - à saisir
     - Haute pression (Pa)
   * - ``dT_warm``
     - à saisir
     - Écart au bout chaud de l'échangeur (K), **ou** ``effectiveness``, son efficacité
   * - ``T_compressed``
     - gaz entrant
     - Température après le compresseur et son refroidisseur (K)
   * - ``compression``
     - ``'isotherme'``
     - ``'isotherme'`` avec ``eta_isothermal``, ou ``'etagee'`` avec ``n_stages`` et ``eta_stage``
   * - ``x_expander``, ``T_expander``, ``eta_expander``
     - ``None``
     - Cycle de Claude : part du gaz envoyée à la turbine, température d'entrée (K), rendement isentropique
   * - ``recover_work``
     - ``'oui'``
     - Le travail de la turbine est déduit de l'électricité
   * - ``T0``
     - gaz entrant
     - Température ambiante du calcul de rendement (K)

Autres résultats : ``UA_warm`` et ``UA_cold`` (taille des échangeurs), ``dT_min_warm`` et ``dT_min_cold`` (pincements),
``T_valve`` et ``q_valve`` (état autour de la vanne), ``W_expander``.

Variante : passer au cycle de Claude
------------------------------------

La haute pression tombe à 40 bar. Une turbine de rendement 0,80 prend une part du gaz à 190 K :

.. code-block:: python

   # variante : cycle de Claude, part du gaz envoyée à la turbine
   claude = dict(cycle="claude", P_high=40e5, T_expander=190.0, eta_expander=0.80,
                 compression="etagee", n_stages=3, eta_stage=0.80)
   print("part turbinée   liquéfié   électricité      pincement froid")
   for part in (0.60, 0.70, 0.75, 0.80):
       c = liquefier(x_expander=part, **claude)
       print(f"{100*part:8.0f} % {100*c.y:12.1f} % {c.w_liquid/3.6e6:9.2f} kWh/kg {c.dT_min_cold:12.1f} K")

Sortie réelle :

.. code-block:: text

   part turbinée   liquéfié   électricité      pincement froid
         60 %         14.1 %      0.85 kWh/kg         21.1 K
         70 %         16.2 %      0.72 kWh/kg         16.6 K
         75 %         17.3 %      0.67 kWh/kg         13.7 K
         80 %         18.4 %      0.63 kWh/kg          1.5 K

* Le cycle de Claude demande **quatre fois moins d'électricité** que celui de Linde, à une pression cinq fois plus basse.
* À 80 % de gaz turbiné, l'échangeur froid n'a plus que 1,5 K d'écart : il devient très grand. Restez vers 75 %.

L'écart au bout chaud compte autant pour le cycle de Linde :

.. code-block:: python

   for ecart in (3, 6, 10, 20):
       c = liquefier(dT_warm=ecart, **compresseur)
       print(f"{ecart:2d} K : {100*c.y:.1f} % liquéfié, {c.w_liquid/3.6e6:.2f} kWh/kg")

Sortie réelle :

.. code-block:: text

    3 K : 6.9 % liquéfié, 2.90 kWh/kg
    6 K : 6.2 % liquéfié, 3.22 kWh/kg
   10 K : 5.3 % liquéfié, 3.77 kWh/kg
   20 K : 2.9 % liquéfié, 6.88 kWh/kg

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("hydrogène à 25 °C", dict(fluide="Hydrogen")),
       ("haute pression trop basse", dict(P_high=1e5)),
       ("écart et efficacité à la fois", dict(effectiveness=0.9)),
       ("turbine trop chaude", dict(claude, x_expander=0.75, T_expander=250.0)),
       ("trop de gaz turbiné", dict(claude, x_expander=0.85)),
   ]
   for nom, reglages in essais:
       try:
           liquefier(**reglages)
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   hydrogène à 25 °C : aucun liquide : la détente ne refroidit pas assez (gaz trop chaud devant sa température d'inversion, pression trop basse ou écart trop grand)
   haute pression trop basse : haute pression inférieure ou égale à la pression du gaz
   écart et efficacité à la fois : donner l'écart au bout chaud OU l'efficacité de l'échangeur
   turbine trop chaude : échangeur froid : croisement de températures (-39.4 K, gaz comprimé à 137.0 K) ; le bilan seul donnerait 0.2374 kg liquéfié par kg
   trop de gaz turbiné : plus de liquide que de gaz envoyé à la vanne : fraction de turbine trop grande

L'hydrogène et l'hélium s'échauffent en se détendant à température ambiante. Il faut les prérefroidir, à l'azote liquide
par exemple : donnez alors ``T_compressed`` et une entrée froide.

Pièges
------

* **Compression isotherme, l'option par défaut** : c'est un idéal. Pour une consommation réaliste, prenez ``'etagee'``, ou
  donnez ``eta_isothermal``.
* **Ni perte de charge ni entrée de chaleur.** Une installation réelle consomme davantage.
* **Un bilan global peut mentir.** La classe vérifie aussi les températures dans les échangeurs et refuse un cycle
  irréalisable, même si le bilan d'énergie se ferme.
* **Hydrogène** : le travail de conversion ortho-para n'est pas compté.
* **Pas de cycle prérefroidi ni à double pression.** Les grandes unités industrielles font mieux que ces valeurs.

Dans PyqtSimulator
------------------

Le nœud **« Liquéfacteur de gaz (Linde, Claude) »** (op 812) reçoit le gaz et rend le liquide.

Scènes livrées : :doc:`../interface/scenes/liquefaction_de_l_azote_linde_hampson_dincer_et_kanoglu_2010` et
:doc:`../interface/scenes/liquefaction_de_l_azote_claude_kapitza_venkatarathnam_2008`. Chacune montre le cycle entier, avec
son appoint, sa compression étagée et sa vapeur recyclée, puis le même cycle en un seul nœud.

Pour monter un cycle en composants, partez des schémas de R. Gicquel :

* :doc:`../interface/scenes/linde_liquefaction_du_methane_gicquel_2021_fig_11_33` ;
* :doc:`../interface/scenes/linde_liquefaction_de_l_azote_gicquel_2021_fig_11_36` ;
* :doc:`../interface/scenes/claude_liquefaction_de_l_azote_gicquel_2021_fig_11_40` ;
* :doc:`../interface/scenes/brayton_inverse_a_helium_gicquel_2021_fig_11_38`.

Le montage demande **deux nœuds « Bouclage »** pour Linde : un sur la vapeur recyclée, un sur la vapeur froide qui entre dans
le régénérateur. Sans le second, l'échangeur attend un courant qu'il produit lui-même et la scène ne se calcule pas.
Donnez au bouclage un débit et une enthalpie proches du résultat : à l'azote, 93 % de la vapeur recircule et un mauvais départ
coûte des dizaines d'itérations.

.. admonition:: Validation : Dincer et Kanoglu 2010, Venkatarathnam 2008, Flynn 2005
   :class: validation

   Valeurs reprises du test ``test/Reference/test_vb146_liquefaction.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 56 18 14 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Linde idéal, azote, 200 bar : fraction liquéfiée (Dincer 2010, tableaux 5.1 et 5.2, p. 231)
        - 0,0756
        - 0,0755
        - −0,1 %
      * - Même cas : travail par kg liquéfié
        - 6 193 kJ/kg
        - 6 203 kJ/kg
        - +0,2 %
      * - Claude, azote, 40 bar : fraction liquéfiée (Venkatarathnam 2008, p. 42 à 44)
        - 0,161
        - 0,1609
        - −0,1 %
      * - Même cas : rendement exergétique
        - 48,0 %
        - 48,1 %
        - +0,1 point
      * - Linde, air, 200 atm : travail par kg liquéfié (Flynn 2005, exemple 6.3, p. 394)
        - 5 536 kJ/kg
        - 5 576 kJ/kg
        - +0,7 %

   Cycles montés en composants (test ``test/PyqtSimulator/test_scenes_gicquel_cryogenie.py``), R. Gicquel, *Energy Systems*
   (2021) :

   .. list-table::
      :header-rows: 1
      :widths: 56 18 14 12

      * - Cas
        - Publié
        - Modèle
        - Écart
      * - Linde, méthane : débit comprimé pour 1 kg/s liquéfié (fig. 11.33, p. 310)
        - 2,55 kg/s
        - 2,534 kg/s
        - −0,6 %
      * - Même cas : titre après la vanne
        - 0,6078
        - 0,6054
        - −0,4 %
      * - Linde, azote : débit comprimé pour 0,2 kg/s liquéfié (fig. 11.36, p. 312)
        - 2,75 kg/s
        - 2,954 kg/s
        - +7,4 %
      * - Claude, azote : débit comprimé pour 0,188 kg/s liquéfié (fig. 11.40, p. 314)
        - 2,00 kg/s
        - 2,053 kg/s
        - +2,6 %
      * - Brayton inverse, hélium : sortie de la turbine froide (fig. 11.38, p. 313)
        - −258,04 °C
        - −258,04 °C
        - 0,0 K

   L'écart de 7,4 % sur l'azote vient des propriétés du gaz à 200 bar. La fraction liquéfiée dépend de la seule différence
   d'enthalpie entre 1 et 200 bar : 27,2 kJ/kg avec l'équation de référence de l'azote, 29,2 dans le livre.

   Le tableau de Dincer et Kanoglu est aussi reproduit pour l'air, l'oxygène, l'argon, le méthane et le fluor.

   **Écarts déclarés** : la figure 1.28 de Venkatarathnam (Linde, efficacité 0,92) donne 6,7 % de rendement ; la classe
   trouve 5,3 %. Cet écart n'est pas expliqué. Les cycles de Claude de Kerry (2007) et de Flynn (exemple 6.5) sont refusés :
   leurs états publiés font se croiser les températures dans l'échangeur froid.

Voir aussi
----------

* :doc:`detente_distributeurs` : la détente dans une vanne ;
* :doc:`turbine` : la détente avec production de travail ;
* :doc:`exergie` : rendement exergétique ;
* :doc:`echangeur_pincement` : profils de température d'un échangeur.
