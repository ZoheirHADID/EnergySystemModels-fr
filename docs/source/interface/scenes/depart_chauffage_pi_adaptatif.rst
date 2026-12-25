.. _scene_depart_chauffage_pi_adaptatif:

Depart chauffage - PI adaptatif
===============================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_depart_chauffage_pi_adaptatif.svg
   :alt: Scène Depart chauffage - PI adaptatif
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Un départ de chauffage régulé par vanne 3 voies mélangeuse : primaire à 40 °C, retour à 25 °C, un tuyau de transport de 20 m et un régulateur PI adaptatif qui estime le gain du procédé.

**Nœuds employés** (8 nœuds, 9 liaisons) : Source ×2, Vanne 3 voies, Tuyau droit, Capteur, PID adaptatif, Sortie, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 4 - Composants et utilites > Depart chauffage - PI adaptatif**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : « convergence non mesurée » (une passe unique ne prouve rien).

**Ce qu'on observe.** Le calcul stationnaire montre l'état de départ de la régulation : le PI adaptatif sort 0,207 (écart consigne − mesure 5,00 K), la vanne 3 voies est ouverte à 20,7 %, et le départ lit encore 25,0 °C : le tuyau de transport retarde la mesure de 50,1 s. La scène se lit en **simulation dans le temps** (:doc:`../../013-simulation-temporelle/index`), où le gain du procédé est estimé en ligne et les gains du PI adaptés.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Primaire chaudière (40 °C)
     - Source
     - Temp. effective (°C) = 40.000 ; Pression effective (bar) = 3.000
   * - Retour circuit (25 °C)
     - Source
     - Temp. effective (°C) = 25.000 ; Pression effective (bar) = 3.000
   * - Vanne 3 voies mélangeuse
     - Vanne 3 voies
     - Ouverture (%) = 20.7 ; Ratio α effectif (-) = 0.207 ; Kvs voie directe eff. (m3/h) = 8.00
   * - Départ DN40 - 20 m (transport)
     - Tuyau droit
     - Vitesse (m/s) = 0.3990 ; Reynolds (-) = 17883 ; Perte de charge (Pa) = 1057.56
   * - Sonde de départ (τ 30 s)
     - Capteur
     - 25.0 °C
   * - PI adaptatif départ
     - PID adaptatif
     - Sortie PID = 0.207143 ; Delta consigne-mesure = 4.99863 ; Terme P = 0.199945
   * - Vers émetteurs
     - Sortie
     - Température (°C) = 25.0 °C ; Pression (bar) = 2.938 bar ; Débit (kg/h) = 1800.000 kg/h
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - Vanne 3 voies mélangeuse, kvs voie directe eff. : 8.00 m³/h ; Départ DN40 - 20 m (transport), reynolds : 17883 ; Départ DN40 - 20 m (transport), vitesse : 0.399 m/s ; Vanne 3 voies mélangeuse, ratio α effectif : 0.207 ; Vanne 3 voies mélangeuse, perte de charge vanne max : 5102 Pa ; Départ DN40 - 20 m (transport), perte de charge : 1058 Pa ; Valeurs = 8.00 ; 17883 ; 0.399 ; 0.207 ; 5102 ; 1058 ; Source = Vanne 3 voies, Tuyau droit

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
