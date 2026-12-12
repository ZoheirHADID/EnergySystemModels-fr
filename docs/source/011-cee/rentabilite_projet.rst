.. _rentabilite_projet:

=====================================================
Rentabilité d'un projet : temps de retour, VAN et TRI
=====================================================

À quoi ça sert
==============

Vous connaissez le coût des travaux et l'économie annuelle. Cette page répond à trois
questions : en combien d'années l'investissement est remboursé, combien le projet rapporte sur
sa durée de vie, et à quel taux.

Quatre fonctions du module ``Facture.ProjectEconomics`` suffisent :

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Fonction
     - Ce qu'elle rend
   * - ``simple_payback(investissement, gain_annuel)``
     - **Temps de retour brut**, en années
   * - ``npv(flux, taux)``
     - **VAN** (valeur actuelle nette) : le gain total, une fois les années futures ramenées à
       aujourd'hui. Positive, le projet rapporte plus que le taux demandé
   * - ``irr(flux)``
     - **TRI** (taux de rentabilité interne) : le taux qui annule la VAN, en fraction
   * - ``annual_capital_charge_ratio(taux, années)``
     - **Facteur d'annuité** : la part de l'investissement à compter chaque année

Exemple : récupérer la chaleur d'un compresseur
===============================================

L'installation coûte 90 000 €. Elle évite 350 MWh de gaz par an à 50 €/MWh et demande 1 500 €
d'entretien. Ces montants sont des exemples : mettez les vôtres.

.. code-block:: python

    from Facture.ProjectEconomics import npv, irr, simple_payback, annual_capital_charge_ratio

    investissement = 90_000          # €, pose comprise
    gain_annuel = 350 * 50 - 1_500   # €/an : 350 MWh de gaz évités à 50 €/MWh, moins l'entretien
    duree = 15                       # ans
    taux = 0.08                      # taux d'actualisation de l'entreprise

    flux = [-investissement] + [gain_annuel] * duree     # année 0, puis années 1 à 15

    print(f"Gain net annuel       : {gain_annuel:.0f} €/an")
    print(f"Temps de retour brut  : {simple_payback(investissement, gain_annuel):.1f} ans")
    print(f"VAN à 8 %             : {npv(flux, taux):.0f} €")
    print(f"TRI                   : {100 * irr(flux):.1f} %")

Sortie réelle :

.. code-block:: text

    Gain net annuel       : 16000 €/an
    Temps de retour brut  : 5.6 ans
    VAN à 8 %             : 46952 €
    TRI                   : 15.8 %

Le projet est remboursé en 5,6 ans. Sur 15 ans, il rapporte 46 952 € **de plus** qu'un placement
à 8 %. Il resterait intéressant jusqu'à un taux demandé de 15,8 %.

.. figure:: ../images/011_rentabilite_flux_van.svg
   :alt: Flux cumulés brut et actualisé du projet, et VAN selon le taux demandé
   :align: center
   :width: 652px

   Même projet. À gauche : le cumul brut repasse au-dessus de zéro au bout de 5,6 ans ; actualisé à 8 %,
   il ne devient positif qu'à la 8e année, et finit à 47,0 k€, la VAN. À droite : la VAN baisse quand le
   taux demandé monte, et s'annule à 15,8 %, le TRI.

Paramètres à personnaliser
==========================

.. list-table::
   :header-rows: 1
   :widths: 24 56 20

   * - Donnée
     - Comment la choisir
     - Unité
   * - ``flux[0]``
     - Investissement de l'année 0, **négatif**, pose et études comprises, prime déduite
     - €
   * - ``flux[1]``, ``flux[2]``…
     - Gain net de chaque année : énergie évitée moins entretien et consommations ajoutées
     - €/an
   * - ``taux``
     - Taux demandé par l'entreprise. Demandez-le au service financier
     - fraction (0,08 = 8 %)
   * - nombre d'années
     - Durée de vie de l'équipement, ou durée d'activité du site si elle est plus courte
     - ans

Variante : qu'est-ce qui change la décision ?
=============================================

On fait varier une hypothèse à la fois. La prime se déduit de l'investissement : son calcul est
dans :doc:`principe`.

