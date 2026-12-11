.. _equilibrage_reseau:

Équilibrer un réseau : réglage des vannes TA
============================================

``TAValveOptim`` calcule le nombre de tours à donner à **toutes** les vannes
d'équilibrage TA d'un réseau pour que chaque circuit reçoive son débit. Il donne
aussi la pression que la pompe fournit en trop.

Servez-vous-en pour préparer un équilibrage sur plan, ou pour chiffrer ce qu'une
pompe surdimensionnée coûte. Pour une vanne seule, voir :doc:`TA_valve`. Pour
calculer les débits sans chercher de réglage, voir :doc:`resolution_circuit`.

**Il conseille, il ne règle pas.** Après le calcul, les vannes du réseau sont
remises à leur réglage de départ.

Exemple : trois circuits de chauffage
-------------------------------------

Une pompe alimente trois circuits en eau à 60 °C. Toutes les vannes sont grandes
ouvertes, à 4 tours.

.. code-block:: python

   from ThermodynamicCycles.Hydraulic.network import (
       HydraulicNetwork, KvElement, PipeElement, PumpElement, TAValveElement)
   from ThermodynamicCycles.Hydraulic.TAValveOptim import (
       PartnerValve, TAValveOptim, ValveTarget)

   # circuit : (distance m, débit visé m3/h, Kv des émetteurs)
   CIRCUITS = {
       "Bureaux":    (30.0, 4.0, 10.0),
       "Atelier":    (80.0, 6.0, 14.0),
       "Vestiaires": (150.0, 3.0, 8.0),
   }

   def reseau(circuits=CIRCUITS, vanne_principale=False):
       net = HydraulicNetwork(fluid="water", T_K=273.15 + 60, P_ref=2e5)
       net.add_node("retour", fixed_pressure=2e5)
       net.add_node("départ")
       # courbe de pompe : débit m3/h, hauteur m, rendement
       pompe = PumpElement([2, 13, 26], [14.0, 13.0, 10.0], Y_eta=[0.35, 0.70, 0.60],
                           omega=50.0, omega_ref=50.0)
       tete = [pompe, KvElement(40.0, name="chaudière")]
       principale = None
       if vanne_principale:
           tete.append(TAValveElement("STAF-DN65", 8.0))
           principale = PartnerValve("Principale", "tête", tete[-1])
       net.add_branch("tête", "retour", "départ", tete)
       cibles = []
       for nom, (distance, debit, kv) in circuits.items():
           vanne = TAValveElement("STAD-DN40", 4.0)
           # aller et retour, tube de 41,8 mm intérieur, rugosité 0,046 mm
           net.add_branch(nom, "départ", "retour", [
               PipeElement(2 * distance, 0.0418, 0.046e-3), KvElement(kv), vanne])
           cibles.append(ValveTarget(nom, nom, vanne, debit / 3600 * net.rho))
       return net, cibles, principale, pompe

   def tableau(net, rapport):
       print("circuit      visé   avant   après   tours   vanne kPa   remarque")
       for nom, v in rapport["valves"].items():
           q = lambda m: m / net.rho * 3600
           print(f"{nom:11s} {q(v['target']):5.2f} {q(v['current_flow']):7.2f} "
                 f"{q(v['flow']):7.2f} {v['turns']:7.1f} {v['dp_Pa'] / 1000:11.1f}   "
                 f"{v['limit'] or ''}")

   net, cibles, _, _ = reseau()
   rapport = TAValveOptim(net, cibles).optimize()
   tableau(net, rapport)
   print("circuit défavorisé :", rapport["index"])
   print(f"pression en trop   : {rapport['excess_head_Pa'] / 1000:.1f} kPa")

Sortie :

.. code-block:: text

   circuit      visé   avant   après   tours   vanne kPa   remarque
   Bureaux      4.00    7.15    3.98     1.3        88.3
   Atelier      6.00    6.23    5.94     2.6        35.5
   Vestiaires   3.00    4.33    3.05     1.1        67.9
   circuit défavorisé : Atelier
   pression en trop   : 26.2 kPa

* **Avant**, les bureaux, proches de la pompe, prennent près de deux fois leur
  débit.
* **Après**, les trois débits sont tenus à 2 % près. L'écart restant vient de
  l'arrondi au dixième de tour.
* **L'atelier est le circuit défavorisé**, pas les vestiaires, pourtant presque
  deux fois plus loin : c'est la perte de charge au débit visé qui compte, pas la distance.
