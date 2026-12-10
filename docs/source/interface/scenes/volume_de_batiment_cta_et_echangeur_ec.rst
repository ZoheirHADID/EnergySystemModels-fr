.. _scene_volume_de_batiment_cta_et_echangeur_ec:

Volume de batiment - CTA et echangeur EC
========================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_volume_de_batiment_cta_et_echangeur_ec.svg
   :alt: Scène Volume de batiment - CTA et echangeur EC
   :align: center
   :width: 398px

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un bâtiment en mode « année horaire », un nœud qui fabrique une année de températures extérieures et une arrivée d'air. **Scène incomplète**, voir ci-dessous.

**Nœuds employés** (3 nœuds, 2 liaisons) : Volume de bâtiment, Température extérieure, Air Supply.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Volume de batiment - CTA et echangeur EC**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** **La scène livrée ne calcule aucun besoin de chauffage** : le fil entre les deux nœuds ne transporte rien, et le bâtiment affiche « relier le signal t_horaire_C… » dans son état. Le statut **convergé** dit seulement que rien ne bouge. Pour la faire calculer, faites un clic droit sur ce fil, puis **Configurer la liaison de signal…**. Choisissez le sens *Température extérieure → Volume de bâtiment*, émettez ``t_horaire_C``, recevez dans ``t_ext_horaire_C``, puis relancez **Simuler** : les 8 760 heures sont calculées. Malgré son nom, la scène ne contient ni CTA ni échangeur. Pour un bâtiment avec sa CTA, ouvrez plutôt :doc:`batiment_cta_double_flux_et_radiateurs`.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Volume de bâtiment
     - Volume de bâtiment
     - Besoin annuel de froid (MWh) = - ; Puissance max de froid sur l'année (kW) = - ; Besoins par m² : chauffage / froid (kWh/m²) = -
   * - Température extérieure
     - Température extérieure
     - Température publiée t_ext_C (°C) = 0.18 ; Moyenne annuelle (°C) = 13.76 ; Minimum (°C) = -2.17
   * - Air Supply
     - Air Supply
     - Teneur en eau (g/kg as) = 10.6480 ; Enthalpie (kJ/kg as) = 42.0180 ; Débit d'air sec (kg/s) = 1.00369

Validation
----------

**Aucun exemple publié n'est rejoué dans cette scène.** Elle montre le
fonctionnement des nœuds qu'elle assemble ; ses valeurs ne sont confrontées à
aucun article ni à aucun exemple résolu. Les modèles qu'elle emploie peuvent
l'être séparément : voir l'encadré *Validation* de leur page. Une scène de
validation par un cas publié reste **à construire** pour cette configuration
(demande du 08/12/2026, suivie dans la feuille de route du guide).

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
