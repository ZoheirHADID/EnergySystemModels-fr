.. _retards_mesure:

Retards d'un réseau et d'une sonde
==================================

À quoi ça sert
--------------

Savoir **quand** un changement se voit, et ce qu'une mesure en retard fausse. Deux retards s'ajoutent :

* le **transport** : l'eau met du temps à parcourir le tuyau. Classe ``PlugFlowDelay`` ;
* la **sonde** : elle se réchauffe progressivement, surtout dans un doigt de gant. Classe ``FirstOrderLag``.

On s'en sert pour lire un essai sur site, choisir une sonde, estimer l'erreur d'un compteur ou régler une régulation.

Exemple : un départ qui passe de 50 à 70 °C
-------------------------------------------

Le tuyau fait 200 m en DN 50. La sonde est au bout, avec une constante de temps de 40 s.

.. code-block:: python

   import math
   from ThermodynamicCycles.Signals.dynamics import FirstOrderLag, PlugFlowDelay

   def essai_echelon(debit_m3h, longueur_m=200.0, diametre_m=0.0525, sonde_s=40.0, duree_s=1800, pas_s=1):
       """Le départ passe de 50 à 70 °C à t = 0. Température de l'eau et mesure, au bout du tuyau."""
       tuyau = PlugFlowDelay(volume_m3=math.pi / 4 * diametre_m ** 2 * longueur_m, hold="backward")
       sonde = FirstOrderLag(tau_s=sonde_s)
       tuyau.update(0, 50.0, debit_m3h / 3600)          # au départ : tuyau et sonde à 50 °C
       sonde.update(0, 50.0)
       eau, mesure = [50.0], [50.0]
       for t in range(pas_s, duree_s + 1, pas_s):
           eau.append(tuyau.update(t, 70.0, debit_m3h / 3600))
           mesure.append(sonde.update(t, eau[-1]))
       return eau, mesure, tuyau.delay_s

   def premier(valeurs, seuil):
       return next(t for t, v in enumerate(valeurs) if v >= seuil)

   eau, mesure, transport = essai_echelon(debit_m3h=5.0)
   print(f"temps de transport       {transport:.0f} s")
   print(f"l'eau à 70 °C arrive à   {premier(eau, 69.9)} s")
   print(f"la mesure atteint 69 °C  {premier(mesure, 69.0)} s")

Sortie réelle :

.. code-block:: text

   temps de transport       312 s
   l'eau à 70 °C arrive à   312 s
   la mesure atteint 69 °C  431 s

L'eau chaude arrive après 5 minutes. Il faut encore 2 minutes pour que la sonde soit à 1 K de la bonne valeur. Un relevé fait
avant 7 minutes est faux.

.. figure:: ../images/013_retards_echelon_tuyau_sonde.svg
   :alt: Réponse à un échelon de 50 à 70 °C : départ, eau au bout du tuyau et mesure de la sonde
   :align: center
   :width: 520px

   Même essai que ci-dessus, à 5 m³/h. Le départ passe à 70 °C à t = 0 ; l'eau au bout du tuyau (``PlugFlowDelay``)
   reste à 50 °C pendant le temps de transport puis passe à 70 °C d'un coup, à 312 s. La sonde (``FirstOrderLag``,
   40 s) ne part qu'à ce moment et atteint 69 °C à 431 s : les deux valeurs imprimées par l'exemple. Le retard de
   transport décale la courbe, la constante de temps l'arrondit.

**Dans l'interface** : le nœud tuyau droit et le nœud capteur emploient ces deux classes. En Python, ce sont les options
``transport_delay = True`` de ``StraightPipe`` et ``time_constant_s`` du capteur (:doc:`../002-thermodynamic_cycles/capteur_signaux`).
La convention ``hold`` décrite plus bas s'y saisit dans ``transport_hold``.

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Paramètre
     - Ce qu'il change
   * - ``volume_m3``
     - Volume d'eau entre les deux points. Le retard vaut ce volume divisé par le débit.
   * - ``tau_s``
     - Constante de temps de la sonde : temps pour faire 63 % de l'écart. Donnée du fabricant, ou mesurée sur site.
   * - ``hold``
     - ``"backward"`` pour des données enregistrées : la valeur lue à ``t`` couvre le pas qui vient de finir.
       ``"forward"`` (défaut) pour une commande : elle s'applique à partir de ``t``.
   * - ``t`` dans ``update``
     - Temps en secondes, ou date. Avec ``None``, le calcul est permanent : aucun retard.

Variante : débit variable, puis compteur d'énergie
--------------------------------------------------