.. code-block:: python

    # variante : prime, hausse du prix du gaz, durée plus courte
    def projet(nom, prime=0, hausse=0.0, duree=15, taux=0.08):
        gains = [350 * 50 * (1 + hausse) ** (n - 1) - 1_500 for n in range(1, duree + 1)]
        flux = [-(90_000 - prime)] + gains
        print(f"{nom:28s} VAN {npv(flux, taux):7.0f} €   TRI {100 * irr(flux):5.1f} %")

    projet("référence")
    projet("prime de 20 000 €", prime=20_000)
    projet("gaz : +2 % par an", hausse=0.02)
    projet("gaz : -3 % par an", hausse=-0.03)
    projet("arrêt du site après 7 ans", duree=7)
    projet("taux de 12 %", taux=0.12)
    projet("arrêt du site après 5 ans", duree=5)

Sortie réelle :

.. code-block:: text

    référence                    VAN   46952 €   TRI  15.8 %
    prime de 20 000 €            VAN   66952 €   TRI  21.6 %
    gaz : +2 % par an            VAN   65081 €   TRI  17.9 %
    gaz : -3 % par an            VAN   24493 €   TRI  12.7 %
    arrêt du site après 7 ans    VAN   -6698 €   TRI   5.8 %
    taux de 12 %                 VAN   18974 €   TRI  15.8 %
    arrêt du site après 5 ans    VAN  -26117 €   TRI  -3.8 %

* **La durée pèse le plus.** Si le site s'arrête après 7 ans, le projet perd de l'argent à 8 %,
  alors que le temps de retour affiche toujours 5,6 ans.
* **Un prix du gaz qui baisse de 3 % par an** divise la VAN par deux, sans l'annuler.
* **Le taux demandé ne change pas le TRI**, seulement la VAN.
* **Un TRI négatif** veut dire que l'investissement n'est pas remboursé.

Coût du MWh économisé
=====================

L'annuité étale l'investissement sur sa durée de vie, intérêts compris. On obtient un coût par
MWh évité, à comparer au prix d'achat de l'énergie.

.. code-block:: python

    annuite = investissement * annual_capital_charge_ratio(taux, duree)
    print(f"Annuité de l'investissement : {annuite:.0f} €/an")
    print(f"Coût du MWh économisé       : {(annuite + 1_500) / 350:.1f} €/MWh")

Sortie réelle :

.. code-block:: text

    Annuité de l'investissement : 10515 €/an
    Coût du MWh économisé       : 34.3 €/MWh

Économiser un MWh coûte 34,3 € ; l'acheter en coûte 50. Le projet reste rentable tant que le gaz
dépasse 34,3 €/MWh en moyenne.

.. _rentabilite_durees_differentes:

Comparer deux équipements de durées de vie différentes
======================================================

Le prix d'achat ne suffit pas : il faut comparer les coûts **annuels**. Exemple publié (Towler et
Sinnott, ex. 9.6) : un échangeur en acier carbone à remplacer tous les 5 ans, ou en inox tous les
10 ans, à 12 %.

.. code-block:: python

    for nom, prix, vie in (("acier carbone", 140_000, 5), ("inox 304", 182_000, 10)):
        print(f"{nom:13s} {prix} $, {vie:2d} ans : {prix * annual_capital_charge_ratio(0.12, vie):.0f} $/an")
    seuil = 140_000 * annual_capital_charge_ratio(0.12, 5) / annual_capital_charge_ratio(0.12, 10)
    print(f"L'inox reste préférable jusqu'à {seuil:.0f} $")

Sortie réelle :

.. code-block:: text

    acier carbone 140000 $,  5 ans : 38837 $/an
    inox 304      182000 $, 10 ans : 32211 $/an
    L'inox reste préférable jusqu'à 219440 $

L'inox coûte 30 % de plus à l'achat et 17 % de moins par an.

Cas refusés
===========

.. code-block:: python

    from Facture.ProjectEconomics import ProjectEconomicsError
    remplacement = list(flux)
    remplacement[8] -= 30_000        # échangeur à remplacer en année 8
    essais = {
        "gros remplacement en année 8": lambda: irr(remplacement),
        "gain annuel nul": lambda: simple_payback(90_000, 0),
        "investissement oublié": lambda: irr(flux[1:]),
        "taux saisi -100 %": lambda: npv(flux, -1),
    }
    for nom, essai in essais.items():
        try:
            print(nom, essai())
        except ProjectEconomicsError as e:
            print(f"{nom} : {e}")
    print(f"VAN avec le remplacement : {npv(remplacement, taux):.0f} €")

Sortie réelle :

.. code-block:: text

    gros remplacement en année 8 : les flux changent 3 fois de signe : le TRI peut ne pas être unique, la dichotomie n'en rendrait qu'un — utiliser la VAN
    gain annuel nul : flux annuel 0.0 ≤ 0 : l'investissement n'est jamais remboursé
    investissement oublié : les flux ne changent jamais de signe : le TRI n'existe pas
    taux saisi -100 % : taux d'actualisation -1.0 invalide : il doit être fini et > -1 (-100 %)
    VAN avec le remplacement : 30744 €

