Documentation EnergySystemModels
================================

Bienvenue dans la documentation de la bibliothèque EnergySystemModels !

**Développée par Zoheir HADID**

.. admonition:: Copyright
   :class: copyright-auteur

   © 2024-2026, **Zoheir HADID**. Tous droits réservés.

   Le code source de la bibliothèque ``EnergySystemModels`` et le contenu de
   cette documentation sont la propriété intellectuelle de leur auteur. Toute
   reproduction, diffusion ou réutilisation, totale ou partielle, hors du cadre
   prévu par la licence du dépôt, requiert son accord écrit.

Objectif et approche
--------------------

Cette documentation présente la bibliothèque Python EnergySystemModels,
conçue pour faciliter les calculs et analyses liés à l'efficacité
énergétique. Elle combine des explications métier, des exemples exécutables
et des pages de référence pour passer rapidement d'un concept à son
implémentation Python.

Accès rapide
------------

Pour démarrer selon votre besoin :

1. :doc:`quickstart` pour une prise en main rapide.
2. :doc:`usage` pour trouver la page qui répond à votre question.
3. :doc:`gui_tools` pour l'interface graphique ``PyqtSimulator``.
4. :doc:`api` pour les imports et points d'entrée réels.

Prérequis
---------

Afin d'exploiter au mieux les modèles, il est recommandé d'avoir des bases en
Python et en thermique/énergétique. Les exemples restent structurés de façon
progressive pour être utilisables aussi en apprentissage.

Table des matières
------------------

.. toctree::
   :maxdepth: 2
   :caption: Démarrer
   :titlesonly:

   quickstart
   usage
   ports_connexions
   journal_erreurs
   gui_tools

.. toctree::
   :maxdepth: 2
   :caption: 1. Achat d'énergie
   :titlesonly:

   010-achat-energie/index

.. toctree::
   :maxdepth: 2
   :caption: 2. Production d'utilités et d'énergie
   :titlesonly:

   002-thermodynamic_cycles/index
   009-pv-solaire/index

.. toctree::
   :maxdepth: 2
   :caption: 3. Transport des utilités
   :titlesonly:

   001-heat_transfer/index
   004-hydraulic/index
   005-aeraulic/index
   012-electrical/index

.. toctree::
   :maxdepth: 2
   :caption: 4. Usages énergétiques
   :titlesonly:

   003-ahu_modules/index
   003-batiment/index

.. toctree::
   :maxdepth: 2
   :caption: 5. Récupération de chaleur
   :titlesonly:

   006-pinch_analysis/index

.. toctree::
   :maxdepth: 2
   :caption: 6. Financement et subvention
   :titlesonly:

   011-cee/index

.. toctree::
   :maxdepth: 2
   :caption: 7. Mesure et données
   :titlesonly:

   007-ipmvp/index
   008-meteo/index

.. toctree::
   :maxdepth: 2
   :caption: 8. Simulation temporelle et régulation
   :titlesonly:

   013-simulation-temporelle/index

.. toctree::
   :maxdepth: 2
   :caption: Référence
   :titlesonly:

   api
   noyau_calcul
   nomenclature
   contributing
