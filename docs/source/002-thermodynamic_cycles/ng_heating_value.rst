.. _ng_heating_value:

PCS et PCI du gaz naturel — NG_Heating_Value
============================================

Le module ``NG_Heating_Value`` calcule les propriétés thermodynamiques d'un gaz naturel à partir de sa composition molaire, selon la norme **ISO 6976**.

.. figure:: ../images/schema_ng_heating_value.svg
   :alt: NG_Heating_Value — la composition molaire donne le PCS (886,06 kJ/mol)
         et le PCI (798,42 kJ/mol), plus la masse molaire, le Cp, Z et le Wobbe
   :width: 100%
   :align: center

   La composition entre par la gauche ; la norme ISO 6976 en tire **deux**
   pouvoirs calorifiques, qui diffèrent de la chaleur de condensation de
   l'eau formée : **87,6 kJ/mol** sur ce gaz. La masse molaire, le Cp et le
   facteur de compressibilité Z sortent du même calcul.

   Cette distinction n'est pas cosmétique : un rendement de chaudière exprimé
   sur PCS vaut environ **10 points de moins** que le même sur PCI. Les deux
   sont justes ; confondre les deux ne l'est pas.


Résultats : PCS (HHV), PCI (LHV), densité, indice de Wobbe, Cp, facteur de compressibilité Z.

Paramètres
----------

La composition est définie par une liste de ``GasComponent(formule, fraction_molaire)`` :

.. list-table::
   :header-rows: 1

   * - Composant
     - Formule
     - Exemple
   * - Méthane
     - CH4
     - 0.9489
   * - Éthane
     - C2H6
     - 0.01235
   * - Propane
     - C3H8
     - 0.00935
   * - Azote
     - N2
     - 0.00839
   * - CO2
     - CO2
     - 0.01269

Exemple
-------

.. code-block:: python

    from ThermodynamicCycles.Combustion.NG_Heating_Value import NG_Heating_Value

    gas = NG_Heating_Value([
        NG_Heating_Value.GasComponent("CH4", 0.9489),
        NG_Heating_Value.GasComponent("C2H6", 0.01235),
        NG_Heating_Value.GasComponent("C3H8", 0.00935),
        NG_Heating_Value.GasComponent("n-C4H10", 0.00614),
        NG_Heating_Value.GasComponent("i-C5H12", 0.00162),
        NG_Heating_Value.GasComponent("n-C6H14", 0.00056),
        NG_Heating_Value.GasComponent("N2", 0.00839),
        NG_Heating_Value.GasComponent("CO2", 0.01269),
    ])
    print(gas.df)

Sortie ``gas.df`` :

.. code-block:: text

                     Property      Value     Unit
    0                      Cp   2.187875   J/kg/K
    1                   Z mix   0.997736        -
    2          HHV mass (PCS)  52.638600    MJ/kg
    3          LHV mass (PCI)  47.465641    MJ/kg
    4                 HHV vol  40.680428   MJ/Nm3
    5                 LHV vol  36.682635   MJ/Nm3
    6                HHV real  40.772744   MJ/Nm3
    7                LHV real  36.765879   MJ/Nm3
    8                 HHV vol  11.325762  kWh/Nm3
    9                 LHV vol  10.212744  kWh/Nm3
    10                Density   0.772825   kg/Nm3
    11           Density real   0.774579   kg/Nm3
    12       Relative density   0.598088        -
    13  Relative density real   0.599193        -
    14            Wobbe index  52.602098   MJ/Nm3
    15             Wobbe real  52.672812   MJ/Nm3


Lire le résultat
----------------

``gas.df`` a trois colonnes (``Property``, ``Value``, ``Unit``) et **deux
lignes nommées « HHV vol »** (en MJ/Nm³ ligne 4, en kWh/Nm³ ligne 8) : lisez
les valeurs par position, ``gas.df["Value"][8]``, pas par nom. La ligne 8
(kWh/Nm³) est calculée avec le facteur de compressibilité, comme les lignes
« real ».