* **Il reste 26 kPa en trop**, même sur la vanne la moins fermée. Cette pression
  est payée par la pompe et perdue dans les vannes.

.. figure:: ../images/004_equilibrage_point_fonctionnement.svg
   :alt: Courbe de la pompe et courbes du réseau avant et après réglage des vannes TA
   :align: center
   :width: 520px

   Courbe de la pompe à 50 Hz et courbe du réseau, vannes à 4 tours puis aux tours
   conseillés (1,3 / 2,6 / 1,1). Le point de fonctionnement passe de 17,72 m³/h
   sous 12,14 m à 12,97 m³/h sous 13,01 m : 12,97 m³/h est la somme de la colonne
   « après » du tableau (3,98 + 5,94 + 3,05). Fermer les vannes remonte la courbe
   du réseau ; la puissance à l'arbre baisse de 791 à 646 W parce que le débit
   total baisse, pas parce que la pression en trop disparaît.

Personnaliser
-------------

.. list-table::
   :header-rows: 1
   :widths: 24 18 58

   * - Paramètre
     - Défaut
     - Rôle
   * - ``partner``
     - aucun
     - vanne principale, commune à tous les circuits : elle reprend la pression
       en trop
   * - ``speed_pumps``
     - aucune
     - liste des pompes à vitesse variable dont on cherche la vitesse
   * - ``speed_range``
     - de 0,1 à 1
     - rapports de vitesse permis ; à régler sur le minimum du variateur
   * - ``tolerance``
     - un pour cent
     - écart au débit visé sous lequel un circuit est dit équilibré
   * - ``turn_step``
     - un dixième de tour
     - pas du volant ; ``None`` supprime l'arrondi
   * - ``dp_min``
     - 3 000 Pa
     - perte minimale d'une vanne, pour que le débit y soit mesurable
   * - ``criterion``
     - ``'proportional'``
     - partage du manque quand la pression ne suffit pas ; autre choix :
       ``'least_squares'``

Variante : où faire passer la pression en trop
----------------------------------------------

Trois solutions donnent les mêmes débits. Seule la dernière économise de
l'énergie par rapport à la première.

.. code-block:: python

   # variante : vannes seules, vanne principale, pompe à vitesse variable
   def bilan(titre, rapport):
       e = rapport["energy"]["recommended"]
       print(f"{titre:22s} écart max {100 * rapport['max_error']:.1f} %   "
             f"vannes de circuit {e['valve_loss_W']:4.0f} W   "
             f"arbre de pompe {e['pump_shaft_W']:4.0f} W")

   net, cibles, _, _ = reseau()
   bilan("vannes seules", TAValveOptim(net, cibles).optimize())

   net, cibles, principale, _ = reseau(vanne_principale=True)
   bilan("vanne principale", TAValveOptim(net, cibles, partner=principale).optimize())

   net, cibles, _, pompe = reseau()
   r = TAValveOptim(net, cibles, speed_pumps=[pompe], speed_range=(0.4, 1.0)).optimize()
   bilan("vitesse variable", r)
   print(f"vitesse conseillée : {50 * r['speed']['ratio']:.1f} Hz")
   print("tours :", {nom: round(v["turns"], 1) for nom, v in r["valves"].items()})

Sortie :

.. code-block:: text

   vannes seules          écart max 1.6 %   vannes de circuit  214 W   arbre de pompe  646 W
   vanne principale       écart max 0.7 %   vannes de circuit  121 W   arbre de pompe  645 W
   vitesse variable       écart max 0.9 %   vannes de circuit  124 W   arbre de pompe  511 W
   vitesse conseillée : 45.3 Hz
   tours : {'Bureaux': 1.6, 'Atelier': 4.0, 'Vestiaires': 1.4}

* **La vanne principale ne change pas la puissance de la pompe.** Elle déplace la
  perte et la rend lisible en un seul point.
* **Baisser la vitesse à 45,3 Hz économise 21 %** à l'arbre, à débits égaux.
* **Les vannes se règlent pour cette vitesse.** Ralentir la pompe en gardant les
  réglages du premier tableau retire 8 à 11 % de débit à chaque circuit.

.. figure:: ../images/004_equilibrage_reseau.svg
   :alt: Débits avant et après réglage, et puissance de pompe selon la solution
   :width: 100%
   :align: center

   À gauche, les débits avant et après réglage des vannes seules. À droite, la
   puissance à l'arbre de la pompe pour les trois solutions.

