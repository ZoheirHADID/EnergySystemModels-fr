.. _interface_scenes:

Scènes d'exemple
================

.. Page GÉNÉRÉE par tools/scenes_exemple.py — ne pas éditer à la main.

La bibliothèque livre **118 scènes** prêtes à ouvrir dans ``PyqtSimulator`` :
des cycles, des machines frigorifiques, des réseaux hydrauliques et des chaînes
de composants. Elles sont installées avec ``pip install energysystemmodels`` et
se trouvent dans le menu **File > Exemples**, rangées en quatre dossiers. Chaque
scène a **sa page** ci-dessous.

**59 scènes sur 118 rejouent un exemple publié** (article, ouvrage ou norme) : leur
page compare les valeurs publiées à celles que la scène affiche, avec l'écart.
Les autres sont des scènes de démonstration, **sans validation par un cas
publié** ; leur page le dit.

Chaque page a été produite le 2026-12-10 en ouvrant la scène **comme le fait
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

18 scènes, dont **9** validées par un exemple publié.

.. list-table::
   :header-rows: 1
   :widths: 44 56

   * - Scène
     - Validation
   * - :doc:`scenes/brayton_turbine_a_gaz`
     - aucune (scène de démonstration)
   * - :doc:`scenes/brayton_helium_nucleaire`
     - aucune (scène de démonstration)
   * - :doc:`scenes/co2_supercritique`
     - aucune (scène de démonstration)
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
   * - :doc:`scenes/geothermie`
     - aucune (scène de démonstration)
   * - :doc:`scenes/moteurs_otto_et_diesel_moran_2003_ex_9_1_et_9_2`
     - Example 9.1 p. 228-229 et 9.2 p. 232-234 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/rankine_centrale_a_vapeur`
     - aucune (scène de démonstration)
   * - :doc:`scenes/rankine_cycle_vapeur`
     - aucune (scène de démonstration)
   * - :doc:`scenes/rechauffeur_ouvert_moran_2003_ex_8_4`
     - ch. 8, Example 8.4 p. 204-206 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/solaire_a_concentration_segs`
     - aucune (scène de démonstration)
   * - :doc:`scenes/turbine_a_gaz_modele_detaille`
     - aucune (scène de démonstration)
   * - :doc:`scenes/turbine_a_gaz_air_standard_moran_2003_ex_9_3_et_9_4`
     - ch. 9, Ex. 9.3 p. 238-240 et 9.4 p. 242-243 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/turboreacteur`
     - aucune (scène de démonstration)
   * - :doc:`scenes/tuyere_de_turboreacteur_moran_2003_ex_9_6`
     - ch. 9, Example 9.6 p. 313-315 — 1/1 grandeurs retrouvées

.. toctree::
   :hidden:

   scenes/brayton_turbine_a_gaz
   scenes/brayton_helium_nucleaire
   scenes/co2_supercritique
   scenes/cycle_de_brayton_ideal_moran_2003_ex_9_3
   scenes/cycle_de_brayton_reel_moran_2003_ex_9_4
   scenes/cycle_de_rankine_ideal_moran_2003_ex_8_1
   scenes/cycle_de_rankine_reel_moran_2003_ex_8_2
   scenes/diffuseur_de_turboreacteur_moran_2003_ex_9_6
   scenes/geothermie
   scenes/moteurs_otto_et_diesel_moran_2003_ex_9_1_et_9_2
   scenes/rankine_centrale_a_vapeur
   scenes/rankine_cycle_vapeur
   scenes/rechauffeur_ouvert_moran_2003_ex_8_4
   scenes/solaire_a_concentration_segs
   scenes/turbine_a_gaz_modele_detaille
   scenes/turbine_a_gaz_air_standard_moran_2003_ex_9_3_et_9_4
   scenes/turboreacteur
   scenes/tuyere_de_turboreacteur_moran_2003_ex_9_6

Froid et cryogénie
------------------

26 scènes, dont **12** validées par un exemple publié.

.. list-table::
   :header-rows: 1
   :widths: 44 56

   * - Scène
     - Validation
   * - :doc:`scenes/absorption_nh3_h2o_tillner_roth_1998_tab_4`
     - Table 4 p. 79 et 82 (propriétés : Pátek & Klomfar 1995 éq. 6, 9, 10) — 2/2 grandeurs retrouvées
   * - :doc:`scenes/absorption_nh3_lino3_sun_1998_tab_4_et_5`
     - Tables 4 et 5 p. 362-363 (propriétés : Infante Ferreira 1984 éq. 11, 16-18) — 8/8 grandeurs retrouvées
   * - :doc:`scenes/absorption_a_simple_effet`
     - aucune (scène de démonstration)
   * - :doc:`scenes/ballon_de_flash_r134a_gicquel_2021_fig_11_5`
     - ch. 11, Fig. 11.5 p. 291 — 2/2 grandeurs retrouvées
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
   * - :doc:`scenes/liquefaction_simple`
     - aucune (scène de démonstration)
   * - :doc:`scenes/machine_frigorifique_bi_etagee`
     - aucune (scène de démonstration)
   * - :doc:`scenes/machine_frigorifique`
     - aucune (scène de démonstration)
   * - :doc:`scenes/mise_en_froid_d_une_saumure_ashrae_refrigeration_2018_ch_13`
     - ch. 13, Example 1 Pulldown Time, p. 13.4 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/separateur_r134a_gicquel_2021_fig_11_5`
     - ch. 11, Fig. 11.5 p. 291 — 2/2 grandeurs retrouvées

