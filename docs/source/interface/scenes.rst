.. _interface_scenes:

Scènes d'exemple
================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

La bibliothèque livre **332 scènes** prêtes à ouvrir dans ``PyqtSimulator`` :
des cycles, des machines frigorifiques, des réseaux hydrauliques et des chaînes
de composants. Elles sont installées avec ``pip install energysystemmodels`` et
se trouvent dans le menu **File > Exemples**, rangées en quatre dossiers. Chaque
scène a **sa page** ci-dessous.

**268 scènes sur 332 rejouent un exemple publié** (article, ouvrage ou norme) : leur
page compare les valeurs publiées à celles que la scène affiche, avec l'écart.
Les autres sont des scènes de démonstration, **sans validation par un cas
publié** ; leur page le dit.

Chaque page a été produite le 2026-12-24 en ouvrant la scène **comme le fait
l'IHM**, puis en cliquant sur **Simuler** : l'export de la scène, les nœuds
qu'elle emploie et les valeurs que ses nœuds affichent sont relevés, pas
recopiés. Quand une scène ne calcule pas ce qu'elle annonce, sa page le dit.

Ouvrir et lancer une scène
--------------------------

1. Lancer l'interface : ``python -m PyqtSimulator`` (voir :doc:`../gui_tools`).
2. Menu **File > Exemples**, puis le dossier et la scène : le sous-menu reproduit
   l'arborescence ``PyqtSimulator/json/``.
3. **La scène s'ouvre sans calcul** (depuis le 16/11/2026, comme dans ProSim
   Plus) : cliquer sur **Simuler** (F5). Le moteur est choisi par la scène : un
   réseau hydraulique que le solveur nodal sait traduire est résolu par lui ;
   toute autre scène, ou partie de scène, passe par le moteur historique.
4. Après une modification, cliquer de nouveau sur **Simuler**.
5. **Double-cliquer sur un nœud** ouvre sa fenêtre : onglet *Résultats* (ce que le
   nœud a calculé) et onglet *Configuration* (ses réglages).

Chaque équipement porte son nom, et un capteur (température et pression) est posé à chacune de ses sorties. Dans un
cycle frigorifique, le condenseur est en haut, l'évaporateur en bas, le compresseur à droite et le détendeur à gauche :
le fluide tourne dans le sens contraire des aiguilles d'une montre.

La barre d'outils affiche un statut après chaque calcul. « Convergé » veut dire que
le calcul s'est stabilisé, pas que le résultat est juste. Le sens de chaque statut
est dans :doc:`../gui_tools`.