Cas limite : la pompe ne suffit pas
-----------------------------------

Les vestiaires demandent maintenant 7 m³/h. Aucun réglage ne tient tous les
débits ; il faut choisir qui manque.

.. code-block:: python

   # cas limite : débit hors de portée, deux façons de partager le manque
   demande = {**CIRCUITS, "Vestiaires": (150.0, 7.0, 8.0)}
   for critere in ("proportional", "least_squares"):
       net, cibles, _, _ = reseau(demande)
       r = TAValveOptim(net, cibles, criterion=critere).optimize()
       print("---", critere)
       tableau(net, r)
       print("équilibré :", r["balanced"], "| pompe à revoir :", r["pump_adjustment_advised"])

Sortie :

.. code-block:: text

   --- proportional
   circuit      visé   avant   après   tours   vanne kPa   remarque
   Bureaux      4.00    7.15    2.61     0.7       107.6
   Atelier      6.00    6.23    4.06     1.4        81.1
   Vestiaires   7.00    4.33    4.81     4.0         6.1   pression insuffisante
   équilibré : False | pompe à revoir : True
   --- least_squares
   circuit      visé   avant   après   tours   vanne kPa   remarque
   Bureaux      4.00    7.15    3.90     1.3        84.5
   Atelier      6.00    6.23    5.93     2.7        30.8
   Vestiaires   7.00    4.33    4.61     4.0         5.6   pression insuffisante
   équilibré : False | pompe à revoir : True

* ``proportional`` donne à tous **la même part** de leur débit, 65 à 69 % après
  arrondi des tours.
  C'est le réglage référencé de Fridmann : il prépare un relèvement de la pompe.
* ``least_squares`` sert les deux premiers et laisse tout le manque au dernier.
  Les vestiaires n'y perdent que 0,2 m³/h de plus.
* **Lisez « pompe à revoir » avant les tours.** Ici, c'est le tube des vestiaires
  ou la pompe qu'il faut changer.

Ce que le modèle refuse
-----------------------

.. code-block:: python

   # cas refusés
   net, cibles, _, _ = reseau()
   essais = {
       "vanne qui n'est pas TA": lambda: ValveTarget("x", "Bureaux", KvElement(10.0), 1.0),
       "débit visé nul": lambda: ValveTarget("x", "Bureaux", cibles[0].element, 0.0),
       "deux vannes, une branche": lambda: TAValveOptim(net, cibles + [ValveTarget(
           "bis", "Bureaux", TAValveElement("STAD-DN40", 2.0), 1.0)]).optimize(),
   }
   for cas, essai in essais.items():
       try:
           essai()
           print(cas, ": accepté")
       except ValueError as erreur:
           print(f"{cas} : {erreur}")

Sortie :

.. code-block:: text

   vanne qui n'est pas TA : TAValveOptim ne règle que des vannes TA ; 'x' est un KvElement
   débit visé nul : débit visé > 0 requis pour 'x', reçu 0.0
   deux vannes, une branche : deux vannes à régler dans la même branche : leur répartition est indéterminée

Dans l'interface
----------------

1. Ouvrez une scène qui contient des vannes TA, par exemple **File > Exemples >
   3 - Hydraulique > Regulation > Vannes 2 voies - debit variable**.
2. Sur chaque vanne TA, remplissez « Débit visé pour TAValveOptim ».
3. S'il y a une vanne commune, mettez son « Rôle dans TAValveOptim » à
   « Vanne principale ». Une seule est permise.
4. Posez le nœud « TAValveOptim (réglage des vannes TA) ». Il n'a pas de port :
   ne le reliez à rien.
5. Cliquez sur « Simuler », lisez « Réglages conseillés », puis reportez
   vous-même les tours dans les vannes.

Le même calcul sans ouvrir la fenêtre, sur cette scène telle qu'elle est livrée :

.. code-block:: python

   # la scène livrée, sans débit visé saisi
   import json
   from pathlib import Path
   import PyqtSimulator
   from energysystemmodels import adapters      # passerelle scène IHM -> calcul

   fichier = next(Path(PyqtSimulator.__file__).parent.rglob(
       "Vannes 2 voies - debit variable.json"))
   scene = json.loads(fichier.read_text(encoding="utf-8"))
   r = adapters.nodal_network.ta_valve_optim(adapters.legacy_scene_to_model(scene).model)
   for v in r["valves"].values():
       print(f"{v['title']} : visé {v['target_m3h']:.2f}, avant {v['current_flow_m3h']:.2f}, "
             f"après {v['flow_m3h']:.2f} m3/h, {v['turns']:.1f} tours  {v['limit'] or ''}")

