.. _composants_cta:

Composants de CTA hors batteries
================================

Cette page est le **point d'entrée** des composants d'une Centrale de Traitement
d'Air (CTA) fournis par le paquet ``AHU``, à l'exclusion des batteries chaudes
et froides (voir :doc:`batteries`).

Chaque composant est une classe ``Object`` qui échange l'air via des ports
``AirPort`` et expose une méthode ``calculate()`` remplissant un DataFrame
``self.df`` de résultats. **Chaque équipement a désormais sa propre page.**

.. toctree::
   :maxdepth: 2
   :titlesonly:

   composants_cta_parts/airport
   composants_cta_parts/air_neuf
   composants_cta_parts/melange
   composants_cta_parts/recuperateur_plaques
   composants_cta_parts/recuperateur_roue
   composants_cta_parts/humidificateur
   composants_cta_parts/capteur_air

.. toctree::
   :maxdepth: 2
   :titlesonly:

   composants_cta_parts/_commun
   composants_cta_parts/anciennes_versions

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Équipement
     - Classe
     - Ce qu'il fait
   * - :doc:`composants_cta_parts/airport`
     - ``AirPort``
     - l'objet que tous les composants échangent
   * - :doc:`composants_cta_parts/air_neuf`
     - ``FreshAir``
     - l'état de l'air extérieur
   * - :doc:`composants_cta_parts/melange`
     - ``AirMix``
     - air neuf + air repris, vers l'air mélangé
   * - :doc:`composants_cta_parts/recuperateur_plaques`
     - ``Heat_plate_exchanger``
     - récupération de chaleur seule
   * - :doc:`composants_cta_parts/recuperateur_roue`
     - ``Thermal_wheel_exchanger``
     - récupération de chaleur **et** d'humidité
   * - :doc:`composants_cta_parts/humidificateur`
     - ``Humidifier``
     - humidification vapeur ou adiabatique
   * - :doc:`composants_cta_parts/capteur_air`
     - ``AirSensor``
     - mesure d'un état d'air

Le chemin de lecture conseillé suit l'air : ``AirPort``, puis ``FreshAir``, puis
``AirMix`` et les deux récupérateurs, puis ``Humidifier`` et ``AirSensor``.
