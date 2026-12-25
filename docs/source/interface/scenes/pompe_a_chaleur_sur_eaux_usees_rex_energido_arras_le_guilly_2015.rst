.. _scene_pompe_a_chaleur_sur_eaux_usees_rex_energido_arras_le_guilly_2015:

Pompe a chaleur sur eaux usees (REX Energido Arras, Le Guilly 2015)
===================================================================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

.. figure:: ../../images/scene_pompe_a_chaleur_sur_eaux_usees_rex_energido_arras_le_guilly_2015.svg
   :alt: Scène Pompe a chaleur sur eaux usees (REX Energido Arras, Le Guilly 2015)
   :align: center
   :width: 100%

   Scène livrée, simulée puis rangée (« Arranger »), exportée comme par « Exporter la
   scène en SVG… ». Le nom sous chaque symbole est celui du tableau ci-dessous ; les
   notes de texte de la scène sont masquées.

**Ce qu'elle montre.** Les deux pompes à chaleur Carrier 61WG 090 (R410A) d'Arras, vues comme une seule machine. Elles prennent la chaleur de la boucle glycolée, qui passe de 11,9 à 9,5 °C, et chauffent l'eau des bassins, qui arrive à 42,3 °C. Le rendement isentropique est calé sur la fiche Carrier.

**Nœuds employés** (9 nœuds, 7 liaisons) : Source ×2, Sortie ×2, Capteur ×2, Groupe froid raccordé (eau / air), Libelle, Afficheur multi-signaux.

**Ouvrir.** Menu **File > Exemples > 2 - Froid et cryogenie > Pompe a chaleur sur eaux usees (REX Energido Arras, Le Guilly 2015)**, puis bouton **Simuler** (la scène s'ouvre sans calcul). Elle est calculée par le moteur historique (une passe, de l'amont vers les sorties) ; statut affiché : **convergé** (point fixe constaté).

**Ce qu'on observe.** Les deux PAC livrent **144,2 kW** au chauffage pour 32,4 kW au compresseur, soit un COP de 4,45. Le chauffage part à 46,0 °C ; évaporation à 6,5 °C, condensation à 50,0 °C. **À essayer.** Mettez les deux approches à 1 K et le rendement isentropique à 0,6256 (ce réglage redonne aussi le COP 4,31 de la fiche) : le COP ne bouge presque pas (4,47). Le calage ne dépend donc pas du choix des approches. **Piège.** Le nœud tourne à pleine charge en régime permanent ; il ne voit ni les deux étages de puissance ni les cycles marche/arrêt des PAC réelles.

Valeurs affichées par les nœuds après **Simuler** (relevé automatique) :

.. list-table::
   :header-rows: 1
   :widths: 26 16 58

   * - Nœud
     - Type
     - Valeurs affichées
   * - Boucle glycolee (40 m3/h)
     - Source
     - Temp. effective (°C) = 11.900 ; Pression effective (bar) = 2.000
   * - Retour chauffage bassins
     - Source
     - Temp. effective (°C) = 42.300 ; Pression effective (bar) = 2.000
   * - 2 PAC Carrier 61WG 090
     - Groupe froid raccordé (eau / air)
     - Côtés froid / chaud = eau / eau ; Froid produit (kW) = 111.81 ; Puissance compresseur (kW) = 32.38
   * - Vers echangeur EU
     - Sortie
     - Température (°C) = 9.5 °C ; Pression (bar) = 2.000 bar ; Débit (kg/h) = 39991.680 kg/h
   * - Depart chauffage
     - Sortie
     - Température (°C) = 46.0 °C ; Pression (bar) = 2.000 bar ; Débit (kg/h) = 33249.600 kg/h
   * - Référence
     - Libelle
     - Texte = Le Guilly (Veolia), REX Energido Arras, dec. 2015, p. 9, 14, 17-18 ; Octobre 2014 : 166 kW, COP 3,84 ; glycol 11,9 -> 9,5 C ; chauffage 42,3 -> 46,6 C. ; eta_is 0,7373 cale sur la fiche Carrier 61WG 090 (109 kW, COP 4,31).
   * - Sortie : 2 PAC Carrier 61WG 090
     - Capteur
     - 9.5 °C ; 2.00 bar
   * - Sortie : 2 PAC Carrier 61WG 090
     - Capteur
     - 46.0 °C ; 2.00 bar
   * - Essentiel des résultats
     - Afficheur multi-signaux
     - EER : 3.45 ; Chaleur rejetée : 144.2 kW ; Froid produit : 111.8 kW ; Puissance compresseur : 32.4 kW ; Valeurs = 3.45 ; 144.2 ; 111.8 ; 32.4 ; Source = Groupe froid raccordé (eau / air)

Validation : p. 9 (fiche Carrier 61WG 090), p. 14, 17-18 (moyennes d'octobre 2014)
----------------------------------------------------------------------------------

**Source.** Le Guilly (Veolia), *REX Energido Arras apres un an d'exploitation*, Rapport, decembre 2015, 2015 — p. 9 (fiche Carrier 61WG 090), p. 14, 17-18 (moyennes d'octobre 2014) (clé de registre ``le_guilly_2015``).

**L'exemple publié.** 2 PAC R410A : glycol 11,9 → 9,5 °C, chauffage 42,3 → 46,6 °C, 166 kW, COP 3,84

.. list-table:: Valeurs publiées contre valeurs affichées par la scène après **Simuler**
   :header-rows: 1
   :widths: 34 16 16 16 18

   * - Grandeur
     - Publié
     - Scène
     - Écart
     - Tolérance du test
   * - départ chauffage (°C)
     - 46,60
     - **46,04**
     - **−1,20 %**
     - ± 0,7000
   * - COP chaud
     - 3,840
     - **4,453**
     - **+15,96 %**
     - ± 17 %

**Écart connu du modèle, déclaré.** COP 4,45 calculé contre 3,84 mesuré (+16 %) : cycle en régime permanent à pleine charge, alors que les PAC (2 étages) ont tourné à charge partielle avec cycles marche/arrêt ; le COP mesuré inclut peut-être des auxiliaires. 144 kW chauds pour 166 : le froid est imposé par le bilan glycol mesuré (111,6 kW), et les mesures glycol, eaux usées et PAC ne se bouclent pas. DOCUMENTÉ, NON CORRIGÉ.

**Conclusion.** Relevé du 2026-12-25 : les **2 grandeurs** publiées sont retrouvées dans la tolérance du test. La scène livrée est donc un exemple validé, rejoué par l'IHM elle-même. Vérifié à chaque exécution de la suite de la bibliothèque par ``test/PyqtSimulator/test_scenes_validation_publications.py``.

Voir aussi
----------

- :doc:`../scenes` — toutes les scènes livrées et leur état de validation ;
- :doc:`../noeuds` — les nœuds de la palette.
