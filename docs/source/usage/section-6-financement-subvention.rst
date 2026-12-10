.. _usage-financement-subvention:

===========================
Financement et subvention
===========================

Cette page est un **point de départ** : elle vous dit ce que la bibliothèque sait
chiffrer pour financer vos travaux, et vous renvoie à la page qui contient les
exemples exécutables. Les codes et leurs résultats réels vivent dans le chapitre
:doc:`../011-cee/index`.

.. note::
   Le module s'importe **sans préfixe** :
   ``from CEE.CEE import calcul_CEE, list_fiches``. Il n'existe ni
   ``energysystemmodels.CEE``, ni une classe par fiche (``IsolationCombles``,
   ``FenetresPerformantes``…) : **toutes** les fiches passent par une seule
   fonction, ``calcul_CEE(fiche, **paramètres)``.

Ce que la bibliothèque couvre — et ce qu'elle ne couvre pas
===========================================================

Le module ``CEE`` chiffre le volume de **Certificats d'Économies d'Énergie**
(en kWh cumac) d'une opération standardisée, et sa valorisation en euros.
``list_fiches()`` renvoie **214** fiches (relevé du 10/12/2026) :

.. list-table::
   :widths: 46 14 40
   :header-rows: 1

   * - Secteur
     - Fiches
     - La page
   * - Résidentiel (``BAR-…``)
     - 56
     - :doc:`../011-cee/residentiel`
   * - Tertiaire (``BAT-…``)
     - 54
     - :doc:`../011-cee/tertiaire`
   * - Réseaux et transport (``RES-…``, ``TRA-…``)
     - 47
     - :doc:`../011-cee/reseaux_transport`
   * - Industrie (``IND-…``)
     - 32
     - :doc:`../011-cee/industrie`
   * - Agriculture (``AGRI-…``)
     - 25
     - :doc:`../011-cee/agriculture`

.. warning::
   **29 de ces fiches ont été supprimées à l'automne 2026**, et la bibliothèque les
   calcule encore. Vérifiez la vôtre dans :ref:`cee_fiches_supprimees_2026` avant
   de chiffrer une prime.

Le module ``CEE`` ne calcule que les CEE, pas les autres aides. Le temps de retour, la VAN et
le TRI du projet se calculent à part : :doc:`../011-cee/rentabilite_projet`.

Par quoi commencer, selon votre question
========================================

.. list-table::
   :widths: 46 54
   :header-rows: 1

   * - Votre question
     - Où aller
   * - « Comment calculer une prime ? »
     - :doc:`../011-cee/principe` — ``calcul_CEE`` sur un premier exemple
   * - « Quelle fiche pour mon opération ? »
     - :doc:`../011-cee/index` — toutes les fiches par secteur, avec leurs
       paramètres
   * - « Ma fiche est-elle valable à ma date d'engagement ? »
     - :doc:`../011-cee/date_validite`
   * - « Combien cela représente-t-il en euros ? »
     - :doc:`../011-cee/principe` — ``CEE.CEE.euro_MWhcumac`` vaut
       **5 €/MWh cumac** par défaut. Ce n'est pas un prix de marché : remplacez-le
       par le vôtre
   * - « Mon projet est-il rentable, avec ou sans prime ? »
     - :doc:`../011-cee/rentabilite_projet` — temps de retour, VAN, TRI, coût du MWh
       économisé
   * - « Quelles économies avant de chiffrer l'aide ? »
     - :doc:`section-3-transformation` (utilités),
       :doc:`section-4-distribution` (réseaux), puis :doc:`../007-ipmvp/index`
       pour vérifier les économies réelles

Ce qu'est un kWh cumac
======================

Une fiche CEE ne compte pas l'énergie économisée **une année**, mais sur **toute
la durée de vie** conventionnelle de l'équipement, actualisée : c'est le sens de
« cumac » (*cumulé et actualisé*). Un même gain annuel vaut donc davantage de
kWh cumac pour un équipement à longue durée de vie. La durée et le coefficient
d'actualisation sont déjà intégrés aux montants forfaitaires de chaque fiche :
vous n'avez pas à les saisir.

Pour aller plus loin
====================

* :doc:`../011-cee/index` — le chapitre complet, un exemple exécuté par fiche.
* :doc:`../api` — la liste des imports réels, module par module.
* :doc:`section-6-autres` — la suite du parcours : vérifier les économies et
  simuler dans le temps.