**Le TRI est refusé quand les flux changent plusieurs fois de signe**, par exemple avec un gros
remplacement en cours de vie : plusieurs taux peuvent alors annuler la VAN. Décidez sur la VAN,
qui reste calculable.

Pièges
======

* **Le taux est une fraction.** ``npv(flux, 8)`` est accepté et compte 800 % : la VAN tombe à
  −88 000 € au lieu de 46 952 €, sans message.
* **La fonction VAN d'Excel actualise aussi l'année 0.** Avec tous les flux dans la plage, elle
  rend 43 474 € au lieu de 46 952 €. Dans Excel, sortez l'investissement de la plage et
  ajoutez-le à part.
* **Le temps de retour brut ignore la durée de vie** et tout ce qui se passe après le
  remboursement. Il sert à trier, pas à décider.
* **Ne mélangez pas les euros.** Si les gains suivent l'inflation, le taux doit l'inclure ; s'ils
  sont en euros d'aujourd'hui, prenez un taux hors inflation.
* **Impôts et amortissement ne sont pas calculés.** Pour un résultat après impôt, mettez des flux
  déjà nets d'impôt.
* **Les gains tombent en fin d'année**, à partir de l'année 1. Pour des travaux étalés sur deux
  ans, mettez un flux négatif en année 0 et en année 1.

Contrôle
========

.. code-block:: python

    # Towler & Sinnott (2022), ch. 9
    ex94 = [-100, 50, 43.70, 46.22, 43.53, 41.92, 41.92, 40.71, 39.50, 39.50, 39.50]   # M$
    print(f"Ex. 9.4  VAN à 12 % : {npv(ex94, 0.12):.2f} M$ (publié 146,40)")
    print(f"Ex. 9.4  TRI        : {100 * irr(ex94):.2f} % (publié 44,35)")
    print(f"Ex. 9.3  retour     : {simple_payback(1_250_000, 476_500):.2f} ans")
    print(f"Ex. 9.6  annuité    : {annual_capital_charge_ratio(0.12, 5):.3f} (publié 0,277)")
    print(f"Tab. 9.3 15 %, 10 ans : {annual_capital_charge_ratio(0.15, 10):.3f} (publié 0,199)")

Sortie réelle :

.. code-block:: text

    Ex. 9.4  VAN à 12 % : 146.40 M$ (publié 146,40)
    Ex. 9.4  TRI        : 44.35 % (publié 44,35)
    Ex. 9.3  retour     : 2.62 ans
    Ex. 9.6  annuité    : 0.277 (publié 0,277)
    Tab. 9.3 15 %, 10 ans : 0.199 (publié 0,199)

.. admonition:: Validation : Towler et Sinnott 2022, ch. 9, relu
   :class: validation

   **Source** : G. Towler et R. Sinnott, *Chemical Engineering Design*, 3ᵉ éd., 2022 : ex. 9.3
   p. 317, ex. 9.4 p. 320, table 9.3 et ex. 9.6 p. 323 à 325.

   **Montage** : flux de l'ex. 9.4 recopiés du tableau du livre (100 M$ investis, 10 ans).

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Ex. 9.4, VAN à 12 % (M$)
        - 146,40
        - 146,40
        - 0
      * - Ex. 9.4, TRI (%)
        - 44,35
        - 44,35
        - 0
      * - Ex. 9.3, temps de retour (ans)
        - 2,62
        - 2,62
        - 0
      * - Ex. 9.6, acier carbone ($/an)
        - 38 780
        - 38 837
        - +0,1 %
      * - Ex. 9.6, inox 304 ($/an)
        - 32 210
        - 32 211
        - 0

   **Ce que disent les chiffres.** L'écart de 0,1 % vient du livre, qui arrondit le facteur
   d'annuité à 0,277 avant de multiplier.

   **Conclusion.** Les quatre fonctions sont contrôlées sur des cas publiés. Les montants de
   l'exemple du compresseur sont des hypothèses, pas des références de prix.

Pour aller plus loin
====================

* :doc:`principe` : calculer la prime CEE à déduire de l'investissement.
* :doc:`../009-pv-solaire/index` : le bilan d'une installation photovoltaïque donne déjà le temps
  de retour et le TRI.
* :doc:`../010-achat-energie/index` : trouver le prix réel de l'énergie évitée.
* :doc:`../007-ipmvp/index` : vérifier les économies une fois les travaux faits.