Paramètres à personnaliser
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 24 30 46

   * - Grandeur
     - Valeur à saisir
     - Effet sur le résultat
   * - ``GasComponent(formule, x)``
     - une ligne par constituant du bulletin d'analyse, fraction **molaire**
       (0 à 1)
     - Le PCS est la somme pondérée des PCS molaires : chaque fraction compte.
   * - Formule
     - exactement l'une des 12 du tableau interne : ``CH4``, ``C2H6``,
       ``C3H8``, ``n-C4H10``, ``i-C4H10``, ``n-C5H12``, ``i-C5H12``,
       ``neo-C5H12``, ``n-C6H14``, ``N2``, ``CO2``, ``H2``
     - Toute autre écriture compte pour un inerte, sans message (voir
       ci-dessous).
   * - Somme des fractions
     - 1 (normalisez vous-même un bulletin qui ne somme pas à 1)
     - Le module ne normalise pas : une somme de 0,5 divise le PCS par deux.

Variante exécutée : injection d'hydrogène dans le réseau
--------------------------------------------------------

Même gaz que l'exemple, auquel on ajoute 5 à 30 % d'hydrogène (en volume) :
que devient le PCS facturé, et l'indice de Wobbe qui conditionne le réglage
des brûleurs ?

.. code-block:: python

    # variante : injection d'hydrogène dans le réseau de gaz
    from ThermodynamicCycles.Combustion.NG_Heating_Value import NG_Heating_Value

    GAZ = {"CH4": 0.9489, "C2H6": 0.01235, "C3H8": 0.00935, "n-C4H10": 0.00614,
           "i-C5H12": 0.00162, "n-C6H14": 0.00056, "N2": 0.00839, "CO2": 0.01269}

    def melange(part_H2):
        comp = [NG_Heating_Value.GasComponent(f, x * (1 - part_H2)) for f, x in GAZ.items()]
        comp.append(NG_Heating_Value.GasComponent("H2", part_H2))
        df = NG_Heating_Value(comp).df
        return df["Value"]          # lecture par position : deux lignes s'appellent "HHV vol"

    ref = melange(0.0)
    print("H2     PCS kWh/Nm3  PCS MJ/kg  Wobbe MJ/Nm3  densité rel.")
    for h2 in [0.0, 0.05, 0.10, 0.20, 0.30]:
        v = melange(h2)
        print(f"{h2:4.0%}   {v[8]:9.3f}   {v[2]:8.2f}   {v[14]:10.2f}   {v[12]:9.3f}"
              f"   (PCS {v[8] / ref[8] - 1:+6.1%}, Wobbe {v[14] / ref[14] - 1:+6.1%})")

Sortie réelle :

.. code-block:: text

   H2     PCS kWh/Nm3  PCS MJ/kg  Wobbe MJ/Nm3  densité rel.
     0%      11.326      52.64        52.60       0.598   (PCS  +0.0%, Wobbe  +0.0%)
     5%      10.935      53.18        51.96       0.572   (PCS  -3.5%, Wobbe  -1.2%)
    10%      10.544      53.78        51.31       0.545   (PCS  -6.9%, Wobbe  -2.5%)
    20%       9.763      55.16        50.02       0.492   (PCS -13.8%, Wobbe  -4.9%)
    30%       8.983      56.88        48.73       0.440   (PCS -20.7%, Wobbe  -7.4%)

Lecture : chaque point d'hydrogène retire environ 0,7 % de PCS par Nm³ ; à
20 %, il faut 16 % de volume en plus pour livrer la même énergie (1 / 0,862).
L'indice de Wobbe baisse trois fois moins vite parce que le mélange s'allège :
c'est lui qui dit si un brûleur garde sa puissance sans réglage. Par kg, le
PCS monte, l'hydrogène étant très énergétique par unité de masse.

Cas limites : aucun n'est refusé
--------------------------------

.. code-block:: python

    from ThermodynamicCycles.Combustion.NG_Heating_Value import NG_Heating_Value

    def pcs(composition):
        gaz = NG_Heating_Value([NG_Heating_Value.GasComponent(f, x) for f, x in composition])
        return gaz.df["Value"][8]                 # PCS en kWh/Nm3

    print("CH4 pur             :", round(pcs([("CH4", 1.0)]), 3))
    print("somme des x = 0,5   :", round(pcs([("CH4", 0.5)]), 3))
    print("10 % d'éthylène     :", round(pcs([("CH4", 0.9), ("C2H4", 0.1)]), 3))
    print("10 % de 'ch4'       :", round(pcs([("CH4", 0.9), ("ch4", 0.1)]), 3))