.. code-block:: python

   # variante 1 : pompe à vitesse variable
   for debit in (5.0, 2.5, 1.0):
       eau, mesure, transport = essai_echelon(debit, duree_s=3600)
       print(f"{debit:.1f} m³/h : la mesure atteint 69 °C après {premier(mesure, 69.0) / 60:.0f} min")

   # variante 2 : compteur d'énergie, eau froide à 10 °C, puisages d'eau chaude à 60 °C
   def energie_comptee(puisage_s, sonde_s, arret_s=600, nombre=20):
       """Part de l'énergie réelle vue par un compteur dont la sonde chaude a un retard. Entre deux puisages, le tuyau
       revient à 10 °C."""
       sonde, reelle, comptee, t = FirstOrderLag(sonde_s), 0.0, 0.0, 0
       sonde.update(0, 10.0)
       for _ in range(nombre):
           for duree, T, debit in ((puisage_s, 60.0, 1.0), (arret_s, 10.0, 0.0)):
               for _ in range(duree):
                   t += 1
                   reelle += debit * (T - 10.0)
                   comptee += debit * (sonde.update(t, T) - 10.0)
       return comptee / reelle

   for sonde_s in (5, 20):
       parts = "   ".join(f"{puisage} s : {100 * energie_comptee(puisage, sonde_s):.0f} %" for puisage in (30, 120, 600))
       print(f"sonde de {sonde_s:2d} s, énergie comptée pour un puisage de   {parts}")

Sortie réelle :

.. code-block:: text

   5.0 m³/h : la mesure atteint 69 °C après 7 min
   2.5 m³/h : la mesure atteint 69 °C après 12 min
   1.0 m³/h : la mesure atteint 69 °C après 28 min
   sonde de  5 s, énergie comptée pour un puisage de   30 s : 85 %   120 s : 96 %   600 s : 99 %
   sonde de 20 s, énergie comptée pour un puisage de   30 s : 49 %   120 s : 84 %   600 s : 97 %

* **Débit** : à 1 m³/h, il faut attendre 28 minutes. Un régulateur réglé à plein débit peut osciller à bas débit.
* **Compteur** : avec une sonde de 20 s, un puisage de 30 s n'est compté qu'à moitié. C'est un cas défavorable : la sonde
  repart de 10 °C à chaque fois. Sur des usages courts, choisissez une sonde rapide, en contact direct avec l'eau.

Cas limites
-----------

.. code-block:: python

   def essai(nom, calcul):
       try:
           print(nom, ":", calcul())
       except Exception as exc:
           print(f"{nom} : {str(exc)[:110]}")

   def deux_pas(retard, t, *debit):
       """20 °C à 10 s, puis 70 °C à l'instant t."""
       retard.update(10, 20.0, *debit)
       return retard.update(t, 70.0, *debit)

   essai("temps qui recule", lambda: deux_pas(FirstOrderLag(30.0), 0))
   essai("secondes puis date", lambda: deux_pas(FirstOrderLag(30.0), "2026-01-01 00:00:20"))
   essai("convention inconnue", lambda: deux_pas(PlugFlowDelay(1.0, hold="milieu"), 20, 0.01))

   essai("constante de temps négative", lambda: deux_pas(FirstOrderLag(-30.0), 20))
   essai("volume négatif", lambda: deux_pas(PlugFlowDelay(-1.0), 20, 0.01))
   essai("une mesure manquante", lambda: FirstOrderLag(30.0).update(10, math.nan))

   # une série à trou : on saute la mesure absente, le calcul reprend à la suivante
   sonde = FirstOrderLag(30.0)
   valeurs = [sonde.update(t, x) for t, x in ((0, 20.0), (10, math.nan), (20, 70.0), (30, 70.0)) if math.isfinite(x)]
   print("série sans la mesure absente :", [round(v, 1) for v in valeurs])

Sortie réelle :

.. code-block:: text

   temps qui recule : FirstOrderLag : le temps recule (-10 s) ; appeler reset()
   secondes puis date : FirstOrderLag : horodatage en date apres un horodatage en secondes
   convention inconnue : PlugFlowDelay : tenue 'milieu' inconnue (attendu forward ou backward)
   constante de temps négative : FirstOrderLag : tau_s >= 0 requis, recu -30.0
   volume négatif : PlugFlowDelay : volume_m3 >= 0 requis, recu -1.0
   une mesure manquante : FirstOrderLag : entree nan a l'instant 10
   série sans la mesure absente : [20.0, 44.3, 51.6]

Une constante de temps ou un volume négatif est refusé ; zéro supprime le retard. Une valeur manquante (``nan``) arrête le
calcul et donne l'instant : complétez la série avant le calcul, ou sautez ce pas.

