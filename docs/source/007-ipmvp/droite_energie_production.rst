.. _droite_energie_production:

Droite énergie-production et CUSUM
==================================

.. figure:: ../images/scene_audit_droite_de_chauffage_et_cusum_beggs_2002_ex_4_4.svg
   :alt: Scène PyqtSimulator : droite de chauffage d'un immeuble de bureaux
   :align: center
   :width: 385px

   La scène livrée : le gaz d'un immeuble de bureaux, 17 mois de référence et 27 mois de suivi.

À quoi ça sert
--------------

La consommation d'un site suit sa production ou le froid extérieur. ``EnergyProductionLine`` trace cette droite sur une
période de référence, puis répond à trois questions :

* **Que consomme le site à l'arrêt ?** C'est le **talon**, la constante de la droite.
* **Que coûte une tonne de plus ?** C'est la pente.
* **Ai-je économisé depuis ?** C'est l'écart entre la droite et la consommation réelle, mois après mois.

Le **CUSUM** est la somme de ces écarts depuis le début. Quand il descend, le site consomme moins que prévu. Le mois où sa
pente change indique quand la dérive ou l'économie a commencé.

Exemple : une usine, un an avant et un an après travaux
-------------------------------------------------------

24 mois de gaz (MWh) et de production (tonnes). Les 12 premiers servent de référence :

.. code-block:: python

   import contextlib
   import io
   from IPMVP import EnergyProductionLine

   tonnes = [410, 385, 450, 430, 395, 460, 440, 210, 425, 455, 435, 360,       # référence
             420, 390, 445, 435, 400, 455, 430, 220, 430, 450, 440, 350]       # après travaux
   gaz = [331, 322, 352, 345, 322, 364, 349, 225, 337, 358, 349, 303,
          312, 295, 322, 318, 301, 330, 316, 205, 315, 327, 321, 275]

   def ajuster(**reglages):
       d = EnergyProductionLine.Object()
       d.energy, d.variables = gaz, {"tonnes": tonnes}
       d.baseline_count, d.energy_unit = 12, "MWh"
       for nom, valeur in reglages.items():
           setattr(d, nom, valeur)
       with contextlib.redirect_stdout(io.StringIO()):      # le calcul imprime ses étapes
           d.calculate()
       return d

   d = ajuster()
   print(d.equation)
   print("verdict :", d.verdict, f"(R² {d.R2:.3f}, CV(RMSE) {100*d.CV_RMSE:.1f} %)")
   print(d.message)
   print(f"économie : {d.savings:.0f} MWh ± {d.savings_uncertainty:.0f} (confiance 80 %)")

Sortie réelle :

.. code-block:: text

   E (MWh) = 109,252 + 0,545 × tonnes
   verdict : conforme (R² 0.995, CV(RMSE) 0.8 %)
   Talon 109,252 MWh par période.
   économie : 325 MWh ± 18 (confiance 80 %)

* **Talon** : 109 MWh par mois, soit un tiers de la consommation d'un mois normal, même sans produire.
* **Pente** : 0,545 MWh par tonne.
* **Économie** : 325 MWh sur un an, bien plus que sa précision de 18 MWh. Elle est démontrée.

Lire le CUSUM
-------------

.. code-block:: python

   print(d.series[["reel", "modele", "ecart", "cusum"]].iloc[[0, 5, 11, 12, 15, 19, 23]].round(1))

Sortie réelle :

.. code-block:: text

        reel  modele  ecart  cusum
   1   331.0   332.7   -1.7   -1.7
   6   364.0   360.0    4.0    1.6
   12  303.0   305.5   -2.5   -0.0
   13  312.0   338.2  -26.2  -26.2
   16  318.0   346.3  -28.3 -111.1
   20  205.0   229.2  -24.2 -216.3
   24  275.0   300.0  -25.0 -325.5

Le CUSUM reste proche de zéro pendant la référence, puis perd environ 27 MWh chaque mois. L'économie est donc régulière et
date du premier mois après travaux. ``d.series`` contient toute la série, prête à tracer.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Attribut
     - Défaut
     - Rôle
   * - ``energy``
     - à saisir
     - Consommations, une par période
   * - ``variables``
     - à saisir
     - ``{'nom': [valeurs]}``, une ou plusieurs variables, ou une seule liste
   * - ``baseline_count``
     - ``None``
     - Nombre de périodes de référence, en tête de série. Vide : toutes, sans suivi.
   * - ``production``
     - ``None``
     - Production totale, pour la consommation spécifique quand il y a plusieurs variables
   * - ``imposed_intercept``
     - ``None``
     - Constante imposée au lieu d'être estimée ; aucun talon n'est alors annoncé
   * - ``confidence``
     - ``0.8``
     - Niveau de confiance de la précision de l'économie
   * - ``energy_unit``
     - ``''``
     - Libellé repris dans les textes ; aucune conversion n'est faite

