.. _rendement-moteur-ue:

Rendement minimal d'un moteur IE2 ou IE3 (Union européenne)
===========================================================

.. warning::

   **Ces seuils sont anciens.** Ils viennent du règlement (CE) n° 640/2009 et de la norme CEI 60034-30:2008. Le règlement
   (UE) 2019/1781 a remplacé le premier le 1er juillet 2021. Avant un achat, vérifiez le texte en vigueur.

   **IE4 est refusé**, comme les moteurs qui n'ont pas 2, 4 ou 6 pôles : la bibliothèque n'a pas ces seuils. Saisissez alors
   le rendement de la plaque ou du catalogue.

Pour chiffrer le remplacement d'un moteur quand vous n'avez pas encore le catalogue du neuf :
``Electrical.MotorEfficiencyRequirementEU`` donne le rendement minimal de sa classe. C'est une exigence de l'Union européenne :
un autre pays a ses propres seuils.

Il faut saisir :

- la **puissance nominale à l'arbre**, en kW, lue sur la plaque. Ce n'est pas la puissance électrique absorbée ;
- le **nombre de pôles** : 2, 4 ou 6, soit environ 3 000, 1 500 ou 1 000 tr/min à 50 Hz ;
- la **classe** : ``IE2`` ou ``IE3``.

Premier calcul : un moteur de 37 kW
-----------------------------------

.. code-block:: python

    from Electrical import MotorEfficiencyRequirementEU as M

    neuf = M.Object()
    neuf.rated_power = 37          # kW à l'arbre, lus sur la plaque
    neuf.poles = 4                 # environ 1 500 tr/min à 50 Hz
    neuf.ie_class = "IE3"
    neuf.calculate()
    print(f"Rendement minimal : {neuf.efficiency_pct:.1f} %")
    print(f"Puissance absorbée : {neuf.input_power:.3f} kW, dont {neuf.losses:.3f} kW de pertes")
    print(neuf.message)

Sortie réelle :

.. code-block:: text

   Rendement minimal : 93.9 %
   Puissance absorbée : 39.404 kW, dont 2.404 kW de pertes
   Minimum du règlement (CE) 640/2009, remplacé en 2021 ; prendre le rendement de la plaque dès qu'il est connu.

``efficiency_pct`` est en %, ``efficiency`` est la même valeur en fraction (0,939). Les pertes sont un maximum : un bon moteur
fait mieux.

La fonction ``minimum_efficiency`` donne un seuil sans créer d'objet :

.. code-block:: python

    print("   kW   IE2 2p   4p   6p   IE3 2p   4p   6p")
    for p in (0.75, 7.5, 37, 110, 375):
        ie2, ie3 = ([M.minimum_efficiency(p, poles, c)[0] for poles in M.POLES] for c in (M.IE2, M.IE3))
        print(f"{p:6g}   " + " ".join(f"{v:4.1f}" for v in ie2) + "     " + " ".join(f"{v:4.1f}" for v in ie3))

Sortie réelle :

.. code-block:: text

      kW   IE2 2p   4p   6p   IE3 2p   4p   6p
     0.75   77.4 79.6 75.9     80.7 82.5 78.9
      7.5   88.1 88.7 87.2     90.1 90.4 89.1
       37   92.5 92.7 92.2     93.7 93.9 93.3
      110   94.3 94.5 94.3     95.2 95.4 95.1
      375   95.0 95.1 95.0     95.8 96.0 95.8

À 4 pôles, passer d'IE2 à IE3 gagne 2,9 points à 0,75 kW et 0,9 point à 375 kW. En points, le gain est donc plus fort sur
les petits moteurs.

Chiffrer le remplacement
------------------------

Donnez ``efficiency`` au rendement après remplacement de ``Facture.EquipmentReplacement``
(:doc:`../010-achat-energie/remplacement_equipement`).

.. code-block:: python

    from Facture.EquipmentReplacement import Object as Remplacement

    r = Remplacement()
    r.useful_power = 37                       # kW à l'arbre
    r.hours = 6000                            # h/an
    r.efficiency_before = 0.92                # moteur en place
    r.efficiency_after = neuf.efficiency      # fraction : 0,939
    r.calculate()
    print(f"Avant {r.annual_use_before:.0f} kWh/an, après {r.annual_use_after:.0f} kWh/an")
    print(f"Économie : {r.savings:.0f} kWh/an ({r.savings_pct:.1f} %)")

Sortie réelle :

.. code-block:: text

   Avant 241304 kWh/an, après 236422 kWh/an
   Économie : 4883 kWh/an (2.0 %)

Le moteur tourne ici à pleine charge. Sinon, saisissez aussi ``load_factor``. Pour estimer la charge réelle :
:doc:`charge_moteur_mesuree`.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 16 60

   * - Attribut
     - Défaut
     - Rôle
   * - ``rated_power``
     - vide
     - Puissance nominale à l'arbre, de 0,75 à 375 kW
   * - ``poles``
     - 4
     - Nombre de pôles : 2, 4 ou 6
   * - ``ie_class``
     - ``IE3``
     - Classe de rendement : ``IE2`` ou ``IE3``

Variante : un moteur de 33 kW, chargé à 75 %, pour deux classes et deux durées de marche.