Pièges
------

* **Oublier ``hold="backward"`` sur des mesures.** Avec la valeur par défaut, la sortie a un pas de retard en trop. Avec des
  données horaires, c'est une heure.
* **Pas trop long.** La sortie du tuyau change à un instant multiple du pas. Prenez au plus un dixième du retard.
* **Pas de perte thermique ni de mélange.** L'eau arrive à sa température de départ, d'un seul coup. En réalité, le tuyau
  absorbe de la chaleur et le front s'étale. Pour les pertes, voir :doc:`../004-hydraulic/temperatures_reseau`.
* **Débit nul ou inversé.** Le contenu du tuyau reste figé. Un débit négatif est traité comme nul, avec un
  avertissement.

Contrôle : définition d'ASHRAE et calculs à la main
---------------------------------------------------

.. code-block:: python

   # 1. définition d'ASHRAE : 63,2 % de l'écart après une constante de temps
   for pas in (40, 1):
       sonde = FirstOrderLag(40.0)
       sonde.update(0, 0.0)
       for t in range(pas, 41, pas):
           part = sonde.update(t, 100.0)
       print(f"sonde, pas de {pas} s : {part:.1f} %")

   # 2. débit qui baisse de 5 à 1 m³/h en 600 s : le volume entré vaut q0 t - a t² / 2
   volume, q0, a = math.pi / 4 * 0.0525 ** 2 * 200, 5 / 3600, 4 / 3600 / 600
   print(f"arrivée, à la main : {(q0 - math.sqrt(q0 ** 2 - 2 * a * volume)) / a:.1f} s")
   tuyau = PlugFlowDelay(volume, hold="backward")
   tuyau.update(0, 50.0, q0)
   arrivee = next(t for t in range(1, 601) if tuyau.update(t, 70.0, q0 - a * (t - 0.5)) > 60)
   print(f"arrivée, modèle : {arrivee} s")

   # 3. compteur : part comptée = 1 - (tau / T) (1 - exp(-T / tau))
   for puisage in (30, 120):
       exact = 1 - 20 / puisage * (1 - math.exp(-puisage / 20))
       print(f"puisage {puisage} s, à la main : {100 * exact:.1f} %")
       print(f"puisage {puisage} s, modèle : {100 * energie_comptee(puisage, 20):.1f} %")

Sortie réelle :

.. code-block:: text

   sonde, pas de 40 s : 63.2 %
   sonde, pas de 1 s : 63.2 %
   arrivée, à la main : 441.9 s
   arrivée, modèle : 442 s
   puisage 30 s, à la main : 48.2 %
   puisage 30 s, modèle : 49.5 %
   puisage 120 s, à la main : 83.4 %
   puisage 120 s, modèle : 83.8 %

.. admonition:: Validation : ASHRAE 2021 et calculs à la main
   :class: validation

   **Source** : *ASHRAE Handbook Fundamentals* (SI) 2021, ch. 7, p. 7.2 : la constante de temps est le temps mis pour atteindre
   63,2 % de la valeur finale après un échelon. Les autres valeurs attendues sont calculées à la main.
   **Montage** : code ci-dessus, pas de 1 s sauf mention contraire.

   .. list-table::
      :header-rows: 1
      :widths: 46 18 18 18

      * - Grandeur
        - Attendu
        - Modèle
        - Écart
      * - Sonde après une constante de temps, pas de 40 s
        - 63,2 %
        - 63,2 %
        - 0
      * - Sonde après une constante de temps, pas de 1 s
        - 63,2 %
        - 63,2 %
        - 0
      * - Arrivée de l'eau, débit variable
        - 441,9 s
        - 442 s
        - moins d'un pas
      * - Énergie comptée, puisage de 30 s
        - 48,2 %
        - 49,5 %
        - +1,3 point
      * - Énergie comptée, puisage de 120 s
        - 83,4 %
        - 83,8 %
        - +0,4 point

   **Ce que disent les chiffres.** La réponse de la sonde ne dépend pas du pas. Le transport reste juste quand le débit varie.
   L'écart sur le compteur vient du pas de 1 s : l'énergie est additionnée avec la mesure de fin de pas.

   **Conclusion.** Les deux lois sont validées. Aucune mesure sur un vrai tuyau ou une vraie sonde n'est comparée ici : le
   mélange et l'inertie du tuyau ne sont pas représentés.

Voir aussi
----------

- :doc:`regulation_pid` — régler un PI à partir du retard et de la constante de temps ;
- :doc:`series_chronologiques` — rejouer des mesures ;
- :doc:`../002-thermodynamic_cycles/capteur_signaux` — le capteur.