Autres résultats : ``slopes`` et ``t_by_variable`` (par variable), ``specific_consumption``, ``cusum_final``, ``cusum_max``
et ``cusum_max_period``.

**Verdict.** Le modèle est conforme si R² dépasse 0,75, si CV(RMSE) reste sous 0,20 et si chaque coefficient est
significatif (t de Student). Sinon, ni talon ni économie ne sont annoncés.

Variante : ajouter le chauffage
-------------------------------

Un autre atelier chauffe aussi ses locaux. La production seule n'explique pas tout :

.. code-block:: python

   # variante : une variable, puis deux
   gaz_atelier = [337.9, 314.4, 345.7, 321.3, 284.9, 315.2, 301.0, 177.5, 298.6, 328.6, 340.6, 304.2]
   dju = [420, 380, 310, 190, 80, 10, 0, 0, 40, 170, 320, 410]

   for variables in ({"tonnes": tonnes[:12]}, {"tonnes": tonnes[:12], "DJU": dju}):
       d = ajuster(energy=gaz_atelier, variables=variables, baseline_count=None)
       print(d.equation)
       print(f"   {d.verdict} ; R² {d.R2:.3f}")
       print(f"   {d.message}")

Sortie réelle :

.. code-block:: text

   E (MWh) = 70,2053 + 0,582376 × tonnes
      NON CONFORME : |t| de la constante 1,86 < 2,23 ; R² 0.800
      Pas de talon annoncé : le modèle est non conforme.
   E (MWh) = 60,6089 + 0,549075 × tonnes + 0,118812 × DJU
      conforme ; R² 0.998
      Talon 60,6089 MWh par période.

Avec les degrés-jours, le modèle devient conforme et le talon apparaît : 61 MWh par mois, au lieu des 70 MWh non
significatifs de la première droite.

Cas refusés
-----------

.. code-block:: python

   essais = [
       ("un mois manquant", dict(energy=gaz[:-1])),
       ("référence trop courte", dict(baseline_count=2)),
       ("production constante", dict(variables={"tonnes": [400] * 24})),
       ("deux fois la même variable", dict(variables={"tonnes": tonnes, "kg": [1000 * t for t in tonnes]})),
   ]
   for nom, reglages in essais:
       try:
           ajuster(**reglages)
           print(nom, ": accepté")
       except ValueError as e:
           print(f"{nom} : {e}")

Sortie réelle :

.. code-block:: text

   un mois manquant : « tonnes » : 24 valeurs pour 23 consommations (décimales : point, pas virgule)
   référence trop courte : 2 périodes de référence pour 2 coefficients : aucun degré de liberté
   production constante : variable « tonnes » constante sur la période de référence
   deux fois la même variable : variables colinéaires : leurs pentes ne sont pas séparables

Pièges
------

* **Corrélation n'est pas cause.** Un modèle conforme peut reposer sur une variable qui suit la vraie par hasard.
* **Extrapolation.** Un mois de suivi hors de la plage de référence est signalé dans ``message``. Méfiez-vous alors du
  résultat.
* **Aucun mois aberrant n'est retiré.** Corrigez les relevés décalés (facture sur 35 jours, par exemple) avant le calcul.
* **Mois supposés indépendants** : la corrélation d'un mois sur l'autre n'est pas testée.

Dans PyqtSimulator
------------------

Le nœud **« Droite énergie-production »** (op 804) est autonome : saisissez les listes dans ses champs, avec un point
décimal.

Scènes livrées : :doc:`../interface/scenes/audit_droite_de_chauffage_et_cusum_beggs_2002_ex_4_4` et
:doc:`../interface/scenes/audit_droite_non_conforme_36_mois_donnees_algerie_thermies`.

.. admonition:: Validation : Beggs 2002, exemple 4.4 et tableau 4.9, p. 68-70
   :class: validation

   Valeurs reprises du test ``test/Reference/test_vb151_droite_rentabilite_actions.py`` de la bibliothèque.

   .. list-table::
      :header-rows: 1
      :widths: 52 18 18 12

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - Pente (kWh par degré-jour)
        - 427,16
        - 427,157
        - 0
      * - Constante (kWh par mois)
        - 7 744,7
        - 7 744,71
        - 0
      * - CUSUM du 44\ :sup:`e` mois (kWh)
        - −68 910
        - −68 910
        - 0

   Les 44 valeurs du CUSUM sont retrouvées à 1 kWh près.

   **Non validé** : la précision de l'économie, que Beggs ne publie pas, et le cas à plusieurs variables, sans exemple publié.

Voir aussi
----------

* :doc:`mesure_economies` : la démarche IPMVP complète, avec incertitude ;
* :doc:`modeles_mathematiques` : les formules de la régression ;
* :doc:`../010-achat-energie/rentabilite_actions` : retour, VAN et TRI d'une action.