.. code-block:: python

    # variante : votre moteur, son rendement actuel, sa charge, vos heures et votre prix
    puissance, poles, rendement_actuel, charge = 33, 4, 0.89, 0.75
    for classe in ("IE2", "IE3"):
        m = M.Object()
        m.rated_power, m.poles, m.ie_class = puissance, poles, classe
        m.calculate()
        a = Remplacement()
        a.useful_power, a.load_factor = puissance, charge
        a.efficiency_before, a.efficiency_after = rendement_actuel, m.efficiency
        a.energy_price, a.investment, a.currency = 0.15, 3000, "EUR"       # valeurs d'exemple
        for heures in (2000, 6000):
            a.hours = heures
            a.calculate()
            print(f"{classe} ({m.efficiency_pct:.2f} %), {heures} h/an : {a.savings:.0f} kWh/an, "
                  f"{a.annual_gain:.0f} EUR/an, retour {a.payback:.1f} ans")
    print(m.message)

Sortie réelle :

.. code-block:: text

   IE2 (92.48 %), 2000 h/an : 2093 kWh/an, 314 EUR/an, retour 9.6 ans
   IE2 (92.48 %), 6000 h/an : 6279 kWh/an, 942 EUR/an, retour 3.2 ans
   IE3 (93.74 %), 2000 h/an : 2812 kWh/an, 422 EUR/an, retour 7.1 ans
   IE3 (93.74 %), 6000 h/an : 8437 kWh/an, 1266 EUR/an, retour 2.4 ans
   Puissance hors du tableau du règlement (CE) 640/2009, remplacé en 2021 : interpolation entre les deux puissances voisines.

Relevez d'abord les heures de marche : elles changent le temps de retour bien plus que la classe. L'investissement est ici le
même pour les deux classes ; mettez vos deux devis.

Limites
-------

Hors du domaine, le calcul est refusé :

.. code-block:: python

    for champs in (dict(ie_class="IE4"), dict(poles=8), dict(rated_power=400)):
        essai = M.Object()
        essai.rated_power = 37
        for nom, valeur in champs.items():
            setattr(essai, nom, valeur)
        try:
            essai.calculate()
        except M.MotorEfficiencyRequirementError as refus:
            print(refus)

Sortie réelle :

.. code-block:: text

   IE4 : seuils non détenus (règlement UE 2019/1781, CEI 60034-30-1) ; saisir le rendement de la plaque
   8 pôles : le règlement 640/2009 couvre 2, 4 et 6 pôles
   puissance nominale 400 kW : le règlement 640/2009 va de 0,75 à 375 kW

- **Moteurs triphasés à induction, à une vitesse, 50 Hz.** Ni 60 Hz, ni monophasé.
- **Rendement à pleine charge.** À charge partielle, il change : :doc:`moteur_variateur`.
- **Puissance hors du tableau.** Le seuil est interpolé entre les deux puissances voisines, en log de la puissance. C'est un
  choix de la bibliothèque, pas une règle du règlement ; ``message`` le signale.
- **Exclusions non contrôlées** : moteurs immergés, moteurs-freins et autres cas exclus par le règlement.
- **Dates du règlement 640/2009, pour dater un moteur en place** : IE2 depuis le 16 juin 2011 ; IE3, ou IE2 avec variateur,
  depuis le 1er janvier 2015 de 7,5 à 375 kW, et depuis le 1er janvier 2017 dès 0,75 kW.

Dans PyqtSimulator et sur le site
---------------------------------

Nœud « Rendement minimal d'un moteur (UE) » (853). Reliez son signal ``efficiency`` au rendement après du nœud « Remplacement
d'équipement (économie) ». Scène « Audit - transformateurs en parallele et classe de moteur », dans
**Exemples > 10 - Audit, comptage et tarifs > Économies : moteurs, pompes et électricité** : le moteur de 37 kW ci-dessus et son
remplacement. La même scène contient les cas de transformateurs de :ref:`electrical-nombre-economique`.

Validation
----------

.. list-table::
   :header-rows: 1
   :widths: 50 20 20 10

   * - Cas (pages du PDF)
     - Publié
     - Calculé
     - Écart
   * - Waide et Brunner, table 32 p. 93 : 132 seuils, IE2 et IE3
     - table
     - identiques
     - nul
   * - Ma et Bai, tables 2.4 et 2.5 p. 55-56 : les mêmes 132 seuils
     - tables
     - identiques
     - nul
   * - 37 kW, 4 pôles, 6 000 h, 92 % remplacé par IE3
     - 4 883 kWh/an
     - 4 883 kWh/an
     - nul

Le module reprend la table de Waide et Brunner ; celle de Ma et Bai la contrôle, relevée à part. La dernière ligne vient d'un
exercice de formation d'audit, pas d'un livre.

- **P. Waide et C. U. Brunner**, *Energy-Efficiency Policy Opportunities for Electric Motor-Driven Systems*, AIE, 2011 : règlement (CE) n° 640/2009.
- **Ma et Bai**, *Energy-saving Principles and Technologies for Induction Motors*, Wiley, 2018, chapitre 2 : norme CEI 60034-30:2008.
- Test : ``test/Reference/test_vb164_transformateurs_moteurs.py``.

.. warning::

   **Ma et Bai, p. 54 et table 2.6 p. 56** : la formule d'interpolation, avec les coefficients imprimés, ne redonne pas les
   tableaux du même livre. L'écart atteint 0,24 point (IE2, 2 pôles), 0,3 point (4 pôles) et 0,8 point (IE3, 6 pôles,
   0,75 kW). La bibliothèque ne l'emploie pas.

Voir aussi
----------

- :doc:`../010-achat-energie/remplacement_equipement` : économie et temps de retour du remplacement ;
- :doc:`moteur_variateur` : rendement à charge partielle et avec un variateur ;
- :doc:`charge_moteur_mesuree` : estimer la charge du moteur en place ;
- :doc:`debit_variable` : gain d'un variateur sur un ventilateur ou une pompe ;
- :doc:`index` : compensation du réactif et pertes des transformateurs.
