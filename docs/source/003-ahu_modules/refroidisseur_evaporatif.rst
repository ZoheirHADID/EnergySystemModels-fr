Refroidisseur évaporatif
========================

``ThermodynamicCycles.EvaporativeCooler`` modélise le refroidissement de l'air
par évaporation d'eau. Le modèle est défini par son **efficacité**, selon ASHRAE
Handbook — HVAC Systems and Equipment 2008 (SI), ch. 40 :

* **direct** (p. 40.1, éq. 1) : efficacité de saturation
  ``εe = (t1 − t2) / (t1 − t*)``, où t* est la température thermodynamique de
  bulbe humide de l'air entrant. Le procédé est adiabatique : l'air suit la
  ligne de t* constant et s'humidifie ;
* **indirect** (p. 40.3, éq. 2) : *wet-bulb depression efficiency*
  ``WBDE = (t1 − t2) / (t1 − ts')``, où ts' est la température humide de l'air
  **secondaire**. L'air traité est refroidi sans gain d'humidité.

Exemple
-------

.. code-block:: python

   from AHU.air_humide import air_humide as ah
   from AHU.AirPort.AirPort import AirPort
   from ThermodynamicCycles.EvaporativeCooler import EvaporativeCooler

   air = AirPort()
   air.w = ah.Air_w(T_db=35.0, RH=25.0)          # g/kg air sec
   air.h = ah.Air_h(T_db=35.0, w=air.w)          # kJ/kg air sec
   air.F = 1.2                                   # kg/s air humide

   direct = EvaporativeCooler.Object()
   direct.Inlet = air
   direct.kind = "direct"
   direct.effectiveness = 0.85                   # donnée constructeur
   direct.calculate()
   # t* = 20.23 °C, sortie 22.45 °C à 81.9 % HR, 22.4 kg/h d'eau évaporée

   indirect = EvaporativeCooler.Object()
   indirect.Inlet = air
   indirect.kind = "indirect"
   indirect.effectiveness = 0.70
   indirect.secondary_wet_bulb_degC = 17.0       # air de reprise
   indirect.calculate()
   # sortie 22.4 °C, humidité absolue inchangée

Dans PyqtSimulator, le nœud **Refroidisseur évaporatif** (famille CTA) expose
le type, l'efficacité en %, la température humide de l'air secondaire (en mode
indirect) et la perte de charge.

Ce qu'on personnalise
---------------------

.. list-table:: Les réglages du modèle
   :header-rows: 1
   :widths: 24 18 58

   * - Attribut
     - Unité
     - Ce qu'il change, et à quoi le reconnaître
   * - ``kind``
     - —
     - ``"direct"`` (défaut) ou ``"indirect"``. **Le choix change tout** : en
       direct, l'air s'humidifie et sa température suit la ligne de bulbe humide
       constant ; en indirect, il se refroidit **sans** gagner d'humidité. Un
       résultat plausible avec le mauvais ``kind`` reste faux.
   * - ``effectiveness``
     - 0 à 1
     - L'efficacité **de saturation** (direct) ou le **WBDE** (indirect). Pas de
       valeur par défaut : c'est une donnée constructeur. ASHRAE donne 70 à
       > 95 % en direct, 60 à 80 % en indirect.
   * - ``secondary_wet_bulb_degC``
     - °C
     - Température humide de l'air **secondaire** — utilisée **uniquement** en
       indirect. Ignorée en direct.
   * - ``P_drop``
     - Pa
     - Perte de charge **imposée**, pas corrélée. Elle ressort à la sortie mais
       n'influence pas le calcul thermique.

Variante exécutée : l'efficacité, seul levier réel
--------------------------------------------------

L'air d'entrée est celui de l'exemple ci-dessus (35 °C sec, 25 % HR, soit
**20,23 °C de bulbe humide**). Faire varier l'efficacité de 0,85 à 0,60 ne change
que le résultat, pas le point de départ :

