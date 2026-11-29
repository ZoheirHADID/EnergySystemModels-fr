.. _batiment:

Bâtiment
========

Modèles thermiques de bâtiment. Depuis le 2026-11-29, la bibliothèque n'a plus
qu'**un seul moteur** — ``BuildingRC`` — dont ``VolumeBatiment`` est une façade.

.. toctree::
   :maxdepth: 3
   :titlesonly:

   buildingrc
   volume_batiment

Les deux pages ne documentent donc pas deux physiques concurrentes, mais deux
**entrées** dans le même moteur :

.. list-table::
   :header-rows: 1
   :widths: 24 38 38

   * - Page
     - Ce qu'elle expose
     - Quand l'utiliser
   * - :doc:`buildingrc`
     - La **classe** ``BuildingRC`` (dataclass), ``ParoiMassive``, ``Sol``
     - Modèle complet : inertie, thermostat, besoin, température d'équilibre,
       simulation annuelle
   * - :doc:`volume_batiment`
     - Le bilan de zone et le nœud ``PyqtSimulator`` op 995
     - API simple par attributs, ou **ports d'air** neuf / extrait dans une scène

.. warning::

   ``VolumeBatiment`` **n'existe plus** : ``Building.volume``,
   ``ThermodynamicCycles.Building.volume`` et ``Building.zone`` ont été
   supprimés le 2026-11-29 lors de la fusion. La page :doc:`volume_batiment`
   conserve les **équations** du bilan de zone, qui restent justes, mais son
   code s'écrit désormais avec ``BuildingRC``.

   Seul alias survivant : ``AHU.Building.BuildingRC``.

.. note::

   ``Building.BuildingRC`` a remplacé ``AHU.Building.BuildingRC``. L'ancien
   chemin d'import reste valable en **alias** ; le chemin à utiliser est
   ``Building.BuildingRC``.

   Le modèle n'est pas un composant de CTA : c'est la zone qu'une CTA dessert.
   Il est donc documenté ici, et non dans :doc:`../003-ahu_modules/composants_cta`.