Sortie :

.. code-block:: text

   Équilibrage terminal 1 : visé 4.52, avant 13.45, après 4.65 m3/h, 0.8 tours
   Équilibrage terminal 2 : visé 4.52, avant 4.23, après 4.49 m3/h, 2.5 tours
   Équilibrage terminal 3 : visé 4.52, avant 1.54, après 1.66 m3/h, 4.0 tours  pression insuffisante

Sans débit saisi, le nœud vise **1 m/s** dans le tuyau de chaque vanne. Ce n'est
pas votre débit de projet : ici, le terminal 3 ne peut pas l'atteindre.

Pièges
------

* **Un seul fonctionnement est traité.** Réglez toutes vannes de régulation
  ouvertes, au débit nominal.
* **« Pression insuffisante » avec une vanne principale** : la vanne principale est
  arrondie au dixième de tour le plus proche. Si l'arrondi la ferme un peu, le
  circuit défavorisé passe juste sous sa pression et reçoit ce message. Regardez
  l'écart de débit : s'il est sous 1 %, le réglage est bon. Ici, 4,3 tours sur la
  vanne principale laissent l'atelier à −0,7 % ; 4,4 tours le mettent à +0,9 %.
* **« Vanne trop grande »** : le réglage demandé est sous le premier point de la
  table du fabricant. Prenez un diamètre plus petit.
* **Sous un tour, un dixième de tour compte beaucoup.** Petitjean conseille de
  travailler entre 50 et 100 % d'ouverture (p. 47).
* **Débit visé en kg/s** dans ``ValveTarget``, en m³/h dans l'interface.
* **Puissance à l'arbre** : ni le moteur ni le variateur ne sont comptés, sauf si
  vous donnez leurs rendements à la pompe.

Contrôle : deux réseaux du manuel TA
------------------------------------

Le manuel de Petitjean donne deux réseaux équilibrés, avec la perte de charge de
chaque vanne. On les reconstruit et on laisse ``TAValveOptim`` trouver les
réglages.

.. code-block:: python

   # Petitjean 2000, fig. 3.5 p. 13 et fig. 5.7 p. 25 : pertes en kPa
   from math import sqrt

   def module(pompe, amont, terminaux, q=1.0, troncon=2.0):
       """Terminaux en parallèle, q m3/h chacun, 2 kPa par tronçon de collecteur."""
       kv = lambda debit, perte: debit / sqrt(perte / 100)
       net = HydraulicNetwork(fluid="water", T_K=288.15, P_ref=2e5)
       net.add_node("R", fixed_pressure=2e5)
       n, h = len(terminaux), pompe * 1000 / (net.rho * 9.80665)
       principale = TAValveElement("STAD-DN50", 4.0)
       net.add_node("N1")
       net.add_branch("tête", "R", "N1", [
           PumpElement([0.1, n * q, 2 * n * q], [h, h, h]), KvElement(kv(n * q, amont)), principale])
       cibles = []
       for i, perte in enumerate(terminaux, 1):
           if i > 1:
               net.add_node(f"N{i}")
               net.add_branch(f"tronçon {i}", f"N{i-1}", f"N{i}",
                              [KvElement(kv((n - i + 1) * q, troncon))])
           vanne = TAValveElement("STAD-DN25", 4.0)
           net.add_branch(f"c{i}", f"N{i}", "R", [KvElement(kv(q, perte)), vanne])
           cibles.append(ValveTarget(i, f"c{i}", vanne, q / 3600 * net.rho))
       return net, cibles, PartnerValve("principale", "tête", principale)

   def rejoue(titre, *donnees):
       net, cibles, principale = module(*donnees)
       r = TAValveOptim(net, cibles, partner=principale, turn_step=None).optimize()
       pertes = " / ".join(f"{v['dp_Pa'] / 1000:.2f}" for v in r["valves"].values())
       print(f"{titre} : vannes {pertes} ; principale {r['partner']['dp_Pa'] / 1000:.2f} ; "
             f"défavorisé {r['index']} ; pompe {r['energy']['recommended']['pump_hydraulic_W']:.1f} W")

   rejoue("fig. 3.5 b, pompe 60 kPa", 60, 26, [10, 11, 7, 5])
   rejoue("fig. 3.5 b, pompe 45 kPa", 45, 26, [10, 11, 7, 5])
   rejoue("fig. 5.7", 80, 10, [20, 40, 20, 15, 20])

   # annexe C p. 48 : STAD 32, 2 000 l/h, 3 kPa
   from ThermodynamicCycles.Hydraulic.TAValveOptim import turns_for_kv
   table = TAValveElement("STAD-DN32", 4.0).turns_table()
   print(f"STAD 32 : {turns_for_kv(table, 2.0 / sqrt(0.03)):.2f} tours")