.. code-block:: python

   # variante : l'efficacite balayee de 0,85 a 0,60 sur le meme air d'entree
   from AHU.air_humide import air_humide as ah
   from AHU.AirPort.AirPort import AirPort
   from ThermodynamicCycles.EvaporativeCooler import EvaporativeCooler

   for eps in (0.85, 0.70, 0.60):
       air = AirPort()
       air.w = ah.Air_w(T_db=35.0, RH=25.0)
       air.h = ah.Air_h(T_db=35.0, w=air.w)
       air.F = 1.2
       c = EvaporativeCooler.Object()
       c.Inlet = air
       c.kind = "direct"
       c.effectiveness = eps
       c.calculate()
       print(f"eps {eps:.2f} -> sortie {c.T_out:.2f} C, "
             f"bulbe humide {c.T_wb_out:.2f} C, eau {c.F_water * 3600:.1f} kg/h")

Sortie réelle :

.. code-block:: text

   eps 0.85 -> sortie 22.45 C, bulbe humide 20.23 C, eau 22.4 kg/h
   eps 0.70 -> sortie 24.66 C, bulbe humide 20.23 C, eau 18.4 kg/h
   eps 0.60 -> sortie 26.14 C, bulbe humide 20.23 C, eau 15.7 kg/h

**Ce que la variante apprend, et qu'aucune ligne du modèle ne dit.** Le bulbe
humide de sortie vaut **20,23 °C dans les trois cas** — exactement celui de
l'entrée. Ce n'est pas une coïncidence : en refroidissement évaporatif **direct**,
le procédé est adiabatique et l'air suit une ligne de **bulbe humide constant**.
L'efficacité ne déplace donc pas la limite physique, elle dit seulement **quelle
fraction du chemin vers t\*** le média parvient à parcourir :

* à 0,85, il reste **2,2 K** au-dessus de t\* (22,45 contre 20,23) ;
* à 0,60, il en reste **5,9 K** (26,14).

**La conséquence pratique** : une efficacité de 60 % au lieu de 85 % coûte
**3,7 K** de température de soufflage. Sur une CTA, ces 3,7 K se paient en débit
d'air supplémentaire (proportionnel au ΔT) ou en confort dégradé. C'est pourquoi
le choix du média se fait sur l'efficacité, jamais sur la surface.

**Et l'eau évaporée suit la même pente** : 22,4 / 18,4 / 15,7 kg/h. Un média plus
efficace refroidit mieux **et** consomme plus d'eau — 43 % de plus ici. Sur un
site où l'eau est comptée, c'est un arbitrage à expliciter.


Validation et limites
---------------------

* Le modèle retrouve l'exemple de la Fig. 5 d'ASHRAE (p. 40.3-40.4) : air neuf
  à 39 °C sec / 21,1 °C humide refroidi indirectement à 23 °C, avec de l'air de
  reprise à 17 °C humide. Il calcule 15,85 °C humide en sortie, pour 15,8 °C
  publiés.
* L'efficacité **n'a pas de valeur par défaut** : c'est une donnée constructeur.
  ASHRAE n'en donne que des plages, 70 à plus de 95 % en direct selon
  l'épaisseur du média et la vitesse, et 60 à 80 % en indirect.
* En indirect, le côté secondaire (débit, eau évaporée, état de rejet) n'est
  pas calculé : seule sa température humide d'entrée intervient. Une sortie
  sous le point de rosée de l'air traité est refusée, car la condensation n'est
  pas modélisée.
* La perte de charge est imposée (``P_drop``, Pa), pas corrélée.

.. admonition:: Validation : l'exemple publié
   :class: validation

   **ASHRAE HVAC Systems and Equipment 2008, ch.40 : efficacité de saturation (éq. 1) et WBDE (éq. 2).** L'exemple de la figure 5 est retrouvé.

   Vérifié par ``test/ThermodynamicCycles/test_evaporative_cooler.py``.

   Source : **ASHRAE Handbook — HVAC Systems and Equipment, 2008**, ch.40, éq. 1 et 2, figure 5.