Sortie réelle :

.. code-block:: text

   CH4 pur             : 11.071
   somme des x = 0,5   : 5.527
   10 % d'éthylène     : 9.96
   10 % de 'ch4'       : 9.96

Pièges
------

* **Une formule inconnue vaut zéro, sans message.** L'éthylène (``C2H4``),
  l'hydrogène sulfuré (``H2S``), l'hélium ou une faute de casse (``ch4``)
  reçoivent un PCS nul : le gaz perd 10 % de PCS comme si ces 10 % étaient de
  l'azote. Pour ``He`` et ``H2S``, la masse molaire elle-même est fausse (seuls
  C, H, O, N sont lus).
* **La somme des fractions n'est pas contrôlée** : 0,5 de méthane donne la
  moitié du PCS.
* **La ligne « Cp » est en kJ/(kg·K)** (2,19 pour ce gaz) malgré l'unité
  ``J/kg/K`` affichée, et c'est une moyenne pondérée par les fractions
  **molaires** de capacités **massiques** : n'en faites pas une donnée de
  dimensionnement.
* **Conditions de référence** : volumes à 0 °C et 1,01325 bar (Nm³). Un PCS
  en kWh/Nm³ ne se compare pas directement à un PCS « à 15 °C » d'une autre
  source.

Voir aussi : :doc:`ng_boiler_efficiency` (rendement de chaudière sur la même
composition) et :doc:`fluid_source` (Nm³, Sm³ et m³ réels).

Référence ATG 1983 : l'exemple résolu de Dewerdt 1984
------------------------------------------------------

Le modèle porte **deux jeux de constantes**, et le choix du jeu déplace le PCS de
**0,20 %**. C'est assez pour changer une facture, et le guide ne le disait pas.

**Le second jeu** vient de P. Dewerdt, *Combustibles gazeux — Gaz naturel*,
**Techniques de l'Ingénieur A 1 755 (1984)**, tableau 2 p. 3 : les constantes
**ATG 1983** à 1,01325 bar et 273,15 K, avec :math:`\sqrt{b_i} = \sqrt{1 - Z_i}`.
Il s'active par ``reference='atg_1983_0C'``.

**L'exemple résolu de l'article** (p. 6) porte sur un gaz à six constituants :

.. code-block:: text

   CH4 0,8130   C2H6 0,0475   C3H8 0,0487
   n-C4H10 0,0242   i-C4H10 0,0241   N2 0,0425

**Paramètres et valeurs**, comparées à celles publiées :

.. list-table:: Exemple p. 6 de Dewerdt, contre le calcul
   :header-rows: 1
   :widths: 34 24 24 18

   * - Grandeur
     - Publié (article)
     - Calculé (ATG 1983)
     - Écart
   * - Σ x·Hs (PCS molaire)
     - 1 047,44 kJ/mol
     - **1 047,4342 kJ/mol**
     - −0,0006 %
   * - Facteur de compressibilité Z
     - 0,99608
     - **0,996088**
     - +0,0008 %
   * - PCS réel
     - 46,9157 MJ/Nm³
     - **46,9146 MJ/Nm³**
     - **−0,0024 %**
   * - PCS volumique
     - 13,032 kWh/Nm³
     - **13,0318 kWh/Nm³**
     - −0,002 %

**Ce que le jeu par défaut donne sur le même gaz**, et pourquoi il diffère :

.. code-block:: text

   référence 'atg_1983_0C' : PCS 46,9146 MJ/Nm3   Z 0,996088
   référence par défaut     : PCS 46,8217 MJ/Nm3   Z 0,996772   (-0,198 %)

**D'où vient ce −0,20 %, et pourquoi il est déclaré plutôt que corrigé.** Le jeu
par défaut mélange les **références de température** : il prend Hs et b à
25 °C alors que le **volume** est ramené à 0 °C. L'article, lui, prend tout à 0 °C.
L'écart n'est donc pas une erreur de calcul mais une **incohérence de références**,
assumée parce que le jeu par défaut sert au quotidien (facturation, bilans) où
l'on raisonne à 15 ou 25 °C.