Sortie :

.. code-block:: text

   fig. 3.5 b, pompe 60 kPa : vannes 6.00 / 3.00 / 5.00 / 5.00 ; principale 18.00 ; défavorisé 2 ; pompe 66.7 W
   fig. 3.5 b, pompe 45 kPa : vannes 6.00 / 3.00 / 5.00 / 5.00 ; principale 3.00 ; défavorisé 2 ; pompe 50.0 W
   fig. 5.7 : vannes 25.00 / 3.00 / 21.00 / 24.00 / 17.00 ; principale 25.00 ; défavorisé 2 ; pompe 111.1 W
   STAD 32 : 3.42 tours

.. admonition:: Validation : deux réseaux équilibrés de Petitjean (2000)
   :class: validation

   **Source.** R. Petitjean, *Balancing of Distribution Systems*, TA Hydronics
   Manual n° 2, 2ᵉ éd., 2000 : figure 3.5 (b) p. 13, figure 5.7 p. 25, annexe C
   p. 48. Règle des 3 kPa : § 5.3 p. 19.

   **Montage.** Les figures donnent la perte de chaque terminal et la pression
   disponible à ses bornes, qui baisse de 2 kPa d'un terminal au suivant. Le manuel
   ne donne pas les débits : 1 m³/h par terminal est notre choix, sans effet sur les
   pertes attendues. Les 26 kPa en amont de la figure 3.5 s'en déduisent
   (60 − 18 − 16). Pour la figure 5.7, la pompe (80 kPa) et l'amont (10 kPa) sont
   aussi notre choix : la perte de la vanne principale n'y est pas comparée.

   .. list-table::
      :header-rows: 1
      :widths: 40 22 22 16

      * - Grandeur
        - Manuel
        - Modèle
        - Écart
      * - Fig. 3.5 b, vannes de circuit (kPa)
        - 6 / 3 / 5 / 5
        - 6,00 / 3,00 / 5,00 / 5,00
        - nul
      * - Fig. 3.5 b, vanne principale (kPa)
        - 18
        - 18,00
        - nul
      * - Même réseau, pompe à 45 kPa : principale (kPa)
        - 3
        - 3,00
        - nul
      * - Baisse de la puissance de pompage
        - 25 %
        - 25 % (66,7 → 50,0 W)
        - nul
      * - Fig. 5.7, vannes de circuit (kPa)
        - 25 / 3 / 21 / 24 / 17
        - 25,00 / 3,00 / 21,00 / 24,00 / 17,00
        - nul
      * - STAD 32, 2 000 l/h sous 3 kPa (tours)
        - 3,45
        - 3,42
        - −0,03

   **Ce que disent les chiffres.** Le modèle désigne le bon circuit défavorisé, le
   terminal 2 dans les deux réseaux, et lui laisse la perte minimale de 3 kPa. Les
   autres pertes en découlent par différence de pression : un écart nul est donc
   attendu si la méthode est la bonne. L'écart de 0,03 tour sur la STAD 32 est plus
   petit que le pas du volant.

   **Conclusion.** La recherche de l'équilibrage optimal, avec vanne principale, est
   validée. **Ne sont pas contrôlés** ici contre une source : la recherche de
   vitesse, le partage du manque de pression (la règle est celle de P. Fridmann,
   *Équilibrage des réseaux de distribution*, Techniques de l'ingénieur BE 9 200,
   1999, p. 19, sans cas chiffré rejoué), la cible en écart de température, et un
   réseau mesuré sur site.

Voir aussi
----------

* :doc:`TA_valve` — la vanne seule : Kv, diamètres, finesse de réglage.
* :doc:`resolution_circuit` — construire et résoudre un réseau.
* :doc:`regulateur_dp` — tenir la pression quand les débits varient.
* :doc:`../002-thermodynamic_cycles/pompe` — courbe de pompe et vitesse variable.
* :doc:`../interface/noeuds` — tous les éléments de l'interface.