La simulation dans le temps (niveau d'une bâche, régulation PID) et le coup de
bélier ont leurs propres boutons ; ils sont décrits dans
:doc:`../013-simulation-temporelle/index`.

Ce qu'il faut savoir avant d'exploiter une scène
------------------------------------------------

Relevé en ouvrant les scènes, et consigné dans le suivi des défauts de la
bibliothèque :

- **Une boucle fermée a besoin d'un nœud « Bouclage »**, qui dit où commencer. Sans
  lui, le moteur historique ne la calcule pas (exemple dans :doc:`../gui_tools`).
- Le nœud *Source* lit l'unité de débit « m³/h » écrite avec exposant comme « m3/h »
  et **refuse** une unité inconnue (le nœud passe en erreur) au lieu de la prendre,
  sans le dire, pour des kg/s (corrigé le 28/09/2026).
- **Sur une scène résolue par le solveur nodal, le nœud Source continue d'afficher
  15 °C et 1,013 bar**, ses valeurs de construction : lire la température et la
  pression réelles sur un capteur. Les tableaux des pages omettent donc ces sources.
- Un **titre de nœud** est un libellé saisi (« Pompe à courbe — point réseau
  25,87 m³/h ») : il ne suit pas le calcul.

Cycles thermodynamiques
-----------------------

68 scènes, dont **59** validées par un exemple publié.

.. list-table::
   :header-rows: 1
   :widths: 44 56

   * - Scène
     - Validation
   * - :doc:`scenes/brayton_turbine_a_gaz`
     - aucune (scène de démonstration)
   * - :doc:`scenes/brayton_helium_nucleaire`
     - aucune (scène de démonstration)
   * - :doc:`scenes/centrale_a_vapeur_hors_charge_nominale_gicquel_2026_fig_10_4_1`
     - cas des notes de la scène — 13/13 grandeurs retrouvées
   * - :doc:`scenes/circuit_secondaire_d_un_rep_gicquel_2021_fig_8_25`
     - cas des notes de la scène — 17/17 grandeurs retrouvées
   * - :doc:`scenes/circuit_secondaire_de_flamanville_3_gicquel_2026_fig_10_5_1`
     - cas des notes de la scène — 25/25 grandeurs retrouvées
   * - :doc:`scenes/co2_supercritique`
     - aucune (scène de démonstration)
   * - :doc:`scenes/co2_supercritique_a_precompression_gicquel_2021_fig_14_10`
     - cas des notes de la scène — 13/13 grandeurs retrouvées
   * - :doc:`scenes/co2_supercritique_a_recompression_gicquel_2021_fig_14_14`
     - cas des notes de la scène — 14/14 grandeurs retrouvées
   * - :doc:`scenes/co2_supercritique_a_refroidissement_partiel_gicquel_2021_fig_14_15`
     - cas des notes de la scène — 14/14 grandeurs retrouvées
   * - :doc:`scenes/cogeneration_par_microturbine_gicquel_2021_fig_10_14`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/cogeneration_par_moteur_a_gaz_gicquel_2021_fig_10_11`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/combustion_en_boucle_chimique_clc_gicquel_2021_fig_15_45`
     - cas des notes de la scène — 12/12 grandeurs retrouvées
   * - :doc:`scenes/cycle_binaire_eau_ammoniac_gicquel_2021_fig_8_17`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/cycle_combine_a_air_gicquel_2021_fig_14_17`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/cycle_combine_a_recompression_de_vapeur_gicquel_2021_fig_14_25`
     - cas des notes de la scène — 13/13 grandeurs retrouvées
   * - :doc:`scenes/cycle_combine_a_une_pression_gicquel_2021_fig_10_5`
     - cas des notes de la scène — 11/11 grandeurs retrouvées
   * - :doc:`scenes/cycle_combine_a_vapeur_flash_gicquel_2021_fig_14_22`
     - cas des notes de la scène — 17/17 grandeurs retrouvées
   * - :doc:`scenes/cycle_de_brayton_ideal_moran_2003_ex_9_3`
     - ch. 9, Example 9.3 p. 238-240 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/cycle_de_brayton_reel_moran_2003_ex_9_4`
     - ch. 9, Example 9.4 p. 242-243 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/cycle_de_rankine_ideal_moran_2003_ex_8_1`
     - ch. 8, Example 8.1 p. 191-193 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/cycle_de_rankine_reel_moran_2003_ex_8_2`
     - ch. 8, Example 8.2 p. 196-197 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/diffuseur_de_turboreacteur_moran_2003_ex_9_6`
     - ch. 9, Example 9.6 p. 313-314 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/energie_thermique_des_mers_a_cycle_ouvert_gicquel_2021_fig_16_18`
     - cas des notes de la scène — 12/12 grandeurs retrouvées
   * - :doc:`scenes/energie_thermique_des_mers_gicquel_2021_fig_8_30`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/geothermie`
     - aucune (scène de démonstration)
   * - :doc:`scenes/geothermie_a_double_flash_gicquel_2021_fig_16_24`
     - cas des notes de la scène — 13/13 grandeurs retrouvées
   * - :doc:`scenes/geothermie_a_simple_flash_gicquel_2021_fig_16_22`
     - cas des notes de la scène — 11/11 grandeurs retrouvées
   * - :doc:`scenes/geothermie_a_vapeur_directe_gicquel_2021_fig_16_20`
     - cas des notes de la scène — 8/8 grandeurs retrouvées
   * - :doc:`scenes/geothermie_binaire_au_butane_gicquel_2021_fig_16_26`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/geothermie_combinee_vapeur_et_butane_gicquel_2021_fig_16_28`
     - cas des notes de la scène — 11/11 grandeurs retrouvées
   * - :doc:`scenes/moteur_a_essence_gicquel_2021_fig_9_36`
     - cas des notes de la scène — 4/4 grandeurs retrouvées
   * - :doc:`scenes/moteur_a_gaz_gicquel_2021_fig_9_24`
     - cas des notes de la scène — 6/6 grandeurs retrouvées
   * - :doc:`scenes/moteurs_otto_et_diesel_moran_2003_ex_9_1_et_9_2`
     - Example 9.1 p. 228-229 et 9.2 p. 232-234 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/oxycombustion_azep_a_membrane_gicquel_2021_fig_15_46`
     - cas des notes de la scène — 11/11 grandeurs retrouvées
   * - :doc:`scenes/oxycombustion_en_cycle_combine_gicquel_2021_fig_15_41`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/oxycombustion_graz_gicquel_2021_fig_15_44`
     - cas des notes de la scène — 13/13 grandeurs retrouvées
   * - :doc:`scenes/oxycombustion_matiant_gicquel_2021_fig_15_43`
     - cas des notes de la scène — 13/13 grandeurs retrouvées
   * - :doc:`scenes/oxycombustion_water_cycle_gicquel_2021_fig_15_42`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/pile_sofc_et_turbine_a_gaz_gicquel_2021_fig_18_16`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/pile_sofc_gicquel_2021_fig_18_9`
     - cas des notes de la scène — 2/2 grandeurs retrouvées
   * - :doc:`scenes/pile_sofc_refroidie_gicquel_2021_fig_18_12`
     - cas des notes de la scène — 4/4 grandeurs retrouvées
   * - :doc:`scenes/rankine_a_rechauffeur_a_surface_gicquel_2021_fig_8_11`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/rankine_a_resurchauffe_gicquel_2021_fig_8_8`
     - cas des notes de la scène — 13/13 grandeurs retrouvées
   * - :doc:`scenes/rankine_a_soutirage_a_30_bar_gicquel_2011_fig_16_1_11`
     - cas des notes de la scène — 12/12 grandeurs retrouvées
   * - :doc:`scenes/rankine_a_soutirage_et_melange_gicquel_2021_fig_8_10`
     - cas des notes de la scène — 11/11 grandeurs retrouvées
   * - :doc:`scenes/rankine_centrale_a_vapeur`
     - aucune (scène de démonstration)
   * - :doc:`scenes/rankine_cycle_vapeur`
     - aucune (scène de démonstration)
   * - :doc:`scenes/rankine_supercritique_gicquel_2021_fig_8_15`
     - cas des notes de la scène — 12/12 grandeurs retrouvées
   * - :doc:`scenes/reacteur_a_boulets_a_echangeur_intermediaire_gicquel_2021_fig_15_27`
     - cas des notes de la scène — 15/15 grandeurs retrouvées
   * - :doc:`scenes/reacteur_a_eau_supercritique_gicquel_2021_fig_15_20`
     - cas des notes de la scène — 13/13 grandeurs retrouvées
   * - :doc:`scenes/rechauffeur_ouvert_moran_2003_ex_8_4`
     - ch. 8, Example 8.4 p. 204-206 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/solaire_a_concentration_segs`
     - aucune (scène de démonstration)
   * - :doc:`scenes/trigeneration_par_microturbine_et_absorption_gicquel_2021_fig_10_20`
     - cas des notes de la scène — 15/15 grandeurs retrouvées
   * - :doc:`scenes/turbine_a_gaz_a_air_humide_gicquel_2021_fig_14_7`
     - cas des notes de la scène — 16/16 grandeurs retrouvées
   * - :doc:`scenes/turbine_a_gaz_a_air_refroidi_gicquel_2021_fig_9_8`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/turbine_a_gaz_a_combustion_sequentielle_gicquel_2021_fig_9_7`
     - cas des notes de la scène — 6/6 grandeurs retrouvées
   * - :doc:`scenes/turbine_a_gaz_a_compression_refroidie_gicquel_2021_fig_9_6`
     - cas des notes de la scène — 6/6 grandeurs retrouvées
   * - :doc:`scenes/turbine_a_gaz_a_cycle_ferme_a_helium_gicquel_2011_fig_12_1_20`
     - cas des notes de la scène — 5/5 grandeurs retrouvées
   * - :doc:`scenes/turbine_a_gaz_a_injection_de_vapeur_gicquel_2011_fig_12_1_32`
     - cas des notes de la scène — 6/6 grandeurs retrouvées
   * - :doc:`scenes/turbine_a_gaz_a_regeneration_gicquel_2021_fig_9_4`
     - cas des notes de la scène — 8/8 grandeurs retrouvées
   * - :doc:`scenes/turbine_a_gaz_modele_detaille`
     - aucune (scène de démonstration)
   * - :doc:`scenes/turbine_a_gaz_air_standard_moran_2003_ex_9_3_et_9_4`
     - ch. 9, Ex. 9.3 p. 238-240 et 9.4 p. 242-243 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/turbine_a_gaz_refroidie_sequentielle_regeneree_gicquel_2011_fig_12_1_30`
     - cas des notes de la scène — 11/11 grandeurs retrouvées
   * - :doc:`scenes/turbine_a_gaz_simple_gicquel_2011_fig_12_1_18`
     - cas des notes de la scène — 5/5 grandeurs retrouvées
   * - :doc:`scenes/turboreacteur`
     - aucune (scène de démonstration)
   * - :doc:`scenes/turboreacteur_a_double_flux_gicquel_2021_fig_9_17`
     - cas des notes de la scène — 13/13 grandeurs retrouvées
   * - :doc:`scenes/turboreacteur_a_postcombustion_gicquel_2011_fig_12_2_21`
     - cas des notes de la scène — 7/7 grandeurs retrouvées
   * - :doc:`scenes/tuyere_de_turboreacteur_moran_2003_ex_9_6`
     - ch. 9, Example 9.6 p. 313-315 — 1/1 grandeurs retrouvées

.. toctree::
   :hidden:

   scenes/brayton_turbine_a_gaz
   scenes/brayton_helium_nucleaire
   scenes/centrale_a_vapeur_hors_charge_nominale_gicquel_2026_fig_10_4_1
   scenes/circuit_secondaire_d_un_rep_gicquel_2021_fig_8_25
   scenes/circuit_secondaire_de_flamanville_3_gicquel_2026_fig_10_5_1
   scenes/co2_supercritique
   scenes/co2_supercritique_a_precompression_gicquel_2021_fig_14_10
   scenes/co2_supercritique_a_recompression_gicquel_2021_fig_14_14
   scenes/co2_supercritique_a_refroidissement_partiel_gicquel_2021_fig_14_15
   scenes/cogeneration_par_microturbine_gicquel_2021_fig_10_14
   scenes/cogeneration_par_moteur_a_gaz_gicquel_2021_fig_10_11
   scenes/combustion_en_boucle_chimique_clc_gicquel_2021_fig_15_45
   scenes/cycle_binaire_eau_ammoniac_gicquel_2021_fig_8_17
   scenes/cycle_combine_a_air_gicquel_2021_fig_14_17
   scenes/cycle_combine_a_recompression_de_vapeur_gicquel_2021_fig_14_25
   scenes/cycle_combine_a_une_pression_gicquel_2021_fig_10_5
   scenes/cycle_combine_a_vapeur_flash_gicquel_2021_fig_14_22
   scenes/cycle_de_brayton_ideal_moran_2003_ex_9_3
   scenes/cycle_de_brayton_reel_moran_2003_ex_9_4
   scenes/cycle_de_rankine_ideal_moran_2003_ex_8_1
   scenes/cycle_de_rankine_reel_moran_2003_ex_8_2
   scenes/diffuseur_de_turboreacteur_moran_2003_ex_9_6
   scenes/energie_thermique_des_mers_a_cycle_ouvert_gicquel_2021_fig_16_18
   scenes/energie_thermique_des_mers_gicquel_2021_fig_8_30
   scenes/geothermie
   scenes/geothermie_a_double_flash_gicquel_2021_fig_16_24
   scenes/geothermie_a_simple_flash_gicquel_2021_fig_16_22
   scenes/geothermie_a_vapeur_directe_gicquel_2021_fig_16_20
   scenes/geothermie_binaire_au_butane_gicquel_2021_fig_16_26
   scenes/geothermie_combinee_vapeur_et_butane_gicquel_2021_fig_16_28
   scenes/moteur_a_essence_gicquel_2021_fig_9_36
   scenes/moteur_a_gaz_gicquel_2021_fig_9_24
   scenes/moteurs_otto_et_diesel_moran_2003_ex_9_1_et_9_2
   scenes/oxycombustion_azep_a_membrane_gicquel_2021_fig_15_46
   scenes/oxycombustion_en_cycle_combine_gicquel_2021_fig_15_41
   scenes/oxycombustion_graz_gicquel_2021_fig_15_44
   scenes/oxycombustion_matiant_gicquel_2021_fig_15_43
   scenes/oxycombustion_water_cycle_gicquel_2021_fig_15_42
   scenes/pile_sofc_et_turbine_a_gaz_gicquel_2021_fig_18_16
   scenes/pile_sofc_gicquel_2021_fig_18_9
   scenes/pile_sofc_refroidie_gicquel_2021_fig_18_12
   scenes/rankine_a_rechauffeur_a_surface_gicquel_2021_fig_8_11
   scenes/rankine_a_resurchauffe_gicquel_2021_fig_8_8
   scenes/rankine_a_soutirage_a_30_bar_gicquel_2011_fig_16_1_11
   scenes/rankine_a_soutirage_et_melange_gicquel_2021_fig_8_10
   scenes/rankine_centrale_a_vapeur
   scenes/rankine_cycle_vapeur
   scenes/rankine_supercritique_gicquel_2021_fig_8_15
   scenes/reacteur_a_boulets_a_echangeur_intermediaire_gicquel_2021_fig_15_27
   scenes/reacteur_a_eau_supercritique_gicquel_2021_fig_15_20
   scenes/rechauffeur_ouvert_moran_2003_ex_8_4
   scenes/solaire_a_concentration_segs
   scenes/trigeneration_par_microturbine_et_absorption_gicquel_2021_fig_10_20
   scenes/turbine_a_gaz_a_air_humide_gicquel_2021_fig_14_7
   scenes/turbine_a_gaz_a_air_refroidi_gicquel_2021_fig_9_8
   scenes/turbine_a_gaz_a_combustion_sequentielle_gicquel_2021_fig_9_7
   scenes/turbine_a_gaz_a_compression_refroidie_gicquel_2021_fig_9_6
   scenes/turbine_a_gaz_a_cycle_ferme_a_helium_gicquel_2011_fig_12_1_20
   scenes/turbine_a_gaz_a_injection_de_vapeur_gicquel_2011_fig_12_1_32
   scenes/turbine_a_gaz_a_regeneration_gicquel_2021_fig_9_4
   scenes/turbine_a_gaz_modele_detaille
   scenes/turbine_a_gaz_air_standard_moran_2003_ex_9_3_et_9_4
   scenes/turbine_a_gaz_refroidie_sequentielle_regeneree_gicquel_2011_fig_12_1_30
   scenes/turbine_a_gaz_simple_gicquel_2011_fig_12_1_18
   scenes/turboreacteur
   scenes/turboreacteur_a_double_flux_gicquel_2021_fig_9_17
   scenes/turboreacteur_a_postcombustion_gicquel_2011_fig_12_2_21
   scenes/tuyere_de_turboreacteur_moran_2003_ex_9_6

Froid et cryogénie
------------------

76 scènes, dont **61** validées par un exemple publié.

.. list-table::
   :header-rows: 1
   :widths: 44 56

   * - Scène
     - Validation
   * - :doc:`scenes/absorption_libr_h2o_simple_effet_100_kw_meunier_2010_tab_9_2`
     - ch. 9, § 9.1, tableau 9.2 p. 251-252 — 6/6 grandeurs retrouvées
   * - :doc:`scenes/absorption_libr_h2o_simple_effet_gicquel_2021_fig_13_17`
     - cas des notes de la scène — 12/12 grandeurs retrouvées
   * - :doc:`scenes/absorption_nh3_h2o_tillner_roth_1998_tab_4`
     - Table 4 p. 79 et 82 (propriétés : Pátek & Klomfar 1995 éq. 6, 9, 10) — 2/2 grandeurs retrouvées
   * - :doc:`scenes/absorption_nh3_lino3_sun_1998_tab_4_et_5`
     - Tables 4 et 5 p. 362-363 (propriétés : Infante Ferreira 1984 éq. 11, 16-18) — 8/8 grandeurs retrouvées
   * - :doc:`scenes/absorption_a_simple_effet`
     - aucune (scène de démonstration)
   * - :doc:`scenes/ballon_de_flash_r134a_gicquel_2021_fig_11_5`
     - ch. 11, Fig. 11.5 p. 291 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/bi_etage_a_evaporateur_moyenne_pression_r134a_gicquel_2021_fig_11_9`
     - cas des notes de la scène — 11/11 grandeurs retrouvées
   * - :doc:`scenes/bi_etage_a_injection_partielle_r134a_gicquel_2021_fig_11_8`
     - cas des notes de la scène — 8/8 grandeurs retrouvées
   * - :doc:`scenes/bi_etage_a_injection_totale_r134a_gicquel_2021_fig_11_5`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/brayton_inverse_a_helium_gicquel_2021_fig_11_38`
     - cas des notes de la scène — 5/5 grandeurs retrouvées
   * - :doc:`scenes/cascade_r134a_gicquel_2021_fig_11_11`
     - cas des notes de la scène — 8/8 grandeurs retrouvées
   * - :doc:`scenes/cascade_r245ca_nh3_de_sterilisation_du_lait_gicquel_2021_fig_11_13`
     - cas des notes de la scène — 15/15 grandeurs retrouvées
   * - :doc:`scenes/claude_liquefaction_de_l_azote_gicquel_2021_fig_11_40`
     - cas des notes de la scène — 6/6 grandeurs retrouvées
   * - :doc:`scenes/climatisation_automobile_a_brayton_inverse_ouvert_gicquel_2021_fig_11_28`
     - cas des notes de la scène — 6/6 grandeurs retrouvées
   * - :doc:`scenes/co2_supercritique_a_ejecteur_gicquel_2021_fig_11_25`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/cryogenie`
     - aucune (scène de démonstration)
   * - :doc:`scenes/1_cycle_mono_etage`
     - aucune (scène de démonstration)
   * - :doc:`scenes/2_bi_etage_inj_partielle_desurchauffe_par_detendeur`
     - aucune (scène de démonstration)
   * - :doc:`scenes/3_bi_etage_inj_partielle_sous_refroid_et_desurchauffe`
     - aucune (scène de démonstration)
   * - :doc:`scenes/4_bi_etage_inj_partielle_sous_refroidissement`
     - aucune (scène de démonstration)
   * - :doc:`scenes/5_bi_etage_injection_totale`
     - aucune (scène de démonstration)
   * - :doc:`scenes/6_economiseur_a_injection_partielle`
     - aucune (scène de démonstration)
   * - :doc:`scenes/7_economiseur_a_injection_totale`
     - aucune (scène de démonstration)
   * - :doc:`scenes/8_cascade_r744_r507a_evapocondenseur`
     - aucune (scène de démonstration)
   * - :doc:`scenes/desurchauffeur_r134a_gicquel_2021_fig_11_1_et_11_5`
     - ch. 11, Fig. 11.1 p. 288, Fig. 11.5 p. 291 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/froid_co2_transcritique_echangeur_interne_meunier_2010_tab_2_1`
     - ch. 2, tableau 2.1 p. 44-46 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/froid_bi_etage_injection_totale_nh3_isentropique_meunier_2010_p_188`
     - ch. 7, § 7.1.2, exemple p. 188-189 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/froid_bi_etage_injection_totale_nh3_rendement_0_83_meunier_2010_p_188`
     - ch. 7, § 7.1.2, exemple p. 188-189 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/froid_cascade_r_404a_r_23_isentropique_meunier_2010_p_210`
     - ch. 7, cascade fig. 7.45-7.47 p. 208-210 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/froid_cascade_r_404a_r_23_rendement_0_5_meunier_2010_p_210`
     - ch. 7, cascade fig. 7.45-7.47 p. 208-210 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/froid_chambre_froide_dincer_2003`
     - cas des notes de la scène — 4/4 grandeurs retrouvées
   * - :doc:`scenes/froid_cinq_fluides_r_134a_meunier_2010_tab_3_19`
     - ch. 3, tableau 3.19 p. 114-115 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/froid_cinq_fluides_r_22_meunier_2010_tab_3_19`
     - ch. 3, tableau 3.19 p. 114-115 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/froid_cinq_fluides_r_600a_meunier_2010_tab_3_19`
     - ch. 3, tableau 3.19 p. 114-115 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/froid_cinq_fluides_r_717_meunier_2010_tab_3_19`
     - ch. 3, tableau 3.19 p. 114-115 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/froid_cinq_fluides_r_718_meunier_2010_tab_3_19`
     - ch. 3, tableau 3.19 p. 114-115 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/froid_cycle_de_reference_r_134a_meunier_2010_tab_4_1`
     - ch. 4, tableau 4.1 p. 125-126 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/froid_cycle_de_reference_r_404a_meunier_2010_tab_4_1`
     - ch. 4, tableau 4.1 p. 125-126 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/froid_cycle_de_reference_r_717_meunier_2010_tab_4_1`
     - ch. 4, tableau 4.1 p. 125-126 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/froid_echangeur_liquide_vapeur_r_134a_meunier_2010_tab_4_6`
     - ch. 4, tableau 4.6 p. 138-140 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/froid_echangeur_liquide_vapeur_r_717_meunier_2010_tab_4_6`
     - ch. 4, tableau 4.6 p. 138-140 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/froid_groupe_r_407c_deux_regimes_meunier_2010_tab_11_1`
     - ch. 11, § 11.2, tableaux 11.1a et 11.1b p. 292-293 — 16/16 grandeurs retrouvées
   * - :doc:`scenes/froid_mono_etage_nh3_30_30_isentropique_meunier_2010_p_188`
     - ch. 7, exemple p. 188-189 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/froid_mono_etage_nh3_30_30_rendement_0_6_meunier_2010_p_188`
     - ch. 7, exemple p. 188-189 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/froid_refroidissement_et_congelation_des_aliments_ashrae_2018_sun_2012`
     - cas des notes de la scène — 6/6 grandeurs retrouvées
   * - :doc:`scenes/froid_rendements_compresseur_cycle_constructeur_et_bitzer_w2na_meunier_2010_p_166_169`
     - ch. 6, § 6.2.1-6.2.2, tableaux 6.1-6.4 p. 166-169 — 18/18 grandeurs retrouvées
   * - :doc:`scenes/froid_six_fluides_r_134a_10_kw_meunier_2010_tab_7_1`
     - ch. 7, tableau 7.1 p. 183-184 — 14/14 grandeurs retrouvées
   * - :doc:`scenes/froid_six_fluides_r_22_10_kw_meunier_2010_tab_7_1`
     - ch. 7, tableau 7.1 p. 183-184 — 15/15 grandeurs retrouvées
   * - :doc:`scenes/froid_six_fluides_r_404a_10_kw_meunier_2010_tab_7_1`
     - ch. 7, tableau 7.1 p. 183-184 — 15/15 grandeurs retrouvées
   * - :doc:`scenes/froid_six_fluides_r_407c_10_kw_meunier_2010_tab_7_1`
     - ch. 7, tableau 7.1 p. 183-184 — 8/8 grandeurs retrouvées
   * - :doc:`scenes/froid_six_fluides_r_410a_10_kw_meunier_2010_tab_7_1`
     - ch. 7, tableau 7.1 p. 183-184 — 15/15 grandeurs retrouvées
   * - :doc:`scenes/froid_six_fluides_r_717_10_kw_meunier_2010_tab_7_1`
     - ch. 7, tableau 7.1 p. 183-184 — 15/15 grandeurs retrouvées
   * - :doc:`scenes/froid_r_134a_9_bar_moran_2003_ex_8_6`
     - ch. 8, Example 8.6 p. 214-215 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/froid_r_134a_ideal_moran_2003_ex_8_5`
     - ch. 8, Example 8.5 p. 212-213 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/froid_r_134a_reel_moran_2003_ex_8_7`
     - ch. 8, Example 8.7 p. 215-216 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/givrage_d_une_plaque_froide_sahin_1994_fig_3`
     - Fig. 3 p. 109 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/groupe_frigorifique_assemble_moran_2003_ex_8_5_a_8_7`
     - ch. 8, Examples 8.5, 8.6, 8.7 p. 212-216 — 9/9 grandeurs retrouvées
   * - :doc:`scenes/groupe_froid_a_charge_partielle_ashrae_2024_ch_43_fig_13`
     - ch. 43, Fig. 13 p. 43.15 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/groupe_froid_raccorde_eau_glacee_et_condenseur_a_eau`
     - aucune (scène de démonstration)
   * - :doc:`scenes/linde_liquefaction_de_l_azote_gicquel_2021_fig_11_36`
     - cas des notes de la scène — 6/6 grandeurs retrouvées
   * - :doc:`scenes/linde_liquefaction_du_methane_gicquel_2021_fig_11_33`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/liquefaction_de_l_azote_claude_kapitza_venkatarathnam_2008`
     - Venkatarathnam 2008, tableau 1.4, p. 42 — grandeurs retrouvées
   * - :doc:`scenes/liquefaction_de_l_azote_linde_hampson_dincer_et_kanoglu_2010`
     - Dincer et Kanoglu 2010, tableaux 5.1 et 5.2, p. 231 — grandeurs retrouvées
   * - :doc:`scenes/liquefaction_simple`
     - aucune (scène de démonstration)
   * - :doc:`scenes/machine_frigorifique_a_aerocondenseur_gicquel_2021_fig_5_25`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/machine_frigorifique_a_tour_de_refroidissement_gicquel_2021_fig_5_26`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/machine_frigorifique_bi_etagee`
     - aucune (scène de démonstration)
   * - :doc:`scenes/machine_frigorifique`
     - aucune (scène de démonstration)
   * - :doc:`scenes/machine_frigorifique_de_15_kw_gicquel_2026_fig_10_3_1`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/machine_frigorifique_r407c_gicquel_2021_fig_11_14`
     - cas des notes de la scène — 8/8 grandeurs retrouvées
   * - :doc:`scenes/mise_en_froid_d_une_saumure_ashrae_refrigeration_2018_ch_13`
     - ch. 13, Example 1 Pulldown Time, p. 13.4 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/module_frigorifique_r290_de_vehicule_electrique`
     - aucune (scène de démonstration)
   * - :doc:`scenes/pompe_a_chaleur_r134a_gicquel_2021_fig_11_41`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/pompe_a_chaleur_sur_eaux_usees_rex_energido_arras_le_guilly_2015`
     - p. 9 (fiche Carrier 61WG 090), p. 14, 17-18 (moyennes d'octobre 2014) — 2/2 grandeurs retrouvées
   * - :doc:`scenes/separateur_r134a_gicquel_2021_fig_11_5`
     - ch. 11, Fig. 11.5 p. 291 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/stockage_par_nodules_climatisation_desmons_2009`
     - cas des notes de la scène — 4/4 grandeurs retrouvées

.. toctree::
   :hidden:

   scenes/absorption_libr_h2o_simple_effet_100_kw_meunier_2010_tab_9_2
   scenes/absorption_libr_h2o_simple_effet_gicquel_2021_fig_13_17
   scenes/absorption_nh3_h2o_tillner_roth_1998_tab_4
   scenes/absorption_nh3_lino3_sun_1998_tab_4_et_5
   scenes/absorption_a_simple_effet
   scenes/ballon_de_flash_r134a_gicquel_2021_fig_11_5
   scenes/bi_etage_a_evaporateur_moyenne_pression_r134a_gicquel_2021_fig_11_9
   scenes/bi_etage_a_injection_partielle_r134a_gicquel_2021_fig_11_8
   scenes/bi_etage_a_injection_totale_r134a_gicquel_2021_fig_11_5
   scenes/brayton_inverse_a_helium_gicquel_2021_fig_11_38
   scenes/cascade_r134a_gicquel_2021_fig_11_11
   scenes/cascade_r245ca_nh3_de_sterilisation_du_lait_gicquel_2021_fig_11_13
   scenes/claude_liquefaction_de_l_azote_gicquel_2021_fig_11_40
   scenes/climatisation_automobile_a_brayton_inverse_ouvert_gicquel_2021_fig_11_28
   scenes/co2_supercritique_a_ejecteur_gicquel_2021_fig_11_25
   scenes/cryogenie
   scenes/1_cycle_mono_etage
   scenes/2_bi_etage_inj_partielle_desurchauffe_par_detendeur
   scenes/3_bi_etage_inj_partielle_sous_refroid_et_desurchauffe
   scenes/4_bi_etage_inj_partielle_sous_refroidissement
   scenes/5_bi_etage_injection_totale
   scenes/6_economiseur_a_injection_partielle
   scenes/7_economiseur_a_injection_totale
   scenes/8_cascade_r744_r507a_evapocondenseur
   scenes/desurchauffeur_r134a_gicquel_2021_fig_11_1_et_11_5
   scenes/froid_co2_transcritique_echangeur_interne_meunier_2010_tab_2_1
   scenes/froid_bi_etage_injection_totale_nh3_isentropique_meunier_2010_p_188
   scenes/froid_bi_etage_injection_totale_nh3_rendement_0_83_meunier_2010_p_188
   scenes/froid_cascade_r_404a_r_23_isentropique_meunier_2010_p_210
   scenes/froid_cascade_r_404a_r_23_rendement_0_5_meunier_2010_p_210
   scenes/froid_chambre_froide_dincer_2003
   scenes/froid_cinq_fluides_r_134a_meunier_2010_tab_3_19
   scenes/froid_cinq_fluides_r_22_meunier_2010_tab_3_19
   scenes/froid_cinq_fluides_r_600a_meunier_2010_tab_3_19
   scenes/froid_cinq_fluides_r_717_meunier_2010_tab_3_19
   scenes/froid_cinq_fluides_r_718_meunier_2010_tab_3_19
   scenes/froid_cycle_de_reference_r_134a_meunier_2010_tab_4_1
   scenes/froid_cycle_de_reference_r_404a_meunier_2010_tab_4_1
   scenes/froid_cycle_de_reference_r_717_meunier_2010_tab_4_1
   scenes/froid_echangeur_liquide_vapeur_r_134a_meunier_2010_tab_4_6
   scenes/froid_echangeur_liquide_vapeur_r_717_meunier_2010_tab_4_6
   scenes/froid_groupe_r_407c_deux_regimes_meunier_2010_tab_11_1
   scenes/froid_mono_etage_nh3_30_30_isentropique_meunier_2010_p_188
   scenes/froid_mono_etage_nh3_30_30_rendement_0_6_meunier_2010_p_188
   scenes/froid_refroidissement_et_congelation_des_aliments_ashrae_2018_sun_2012
   scenes/froid_rendements_compresseur_cycle_constructeur_et_bitzer_w2na_meunier_2010_p_166_169
   scenes/froid_six_fluides_r_134a_10_kw_meunier_2010_tab_7_1
   scenes/froid_six_fluides_r_22_10_kw_meunier_2010_tab_7_1
   scenes/froid_six_fluides_r_404a_10_kw_meunier_2010_tab_7_1
   scenes/froid_six_fluides_r_407c_10_kw_meunier_2010_tab_7_1
   scenes/froid_six_fluides_r_410a_10_kw_meunier_2010_tab_7_1
   scenes/froid_six_fluides_r_717_10_kw_meunier_2010_tab_7_1
   scenes/froid_r_134a_9_bar_moran_2003_ex_8_6
   scenes/froid_r_134a_ideal_moran_2003_ex_8_5
   scenes/froid_r_134a_reel_moran_2003_ex_8_7
   scenes/givrage_d_une_plaque_froide_sahin_1994_fig_3
   scenes/groupe_frigorifique_assemble_moran_2003_ex_8_5_a_8_7
   scenes/groupe_froid_a_charge_partielle_ashrae_2024_ch_43_fig_13
   scenes/groupe_froid_raccorde_eau_glacee_et_condenseur_a_eau
   scenes/linde_liquefaction_de_l_azote_gicquel_2021_fig_11_36
   scenes/linde_liquefaction_du_methane_gicquel_2021_fig_11_33
   scenes/liquefaction_de_l_azote_claude_kapitza_venkatarathnam_2008
   scenes/liquefaction_de_l_azote_linde_hampson_dincer_et_kanoglu_2010
   scenes/liquefaction_simple
   scenes/machine_frigorifique_a_aerocondenseur_gicquel_2021_fig_5_25
   scenes/machine_frigorifique_a_tour_de_refroidissement_gicquel_2021_fig_5_26
   scenes/machine_frigorifique_bi_etagee
   scenes/machine_frigorifique
   scenes/machine_frigorifique_de_15_kw_gicquel_2026_fig_10_3_1
   scenes/machine_frigorifique_r407c_gicquel_2021_fig_11_14
   scenes/mise_en_froid_d_une_saumure_ashrae_refrigeration_2018_ch_13
   scenes/module_frigorifique_r290_de_vehicule_electrique
   scenes/pompe_a_chaleur_r134a_gicquel_2021_fig_11_41
   scenes/pompe_a_chaleur_sur_eaux_usees_rex_energido_arras_le_guilly_2015
   scenes/separateur_r134a_gicquel_2021_fig_11_5
   scenes/stockage_par_nodules_climatisation_desmons_2009

Hydraulique
-----------

19 scènes, dont **0** validées par un exemple publié.

.. list-table::
   :header-rows: 1
   :widths: 44 56

   * - Scène
     - Validation
   * - :doc:`scenes/remplissage_regule_par_niveau`
     - aucune (scène de démonstration)
   * - :doc:`scenes/eau_glacee_glycolee_meg_30`
     - aucune (scène de démonstration)
   * - :doc:`scenes/coudes_90_influence_du_rayon_r_d_sur_le_debit`
     - aucune (scène de démonstration)
   * - :doc:`scenes/pompe_deux_branches_en_pression`
     - aucune (scène de démonstration)
   * - :doc:`scenes/pompe_et_vanne_d_equilibrage`
     - aucune (scène de démonstration)
   * - :doc:`scenes/pompes_en_parallele_avec_clapets`
     - aucune (scène de démonstration)
   * - :doc:`scenes/pompes_en_serie_surpression`
     - aucune (scène de démonstration)
   * - :doc:`scenes/reducteur_de_pression_et_buses`
     - aucune (scène de démonstration)
   * - :doc:`scenes/regulateur_de_pression_differentielle_stap`
     - aucune (scène de démonstration)
   * - :doc:`scenes/regulation_de_debit_par_pid`
     - aucune (scène de démonstration)
   * - :doc:`scenes/vanne_d_isolement_fermee`
     - aucune (scène de démonstration)
   * - :doc:`scenes/vannes_2_voies_debit_variable`
     - aucune (scène de démonstration)
   * - :doc:`scenes/reseau_de_distribution`
     - aucune (scène de démonstration)
   * - :doc:`scenes/reseau_synthetique_164_noeuds`
     - aucune (scène de démonstration)
   * - :doc:`scenes/usine_reseau_industriel_maille`
     - aucune (scène de démonstration)
   * - :doc:`scenes/montage_en_injection`
     - aucune (scène de démonstration)
   * - :doc:`scenes/montage_en_melange`
     - aucune (scène de démonstration)
   * - :doc:`scenes/montage_en_repartition_decharge`
     - aucune (scène de démonstration)
   * - :doc:`scenes/vanne_grande_ouverte`
     - aucune (scène de démonstration)

.. toctree::
   :hidden:

   scenes/remplissage_regule_par_niveau
   scenes/eau_glacee_glycolee_meg_30
   scenes/coudes_90_influence_du_rayon_r_d_sur_le_debit
   scenes/pompe_deux_branches_en_pression
   scenes/pompe_et_vanne_d_equilibrage
   scenes/pompes_en_parallele_avec_clapets
   scenes/pompes_en_serie_surpression
   scenes/reducteur_de_pression_et_buses
   scenes/regulateur_de_pression_differentielle_stap
   scenes/regulation_de_debit_par_pid
   scenes/vanne_d_isolement_fermee
   scenes/vannes_2_voies_debit_variable
   scenes/reseau_de_distribution
   scenes/reseau_synthetique_164_noeuds
   scenes/usine_reseau_industriel_maille
   scenes/montage_en_injection
   scenes/montage_en_melange
   scenes/montage_en_repartition_decharge
   scenes/vanne_grande_ouverte

Composants et utilités
----------------------

169 scènes, dont **148** validées par un exemple publié.

.. list-table::
   :header-rows: 1
   :widths: 44 56

   * - Scène
     - Validation
   * - :doc:`scenes/absorbeur_a_l_huile_methode_de_kremser_aspen_hysys_haydary_2019_ex_6_8`
     - Example 6.8 p. 145-148, Tables 6.7 et 6.8 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/adsorption_percee_et_dimensionnement_seader_2011_tan_2014`
     - cas des notes de la scène — 5/5 grandeurs retrouvées
   * - :doc:`scenes/aerorefrigerant_feidt_2010_be_8940`
     - § 3.3.10, tableaux 7 et 8, p. BE 8 940-16/-17 — 7/7 grandeurs retrouvées
   * - :doc:`scenes/air_chauffe_dans_une_gaine_moran_2003_ex_10_2`
     - § 10.5.2, Example 10.2 (p. 330-332 du PDF) — 3/3 grandeurs retrouvées
   * - :doc:`scenes/air_comprime_compresseur_a_vitesse_variable_ballon_et_purge`
     - aucune (scène de démonstration)
   * - :doc:`scenes/air_comprime_compresseur_tout_ou_rien_ballon_dimensionne_et_purge`
     - aucune (scène de démonstration)
   * - :doc:`scenes/air_comprime_fuites_et_essai_de_fuites_saidur_2010_wang_2009_bref_2009`
     - cas des notes de la scène — 3/3 grandeurs retrouvées
   * - :doc:`scenes/air_humide_humidification_vapeur_ashrae_2021_ex_5`
     - ch. 1, Example 5 p. 1.15 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/air_humide_melange_adiabatique_ashrae_2021_ex_4`
     - ch. 1, Example 4 p. 1.14 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/air_neuf_ashrae_fundamentals_2021_ch_1_ex_2_et_3`
     - ch. 1, Examples 2 et 3 p. 1.12 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/alternateur_et_reducteur_pertes_bernot_2003_shigley_2024`
     - D 3 552 (2003), tableau 1 et figure 4 ; Shigley 2024, exemple 15-3 — grandeurs retrouvées
   * - :doc:`scenes/appoint_electrique_d_une_chaufferie_gaz_spot_et_afrr`
     - aucune (scène de démonstration)
   * - :doc:`scenes/audit_calorifuge_tube_conduite_et_cuve_beggs_et_capehart`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/audit_charge_d_un_moteur_et_eau_de_tour`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/audit_chaudieres_rendement_et_exces_d_air_desai`
     - cas des notes de la scène — 6/6 grandeurs retrouvées
   * - :doc:`scenes/audit_combustion_siegert_et_exces_d_air_bref_2009`
     - cas des notes de la scène — 4/4 grandeurs retrouvées
   * - :doc:`scenes/audit_conduites_de_vapeur_et_calorifuge_desai`
     - cas des notes de la scène — 11/11 grandeurs retrouvées
   * - :doc:`scenes/audit_debit_variable_ventilateur_et_pompe_krarti_et_beggs`
     - cas des notes de la scène — 17/17 grandeurs retrouvées
   * - :doc:`scenes/audit_degres_jours_et_cogeneration_beggs_et_krarti`
     - cas des notes de la scène — 17/17 grandeurs retrouvées
   * - :doc:`scenes/audit_droite_de_chauffage_et_cusum_beggs_2002_ex_4_4`
     - Beggs 2002, exemple 4.4 et tableau 4.9, p. 68-70 — grandeurs retrouvées
   * - :doc:`scenes/audit_droite_non_conforme_36_mois_donnees_algerie_thermies`
     - aucune (scène de démonstration)
   * - :doc:`scenes/audit_echangeurs_et_tour_de_refroidissement_desai`
     - cas des notes de la scène — 12/12 grandeurs retrouvées
   * - :doc:`scenes/audit_electricite_avant_et_apres_krarti_2011_ch_5`
     - cas des notes de la scène — 7/7 grandeurs retrouvées
   * - :doc:`scenes/audit_enveloppe_consigne_et_portes_doty`
     - cas des notes de la scène — 7/7 grandeurs retrouvées
   * - :doc:`scenes/audit_etancheite_degres_jours_et_eau_chaude_krarti_ashrae_shapiro`
     - cas des notes de la scène — 15/15 grandeurs retrouvées
   * - :doc:`scenes/audit_four_a_induction_et_six_actions_ashok_kumar`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/audit_free_cooling_a_eau_doty_2016`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/audit_groupe_froid_courroie_moteur_et_pompe_desai`
     - cas des notes de la scène — 7/7 grandeurs retrouvées
   * - :doc:`scenes/audit_lumiere_du_jour_moteur_et_ventilateurs_krarti_turner_rossiter_thumann`
     - cas des notes de la scène — 8/8 grandeurs retrouvées
   * - :doc:`scenes/audit_parois_toiture_et_vitrage_beggs_et_krarti`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/audit_recuperation_de_chaleur_beggs`
     - cas des notes de la scène — 13/13 grandeurs retrouvées
   * - :doc:`scenes/audit_remplacements_a_meilleur_rendement_krarti_2011`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/audit_rentabilite_cout_global_et_droite_capehart_et_beggs`
     - cas des notes de la scène — 14/14 grandeurs retrouvées
   * - :doc:`scenes/audit_rentabilite_droite_et_cusum_desai`
     - cas des notes de la scène — 8/8 grandeurs retrouvées
   * - :doc:`scenes/audit_rentabilite_moteurs_pompes_et_eclairage_jayamaha_rossiter_turner`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/audit_rentabilite_retour_van_et_tri_towler_2022_ex_9_4`
     - Towler et Sinnott 2022, exemple 9.4 ; BREF 2009, tableau 3.26 — grandeurs retrouvées
   * - :doc:`scenes/audit_siderurgie_actions_et_pont_roulant_dutta`
     - cas des notes de la scène — 4/4 grandeurs retrouvées
   * - :doc:`scenes/audit_synthese_de_huit_actions_donnees_algerie_da`
     - aucune (scène de démonstration)
   * - :doc:`scenes/audit_tarif_electrique_et_stockage_de_glace`
     - cas des notes de la scène — 18/18 grandeurs retrouvées
   * - :doc:`scenes/audit_tirage_thermique_et_bain_ouvert`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/audit_transformateurs_en_parallele_et_classe_de_moteur`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/audit_ventilateur_moteur_eclairage_et_condensats_beggs_et_capehart`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/audit_ventilateurs_froid_eau_et_air_neuf_doty`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/audit_vitesse_variable_et_rognage_de_roue_desai`
     - cas des notes de la scène — 9/9 grandeurs retrouvées
   * - :doc:`scenes/ballon_melange_kalogirou_2014_ex_5_2`
     - Example 5.2 p. 286-287, Table 5.3 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/ballon_stratifie`
     - aucune (scène de démonstration)
   * - :doc:`scenes/batiment_cta_double_flux_et_radiateurs`
     - aucune (scène de démonstration)
   * - :doc:`scenes/batterie_chaude_nut_cengel_2015_ex_11_6`
     - Example 11-6 p. 671 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/batterie_froide_a_sortie_imposee_trott_2000_ex_24_8_ashrae_2008_ch_22_ex_2`
     - Trott & Welch 2000 ch. 24 Ex. 24.8 p. 249-250 ; ASHRAE S&E 2008 ch. 22 Ex. 2 p. 22.8 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/batterie_froide_expert_ashrae_hvac_2008_ch_22_ex_3`
     - ch. 22, Example 3 p. 22.13 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/batterie_froide_seche_ashrae_2008_ch_22_ex_1`
     - ch. 22, Example 1 p. 22.8 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/bouteille_de_decouplage_wang_2001_table_7_8`
     - table 7.8 p. 7.42 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/compresseur_d_air_refroidi_gicquel_2026_fig_10_2_1`
     - cas des notes de la scène — 5/5 grandeurs retrouvées
   * - :doc:`scenes/cta_recyclage_ashrae_fundamentals_2021_ch_1_ex_4`
     - ch. 1, Example 4 p. 1.14 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/cta_recuperation_ashrae_hvac_2008_ch_25_ex_9`
     - ch. 25, Example 9 p. 25.22 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/capteur_solaire_plan_kalogirou_2014_ex_4_2`
     - Example 4.2 p. 244-245, Table 4.4 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/centrale_d_air_comprime_bilan_atlas_copco_2015_ch_5`
     - ch. 5 p. 114-122 (§ 5.3, 5.4.1, 5.4.2, 5.5, 5.7) — 7/7 grandeurs retrouvées
   * - :doc:`scenes/chaine_de_valeur_energetique`
     - aucune (scène de démonstration)
   * - :doc:`scenes/chambre_de_combustion_colannino_2006_ex_2_3`
     - ch. 2, Example 2.3 p. 136 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/chaudiere_biomasse_haydary_2019_ex_14_2`
     - Example 14.2, Table 14.5 p. 330-331 (Table 14.3 p. 322) — 3/3 grandeurs retrouvées
   * - :doc:`scenes/chaudiere_de_recuperation_dimensionnement_et_autre_regime_ganapathy_1991`
     - Ganapathy 1991, exemple 1, p. 215 et 219 — grandeurs retrouvées
   * - :doc:`scenes/chaudiere_vapeur_a_tubes_d_eau_ganapathy_2003_table_3_4`
     - ch. 3, table 3.4 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/chaudiere`
     - aucune (scène de démonstration)
   * - :doc:`scenes/cheminee_tirage_et_hauteur_ashrae_s_e_2008_ch_34`
     - ch. 34, ex. 1 p. 34.12 et ex. 2 p. 34.15 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/colonne_ipa_eau_dmso_recuperation_du_solvant_aspen_radfrac_nrtl_luyben_2010`
     - ch. 10, Tables 10.1-10.2 p. 302, Fig. 10.14 p. 312 — 7/7 grandeurs retrouvées
   * - :doc:`scenes/colonne_a_garnissage_stichlmair_1989_trambouze_1999`
     - Stichlmair 1989, p. 27-28 ; Trambouze 1999, p. 79-80 ; Cussler 2009, p. 318 — grandeurs retrouvées
   * - :doc:`scenes/combustion_d_un_effluent_haydary_2019_ex_11_3`
     - ch. 11, Example 11.3 p. 250, Table 11.6 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/compensation_de_l_energie_reactive_hofmann_2012`
     - éq. (8.4) p. 77 ; § 10.3 p. 118-119 ; ch. 8 Example 1 p. 83 — 6/6 grandeurs retrouvées
   * - :doc:`scenes/compresseur_a_piston_ouvert_winandy_2002_r12`
     - Table 1 p. 187 (essais mesurés B2 et A6) — 2/2 grandeurs retrouvées
   * - :doc:`scenes/compresseur_de_gaz_naturel_peng_robinson_aspen_hysys_haydary_2019_ex_4_2`
     - ch. 4, Example 4.2 p. 89-92, Table 4.2, Fig. 4.10 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/compresseur_de_recyclage_n_octane_peng_robinson_aspen_hysys_foo_2023_ch_13`
     - ch. 13, Table 13.4 p. 290, Table 13.2 p. 281 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/compresseur`
     - aucune (scène de démonstration)
   * - :doc:`scenes/comptage_diaphragme_et_energie_cengel_2013_et_2015`
     - 8-113 p. 8-86 ; Çengel et Ghajar 2015 ex. 11-4 p. 668 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/condenseur_de_surface_cengel_2015_ex_11_3`
     - ex. 11-3 p. 667-668 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/conduite_adiabatique_bloquee_fanno_babu_2015`
     - cas des notes de la scène — 5/5 grandeurs retrouvées
   * - :doc:`scenes/conduite_d_eau_1_5_in_sch_40_turton_2018_ex_19_4`
     - ch. 19, Example 19.4, p. 712-714 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/conduite_de_gaz_diametre_et_pression_d_arrivee_menon_2004`
     - cas des notes de la scène — 3/3 grandeurs retrouvées
   * - :doc:`scenes/conduite_enterree_epaisseur_d_isolant_et_temperature_du_sol_ashrae_2024`
     - ASHRAE 2024, ch. 12, exemples 6 et 13 — grandeurs retrouvées
   * - :doc:`scenes/conduite_gaz_liquide_taux_de_vide_et_perte_de_charge_vdi_2010`
     - cas des notes de la scène — 4/4 grandeurs retrouvées
   * - :doc:`scenes/conduite_vapeur_surchauffee_crane_2009_ex_7_10`
     - ch. 7, Example 7-10 p. 7-6 ; table A-18 p. A-18 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/cristalliseur_cuso4_pentahydrate_aspen_plus_haydary_2019_ex_7_2`
     - ch. 7, Example 7.2 p. 160-162, Tables 7.3-7.4 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/cristalliseur_evaporatif_mgso4_monohydrate_seader_2011_ex_4_17`
     - ch. 4 §4.10.1, exemple 4.17 p. 166 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/debitmetre_a_coin_huile_lourde_a_bas_reynolds_hollingshead_2011`
     - Hollingshead et al. 2011, p. 565 — grandeurs retrouvées
   * - :doc:`scenes/decanteur_acetate_d_ethyle_aspen_plus_haydary_2019_ch_8`
     - ch. 8 Table 8.7 p. 192 ; NRTL Fig. 2.27 p. 34 ; MW Table 8.1 p. 183 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/decanteur_acetone_eau_mibk_aspen_plus_al_malah_2017_ch_4`
     - ch. 4, Fig. 4.2 p. 100 ; NRTL Fig. 3.2 p. 73 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/decanteur_acetone_eau_mibk_1er_etage_aspen_plus_al_malah_2017_ch_3`
     - ch. 3 p. 90 ; résultats Fig. 4.2 p. 100 ; NRTL Fig. 3.2 p. 73 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/degazeur_thermique_spirax_sarco_2007_ex_3_21_1`
     - ex. 3.21.1 p. 3.21.8 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/depart_chauffage_pi_adaptatif`
     - aucune (scène de démonstration)
   * - :doc:`scenes/dessalement_flash_a_trois_etages_gicquel_2021_fig_17_14`
     - cas des notes de la scène — 15/15 grandeurs retrouvées
   * - :doc:`scenes/detendeur_autonome_kv_et_laminage_isa_75_01_01_et_bref_2009`
     - ISA-75.01.01 ex. 3 p. 60 ; BREF 2009 p. 340 — grandeurs retrouvées
   * - :doc:`scenes/detendeur_spiro_lemort_2009_fig_11`
     - Fig. 11 p. 3101, Table 3 p. 3100 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/diametre_economique_de_conduite_aspen_plus_al_malah_2017_ch_9`
     - ch. 9, éq. 9.1-9.5 p. 251-252, Fig. 9.15-9.16 p. 260 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/distillation_debutaniseur_methode_courte_unisim_foo_2023_ch_6`
     - ch. 6, Table 6.1 p. 128, Fig. 6.6 p. 133, Table 6.2 p. 135 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/distillation_methode_courte_gilliland_1940_cas_v`
     - Tableau I, cas V — 1/1 grandeurs retrouvées
   * - :doc:`scenes/distillation_methode_courte_c3_c6_haydary_2019_ex_6_3`
     - ch. 6, éq. 6.13 et Example 6.3 p. 129-131, Fig. 6.8 — 6/6 grandeurs retrouvées
   * - :doc:`scenes/distillation_discontinue_rayleigh_et_reflux_seader_2011_korovessi_2006`
     - Seader 2011, ex. 13.1 ; Korovessi et Linninger 2006, ex. 5.2 et 5.3 — grandeurs retrouvées
   * - :doc:`scenes/distributeur_servovalve_guillon_1991_ti_b_6071`
     - § 3.4 p. 20 (exemple de choix de servovalve) — 3/3 grandeurs retrouvées
   * - :doc:`scenes/ecs_et_vase_d_expansion_ashrae_2007_et_2008`
     - S&E 2008 ch. 12 ex. 1 p. 12.6 ; Applications 2007 ch. 49 ex. 1 p. 49.15 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/echangeur_eaux_usees_boucle_glycolee_rex_energido_arras_le_guilly_2015`
     - p. 6 (fiche Alfa Laval ALSHE SW 625) et p. 16-17 (moyennes d'octobre 2014) — 2/2 grandeurs retrouvées
   * - :doc:`scenes/epaisseur_economique_de_calorifuge_bahadori_2014`
     - § 1.7, tableau 1.16 p. 55 et exemple p. 60 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/etude_tarifaire_sonelgaz_12_mois_formation_auditeur_dz`
     - corrigé de la formation « Auditeur énergétique DZ » — grandeurs retrouvées
   * - :doc:`scenes/evaporateur_a_simple_effet_gicquel_2021_fig_17_2`
     - cas des notes de la scène — 10/10 grandeurs retrouvées
   * - :doc:`scenes/evaporateur_a_triple_effet_gicquel_2021_fig_17_4`
     - cas des notes de la scène — 12/12 grandeurs retrouvées
   * - :doc:`scenes/facture_sonelgaz_tarif_41_formation_auditeur_dz`
     - corrigé de la formation « Auditeur énergétique DZ » — grandeurs retrouvées
   * - :doc:`scenes/filtre_de_cristaux_cuso4_split_fractions_aspen_plus_haydary_2019_ex_7_3`
     - ch. 7, Example 7.3 p. 162-163, Table 7.5 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/filtre_sur_liquide_propre_et_colmate_han_2008`
     - Han 2008, p. 177 ; Idel'chik 2008, p. 598 — grandeurs retrouvées
   * - :doc:`scenes/flash_c3_c6_a_v_f_impose_peng_robinson_aspen_hysys_haydary_2019_ex_6_1`
     - Example 6.1 p. 126-127, Table 6.1 — 9/9 grandeurs retrouvées
   * - :doc:`scenes/flash_du_reacteur_n_octane_peng_robinson_aspen_hysys_foo_2023_ch_13`
     - ch. 13, Table 13.4 p. 290 (courants 2 et 3) — 7/7 grandeurs retrouvées
   * - :doc:`scenes/four_a_methane_haydary_2019_ex_11_1`
     - ch. 11, Example 11.1 p. 241-242, Table 11.2 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/four_industriel_air_prechauffe_trinks_2004`
     - Trinks et al. 2004, exemples 5.1 p. 201 et 7.1 p. 316 — grandeurs retrouvées
   * - :doc:`scenes/four_industriel_bilan_bee_ch_4`
     - ch. 4 p. 99-104 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/foyer_temperature_de_sortie_et_flux_vdi_2010_mullinger_2014`
     - VDI Heat Atlas 2010, K5 § 3.2 ; Mullinger et Jenkins 2014, ex. 6.1 — grandeurs retrouvées
   * - :doc:`scenes/froid_r_152a_a_5_degc_turton_2018_ex_8_5`
     - ch. 8, Example 8.5, p. 227-228, Table E8.5 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/gaine_spiralee_ashrae_2021_ch_21_ex_6`
     - ch. 21, Example 6 p. 21.6, Table 2 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/gaz_sonelgaz_t21_contre_t22_algerie_creg_2016`
     - aucune (scène de démonstration)
   * - :doc:`scenes/gazeification_rdf_oxygene_vapeur_haydary_2019_ex_14_3`
     - Example 14.3, Table 14.10 p. 338-339 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/ligne_vapeur_calorifugee_cengel_2015_ex_3_8`
     - Example 3-8 p. 166-167 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/lit_d_oxyde_de_zinc_gaz_naturel_higman_2003`
     - Higman et van der Burgt 2003, p. 312 — grandeurs retrouvées
   * - :doc:`scenes/lit_de_grains_ergun_towler_2022_ex_15_4`
     - Example 15.4 p. 552, éq. 15.28 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/manutention_des_solides_couper_2010`
     - ex. 5.2, 5.3, 5.4 et 12.1 — 7/7 grandeurs retrouvées
   * - :doc:`scenes/orifice_mince_crane_ex_7_12`
     - Example 7-12 p. 7-7, étapes 7 à 10 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/papillon_rectangulaire_idelchik_diagramme_9_18`
     - Diagram 9.18 p. 647, tableau des zeta_quad — 1/1 grandeurs retrouvées
   * - :doc:`scenes/paroi_composite_en_reseau_thermique`
     - aucune (scène de démonstration)
   * - :doc:`scenes/pompe_vitesse_rognage_et_circulateur_regule_rishel_2006`
     - p. 602-604 et table 10.1 p. 285 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/pompe_d_eau_1_a_6_bar_haydary_2019_ex_4_1_a`
     - ch. 4, Example 4.1 a, p. 86, Fig. 4.4 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/pouvoir_calorifique_d_un_gaz_de_four_haydary_2019_ex_10_6`
     - ch. 10, Example 10.6 p. 235 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/pouvoir_calorifique_du_gaz_naturel_dewerdt_1984_ti_a_1755`
     - tableau 2 p. 3, exemple p. 6, tableau 1 p. 3 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/prix_spot_france_prevu_appoint_electrique_d_une_chaufferie_gaz`
     - aucune (scène de démonstration)
   * - :doc:`scenes/procede_courants_a_constituants_relies_al_malah_2017_haydary_2019`
     - aucune (scène de démonstration)
   * - :doc:`scenes/purgeur_vapeur_defaillant_ouvert_taplin_2014_tab_14_1`
     - ch. 14, Tableau 14.1 p. 265 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/rayonnement_des_fumees_four_cylindrique_et_cube_cengel_2015_vdi_2010`
     - Çengel et Ghajar 2015, ex. 13-14 et 13-15 ; VDI Heat Atlas 2010, K3 ex. 1 — grandeurs retrouvées
   * - :doc:`scenes/reacteur_agite_ethylbenzene_al_malah_2017_ch_15`
     - ch. 15, Fig. 15.11 p. 416 et Fig. 15.19 p. 420 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/reacteur_de_gibbs_white_johnson_dantzig_1958`
     - exemple p. 753-755, Table III — 2/2 grandeurs retrouvées
   * - :doc:`scenes/reacteur_piston_lhhw_synthese_du_methanol_aspen_plus_al_malah_2017_ch_7`
     - ch. 7 p. 197-214, Fig. 7.3-7.5 et 7.16-7.17 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/reacteur_piston_craquage_de_l_acetone_aspen_plus_al_malah_2017_ch_6`
     - ch. 6 p. 155-167, Fig. 6.16 (Fogler ex. 8.5) — 2/2 grandeurs retrouvées
   * - :doc:`scenes/rechauffeur_a_paroi_chaude_vdi_g2_table_2`
     - G2 § 7, Table 2 p. 706 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/reformage_du_methane_a_l_equilibre_haydary_2019_ex_5_2`
     - ch. 5, Example 5.2 p. 108-109, Fig. 5.15 p. 111 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/refroidisseur_benzene_toluene_peng_robinson_aspen_hysys_haydary_2019_ex_3_2`
     - ch. 3, Example 3.2 p. 67-69, Fig. 3.8 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/refroidisseur_evaporatif_indirect_ashrae_2008_ch_40_fig_5`
     - ch. 40, Fig. 5 p. 40.3-40.4 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/registre_iris_pithoud_2019_iris_080`
     - p. 18, abaque IRIS 80 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/reseau_enterre_aller_et_retour_caniveau_ashrae_2024_et_2013`
     - ASHRAE 2024, ch. 12, exemples 9 et 10 ; ASHRAE 2013, exemple 4.7 — grandeurs retrouvées
   * - :doc:`scenes/reseau_vapeur_ligne_calorifugee_et_antenne_nue`
     - aucune (scène de démonstration)
   * - :doc:`scenes/roue_de_recuperation_ashrae_2008_ch_25_ex_1`
     - ch. 25, Example 1 p. 25.3-25.4 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/roue_thermique_efficacite_et_ntu_shah_et_sekulic_2003`
     - cas des notes de la scène — 3/3 grandeurs retrouvées
   * - :doc:`scenes/recuperateur_a_plaques_ashrae_hvac_2008_ch_25_ex_4`
     - ch. 25, Example 4 p. 25.18 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/sechage_lit_epais_et_diffusion_bala_2017_seader_2011`
     - cas des notes de la scène — 4/4 grandeurs retrouvées
   * - :doc:`scenes/secheur_de_feuille_perry_2008_ex_15`
     - § 12, ex. 15 p. 12-26 à 12-28 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/sechoir_a_atomisation_gicquel_2021_fig_17_18`
     - cas des notes de la scène — 5/5 grandeurs retrouvées
   * - :doc:`scenes/sechoir_chauffe_par_combustion_gicquel_2021_fig_17_22`
     - cas des notes de la scène — 4/4 grandeurs retrouvées
   * - :doc:`scenes/sechoirs_tambour_cinetique_et_bande_coulson_2002_mujumdar_2006`
     - ex. 16.5 p. 930 ; AIChE 2006 § 802 ; Couper 2010 ex. 9.2 ; Mujumdar 2006 fig. 5.5 — 6/6 grandeurs retrouvées
   * - :doc:`scenes/separateurs_huile_et_eau_cyclones_et_gateau_towler_2022_leclerc_1999`
     - ex. 16.4 p. 607 et ex. 18.2 p. 771 ; Leclerc 1999 § 4.2 p. 14 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/series_chronologiques_autoconsommation_pv_avec_batterie`
     - aucune (scène de démonstration)
   * - :doc:`scenes/series_chronologiques_ballon_pilote_par_fichier`
     - aucune (scène de démonstration)
   * - :doc:`scenes/series_chronologiques_chaudiere_gaz_pilotee_par_une_serie`
     - aucune (scène de démonstration)
   * - :doc:`scenes/sonde_geothermique_chiasson_2016_ex_5_1`
     - Ex. 5.1 p. 150-151 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/soupape_de_surete_vapeur_gaz_et_liquide_crosby_1997`
     - Crosby 1997, p. 6-6, 6-7 et 7-10 — grandeurs retrouvées
   * - :doc:`scenes/station_de_detente_et_desurchauffe_turton_2018_ex_8_6`
     - ch. 8, Example 8.6, p. 230, Fig. E8.6 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/tour_de_refroidissement_ashrae_2008_ch_39_ex_1`
     - ch. 39, p. 39.16, Example 1, Table 2 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/transfert_d_eau_entre_deux_bacs_aspen_plus_al_malah_2017_ch_8`
     - ch. 8, Fig. 8.13-8.17 p. 237-240 — 9/9 grandeurs retrouvées
   * - :doc:`scenes/turbine_vapeur_hp_vers_mp_et_lp_turton_2018_ex_8_6`
     - ch. 8, Example 8.6, p. 231-233 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/turbines_vapeur_de_willans_varbanov_2004`
     - étude de cas, Table 9 p. 574, Fig. 24 et 25 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/tuyau_calorifuge_et_reseau_thermique`
     - aucune (scène de démonstration)
   * - :doc:`scenes/tuyauterie_frigorifique_aspiration_et_liquide_mcquay_ag_31_011`
     - cas des notes de la scène — 5/5 grandeurs retrouvées
   * - :doc:`scenes/vanne_3_voies_kv_ashrae_hvac_2024_ch_46`
     - ch. 46 Valves, éq. (1)-(2) p. 46.10 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/vapeur_purge_condensats_purgeurs_et_vannes_nues_bref_2009`
     - cas des notes de la scène — 7/7 grandeurs retrouvées
   * - :doc:`scenes/ventilateur_a_courbe_merigoux_1999_bm_4500`
     - § 3.4 p. 28-29, Fig. 39 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/ventilateur_puissance_sfp_merigoux_1999_bm_4500`
     - § 3.4 p. 28-29, Fig. 39 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/vide_debit_a_aspirer_pompe_a_anneau_et_vidage_bannwarth_2005`
     - ex. 1.18 p. 86-96, fig. 3-38 p. 193, ex. 6.1 p. 333 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/volume_de_batiment_cta_et_echangeur_ec`
     - aucune (scène de démonstration)

.. toctree::
   :hidden:

   scenes/absorbeur_a_l_huile_methode_de_kremser_aspen_hysys_haydary_2019_ex_6_8
   scenes/adsorption_percee_et_dimensionnement_seader_2011_tan_2014
   scenes/aerorefrigerant_feidt_2010_be_8940
   scenes/air_chauffe_dans_une_gaine_moran_2003_ex_10_2
   scenes/air_comprime_compresseur_a_vitesse_variable_ballon_et_purge
   scenes/air_comprime_compresseur_tout_ou_rien_ballon_dimensionne_et_purge
   scenes/air_comprime_fuites_et_essai_de_fuites_saidur_2010_wang_2009_bref_2009
   scenes/air_humide_humidification_vapeur_ashrae_2021_ex_5
   scenes/air_humide_melange_adiabatique_ashrae_2021_ex_4
   scenes/air_neuf_ashrae_fundamentals_2021_ch_1_ex_2_et_3
   scenes/alternateur_et_reducteur_pertes_bernot_2003_shigley_2024
   scenes/appoint_electrique_d_une_chaufferie_gaz_spot_et_afrr
   scenes/audit_calorifuge_tube_conduite_et_cuve_beggs_et_capehart
   scenes/audit_charge_d_un_moteur_et_eau_de_tour
   scenes/audit_chaudieres_rendement_et_exces_d_air_desai
   scenes/audit_combustion_siegert_et_exces_d_air_bref_2009
   scenes/audit_conduites_de_vapeur_et_calorifuge_desai
   scenes/audit_debit_variable_ventilateur_et_pompe_krarti_et_beggs
   scenes/audit_degres_jours_et_cogeneration_beggs_et_krarti
   scenes/audit_droite_de_chauffage_et_cusum_beggs_2002_ex_4_4
   scenes/audit_droite_non_conforme_36_mois_donnees_algerie_thermies
   scenes/audit_echangeurs_et_tour_de_refroidissement_desai
   scenes/audit_electricite_avant_et_apres_krarti_2011_ch_5
   scenes/audit_enveloppe_consigne_et_portes_doty
   scenes/audit_etancheite_degres_jours_et_eau_chaude_krarti_ashrae_shapiro
   scenes/audit_four_a_induction_et_six_actions_ashok_kumar
   scenes/audit_free_cooling_a_eau_doty_2016
   scenes/audit_groupe_froid_courroie_moteur_et_pompe_desai
   scenes/audit_lumiere_du_jour_moteur_et_ventilateurs_krarti_turner_rossiter_thumann
   scenes/audit_parois_toiture_et_vitrage_beggs_et_krarti
   scenes/audit_recuperation_de_chaleur_beggs
   scenes/audit_remplacements_a_meilleur_rendement_krarti_2011
   scenes/audit_rentabilite_cout_global_et_droite_capehart_et_beggs
   scenes/audit_rentabilite_droite_et_cusum_desai
   scenes/audit_rentabilite_moteurs_pompes_et_eclairage_jayamaha_rossiter_turner
   scenes/audit_rentabilite_retour_van_et_tri_towler_2022_ex_9_4
   scenes/audit_siderurgie_actions_et_pont_roulant_dutta
   scenes/audit_synthese_de_huit_actions_donnees_algerie_da
   scenes/audit_tarif_electrique_et_stockage_de_glace
   scenes/audit_tirage_thermique_et_bain_ouvert
   scenes/audit_transformateurs_en_parallele_et_classe_de_moteur
   scenes/audit_ventilateur_moteur_eclairage_et_condensats_beggs_et_capehart
   scenes/audit_ventilateurs_froid_eau_et_air_neuf_doty
   scenes/audit_vitesse_variable_et_rognage_de_roue_desai
   scenes/ballon_melange_kalogirou_2014_ex_5_2
   scenes/ballon_stratifie
   scenes/batiment_cta_double_flux_et_radiateurs
   scenes/batterie_chaude_nut_cengel_2015_ex_11_6
   scenes/batterie_froide_a_sortie_imposee_trott_2000_ex_24_8_ashrae_2008_ch_22_ex_2
   scenes/batterie_froide_expert_ashrae_hvac_2008_ch_22_ex_3
   scenes/batterie_froide_seche_ashrae_2008_ch_22_ex_1
   scenes/bouteille_de_decouplage_wang_2001_table_7_8
   scenes/compresseur_d_air_refroidi_gicquel_2026_fig_10_2_1
   scenes/cta_recyclage_ashrae_fundamentals_2021_ch_1_ex_4
   scenes/cta_recuperation_ashrae_hvac_2008_ch_25_ex_9
   scenes/capteur_solaire_plan_kalogirou_2014_ex_4_2
   scenes/centrale_d_air_comprime_bilan_atlas_copco_2015_ch_5
   scenes/chaine_de_valeur_energetique
   scenes/chambre_de_combustion_colannino_2006_ex_2_3
   scenes/chaudiere_biomasse_haydary_2019_ex_14_2
   scenes/chaudiere_de_recuperation_dimensionnement_et_autre_regime_ganapathy_1991
   scenes/chaudiere_vapeur_a_tubes_d_eau_ganapathy_2003_table_3_4
   scenes/chaudiere
   scenes/cheminee_tirage_et_hauteur_ashrae_s_e_2008_ch_34
   scenes/colonne_ipa_eau_dmso_recuperation_du_solvant_aspen_radfrac_nrtl_luyben_2010
   scenes/colonne_a_garnissage_stichlmair_1989_trambouze_1999
   scenes/combustion_d_un_effluent_haydary_2019_ex_11_3
   scenes/compensation_de_l_energie_reactive_hofmann_2012
   scenes/compresseur_a_piston_ouvert_winandy_2002_r12
   scenes/compresseur_de_gaz_naturel_peng_robinson_aspen_hysys_haydary_2019_ex_4_2
   scenes/compresseur_de_recyclage_n_octane_peng_robinson_aspen_hysys_foo_2023_ch_13
   scenes/compresseur
   scenes/comptage_diaphragme_et_energie_cengel_2013_et_2015
   scenes/condenseur_de_surface_cengel_2015_ex_11_3
   scenes/conduite_adiabatique_bloquee_fanno_babu_2015
   scenes/conduite_d_eau_1_5_in_sch_40_turton_2018_ex_19_4
   scenes/conduite_de_gaz_diametre_et_pression_d_arrivee_menon_2004
   scenes/conduite_enterree_epaisseur_d_isolant_et_temperature_du_sol_ashrae_2024
   scenes/conduite_gaz_liquide_taux_de_vide_et_perte_de_charge_vdi_2010
   scenes/conduite_vapeur_surchauffee_crane_2009_ex_7_10
   scenes/cristalliseur_cuso4_pentahydrate_aspen_plus_haydary_2019_ex_7_2
   scenes/cristalliseur_evaporatif_mgso4_monohydrate_seader_2011_ex_4_17
   scenes/debitmetre_a_coin_huile_lourde_a_bas_reynolds_hollingshead_2011
   scenes/decanteur_acetate_d_ethyle_aspen_plus_haydary_2019_ch_8
   scenes/decanteur_acetone_eau_mibk_aspen_plus_al_malah_2017_ch_4
   scenes/decanteur_acetone_eau_mibk_1er_etage_aspen_plus_al_malah_2017_ch_3
   scenes/degazeur_thermique_spirax_sarco_2007_ex_3_21_1
   scenes/depart_chauffage_pi_adaptatif
   scenes/dessalement_flash_a_trois_etages_gicquel_2021_fig_17_14
   scenes/detendeur_autonome_kv_et_laminage_isa_75_01_01_et_bref_2009
   scenes/detendeur_spiro_lemort_2009_fig_11
   scenes/diametre_economique_de_conduite_aspen_plus_al_malah_2017_ch_9
   scenes/distillation_debutaniseur_methode_courte_unisim_foo_2023_ch_6
   scenes/distillation_methode_courte_gilliland_1940_cas_v
   scenes/distillation_methode_courte_c3_c6_haydary_2019_ex_6_3
   scenes/distillation_discontinue_rayleigh_et_reflux_seader_2011_korovessi_2006
   scenes/distributeur_servovalve_guillon_1991_ti_b_6071
   scenes/ecs_et_vase_d_expansion_ashrae_2007_et_2008
   scenes/echangeur_eaux_usees_boucle_glycolee_rex_energido_arras_le_guilly_2015
   scenes/epaisseur_economique_de_calorifuge_bahadori_2014
   scenes/etude_tarifaire_sonelgaz_12_mois_formation_auditeur_dz
   scenes/evaporateur_a_simple_effet_gicquel_2021_fig_17_2
   scenes/evaporateur_a_triple_effet_gicquel_2021_fig_17_4
   scenes/facture_sonelgaz_tarif_41_formation_auditeur_dz
   scenes/filtre_de_cristaux_cuso4_split_fractions_aspen_plus_haydary_2019_ex_7_3
   scenes/filtre_sur_liquide_propre_et_colmate_han_2008
   scenes/flash_c3_c6_a_v_f_impose_peng_robinson_aspen_hysys_haydary_2019_ex_6_1
   scenes/flash_du_reacteur_n_octane_peng_robinson_aspen_hysys_foo_2023_ch_13
   scenes/four_a_methane_haydary_2019_ex_11_1
   scenes/four_industriel_air_prechauffe_trinks_2004
   scenes/four_industriel_bilan_bee_ch_4
   scenes/foyer_temperature_de_sortie_et_flux_vdi_2010_mullinger_2014
   scenes/froid_r_152a_a_5_degc_turton_2018_ex_8_5
   scenes/gaine_spiralee_ashrae_2021_ch_21_ex_6
   scenes/gaz_sonelgaz_t21_contre_t22_algerie_creg_2016
   scenes/gazeification_rdf_oxygene_vapeur_haydary_2019_ex_14_3
   scenes/ligne_vapeur_calorifugee_cengel_2015_ex_3_8
   scenes/lit_d_oxyde_de_zinc_gaz_naturel_higman_2003
   scenes/lit_de_grains_ergun_towler_2022_ex_15_4
   scenes/manutention_des_solides_couper_2010
   scenes/orifice_mince_crane_ex_7_12
   scenes/papillon_rectangulaire_idelchik_diagramme_9_18
   scenes/paroi_composite_en_reseau_thermique
   scenes/pompe_vitesse_rognage_et_circulateur_regule_rishel_2006
   scenes/pompe_d_eau_1_a_6_bar_haydary_2019_ex_4_1_a
   scenes/pouvoir_calorifique_d_un_gaz_de_four_haydary_2019_ex_10_6
   scenes/pouvoir_calorifique_du_gaz_naturel_dewerdt_1984_ti_a_1755
   scenes/prix_spot_france_prevu_appoint_electrique_d_une_chaufferie_gaz
   scenes/procede_courants_a_constituants_relies_al_malah_2017_haydary_2019
   scenes/purgeur_vapeur_defaillant_ouvert_taplin_2014_tab_14_1
   scenes/rayonnement_des_fumees_four_cylindrique_et_cube_cengel_2015_vdi_2010
   scenes/reacteur_agite_ethylbenzene_al_malah_2017_ch_15
   scenes/reacteur_de_gibbs_white_johnson_dantzig_1958
   scenes/reacteur_piston_lhhw_synthese_du_methanol_aspen_plus_al_malah_2017_ch_7
   scenes/reacteur_piston_craquage_de_l_acetone_aspen_plus_al_malah_2017_ch_6
   scenes/rechauffeur_a_paroi_chaude_vdi_g2_table_2
   scenes/reformage_du_methane_a_l_equilibre_haydary_2019_ex_5_2
   scenes/refroidisseur_benzene_toluene_peng_robinson_aspen_hysys_haydary_2019_ex_3_2
   scenes/refroidisseur_evaporatif_indirect_ashrae_2008_ch_40_fig_5
   scenes/registre_iris_pithoud_2019_iris_080
   scenes/reseau_enterre_aller_et_retour_caniveau_ashrae_2024_et_2013
   scenes/reseau_vapeur_ligne_calorifugee_et_antenne_nue
   scenes/roue_de_recuperation_ashrae_2008_ch_25_ex_1
   scenes/roue_thermique_efficacite_et_ntu_shah_et_sekulic_2003
   scenes/recuperateur_a_plaques_ashrae_hvac_2008_ch_25_ex_4
   scenes/sechage_lit_epais_et_diffusion_bala_2017_seader_2011
   scenes/secheur_de_feuille_perry_2008_ex_15
   scenes/sechoir_a_atomisation_gicquel_2021_fig_17_18
   scenes/sechoir_chauffe_par_combustion_gicquel_2021_fig_17_22
   scenes/sechoirs_tambour_cinetique_et_bande_coulson_2002_mujumdar_2006
   scenes/separateurs_huile_et_eau_cyclones_et_gateau_towler_2022_leclerc_1999
   scenes/series_chronologiques_autoconsommation_pv_avec_batterie
   scenes/series_chronologiques_ballon_pilote_par_fichier
   scenes/series_chronologiques_chaudiere_gaz_pilotee_par_une_serie
   scenes/sonde_geothermique_chiasson_2016_ex_5_1
   scenes/soupape_de_surete_vapeur_gaz_et_liquide_crosby_1997
   scenes/station_de_detente_et_desurchauffe_turton_2018_ex_8_6
   scenes/tour_de_refroidissement_ashrae_2008_ch_39_ex_1
   scenes/transfert_d_eau_entre_deux_bacs_aspen_plus_al_malah_2017_ch_8
   scenes/turbine_vapeur_hp_vers_mp_et_lp_turton_2018_ex_8_6
   scenes/turbines_vapeur_de_willans_varbanov_2004
   scenes/tuyau_calorifuge_et_reseau_thermique
   scenes/tuyauterie_frigorifique_aspiration_et_liquide_mcquay_ag_31_011
   scenes/vanne_3_voies_kv_ashrae_hvac_2024_ch_46
   scenes/vapeur_purge_condensats_purgeurs_et_vannes_nues_bref_2009
   scenes/ventilateur_a_courbe_merigoux_1999_bm_4500
   scenes/ventilateur_puissance_sfp_merigoux_1999_bm_4500
   scenes/vide_debit_a_aspirer_pompe_a_anneau_et_vidage_bannwarth_2005
   scenes/volume_de_batiment_cta_et_echangeur_ec

Voir aussi
----------

- :doc:`noeuds` — tous les nœuds de la palette, famille par famille ;
- :doc:`../gui_tools` — l'interface, les connexions, l'écriture d'un nœud ;
- :doc:`../004-hydraulic/index` — les modèles des scènes hydrauliques ;
- :doc:`../013-simulation-temporelle/index` — simulation temporelle et régulation.