**Le choix à faire, en pratique :**

* **facture, audit, bilan d'énergie** — garder le jeu par défaut, et savoir que le
  PCS est 0,2 % sous la valeur « vraie » à 0 °C ;
* **comparaison avec un PCS publié par un fournisseur ou un article** — passer
  ``reference='atg_1983_0C'``, sinon l'écart de 0,2 % se lit comme un défaut du
  modèle alors qu'il vient du choix des références.

Sur 12 000 kWh PCS facturés, 0,2 % représentent **24 kWh** — de quoi contester ou
confirmer une facture, à condition de savoir sur quelle base on parle.

**Vérifié par** ``test/Combustion/test_ng_heating_value_dewerdt_1984.py`` : l'exemple
p. 6, et les **six gaz français du tableau 1** (Lacq, Groningue, Ekofisk, Megal,
Fos, Arzew) à **0,1 %**.

.. _validation_ng_heating_value:

Validation chiffrée : le code de l'exemple Dewerdt p. 6
-------------------------------------------------------

**Résultat.** Avec ``reference='atg_1983_0C'``, le PCS sort à 46,9146 MJ/Nm³ pour
46,9157 publiés (−0,0024 %). Le jeu par défaut donne 46,8217 (−0,20 %).

**Source** (relue) : P. Dewerdt, *Combustibles gazeux — Gaz naturel*, Techniques
de l'Ingénieur A 1 755, 1984, **exemple p. 6** (constantes du tableau 2 p. 3).

.. code-block:: python

    from ThermodynamicCycles.Combustion.NG_Heating_Value import NG_Heating_Value as NG

    # Dewerdt (1984), Techniques de l'Ingénieur A 1 755, exemple p. 6 : constantes ATG 1983
    # à 1,01325 bar et 273,15 K. Publié : somme x.Hs = 1 047,44 kJ/mol, Z = 0,99608,
    # PCS = 46,9157 MJ/m³ = 13,032 kWh/m³.
    gaz = [("CH4", 0.8130), ("C2H6", 0.0475), ("C3H8", 0.0487),
           ("n-C4H10", 0.0242), ("i-C4H10", 0.0241), ("N2", 0.0425)]

    for reference in ("atg_1983_0C", None):          # None = jeu par défaut
        g = NG([NG.GasComponent(f, x) for f, x in gaz], reference=reference)
        df = g.df
        pcs = float(df[(df.Property == "HHV real") & (df.Unit == "MJ/Nm3")].Value.iloc[0])
        print(f"{reference or 'defaut'} : PCS_mol = {g.HHV_mol():.2f} kJ/mol  Z = {g.Z():.5f}  "
              f"PCS = {pcs:.4f} MJ/Nm3")

Sortie réelle :

.. code-block:: text

    atg_1983_0C : PCS_mol = 1047.43 kJ/mol  Z = 0.99609  PCS = 46.9146 MJ/Nm3
    defaut : PCS_mol = 1046.08 kJ/mol  Z = 0.99677  PCS = 46.8217 MJ/Nm3

**Consigne.** Pour comparer à un PCS publié à 0 °C, passer
``reference='atg_1983_0C'`` (voir la section précédente pour le jeu par défaut).

.. admonition:: Validation : Dewerdt 1984, Techniques de l'Ingénieur A 1 755, exemple p. 6, relu
   :class: validation

   **Montage** : ``NG_Heating_Value``, gaz à six constituants de l'exemple,
   constantes ATG 1983 à 273,15 K.

   .. list-table::
      :header-rows: 1

      * - Grandeur
        - Publié
        - Modèle
        - Écart
      * - PCS_mol
        - 1 047,44 kJ/mol
        - 1047.43
        - −0,001 %
      * - atg_1983_0C
        - 46,9157 MJ/m³
        - 46.9146
        - −0,0024 %

   **Conclusion.** PCS et Z validés avec le jeu ATG 1983 (détail :
   :ref:`validation_ng_heating_value`). Le jeu par défaut est 0,20 % plus bas,
   écart de références déclaré. ISO 6976 n'est pas rejouée ici.