.. toctree::
   :hidden:

   scenes/absorption_nh3_h2o_tillner_roth_1998_tab_4
   scenes/absorption_nh3_lino3_sun_1998_tab_4_et_5
   scenes/absorption_a_simple_effet
   scenes/ballon_de_flash_r134a_gicquel_2021_fig_11_5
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
   scenes/froid_r_134a_9_bar_moran_2003_ex_8_6
   scenes/froid_r_134a_ideal_moran_2003_ex_8_5
   scenes/froid_r_134a_reel_moran_2003_ex_8_7
   scenes/givrage_d_une_plaque_froide_sahin_1994_fig_3
   scenes/groupe_frigorifique_assemble_moran_2003_ex_8_5_a_8_7
   scenes/groupe_froid_a_charge_partielle_ashrae_2024_ch_43_fig_13
   scenes/groupe_froid_raccorde_eau_glacee_et_condenseur_a_eau
   scenes/liquefaction_simple
   scenes/machine_frigorifique_bi_etagee
   scenes/machine_frigorifique
   scenes/mise_en_froid_d_une_saumure_ashrae_refrigeration_2018_ch_13
   scenes/separateur_r134a_gicquel_2021_fig_11_5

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

55 scènes, dont **38** validées par un exemple publié.

.. list-table::
   :header-rows: 1
   :widths: 44 56

   * - Scène
     - Validation
   * - :doc:`scenes/aerorefrigerant_feidt_2010_be_8940`
     - § 3.3.10, tableaux 7 et 8, p. BE 8 940-16/-17 — 7/7 grandeurs retrouvées
   * - :doc:`scenes/air_comprime_compresseur_a_vitesse_variable_ballon_et_purge`
     - aucune (scène de démonstration)
   * - :doc:`scenes/air_comprime_compresseur_tout_ou_rien_ballon_dimensionne_et_purge`
     - aucune (scène de démonstration)
   * - :doc:`scenes/air_humide_humidification_vapeur_ashrae_2021_ex_5`
     - ch. 1, Example 5 p. 1.15 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/air_humide_melange_adiabatique_ashrae_2021_ex_4`
     - ch. 1, Example 4 p. 1.14 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/air_neuf_ashrae_fundamentals_2021_ch_1_ex_2_et_3`
     - ch. 1, Examples 2 et 3 p. 1.12 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/appoint_electrique_d_une_chaufferie_gaz_spot_et_afrr`
     - aucune (scène de démonstration)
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
   * - :doc:`scenes/cta_recyclage_ashrae_fundamentals_2021_ch_1_ex_4`
     - ch. 1, Example 4 p. 1.14 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/cta_recuperation_ashrae_hvac_2008_ch_25_ex_9`
     - ch. 25, Example 9 p. 25.22 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/capteur_solaire_plan_kalogirou_2014_ex_4_2`
     - Example 4.2 p. 244-245, Table 4.4 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/chaine_de_valeur_energetique`
     - aucune (scène de démonstration)
   * - :doc:`scenes/chambre_de_combustion_colannino_2006_ex_2_3`
     - ch. 2, Example 2.3 p. 136 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/chaudiere`
     - aucune (scène de démonstration)
   * - :doc:`scenes/compensation_de_l_energie_reactive_hofmann_2012`
     - éq. (8.4) p. 77 ; § 10.3 p. 118-119 ; ch. 8 Example 1 p. 83 — 6/6 grandeurs retrouvées
   * - :doc:`scenes/compresseur_a_piston_ouvert_winandy_2002_r12`
     - Table 1 p. 187 (essais mesurés B2 et A6) — 2/2 grandeurs retrouvées
   * - :doc:`scenes/compresseur`
     - aucune (scène de démonstration)
   * - :doc:`scenes/conduite_vapeur_surchauffee_crane_2009_ex_7_10`
     - ch. 7, Example 7-10 p. 7-6 ; table A-18 p. A-18 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/depart_chauffage_pi_adaptatif`
     - aucune (scène de démonstration)
   * - :doc:`scenes/detendeur_spiro_lemort_2009_fig_11`
     - Fig. 11 p. 3101, Table 3 p. 3100 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/distillation_methode_courte_gilliland_1940_cas_v`
     - Tableau I, cas V — 1/1 grandeurs retrouvées
   * - :doc:`scenes/distributeur_servovalve_guillon_1991_ti_b_6071`
     - § 3.4 p. 20 (exemple de choix de servovalve) — 3/3 grandeurs retrouvées
   * - :doc:`scenes/gaine_spiralee_ashrae_2021_ch_21_ex_6`
     - ch. 21, Example 6 p. 21.6, Table 2 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/ligne_vapeur_calorifugee_cengel_2015_ex_3_8`
     - Example 3-8 p. 166-167 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/lit_de_grains_ergun_towler_2022_ex_15_4`
     - Example 15.4 p. 552, éq. 15.28 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/orifice_mince_crane_ex_7_12`
     - Example 7-12 p. 7-7, étapes 7 à 10 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/papillon_rectangulaire_idelchik_diagramme_9_18`
     - Diagram 9.18 p. 647, tableau des zeta_quad — 1/1 grandeurs retrouvées
   * - :doc:`scenes/paroi_composite_en_reseau_thermique`
     - aucune (scène de démonstration)
   * - :doc:`scenes/pouvoir_calorifique_du_gaz_naturel_dewerdt_1984_ti_a_1755`
     - tableau 2 p. 3, exemple p. 6, tableau 1 p. 3 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/prix_spot_france_prevu_appoint_electrique_d_une_chaufferie_gaz`
     - aucune (scène de démonstration)
   * - :doc:`scenes/purgeur_vapeur_defaillant_ouvert_taplin_2014_tab_14_1`
     - ch. 14, Tableau 14.1 p. 265 — 5/5 grandeurs retrouvées
   * - :doc:`scenes/reacteur_de_gibbs_white_johnson_dantzig_1958`
     - exemple p. 753-755, Table III — 2/2 grandeurs retrouvées
   * - :doc:`scenes/rechauffeur_a_paroi_chaude_vdi_g2_table_2`
     - G2 § 7, Table 2 p. 706 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/refroidisseur_evaporatif_indirect_ashrae_2008_ch_40_fig_5`
     - ch. 40, Fig. 5 p. 40.3-40.4 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/registre_iris_pithoud_2019_iris_080`
     - p. 18, abaque IRIS 80 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/reseau_vapeur_ligne_calorifugee_et_antenne_nue`
     - aucune (scène de démonstration)
   * - :doc:`scenes/roue_de_recuperation_ashrae_2008_ch_25_ex_1`
     - ch. 25, Example 1 p. 25.3-25.4 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/recuperateur_a_plaques_ashrae_hvac_2008_ch_25_ex_4`
     - ch. 25, Example 4 p. 25.18 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/series_chronologiques_autoconsommation_pv_avec_batterie`
     - aucune (scène de démonstration)
   * - :doc:`scenes/series_chronologiques_ballon_pilote_par_fichier`
     - aucune (scène de démonstration)
   * - :doc:`scenes/series_chronologiques_chaudiere_gaz_pilotee_par_une_serie`
     - aucune (scène de démonstration)
   * - :doc:`scenes/sonde_geothermique_chiasson_2016_ex_5_1`
     - Ex. 5.1 p. 150-151 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/tour_de_refroidissement_ashrae_2008_ch_39_ex_1`
     - ch. 39, p. 39.16, Example 1, Table 2 — 3/3 grandeurs retrouvées
   * - :doc:`scenes/turbines_vapeur_de_willans_varbanov_2004`
     - étude de cas, Table 9 p. 574, Fig. 24 et 25 — 4/4 grandeurs retrouvées
   * - :doc:`scenes/tuyau_calorifuge_et_reseau_thermique`
     - aucune (scène de démonstration)
   * - :doc:`scenes/vanne_3_voies_kv_ashrae_hvac_2024_ch_46`
     - ch. 46 Valves, éq. (1)-(2) p. 46.10 — 1/1 grandeurs retrouvées
   * - :doc:`scenes/ventilateur_a_courbe_merigoux_1999_bm_4500`
     - § 3.4 p. 28-29, Fig. 39 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/ventilateur_puissance_sfp_merigoux_1999_bm_4500`
     - § 3.4 p. 28-29, Fig. 39 — 2/2 grandeurs retrouvées
   * - :doc:`scenes/volume_de_batiment_cta_et_echangeur_ec`
     - aucune (scène de démonstration)

.. toctree::
   :hidden:

   scenes/aerorefrigerant_feidt_2010_be_8940
   scenes/air_comprime_compresseur_a_vitesse_variable_ballon_et_purge
   scenes/air_comprime_compresseur_tout_ou_rien_ballon_dimensionne_et_purge
   scenes/air_humide_humidification_vapeur_ashrae_2021_ex_5
   scenes/air_humide_melange_adiabatique_ashrae_2021_ex_4
   scenes/air_neuf_ashrae_fundamentals_2021_ch_1_ex_2_et_3
   scenes/appoint_electrique_d_une_chaufferie_gaz_spot_et_afrr
   scenes/ballon_melange_kalogirou_2014_ex_5_2
   scenes/ballon_stratifie
   scenes/batiment_cta_double_flux_et_radiateurs
   scenes/batterie_chaude_nut_cengel_2015_ex_11_6
   scenes/batterie_froide_a_sortie_imposee_trott_2000_ex_24_8_ashrae_2008_ch_22_ex_2
   scenes/batterie_froide_expert_ashrae_hvac_2008_ch_22_ex_3
   scenes/batterie_froide_seche_ashrae_2008_ch_22_ex_1
   scenes/cta_recyclage_ashrae_fundamentals_2021_ch_1_ex_4
   scenes/cta_recuperation_ashrae_hvac_2008_ch_25_ex_9
   scenes/capteur_solaire_plan_kalogirou_2014_ex_4_2
   scenes/chaine_de_valeur_energetique
   scenes/chambre_de_combustion_colannino_2006_ex_2_3
   scenes/chaudiere
   scenes/compensation_de_l_energie_reactive_hofmann_2012
   scenes/compresseur_a_piston_ouvert_winandy_2002_r12
   scenes/compresseur
   scenes/conduite_vapeur_surchauffee_crane_2009_ex_7_10
   scenes/depart_chauffage_pi_adaptatif
   scenes/detendeur_spiro_lemort_2009_fig_11
   scenes/distillation_methode_courte_gilliland_1940_cas_v
   scenes/distributeur_servovalve_guillon_1991_ti_b_6071
   scenes/gaine_spiralee_ashrae_2021_ch_21_ex_6
   scenes/ligne_vapeur_calorifugee_cengel_2015_ex_3_8
   scenes/lit_de_grains_ergun_towler_2022_ex_15_4
   scenes/orifice_mince_crane_ex_7_12
   scenes/papillon_rectangulaire_idelchik_diagramme_9_18
   scenes/paroi_composite_en_reseau_thermique
   scenes/pouvoir_calorifique_du_gaz_naturel_dewerdt_1984_ti_a_1755
   scenes/prix_spot_france_prevu_appoint_electrique_d_une_chaufferie_gaz
   scenes/purgeur_vapeur_defaillant_ouvert_taplin_2014_tab_14_1
   scenes/reacteur_de_gibbs_white_johnson_dantzig_1958
   scenes/rechauffeur_a_paroi_chaude_vdi_g2_table_2
   scenes/refroidisseur_evaporatif_indirect_ashrae_2008_ch_40_fig_5
   scenes/registre_iris_pithoud_2019_iris_080
   scenes/reseau_vapeur_ligne_calorifugee_et_antenne_nue
   scenes/roue_de_recuperation_ashrae_2008_ch_25_ex_1
   scenes/recuperateur_a_plaques_ashrae_hvac_2008_ch_25_ex_4
   scenes/series_chronologiques_autoconsommation_pv_avec_batterie
   scenes/series_chronologiques_ballon_pilote_par_fichier
   scenes/series_chronologiques_chaudiere_gaz_pilotee_par_une_serie
   scenes/sonde_geothermique_chiasson_2016_ex_5_1
   scenes/tour_de_refroidissement_ashrae_2008_ch_39_ex_1
   scenes/turbines_vapeur_de_willans_varbanov_2004
   scenes/tuyau_calorifuge_et_reseau_thermique
   scenes/vanne_3_voies_kv_ashrae_hvac_2024_ch_46
   scenes/ventilateur_a_courbe_merigoux_1999_bm_4500
   scenes/ventilateur_puissance_sfp_merigoux_1999_bm_4500
   scenes/volume_de_batiment_cta_et_echangeur_ec

Voir aussi
----------

- :doc:`noeuds` — tous les nœuds de la palette, famille par famille ;
- :doc:`../gui_tools` — l'interface, les connexions, l'écriture d'un nœud ;
- :doc:`../004-hydraulic/index` — les modèles des scènes hydrauliques ;
- :doc:`../013-simulation-temporelle/index` — simulation temporelle et régulation.
