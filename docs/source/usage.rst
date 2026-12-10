=====================
Parcours de lecture
=====================

.. _installation:

Ce parcours suit la **chaîne de valeur énergétique d'un site** : de l'énergie
achetée jusqu'à l'usage final. Chaque section dit quelle question relève de quel
modèle et renvoie à la page de chapitre qui porte l'exemple exécutable et sa
sortie réelle.

Avant de commencer, installez la bibliothèque et exécutez un premier calcul :
voir :doc:`quickstart`.

Trouver sa page par la question
-------------------------------

Les questions les plus courantes mènent directement à la page qui porte l'exemple.
Si la vôtre n'y est pas, prenez la section correspondante dans le parcours plus bas.

**Acheter et financer**

.. list-table::
   :widths: 54 46
   :header-rows: 1

   * - Votre question
     - La page
   * - « Ma facture est-elle juste ? »
     - :doc:`010-achat-energie/guide_audit_facture`
   * - « Combien me coûte le réseau électrique ? »
     - :doc:`010-achat-energie/contrat_electricite`
   * - « Combien me coûte le gaz ? »
     - :doc:`010-achat-energie/contrat_gaz`
   * - « Quelle prime CEE pour mes travaux ? »
     - :doc:`011-cee/principe`

**Produire la chaleur, le froid et l'électricité**

.. list-table::
   :widths: 54 46
   :header-rows: 1

   * - Votre question
     - La page
   * - « Quel COP pour mon groupe froid ou ma PAC ? »
     - :doc:`002-thermodynamic_cycles/chiller`
   * - « Que consomme mon groupe froid à charge partielle ? »
     - :doc:`002-thermodynamic_cycles/groupe_froid_charge_partielle`
   * - « Quel rendement pour ma chaudière gaz ? »
     - :doc:`002-thermodynamic_cycles/ng_boiler_efficiency`
   * - « Que produira ma centrale photovoltaïque ? »
     - :doc:`009-pv-solaire/index`

**Distribuer**

.. list-table::
   :widths: 54 46
   :header-rows: 1

   * - Votre question
     - La page
   * - « Quelle épaisseur d'isolant sur ma tuyauterie ? »
     - :doc:`001-heat_transfer/pipe_insulation_analysis`
   * - « Quelle perte de charge dans ma conduite d'eau ? »
     - :doc:`004-hydraulic/perte_pression_lineaire`
   * - « Quels débits dans mon réseau bouclé ? »
     - :doc:`004-hydraulic/resolution_circuit`
   * - « Combien coûte la perte de charge de mes gaines ? »
     - :doc:`005-aeraulic/ventilateur`
   * - « Combien perd mon transformateur ? »
     - :doc:`012-electrical/index`

**Utiliser et récupérer**

.. list-table::
   :widths: 54 46
   :header-rows: 1

   * - Votre question
     - La page
   * - « Quelle puissance pour ma batterie de CTA ? »
     - :doc:`003-ahu_modules/batteries`
   * - « Quels besoins annuels pour mon bâtiment ? »
     - :doc:`003-batiment/avant_projet`
   * - « Quelle puissance pour mon échangeur ? »
     - :doc:`002-thermodynamic_cycles/echangeurs`
   * - « Quelle chaleur récupérer entre mes procédés ? »
     - :doc:`006-pinch_analysis/index`

**Mesurer et simuler dans le temps**

.. list-table::
   :widths: 54 46
   :header-rows: 1

   * - Votre question
     - La page
   * - « Combien de degrés-jours ? »
     - :doc:`008-meteo/degres_jours`
   * - « Mes travaux ont-ils fait économiser de l'énergie ? »
     - :doc:`007-ipmvp/index`
   * - « Comment évolue mon installation heure par heure ? »
     - :doc:`013-simulation-temporelle/simulation_temporelle`

Le parcours complet
-------------------

1. :doc:`usage/section-1-achat-facturation` — **acheter l'énergie** : TURPE, gaz
   naturel (ATRD/ATRT), tarifs Sonalgaz, audit de facture.
2. :doc:`usage/section-2-donnees-production` — **mesurer et produire** : données
   météo, degrés-jours, production photovoltaïque.
3. :doc:`usage/section-3-transformation` — **transformer** : cycles
   thermodynamiques, production de froid et de chaleur, échangeurs.
4. :doc:`usage/section-4-distribution` — **distribuer** : transfert de chaleur,
   réseaux hydrauliques et aérauliques, transformateurs.
5. :doc:`usage/section-5-usages-finaux` — **consommer** : centrales de traitement
   d'air, bâtiment, récupération de chaleur, analyse Pinch.
6. :doc:`usage/section-6-financement-subvention` — **financer** : certificats
   d'économies d'énergie.
7. :doc:`usage/section-6-autres` — **vérifier et simuler** : économies mesurées
   (IPMVP), simulation temporelle, régulation, installation.

.. note::
   Les modules s'importent **sans préfixe** :
   ``from ThermodynamicCycles.Source import Source``. La liste complète des points
   d'entrée réels est dans :doc:`api`.

.. toctree::
   :maxdepth: 2
   :titlesonly:

   usage/section-1-achat-facturation
   usage/section-2-donnees-production
   usage/section-3-transformation
   usage/section-4-distribution
   usage/section-5-usages-finaux
   usage/section-6-financement-subvention
   usage/section-6-autres
