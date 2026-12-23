# Défauts de la bibliothèque rencontrés en documentant

> Ce dépôt est **de la documentation** : il ne modifie jamais
> `EnergySystemModels/src/`. Un défaut rencontré en exécutant un exemple se
> constate, se reproduit et s'inscrit ici — sa correction appartient à la boucle du
> dépôt source. Une entrée se **retire** dès qu'une exécution montre qu'elle est
> corrigée.

## `energysystemmodels.service` (solveur nodal) — débit de source en m³/h converti à 1 000 kg/m³ quelle que soit la température

Constaté le 2026-11-25 (page `docs/source/noyau_calcul.rst`, section « Pièges »).
`adapters/nodal_network.py:142-151`, `_source_mass_flow` : `m3/h` → `value * 1000 / 3600`,
`m3/s` → `value * 1000`, sans lire la masse volumique du fluide de la source (`t`,
`choice_fluid`). Le modèle `Source` objet, lui, convertit avec la masse volumique réelle.

```python
# tronçon 90 m³/h, DN125, 250 m, acier du commerce (cf. noyau_calcul.rst, fonction troncon)
service.solve(troncon(90.0, 125, t_degC=80.0))
# tube : mass_flow 25,000 kg/s, dP 70 714 Pa
# attendu (ρ = 971,8 kg/m³ à 80 °C) : 24,30 kg/s ; Source + StraightPipe objets : 66 890 Pa
```

Effet : à 80 °C, 92,6 m³/h réels injectés au lieu de 90, perte de charge +5,7 % ; l'écart
croît avec l'eau glycolée. Contournement dit au lecteur : saisir le débit en kg/s.
Correction attendue : convertir avec `rho(fluide, T, P)` de la source.

**Corrigé** (constaté le 10/12/2026) : 24,298 kg/s et 66 890 Pa à 80 °C. Piège retiré de `noyau_calcul`.

## ✅ CORRIGÉ (lib 61e916dc, revérifié le 2026-12-10) — `ThermodynamicCycles.Chiller` — fluide sec à rendement élevé : refoulement à la saturation exacte, CoolProp refuse

- Le cas lève `WetDischargeError` (titre 0,986) et dit d'augmenter la surchauffe ; à 10 K il passe (COP 4,10).

Constaté le 2026-11-21 (handbook, itération 62). Avec un fluide « sec » (R245fa) et
un rendement isentropique élevé, le calcul échoue dès que la condensation
dépasse environ 100 °C :

```python
from ThermodynamicCycles.Chiller import Object as Chiller
ch = Chiller(fluid='R245fa', evap_params={'Ti_degC': 45, 'surchauff': 5, 'F': 1.0},
             comp_params={'Tcond_degC': 105, 'eta_is': 0.85, 'Tdischarge_target': 200},
             cond_params={'subcooling': 3})
ch.calculate_cycle()
# ValueError: Saturation pressure [1.41175e+06 Pa] corresponding to T [378.15 K]
# is within 1e-4 % of given p : PropsSI("H","P",1411746.015,"T",378.15,"R245fa")
```

Le même cas passe à `eta_is` = 0,75 (COP 3,69) ; à 85 °C de condensation, il
passe jusqu'à 0,85 (COP 6,52). Les valeurs 0,84 et 0,845 échouent aussi. Hypothèse :
un composant (désurchauffeur ou condenseur) évalue `h(P, T)` exactement à
`T = Tsat(P)`, où CoolProp refuse le flash PT. Un état diphasique demande `h(P, Q)`.

## `Hydraulic.GateValve` — coefficients par défaut 3,45 fois Crane ; `bore_type` inconnu accepté en silence

- **Corrigé en partie le 28/09/2026** : `bore_type` inconnu → `ValueError` ; `source='crane'` avec `ouverture < 1` → `ValueError` (Crane ne publie que grande ouverte) ; la docstring n'attribue plus K1 = 0,7 / K∞ = 0,35 à « Hooper 1988, CRANE TP410 » (TP-410 p. A-28 relue : K1 = 8 f_T, 0,152 en 2"). Tests `test/Hydraulic/test_opercule_clapet_2026_09.py`. **Reste ouvert** : le défaut reste `'legacy'` (×3,45) — la règle D1 (test `test_le_defaut_reste_legacy_sur_les_cinq_modules`, baseline `test/Reference`) en fait un arbitrage humain ; la loi d'ouverture `ouverture**2.5 + 0.01` reste sans source.
- **Page concernée** : `docs/source/004-hydraulic/vanne_isolement.rst` (les trois
  écarts y sont dits au lecteur, mesures à l'appui).
- **Reproduction** (2026-09-28) : eau 15 °C, 3 bar, 2 kg/s, DN50, passage standard,
  grande ouverte → `source='legacy'` : ζ = 0,525 (272,6 Pa) ; `source='crane'` :
  ζ = 0,152 (78,9 Pa).
- **Trace** :
  - `GateValve.py:56-59` — `coeff_base` standard K1 = 0,7, K∞ = 0,35, attribués en
    docstring à « Hooper 1988, CRANE TP410 » sans page ; la voie `'crane'`
    (`:174-180`, K = n·f_T, TP-410 éd. 2009 p. A-28/A-29) est celle que le code
    appelle « source primaire ». Écart ×3,45 sur la même vanne.
  - `:98` — `coeff_base.get(self.bore_type, coeff_base['standard'])` : un
    `bore_type` inconnu retombe sur `'standard'` sans exception (invariant n° 2).
  - `:156-169` — loi d'ouverture `ouverture**2.5 + 0.01`, commentée « typique pour
    vannes papillon », sans citation (invariant n° 1) ; `ouverture = 0` → ×100,
    la vanne n'est jamais fermée.
- **Traitement dans le guide** : page publiée, écarts dits, `source='crane'`
  recommandé pour une perte réelle.

## `Compressor_m` — débit imposé par la cylindrée sans que le port d'entrée soit corrigé, et impressions de mise au point

- **Corrigé en partie le 28/09/2026** : le modèle — `Inlet.F` aligné sur le débit imposé, débit amont gardé dans `F_upstream` (ligne `F_amont remplace (kg/s)` du df), 9 `print` supprimés, `VolEff <= 0` → `ValueError` ; tests `test/ThermodynamicCycles/test_machines_debit_impose.py`. **Reste ouvert** : la palette IHM (libellés qui ne diffèrent que par un accent, icône partagée, `MecEff = 0.7` du nœud), nœud hors du périmètre du lot.
- **Page concernée** : `docs/source/002-thermodynamic_cycles/compressor.rst` (section Compressor_m).
- **Reproduction** (2026-09-28) : Source R134a 2 bar / 0 °C, `F = 0.1` kg/s,
  `Fluid_connect(CM.Inlet, ASP.Outlet)`, `CM.HP = 10e5`, `CM.cyl = 0.0005`,
  `CM.Tdischarge_target = None`, `calculate()` → `CM.F = Outlet.F = 0.1813` kg/s
  alors que `Inlet.F` reste à 0,1 : le débit change au passage du compresseur,
  sans message. `calculate()` imprime 9 lignes (`self.eta_is=`, `self.F=`…).
- **Autre défaut** : aucune garde sur `VolEff = a0 − a1·Taux`, négatif au-delà
  de Taux = a0/a1 (25 avec les défauts) → débit négatif.
- **Palette IHM** : `compressor_m` (« Compresseur volumetrique ») et
  `volumetric_compressor` (« Compresseur volumétrique ») ne diffèrent que par un
  accent et partagent la même icône ; le nœud propose `MecEff = 0.7` quand le
  modèle a 1 par défaut.
- **Nature** : incohérence de bilan non signalée (invariant n° 2) ; affichage parasite.
- **Traitement dans le guide** : `redirect_stdout` dans l'exemple ; l'écart de
  débit est affiché et nommé dans les pièges.

## `TurbineBlade` — K par défaut absurde, et le mode « design » ne dimensionne pas

- **Corrigé en partie le 28/09/2026** : le modèle — `K = None` par défaut (absent → `ValueError` en simulation) ; « design » déduit K de `m_flow_design` (sinon `Inlet.F`) ; `P_a <= P_b` lève ; df : `purpose`, `K_stodola`, `F_upstream_kgs`. Tests `test_machines_debit_impose.py`, `test/PyqtSimulator/test_turbine_blade.py` (deux tests convertis). **Reste ouvert** : le champ K du nœud IHM vaut encore 1,0 par défaut (nœud hors du périmètre du lot).
- **Page concernée** : `docs/source/002-thermodynamic_cycles/turbine.rst`.
- **Reproduction** (2026-09-28) : vapeur 40 bar / 400 °C, `Outlet.P = 10e5`, `K`
  laissé à 1,0 → `m_flow = 149 275,9` kg/s, sans avertissement (K ≈ 1,12e-9 pour
  5 kg/s).
- **Mode « design »** : `purpose = "design"` fixe seulement `P_b = P_a −
  dp_design` et applique le K saisi ; aucun K n'est déduit d'un point nominal.
- **Autres défauts** : `P_a <= P_b` donne un débit nul sans exception ;
  `Inlet.F` est réécrit par le débit de Stodola.
- **Nature** : valeur par défaut hors domaine, mode mal nommé.
- **Traitement dans le guide** : K calé explicitement dans l'exemple ; pièges.

## `GasTurbine.Combustor` — aucune garde sur la richesse, et les fumées gardent les propriétés de l'air

- **Corrigé en partie le 28/09/2026** : les gardes — `Inlet.F` absent → `ValueError` ; air nul, `AFR_stoich` (optionnel, fourni par l'utilisateur) dépassé ou enthalpie hors domaine → `CombustionRichnessError` nommée ; tests `test_GasTurbine.py`. **Reste ouvert** : les fumées gardent les propriétés de l'air (hypothèse Modelica), désormais « ÉCART DOCUMENTÉ, NON CORRIGÉ » dans la docstring et la ligne `flue_gas_model` du df.
- **Page concernée** : `docs/source/002-thermodynamic_cycles/combustion_moteurs.rst`.
- **Constat** (2026-09-28) : `h_b = h_a + (P_fuel − Q_cooling)/m_b` quel que
  soit le rapport air/combustible ; au-delà de la stœchiométrie l'enthalpie sort
  du domaine CoolProp (cause de la `ValueError` de `GasTurbine` ci-dessus). Le
  fluide de sortie reste `air`, sans composition de fumées ; `Inlet.F = None`
  compte comme un débit d'air nul, sans exception.
- **Nature** : pas d'exception nommée sur une entrée hors domaine (invariant n° 2).
- **Traitement dans le guide** : pièges (vérifier m_air/m_fuel > ~17 pour le gaz naturel).

## `FlashTank.MulticomponentFlash` — l'enthalpie d'entrée recopiée sur les deux sorties

- **Toujours ouvert au 28/09/2026** : poser `port.h = None` (correction évidente) casse le nœud IHM — `esm_node_helpers.fluid_out` fait `port.h / 1000` → `TypeError`, et 2 tests de `test/PyqtSimulator/test_multicomponent_flash_node.py` échouent (mesuré puis annulé). Il faut d'abord que `fluid_out` / `make_fluid_port` (hors périmètre du lot) acceptent `h = None`, puis modifier `_publier_port`.
- **Page concernée** : `docs/source/002-thermodynamic_cycles/melangeur_flash_stockage.rst`.
- **Constat** : `_publier_port` pose `port.h = self.Inlet.h` sur `Outlet_vapor`
  **et** `Outlet_liquid` ; le flash est isotherme, sans bilan d'énergie, et les
  ports publient une enthalpie qui n'est celle d'aucune des deux phases.
- **Nature** : grandeur publiée non calculée (devrait rester `None`, comme `F`
  sans `molar_masses`).
- **Traitement dans le guide** : piège écrit.

## `MeteoCiel.DJU_costic` — DJU de rafraîchissement des journées mixtes affectés d'un facteur `b` en trop

- **Source trouvée le 10/12/2026, défaut confirmé, à corriger (lib)** : Météo-France, *Fiche méthode Degrés Jours*, v1.1 du 30/03/2005, p. 2, excédent pour TN < S ≤ TX : DJ = (TX − S)·(0,08 + 0,42·(TX − S)/(TX − TN)). Le facteur `b` du code est en trop. Écart jusqu'à 2,53 DJU par jour, −40 % sur une semaine d'été construite. Chauffage exact sur 1 275 journées ; même formule dans la plaquette COSTIC 2019-2020 p. 2. Les deux PDF sont dans la bibliothèque (400.31). Demande : `EnergySystemModels/sprint/demande-loop-doc-fr-dju-ipmvp-2026-12-10.md`.
- **Toujours ouvert au 28/09/2026** : la méthode COSTIC n'est détenue ni par la bibliothèque (`BIBLIOGRAPHIE_REFERENCES.md`), ni dans la bibliographie ou les normes de l'auteur : rien ne permet de dire laquelle des deux branches est fidèle. Formule inchangée ; commentaire « ÉCART DOCUMENTÉ, NON CORRIGÉ » ajouté dans `DJU_costic.py` ; test de verrouillage conservé.
- **Page concernée** : `docs/source/008-meteo/degres_jours.rst` (section « Pièges »).
- **Reproduction** :
  ```python
  from MeteoCiel.DJU_costic import DJU_costic
  DJU_costic(10, 16, base_chauffage=13)          # (0.87, 0)
  DJU_costic(20, 26, base_refroidissement=23)    # (0, 0.435)
  ```
- **Constat** (2026-09-28) : `src/MeteoCiel/DJU_costic.py:17-20`. Pour le chauffage `a*b`
  vaut `base - Tmin` ; pour le rafraîchissement `a = Tmax - base`, `b = a/(Tmax-Tmin)`,
  donc `a*b*(0.08+0.42b)` = `(Tmax-base)*b*(…)` : un facteur `b` de trop. Deux journées
  géométriquement symétriques donnent 0,87 contre 0,435. Sur (5, 25) : 0,0244 au lieu de
  0,244 (formule miroir).
- **Nature** : formule probablement fausse (sous-estime les DJU de rafraîchissement) ; la
  source COSTIC n'est pas détenue par la bibliothèque — à confirmer.
- **Traitement dans le guide** : formule décrite telle que codée, avertissement avec les
  deux cas symétriques exécutés.

## `OpenWeatherMap/config.ini` — une clé d'API réelle est livrée dans le paquet

- **Corrigé en partie le 28/09/2026** (côté fichiers) : `api =` vide dans `src/OpenWeatherMap/config.ini`, `config_historical.ini` et `src/PyqtSimulator/config.ini` ; `get_api_key()` lit d'abord `OPENWEATHERMAP_API_KEY`, puis le fichier, sinon `MissingApiKeyError` ; clés en dur retirées de `test/test_compare_keys.py` et `test/test_api_diagnostic.py` ; `test/Core/test_hygiene_du_depot.py` exige 0 configuration suivie à clé renseignée. **Reste ouvert** : les clés restent dans l'historique git — l'auteur doit les révoquer chez OpenWeatherMap (et réécrire l'historique avant ouverture).
- **Page concernée** : `docs/source/008-meteo/openweathermap.rst`.
- **Constat** : `config.ini` et `config_historical.ini` (inclus par `package_data "*.ini"`)
  contiennent chacun une clé `api=` renseignée : tout installateur utilise et expose la clé
  du mainteneur, et `pip install --upgrade` écrase la clé de l'utilisateur (fichier lu à
  côté du module).
- **Nature** : secret publié ; configuration utilisateur rangée dans le paquet installé.
- **Traitement dans le guide** : l'utilisateur remplace la clé ; la clé livrée n'est pas
  reproduite.

## `coefficients_elec.json` — accise incohérente d'une grille à l'autre

- **Toujours ouvert au 28/09/2026 (valeurs)** : l'accise dépend de la catégorie fiscale du site (ménages ≤ 36 kVA / PME / haute puissance), pas de la grille TURPE — aucune valeur de grille n'est juste pour toutes les combinaisons. Garde ajoutée : `AcciseNonVerifieeWarning` quand le taux vient de la grille, avec les tarifs normaux au 01/02/2025 (impots.gouv.fr : 33,70 / 26,23 / 22,50 EUR/MWh) dans `TURPE.ACCISE_ELEC_TARIFS_NORMAUX_2025_02`, non appliqués automatiquement. Piste : un fichier d'accise par catégorie et période + un paramètre `categorie_fiscale`. Test `test_les_taux_de_grille_restent_incoherents_ecart_documente`.
- **Constat** : pour la même période (2025-02→2025-12), `c_euro_kwh_CSPE_TICFE` vaut
  0,0005, 0,0225 (HTA CU_pf) ou 0,0337 (une entrée HTA LU_pf) selon la grille.
- **Traitement dans le guide** : saisir le taux de la facture.

## `Facture.SONALGAZ_Elec` — poste hors tarif accepté en silence ; libellés BT

- **Corrigé en partie le 28/09/2026** : un poste saisi dont le prix est nul dans le barème lève `ValueError` listant les postes du tarif ; montants BT libellés « DA/trimestre » et formules « fixe_DA_mois x 3 » ; tests `TestSonalgazElecPosteHorsTarif`. **Point « à vérifier » levé le 2026-12-10** : la redevance fixe T41 de 38 673,35 DA/mois est bien celle de la fiche CREG HTA-MP, p. 5 (décision D/22-15/CD).
- **Constat** : `kWh_jour` saisi en tarif 41 est facturé à 0 mais compte dans le seuil
  réactif (50 % de l'actif). En BT (codes 51 à 53), les montants sont trimestriels
  (×3) mais `df` les libelle « DA/mois ».
- **À vérifier** : la redevance fixe du T41 (38 673,35 DA/mois) vaut 75 fois celle des
  T42 à T44 (515,65) et décide seule de la simulation par cadrans.

## ✅ CORRIGÉ le 2026-12-09 (lib ba38ee06, par défaut) — `Hydraulic.GeneralValve` — ΔP = (Q/Kv)²·10⁵ sans la densité relative

- **Option** `densite_relative=True` (classe et nœud) : ΔP = (Q/Kv)²·ρ₁/ρ₀, ρ₀ = 999,10 kg/m³ (ISA-75.01.01 éq. 1). Appliquée **par défaut** depuis ba38ee06 ; `densite_relative=False` redonne l'ancien calcul. Revérifié par la doc le 2026-12-10 : ISA exemple 1, 459,8 kPa pour 460 sans réglage.

- **Origine** : reste de l'entrée « aucun garde-fou quand ΔP dépasse la pression
  amont », corrigée le 28/09/2026 (voir « Corrigés depuis »).
- **Constat** : ΔP = (Q/Kv)²·10⁵ **sans** la densité relative ρ/1000 de la
  définition IEC 60534 — +0,1 % pour l'eau à 20 °C, −3,7 % pour du MEG 30 %.
- **Statut au 28/09/2026** : non traité par le lot hydraulique ; toujours dit au
  lecteur dans « Limites connues » de `vanne_generique.rst`.
- **Mesuré sur un cas publié le 2026-12-08** : ANSI/ISA-75.01.01-2002, exemple 1 p. 55-56 (eau à 363 K, ρ₁/ρ₀ = 0,965, 360 m³/h, Kv 165) : ΔP modèle 475,8 kPa pour 460 publiés (**+3,4 %**, exactement 1/0,965). Incohérence interne : `q_max` (même classe, exemple 2) applique bien Gf et retrouve 360 m³/h. Section `validation_vanne_generique_isa` de `004-hydraulic/vanne_generique.rst`.

## `Frost.FrostedFinnedTubeHEX` — `HR_out` encore sursaturé après correction de la température

- **Origine** : relevé par le lot « échangeurs / CTA » du 28/09/2026, en corrigeant
  la chute de température (voir « Corrigés depuis »).
- **Constat** : sur l'exemple du guide, `HR_out` passe de 1,89 à **1,35** : l'air
  de sortie reste sursaturé, par limite du modèle localisé.
- **Statut au 28/09/2026** : non masqué — attribut `sursature_out` et
  `RuntimeWarning` ; le modèle lui-même n'est pas corrigé.

## `Frost.TubeFinGeometry` — `A_T` n'évolue pas avec le givre

- **Origine** : reste de l'entrée `Frost.Fin` / `Frost.TubeFinGeometry`, corrigée le
  28/09/2026 (voir « Corrigés depuis »).
- **Constat** : la surface d'échange `A_T` reste celle de la géométrie sèche quand
  l'épaisseur de givre croît.
- **Statut au 28/09/2026** : écart dit en commentaire dans le code, non traité.

## `AHU.Coil.CoolingCoil` — `w_target < w_sat(T_sat)` sans action ni avertissement

- **Origine** : défaut associé de l'entrée `CoolingCoil_Expert`, corrigée le
  28/09/2026 (voir « Corrigés depuis ») ; mesuré dans la variante de
  `003-ahu_modules/batteries.rst` à T_sat = 11 °C.
- **Constat** : dans `CoolingCoil` (non Expert), une cible d'humidité inatteignable
  à la température de saturation de la batterie n'est ni atteinte ni signalée.
- **Statut au 28/09/2026** : non modifié (hors du titre traité par le lot) ;
  `CoolingCoil_Expert`, lui, lève désormais `ValueError`.

## `Facture.TURPE` — aucune grille TURPE 7 livrée pour BT < 36 kVA, HTA CU_pm, LU_pm, LU_pf CARD/injection

- **Origine** : conséquence de la correction « grilles qui se chevauchent » du
  28/09/2026 (les 8 grilles TURPE 6 s'arrêtent au 2025-07-31, CRE délibération
  n° 2025-78).
- **Constat** : ces combinaisons ne sont plus calculables après juillet 2025 —
  `GrilleTURPEIntrouvableError` ; 52 tests paramétriques de
  `test/Facture/France/Electricite/test_turpe_2025_08..12` passent en « skip ».
- **Statut au 28/09/2026** : ouvert ; il faut saisir les grilles TURPE 7
  correspondantes depuis la délibération CRE.

## Scène d'exemple « Absorption a simple effet » — boucles de solution fermées, rien n'est calculé

- **Page concernée** : `docs/source/interface/scenes.rst`.
- **Origine** : reste de l'entrée « Scènes d'exemple `PyqtSimulator/json` »,
  corrigée le 28/09/2026 pour les autres scènes (voir « Corrigés depuis »).
- **Constat** : `2 - Froid et cryogenie/Absorption a simple effet.json` a des
  boucles de solution fermées et aucun nœud source de solution pour les couper :
  la scène reste non calculée.
- **Statut au 28/09/2026** : ouvert ; verrouillé par un test de
  `test/PyqtSimulator/test_scenes_exemple_corrigees.py`.

## Nœuds Source / Sortie de l'IHM — affichage non rafraîchi par le solveur nodal ; libellés d'unité

- **Page concernée** : `docs/source/interface/scenes.rst`.
- **Origine** : points de l'entrée « Scènes d'exemple `PyqtSimulator/json` » que le
  lot du 28/09/2026 n'a pas traités (entrée déplacée en « Corrigés depuis »).
- **Affichage de la source** : sur les scènes hydrauliques résolues par le solveur
  nodal, le nœud Source affiche « Temp. effective 15 °C / Pression effective
  1,013 bar » (valeurs de construction) quelle que soit sa saisie (« Montage en
  melange » 70 °C / 3 bar, « Eau glacee glycolee MEG 30 » 7 °C / 2,5 bar) ; les
  capteurs aval lisent bien les bonnes valeurs.
- **Libellés** : le nœud Sortie affiche « Enthalpie (kJ/kg-K) » (ce sont des kJ/kg)
  et colle titre et état (« Air vapeur2.07 ») ; le nœud Source_P_h a un réglage
  « enthalpie (kJ/kg-K) ».
- **Statut au 28/09/2026** : non traité par le lot `donnees_ihm`.

## Corrigés depuis, dans le dépôt source — ne pas rouvrir

- **`Signals.PIDController` — pas plafonné à 60 s, horodatage `datetime` ignoré**
  (corrigé le 2026-09-28) : `_resolve_dt` prend l'écart réel sans plafond,
  convertit dates et `pandas.Timestamp` en secondes, n'intègre pas un même
  instant rappelé et lève sur un temps qui recule, un horodatage illisible ou
  un mélange nombres / dates. Tests `test/Hydraulic/test_regulation_pid.py`
  (0 / 3 600 / 7 200 s -> 10 800 au lieu de 3 720 ; dates horaires -> 10 800
  au lieu de 3).
- **Nœud IHM « PID » — action « Inverse » par défaut** (corrigé le 2026-09-28) :
  `signal_generators.py` (choix du nœud et repli) et `nodal_network.pid_loops`
  partent désormais en « Direct », comme `PIDController` ; tests
  `test/Hydraulic/test_regulation_pid.py` (scène livrée sans choix d'action :
  9 m³/h atteints comme en « Direct »).
- **`PV` — aucun modèle de stockage par batterie, aucun bilan d'autoconsommation**
  (manque relevé puis comblé le 2026-09-28, tests `test/PV/test_PV_batterie.py`).
  `PV.StockageBatterie.Batterie` (réservoir d'énergie : capacité, puissances,
  rendement, plage d'état de charge, autodécharge ; aucune valeur typique par
  défaut), `simuler_autoconsommation()` (stratégie d'autoconsommation maximale,
  bilan pas à pas) et `SolarSystem.autoconsommation()`. Vérifié par exécution dans
  `009-pv-solaire/index.rst` (étapes 4 et 5, cran 5). Restent hors modèle, dits
  dans la page : vieillissement, rendement variable, limites de courant/tension,
  pilotage tarifaire, bilan économique du stockage.

- **`PV.SolarSystem.plot` — une année météo en UTC donnait 13 mois locaux et
  `ValueError`** (régression de la correction du fuseau, relevée puis corrigée le
  2026-09-28). `_par_mois()` regroupe désormais par numéro de mois local (1 à 12)
  dans `plot`, `to_excel` (feuille Mensuel) et `orientation_study` ; test ajouté.
  Vérifié par exécution : la météo UTC de `009-pv-solaire/index.rst` passe `plot()`.

- **`PV.SolarSystem` — un onduleur par module, production négative avec un onduleur
  de chaîne, couple par défaut incompatible, `timezone` inutilisé, `orientation_study`
  figé sur les défauts, `to_excel` sans message** (relevés puis corrigés le
  2026-09-28 dans le dépôt source, tests `test/PV/test_PV_cablage.py`). L'onduleur
  reçoit désormais `modules_par_chaine × chaines_par_onduleur` (× `nb_onduleurs`),
  dimensionnés par `dimensionner_chaines()` (Voc à `t_min_site` ≤ `Vdcmax`, Vmp dans
  la plage MPPT, courant ≤ `Idcmax`, DC/AC ≤ `ratio_dc_ac_max`) ou imposés et
  vérifiés (`ValueError` / `UserWarning`) ; couple incompatible et production ≤ 0
  lèvent `ValueError` ; onduleur par défaut Fronius Primo 3,8 kW (11 modules × 1
  chaîne, 2,42 kWc) ; `timezone` sert au découpage mensuel ; `orientation_study`
  accepte `module_name`, `inverter_name`, `weather` ; `to_excel` sans `openpyxl` lève
  une `ImportError` explicite. Vérifié par exécution dans
  `009-pv-solaire/index.rst` (cran 5).

- **`HEX.AirCoolerDesignHEX` ne calculait pas et dimensionnait mal** (relevé et
  corrigé le 28/09/2026). Avant : `calculate()` levait `TypeError` avec NumPy ≥ 2
  (`math.log` sur le tableau de `fsolve`) et, une fois ce point contourné,
  `fsolve` non borné sortait du domaine (`math domain error`) ; `nb_rangs` était
  figé à 7 par `__init__` (cascade à `else` mal accroché) ; 3 rangs laissait
  `V_air = None` ; les ports préchargés à `P = 101325` ne recevaient pas la
  pression de la source ; `d_vent = None` levait `TypeError` ;
  `nb_baie_design = round(nb_baie)` donnait **0 baie** (`L_tube = 12`,
  `nb_baie = 0.383`) ; `Air_Outlet.F` recopiait le débit de la source d'air ;
  `To_fluid` absent levait une erreur d'arithmétique. Après : R2 par `brentq`
  dans ]0 ; 1[ (`resoudre_R2`, `ValueError` sans racine) ; `nb_rangs` déduit
  dans `calculate()` (`nombre_de_rangs`, valeur posée respectée) ; 3 rangs →
  `ValueError` ; plus de pression préchargée ; `d_vent` absent → `dmin_vent` ;
  `nb_baie_design = max(1, ceil(nb_baie))` ; `Air_Outlet.F = ρ·V_air·Sf·nb_baie_design` ;
  `To_fluid` manquant → `ValueError`. Verrouillé par
  `test/ThermodynamicCycles/HEX/test_AirCoolerDesignHEX.py` (25 tests).
- **`FluidPort.set_humid_gas_mixture()` acceptait une espèce hors table en
  silence** (relevé puis corrigé le 2026-09-27, sur autorisation explicite de
  l'utilisateur de toucher au dépôt source). Une composition contenant du `CO`
  recevait des propriétés inventées (M = 28 g/mol, cp = 1000 J/kg·K). Le modèle
  lève désormais `UnknownHumidGasSpeciesError`, **à la pose de la composition**,
  en nommant les espèces refusées, les cinq admises (`CO2`, `H2O`, `N2`, `O2`,
  `Ar`) et la voie honnête pour transporter une espèce inconnue
  (`set_composition`, composition comme donnée sans modèle de propriétés).
  Verrouillé par `test/ThermodynamicCycles/test_gaz_humide_especes.py` (7 tests).

Entrées déplacées le 28/09/2026 (lots hydraulique, facture, échangeurs/CTA, machines, données/IHM) :

### `ThermodynamicCycles.Source.calculate()` — `TypeError` brut quand `Ti_degC` manque

- **Page concernée** : `docs/source/quickstart.rst` (bloc « Méthode 1 : Attributs
  de l'objet »).
- **Reproduction** :
  ```python
  from ThermodynamicCycles.Source import Source
  s = Source.Object(); s.Pi_bar = 5.0; s.fluid = "R134a"
  s.calculate()
  ```
- **Trace** : `TypeError: unsupported operand type(s) for +: 'NoneType' and
  'float'` — `src/ThermodynamicCycles/Source/Source.py:156`,
  `self.Ti_degC + 273.15`.
- **Nature** : la page est fautive (elle n'a jamais renseigné `Ti_degC`), mais
  l'invariant n° 2 de `$LIB/CLAUDE.md` demande une **exception explicite** plutôt
  qu'une erreur d'arithmétique : une entrée obligatoire absente devrait être
  nommée. Signalé, non bloquant.
- **Traitement dans le guide** : corriger l'exemple (entrée complète, attributs
  réels au lieu de `source.h_outlet` / `source.T_outlet`) — entrée A2 de
  `ROADMAP_DOC.md`.
- **Corrigé le 28/09/2026** : `Source.calculate()` vérifie d'abord `fluid`, `Pi_bar`, `Ti_degC` et lève `Source.MissingInputError` (sous-classe de `ValueError`) qui nomme l'entrée absente, avant toute écriture sur le port. Verrouillé par `test/ThermodynamicCycles/test_Source.py` (+4 : un par entrée manquante, et le cas R134a du guide). Guide mis à jour le même jour : l'avertissement de `quickstart.rst` cite désormais `MissingInputError` (banc : cran 5).

### `FluidPort.set_mixture()` — `C2H6` (éthane) tabulé mais refusé par CoolProp

- **Page concernée** : `docs/source/ports_connexions.rst` (section « Mélange réel
  — Peng-Robinson »).
- **Reproduction** (mesurée le 2026-09-28) :
  ```python
  from ThermodynamicCycles.FluidPort.FluidPort import FluidPort
  p = FluidPort()
  p.set_mixture({"CH4": 0.9, "C2H6": 0.05, "N2": 0.05}, P=20e5, T=293.15, F=0.5)
  ```
- **Trace** : `ValueError: ... fluid: "C2H6" ... key [C2H6] was not found in
  string_to_index_map in JSONFluidLibrary` —
  `src/ThermodynamicCycles/FluidPort/peng_robinson.py:237` et `:251`
  (`PropsSI('Cp0molar', ..., _resolve(n))`). `_resolve()` (`:285`) renvoie le
  symbole interne de la table `COMPONENTS`, que CoolProp accepte pour `CH4`, `N2`,
  `CO2`… mais pas pour `C2H6` (CoolProp attend `Ethane`).
- **Traitement dans le guide** : la page le dit dans un avertissement (« un gaz
  naturel réel se modélise, pour l'instant, sans sa fraction d'éthane ») ; l'exemple
  publié n'en contient pas. Les onze autres constituants de `COMPONENTS` (dont `C3H8` et `n-Butane`) passent, mesurés un par un en mélange avec `N2`.
- **Corrigé le 28/09/2026** : `peng_robinson._coolprop_name()` traduit chaque symbole de `COMPONENTS` vers son nom CoolProp canonique (`C2H6` → `Ethane`, vérifiés un par un) ; utilisé pour `Cp0molar` et pour la `Psat` initiale des points de bulle/rosée (l'éthane y retombait en silence sur Lee-Kesler). Gaz naturel du guide : h = −33 104,8 J/kg, ρ = 14,945 kg/m³. Verrouillé par `test/ThermodynamicCycles/PengRobinson/test_ethane_coolprop.py` (14 tests). Guide mis à jour le même jour : l'avertissement de `ports_connexions.rst` est remplacé par un exemple exécuté avec 8 % d'éthane (banc : cran 5).

### `ThermodynamicCycles/Hydraulic/examples_usage.py` et `examples_vannes.py` — les scripts d'exemples livrés plantent

- **Page concernée** : aucune (constaté en recensant le paquet `Hydraulic` pour
  `docs/source/004-hydraulic/index.rst`) ; le guide ne les cite pas.
- **Reproduction** (mesurée le 2026-09-28) :
  ```python
  import ThermodynamicCycles.Hydraulic.examples_usage    # exécute ses exemples à l'import
  import ThermodynamicCycles.Hydraulic.examples_vannes
  ```
- **Trace** : `examples_usage` — `ValueError` CoolProp, pression négative
  (`PropsSI("T","P",-4023329.968,"H",63458.44,"water")`) après l'exemple 3 (vanne
  générique, courbe d'ouverture) ; `examples_vannes` — `TypeError: PropsSI()`
  appelé avec `P = None` dès l'exemple 1 (comparaison des 4 types de vannes).
- **Traitement dans le guide** : non cités ; les exemples du guide sont écrits et
  exécutés à part.
- **Corrigé le 28/09/2026** : les deux scripts ne s'exécutent plus à l'import (`main()` + `if __name__ == "__main__"`, sortie UTF-8 pour les consoles cp1252) et vont au bout : `examples_vannes` raccorde avant `set_opening` ; `examples_usage` traite les ouvertures hors domaine par l'exception nommée et fait le circuit de l'exemple 5 en cascade directe (bilan fermé : 0,1914 bar = somme des trois pertes). Verrouillé par `test/Hydraulic/test_scripts_exemples_hydrauliques.py` (6 tests).

### `Hydraulic.<Modèle>.Plot()` — `TypeError` pour les 10 modèles qui délèguent à `plot_pressure_network`

- **Page concernée** : `docs/source/004-hydraulic/coudes_tes_singularites.rst`
  (courbes de réseau des six singularités).
- **Reproduction** (mesurée le 2026-09-28, sur chaque modèle calculé) :
  ```python
  from ThermodynamicCycles.Hydraulic import EdgedBend   # ou l'un des 10
  m = EdgedBend.Object(); ...; m.calculate()
  m.Plot()    # TypeError: plot_pressure_network() got an unexpected keyword argument
  ```
- **Trace** : `src/ThermodynamicCycles/Hydraulic/network_plot.py:165` —
  `plot_pressure_network` n'admet que `dp_series, set_flow, get_flow, area, title,
  npts, v_max`, alors que `network_plot_kwargs()` des modèles renvoie aussi `info`
  (les 10) et `curve_label`, `regime` (`Coil`, `CurvedBend`, `EdgedBend`).
  `compute_network_curve` (`:47`) accepte bien ces trois arguments : seul le
  raccord `plot_pressure_network` a été oublié. Modèles touchés (tous vérifiés) :
  `Coil`, `ConvergingTee`, `CurvedBend`, `DivergingTee`, `DpRegulator`,
  `EdgedBend`, `GradualContraction`, `GradualExpansion`, `SuddenContraction`,
  `SuddenExpansion`. Non touchés : les vannes, `Orifice`, `HooperMethod2K`,
  `DarbyMethod3K`, qui ont leur propre `Plot()`.
- **Traitement dans le guide** : figures produites par le chemin de l'IHM
  (`compute_network_curve` + `render_network_figure`, cf.
  `esm_node_helpers.py:1162`) ; la page le dit au lecteur et lui donne ce
  contournement.
- **Corrigé le 28/09/2026** : `network_plot.plot_pressure_network` accepte et relaie `curve_label`, `info`, `regime` (plus `show=True` optionnel) ; les dix `Plot()` rendent leur figure. Verrouillé par `test/Hydraulic/test_plot_reseau_modeles.py` (11 tests). Guide mis à jour (`coudes_tes_singularites.rst`, `elargissement_section.rst`, `reduction_section.rst`, `te_jonction.rst`).

### `Hydraulic.GeneralValve.calculate()` — aucun garde-fou quand ΔP dépasse la pression amont

- **Page concernée** : `docs/source/004-hydraulic/vanne_generique.rst` (essai de
  domaine, où le comportement est montré et expliqué au lecteur).
- **Reproduction** (mesurée le 2026-09-28) : eau 20 °C, 10 bar, 0,5 kg/s,
  `Kvs = 10`, `ouverture = 0.1` → `delta_P` = 1 769 298 Pa > `Inlet.P`.
- **Trace** : `GeneralValve.py:243` écrit `Outlet.P = Inlet.P - delta_P` négatif ;
  la propriété `P` du port appelle CoolProp, qui lève `ValueError` (« unable to
  solve 1phase PY flash … p=-… »). Aucune exception nommée (invariant n° 2). C'est
  aussi la cause du plantage de `examples_usage.py` (entrée plus bas). Quand
  `F_L`, `p_v`, `p_c` sont fournis, le plafond `dp_max` évite le cas.
- **Écart de formule, même modèle** : ΔP = (Q/Kv)²·10⁵ **sans** la densité
  relative ρ/1000 de la définition IEC 60534 — +0,1 % pour l'eau à 20 °C, −3,7 %
  pour du MEG 30 % (1038 kg/m³). Dit au lecteur dans « Limites connues ».
- **Traitement dans le guide** : comportement documenté, exemples calés dans le
  domaine.
- **Corrigé le 28/09/2026** : en mode direct, `P_amont − ΔP ≤ 0` lève `ValueError` « GeneralValve : pression de sortie non physique … » (même forme que `StraightPipe`) avant d'écrire `Outlet.P`. Verrouillé par `test/Hydraulic/test_general_valve_garde_fou.py` (4 tests) ; `vanne_generique.rst` remesurée. L'écart de formule (densité relative absente de ΔP) n'est pas traité : il reste ouvert, entrée dédiée plus haut.

### `Hydraulic.StraightPipe` — traces imprimées à chaque recalcul, étiquetées « bar » sur des pascals

- **Page concernée** : `docs/source/004-hydraulic/resolution_circuit.rst` (la sortie
  réelle publiée contient ces traces, et la page les explique).
- **Reproduction** (2026-09-28) : deux `StraightPipe` en série derrière une `Source`
  à 5 bar, puis `p2.Outlet.P = 3.0e5` → 20 lignes de traces.
- **Trace** : `src/ThermodynamicCycles/Hydraulic/StraightPipe.py:90` (« Détection d'un
  changement de Outlet.P… », inconditionnelle) et `:99` (`P_entrée détectée
  {self.Inlet.P:.3f} bar` — la valeur est en Pa : 500000.000 pour 5 bar).
- **Traitement dans le guide** : sortie publiée telle quelle, note au lecteur.
- **Corrigé le 28/09/2026** : les trois traces des callbacks sont gardées par `DEBUG_STRAIGHTPIPE`, étiquetées « Pa », sans flèche Unicode ; l'erreur avalée par `on_inlet_pressure_change` devient un `RuntimeWarning` ; la branche « ni P_entrée ni P_sortie » lève `ValueError`. Verrouillé par `test/Hydraulic/test_complete_circuit_plot.py` (deux tests convertis + `test_le_circuit_ne_imprime_plus_rien`). `resolution_circuit.rst` : sortie réelle sans les 20 lignes de traces.

### `Hydraulic.CheckValve` — `source='crane'` plante ; l'écoulement inverse n'est pas bloqué ; `alpha` inutilisé

- **Page concernée** : `docs/source/004-hydraulic/clapet_anti_retour.rst` (tout est
  montré par un bloc exécuté et dit au lecteur).
- **Reproduction** (2026-09-28) : eau 15 °C, 3 bar, DN50.
  ```python
  c = CheckValve.Object(); ...; c.source = "crane"; c.calculate()
  # AttributeError: 'Object' object has no attribute 'D_in_pouces'
  ```
- **Trace** :
  - `CheckValve.py`, `_zeta_forward` : la voie `'crane'` lit `self.D_in_pouces`,
    jamais créé dans `__init__` (GateValve, lui, le crée). Contournement donné au
    lecteur : poser `D_in_pouces` avant `calculate()`.
  - écoulement inverse (`F < 0`) : `is_open = False`, `delta_P = dp_crack`, mais
    `Outlet.F = Inlet.F` — le débit inverse (−2 kg/s mesuré) traverse le clapet.
  - `alpha` est déclaré (« angle d'inclinaison pour tilting ») et n'entre dans aucun
    calcul (ζ = 2,0 à 30° comme à 5°).
  - `zeta_coeff.get(check_type, 2.0)` : un type inconnu reçoit 2,0 sans exception
    (invariant n° 2) ; coefficients 1,0 / 2,0 / 4,5 sans citation (invariant n° 1).
  - écart mesuré, clapet à soulèvement : `'crane'` ζ 11,4 contre `'legacy'` 4,5
    (×2,53) ; clapet à battant : 1,9 contre 2,0.
- **Traitement dans le guide** : page publiée, comportements dits.
- **Corrigé le 28/09/2026** : `D_in_pouces` créé (2,0, comme GateValve) ; flux inverse : `Outlet.F = 0` et `blocked_flow` publie le débit retenu ; `alpha` utilisé en `source='crane'` pour le disque basculant (Crane p. A-28 relue : 40/30/20 f_T à 5°, 120/90/60 f_T à 15° — `crane_valves.TILTING_CHECK_MATRIX`), angle non publié refusé, `'legacy'` refuse `alpha ≠ 5°` ; `check_type` inconnu → `ValueError`. Les coefficients `'legacy'` 1,0/2,0/4,5 restent sans source, et c'est écrit. Verrouillé par `test/Hydraulic/test_opercule_clapet_2026_09.py`.

### `AHU.Humidification.Humidifier` — humidité relative > 100 % publiée sans refus

- **Page concernée** : `docs/source/003-ahu_modules/composants_cta.rst` (l'exemple
  publié jusqu'ici visait 8 g/kg et affichait RH = 153 % ; remplacé par une cible
  atteignable, le cas impossible est montré à part).
- **Reproduction** (2026-09-28) : air 18 °C / 20 % HR (w = 2,545 g/kg), 10 000 m³/h,
  `HumidType='adiabatique'` → `wo_target` 5 : RH 58,1 % ; 6 : 82,1 % ; **7 : 113,2 % ;
  8 : 153,2 %** (T = 4,46 °C).
- **Trace** : `src/AHU/Humidification/Humidifier.py:62-84` — le système (`Pv_sat`,
  `T`, `RH`) est résolu à `wo_target` imposé le long de l'enthalpie constante, sans
  vérifier que `wo_target` reste sous la saturation (invariant n° 2).
- **Traitement dans le guide** : comportement montré par un bloc exécuté ; le
  lecteur est invité à vérifier `Outlet.RH < 100 %`.
- **Corrigé le 28/09/2026** : `Humidifier.calculate()` lève `ValueError` (« wo_target … n'est pas atteignable … HR = 113.2 % ») au-delà de la saturation ; le drapeau `ier` de `fsolve` est jugé (résidu mesuré, tolérance = arrondi à 1e-3 d'`Air_w`/`Air_h`). `GenericAHU` (Recovery/Recycling) refuse désormais les lignes inatteignables (8/12 sur le cas du guide) : elles restent dans `df` avec des `NaN` et une colonne `Erreur` ; `_compile_results` ne décale plus les colonnes aval. Verrouillé par `test/AHU/test_Humidifier_saturation.py` ; `test_GenericAHU_recovery.py` et `test_GenericAHU_recycling.py` convertis.

### `Frost.FrostedFinnedTubeHEX` — chaleur latente retranchée comme sensible : air trop froid, HR_out > 1

- **Page concernée** : `docs/source/002-thermodynamic_cycles/condenseur_evaporateur.rst`
  (exemple de la batterie givrante).
- **Reproduction** (2026-09-28) : exemple publié de la page — `Q_sens_W` 2442,55,
  `Q_lat_W` 952,48, `Q_total_W` 3395,03 ; air 12,85 °C → **−2,49 °C**, `HR_out`
  **1,8925** (humidité relative de 189 %).
- **Trace** : `src/ThermodynamicCycles/Frost/FrostedFinnedTubeHEX.py:275`,
  `T_out_air = T_in_air - Q_total / (m_a * Cp_air_humid)`. La chaleur latente
  (givre déposé) ne refroidit pas l'air sec : seule `Q_sens` devrait abaisser la
  température. Avec `Q_sens` seule, la chute vaut 15,34 × 2442,55 / 3395,03 ≈ 11,0 K,
  soit ≈ +1,8 °C en sortie. L'`HR_out` > 1 découle de la température trop basse.
- **Traitement dans le guide** : sortie publiée telle quelle, avec une note au
  lecteur ; `Tair_out_degC` et `HR_out` ne sont pas à reprendre dans un
  dimensionnement.
- **Corrigé le 28/09/2026** : `T_out_air = T_in − Q_sens/(m_a·Cp)` : sur l'exemple du guide l'air sort à 1,81 °C au lieu de −2,49 °C ; `T_out_ref` reçoit toujours `Q_total`. Verrouillé par `test_Frost_defauts_corriges.py` ; `T_OUT_AIR_1H` de `test_FrostedFinnedTubeHEX.py` remesurée (6,417 → 7,3235 °C). **Reste ouvert** : `HR_out` passe de 1,89 à 1,35, toujours sursaturé (entrée dédiée plus haut).

### `Combustion.Combustor_cantera` — `cantera` importé sans être déclaré

- **Page concernée** : `docs/source/002-thermodynamic_cycles/combustion_moteurs.rst`.
- **Constat** (2026-09-28) : `src/ThermodynamicCycles/Combustion/Combustor_cantera.py:2`
  fait `import cantera as ct` sans condition, mais `cantera` est absent de
  `install_requires` (`setup.py:82`). Un lecteur qui fait `pip install
  energysystemmodels` obtient `ModuleNotFoundError: No module named 'cantera'`.
- **Traitement dans le guide** : note « installez `cantera` à part » avant l'exemple.
- **Corrigé le 28/09/2026** : import paresseux : le module s'importe sans `cantera`, `Object()` lève `ImportError` « pip install cantera » ; l'exemple du bas du fichier passe sous `if __name__ == "__main__"` ; `Timestamp` n'est plus posé à la construction. `setup.py` déclare désormais l'extra `combustion` = `cantera` (`energysystemmodels[combustion]`, cité par le message). Verrouillé par `test/Combustion/test_combustion_ebauches_et_dependances.py` (3 tests).

### `GasTurbine` — valeurs par défaut incohérentes (6 g/s d'air pour 70 g/s de combustible)

- **Page concernée** : `docs/source/002-thermodynamic_cycles/combustion_moteurs.rst`.
- **Reproduction** (2026-09-28) : `GasTurbine()` avec ses défauts (`V_s_comp = 1e-4`
  m³, `f_rotor = 50` Hz, `m_fuel = 0.07` kg/s) → le compresseur volumétrique débite
  **0,0061 kg/s** d'air ; la chambre reçoit 11 fois plus de combustible que d'air,
  `h` de sortie = 40,3 MJ/kg, et `ThermoPropsSI` lève `ValueError: unable to solve
  1phase PY flash … PropsSI("T","P",800000,"H",40286658.71,"air")`
  (`GasTurbine/Combustor.py:68`).
- **Nature** : défauts incompatibles entre eux, et aucune garde nommée sur la
  richesse ou la température de chambre (invariant n° 2).
- **Traitement dans le guide** : l'exemple fixe `V_s_comp = 0.06` (3,68 kg/s d'air,
  1050 °C en chambre, 398,4 kW nets) et le dit en commentaire.
- **Corrigé le 28/09/2026** : défaut `V_s_comp` 1e-4 → 0,06 m³ (valeur d'exemple : 3,68 kg/s d'air, 1 050 °C). Au passage : `epsilon_s_tur` et `Outlet.P` n'étaient jamais transmis à la turbine et un `except Exception` basculait en silence — corrigé (`IsenEff`, `LP`) ; P_net de l'exemple du guide 398,4 → 390,8 kW (détente à 1,013 bar au lieu de 1 bar). Verrouillé par `test/ThermodynamicCycles/test_GasTurbine.py`.

### `IPMVP.Mathematical_Models` — pourcentage ANTE-POST rapporté au mesuré, pas à la référence ajustée

- **Page concernée** : `docs/source/007-ipmvp/mesure_economies.rst`.
- **Constat** (2026-09-28) : `src/IPMVP/IPMVP.py:688`,
  `savings_post = (sum_report_prediction - sum_report) / sum_report * 100` — la base
  est la consommation mesurée en suivi. Sur des données construites avec une baisse
  exacte de 18 %, `df_savings` affiche **22,08 %** (ANTE-POST) contre 18,09 %
  (POST-ANTE) ; rapportée à la prédiction, l'économie ANTE-POST vaudrait 18,09 %.
- **Nature** : écart de convention (IPMVP rapporte usuellement l'économie à la
  consommation de référence ajustée) ; les deux colonnes n'ont pas la même base.
- **Traitement dans le guide** : calcul décrit tel qu'il est codé, avertissement et
  recalcul possible depuis `df_savings`.
- **Corrigé le 28/09/2026** : `savings_post = (prédiction − mesuré) / prédiction` ; sources citées en commentaire : FD X30-148:2016 § 5.4.2/5.4.3 et ISO 50006:2014 § 4.5.2 b) (le volume IPMVP détenu ne définit aucun pourcentage). Baisse exacte de 18 % : 21,95 % → 18,00 %. Verrouillé par `test/IPMVP/test_IPMVP.py` (2 tests). Guide : `mesure_economies.rst`, `exemples.rst` (19,03 % → 15,99 %), `modeles_mathematiques.rst`.

### `HEX.AirCoolerDesignHEX` — barèmes rangs → vitesse d'air et `U` sans source ; paliers de rangs sensibles à l'arrondi

- **Page concernée** : `docs/source/002-thermodynamic_cycles/aerorefrigerant.rst`.
- **Constat** (2026-09-28, après correction du modèle) : `VITESSE_AIR_PAR_RANGS`
  ({4: 3,55 ; 5: 3,1 ; 6: 2,75 ; 7: 2,5 m/s}), la règle `nombre_de_rangs`
  (≤ 10 / 50 / 90 K) et les `U` par fluide (850 / 540 / 400 W/m².K) sont hérités
  du code d'origine **sans source écrite** (invariant n° 1). La règle est
  appliquée à l'écart relu sur les ports : eau 80 °C / air 30 °C donne
  50,00000000002251 K → **6 rangs** au lieu des 4 de la règle à 50 K.
- **Autres limites** : aucun nœud `PyqtSimulator` n'enveloppe le modèle ; dans
  `HEX/__init__.py`, le nom `ThermodynamicCycles.HEX.AirCoolerDesignHEX` désigne
  la classe et non le module (`from ThermodynamicCycles.HEX import
  AirCoolerDesignHEX` puis `.Object()` lève `AttributeError`, et l'appel suggéré
  par `tools/inventaire_modeles.py --fiche` est faux pour ce modèle).
- **Traitement dans le guide** : barèmes dits « hérités, sans source » ; le piège
  des paliers est exécuté, avec le conseil d'imposer `nb_rangs` près d'une borne.
- **Corrigé le 28/09/2026** : source retrouvée et lue : R. Feidt, Techniques de l'Ingénieur BE 8 940 v1 (2010), §3.3, tableaux 4 à 6 — vitesses 3,55/3,1/2,75/2,50 m/s et bornes 10/50/90/140 K à l'identique ; U = milieux des plages 800/900, 460/620, 340/460. Citation écrite dans le module (`SOURCE_BAREMES`, `U_PAR_FLUIDE`) ; clé à inscrire dans `References/registry.py` (non faite par le lot). Au-delà de 140 K et fluide sans U tabulé → `ValueError` ; écart arrondi à 1e-6 K avant la règle (80/30 °C → 4 rangs). Écart restant, dit : la source donne la vitesse aux conditions standards (20 °C), le code lit ρ et cp à l'entrée d'air. Verrouillé par `test/ThermodynamicCycles/HEX/test_hex_defauts_corriges.py` (`test_nb_rangs_suit_l_ecart_de_temperature[5]` adapté). Non traitées par le lot : les « autres limites » ci-dessus (aucun nœud IHM, nom `HEX.AirCoolerDesignHEX` désignant la classe).

### `HEX.SingleStreamSurfaceDesignHEX` — `LMTD` publiée seulement quand le débit est nul

- **Page concernée** : `docs/source/002-thermodynamic_cycles/echangeurs.rst`.
- **Reproduction** (2026-09-28) : eau 0,5 kg/s à 20 °C, `U = 500`, `A = 2`,
  `T_wall_degC = 100` → `To_degC = 50.42` (solution exacte 50,43 °C, le point
  fixe est juste) mais `LMTD = None`.
- **Nature** : `self.LMTD = (…) / 2 if m <= 1e-9 else None` — condition inversée ;
  la DTLM calculée dans la boucle n'est jamais publiée.
- **Traitement dans le guide** : dit sous l'exemple.
- **Corrigé le 28/09/2026** : la DTLM qui donne Q = UA·LMTD est publiée (63,58 K sur l'exemple du guide) ; à débit nul, c'est l'écart à la paroi. Un point fixe non convergé en `max_iter` lève `RuntimeError`. Verrouillé par `test_hex_defauts_corriges.py`.

### `HEX.TwoStreamSteadyHEX` (mode `lmtd_inverse`) — bilan non vérifié quand les deux débits sont imposés

- **Page concernée** : `docs/source/002-thermodynamic_cycles/echangeurs.rst`.
- **Reproduction** (2026-09-28) : eau 1 kg/s de 80 → 45 °C (flux 1) et eau 1 kg/s
  de 20 → 50 °C (flux 2), `T1o = 45`, `T2o = 50` → `Qth = −146,5 kW`,
  `UA = 5343 W/K`, `Outlet2.F = 1.0`. Or 1 kg/s d'eau ne reçoit que 125,6 kW
  entre 20 et 50 °C : le bilan est faux de 17 %, sans exception. Avec
  `Inlet2.F = None`, le modèle déduit correctement 1,168 kg/s.
- **Nature** : problème surdéterminé accepté en silence (invariant n° 2).
- **Traitement dans le guide** : l'exemple laisse `Inlet2.F = None` et le
  conseille.
- **Corrigé le 28/09/2026** : avec `Inlet2.F` imposé, le bilan du flux 2 est vérifié à `balance_rtol` près (nouveau paramètre, 1e-3), sinon `ValueError` donnant le débit qui fermerait le bilan (1,16848 kg/s). Le nœud IHM `PyqtSimulator/nodes/dtlm_hex.py` pose désormais `Inlet2.F = None` avant `calculate()`. Verrouillé par `test_hex_defauts_corriges.py`.

### `HEX.TwoStreamDiscretizedCounterflowHEX` — convention de flux inverse de celle du cœur NUT

- **Page concernée** : `docs/source/002-thermodynamic_cycles/echangeurs.rst`.
- **Constat** (2026-09-28) : le flux 1 y est le flux **froid** (`h1` croît), alors
  que `TwoStreamSteadyHEX` prend le flux 1 **chaud**. Mêmes noms de ports, sens
  opposés : brancher comme pour le NUT inverse le transfert. Le calcul lui-même
  est juste (136,70 kW contre 136,79 kW par NUT-ε sur le même cas).
  `Timestamp` n'est jamais renseigné.
- **Traitement dans le guide** : avertissement avant l'exemple.
- **Corrigé le 28/09/2026** : sans changement d'API. Mesure : le transfert va du chaud au froid quel que soit le port ; seul le signe de `Q_total_W` (gain du flux 1) dépend du branchement — le diagnostic « brancher comme le NUT inverse le transfert » était inexact. Ajouts : `Q_flow_W` (≥ 0), `hot_stream`, convention en docstring, colonnes `Q_hot_to_cold_kW` et `hot_stream` ; statut du point fixe mesuré (`converged`, `residual`), non-convergence → `RuntimeWarning`. `Timestamp` reste à renseigner par l'appelant. Verrouillé par `test_hex_defauts_corriges.py`.

### `VolumetricCompressor.Q_losses` déclaré mais jamais calculé

- **Page concernée** : `docs/source/002-thermodynamic_cycles/compressor.rst`.
- **Constat** (2026-09-28) : `Q_losses` est initialisé à `None` (« pertes (W) =
  m_flow*(h_iso - h_b) si refroidi ») mais `calculate()` ne l'affecte jamais ; le
  modèle réécrit aussi `Inlet.F` avec `m_flow`.
- **Nature** : attribut mort qui laisse croire à un mode refroidi.
- **Traitement dans le guide** : dit dans les pièges (modèle adiabatique).
- **Corrigé le 28/09/2026** : `Q_losses = 0.0` après calcul (machine adiabatique, dit dans le code et dans le df `Q_losses_W`) ; débit amont remplacé lisible dans `F_upstream`. Verrouillé par `test_machines_debit_impose.py`.

### `Combustion.Gaz_Boiler` — ébauche : ni combustion, ni sortie d'eau

- **Page concernée** : `docs/source/002-thermodynamic_cycles/combustion_moteurs.rst`.
- **Reproduction** (2026-09-28) : air comburant à 15 °C et eau 3 bar / 60 °C /
  2 kg/s connectés, `calculate()` → le `df` ne contient que `Ti_air (C)` et
  `air_Inlet.P (bar)` ; `Outlet.T` et `Outlet.F` restent `None`.
- **Import inutile** : `thermochem` (`burcat`, `combustion`) importé sans usage ;
  l'import échoue si ce paquet est absent.
- **Nature** : modèle inachevé exposé comme un modèle ; la propagation s'arrête.
- **Traitement dans le guide** : présenté comme ébauche, renvoi vers
  `ng_boiler_efficiency` et `ng_heating_value`.
- **Corrigé le 28/09/2026** : refus explicite : `calculate()` lève `NotImplementedError` en nommant `NG_Boiler_Efficiency` et `NG_Heating_Value` ; l'import inutile de `thermochem` est retiré, et `setup.py` ne déclare plus `thermochem`. Verrouillé par `test/Combustion/test_combustion_ebauches_et_dependances.py`.

### `Fittings.Separator_Simple` — titre écrêté en silence : l'énergie n'est plus conservée

- **Page concernée** : `docs/source/002-thermodynamic_cycles/raccords_fittings.rst`.
- **Reproduction** (2026-09-28) : `Inlet` = R134a 3 bar, `h =
  PropsSI("H","P",3e5,"T",253.15,"R134a")` (liquide à −20 °C, Tsat = 0,67 °C),
  `F = 0.5` → `x = 0.000`, tout le débit ressort en liquide **saturé** (200,9
  contre 173,7 kJ/kg en entrée) : **−13,6 kW** de bilan, sans exception.
- **Nature** : `x = max(0, min(1, x))` remplace un état monophasique par un état
  saturé (énergie créée ou détruite), contraire à l'invariant n° 2 que
  `rachford_rice.SinglePhaseError` applique déjà au flash multi-constituants.
- **Traitement dans le guide** : variante exécutée qui chiffre l'écart ; conseil
  de vérifier `0 < sep.x < 1`.
- **Corrigé le 28/09/2026** : titre hors [0, 1] (tolérance 1e-9) → `SinglePhaseInletError` chiffrant l'écart de bilan (+13,6 kW sur le cas du guide). Verrouillé par `test/ThermodynamicCycles/test_separateur_et_ejecteur.py`.

### `Ejector.Nozzle` — `TypeError` brut de CoolProp quand `Outlet.P` manque

- **Page concernée** : `docs/source/002-thermodynamic_cycles/ejecteur_tour_refroidissement.rst`.
- **Reproduction** (2026-09-28) : `Nozzle()` avec `Inlet` renseigné (R134a,
  10 bar, liquide saturé) sans `Outlet.P` → `TypeError: PropsSI(): incompatible
  function arguments` (`ThermoPropsSI('H','P',P_b,'S',S_a,…)`).
- **Nature** : entrée obligatoire absente non nommée (invariant n° 2).
- **Traitement dans le guide** : piège écrit ; l'exemple fixe `tuyere.Outlet.P`.
- **Corrigé le 28/09/2026** : entrées obligatoires nommées (`ValueError`), `P_b >= P_a` refusé. Verrouillé par `test_separateur_et_ejecteur.py`.

### `Ejector.Diffuser` — repli silencieux sur une formule incompressible

- **Page concernée** : `docs/source/002-thermodynamic_cycles/ejecteur_tour_refroidissement.rst`.
- **Constat** (lecture du code) : la recherche de `P_out` par `brentq` est
  entourée d'un `except Exception:` qui bascule sur `P_out = P_a + rho·0,5·v_3²·epsilon_d`
  sans avertissement ni drapeau.
- **Nature** : toute erreur produit une pression d'allure plausible.
- **Traitement dans le guide** : piège écrit.
- **Corrigé le 28/09/2026** : repli supprimé : un échec de `brentq` lève `RuntimeError` avec la cause. Verrouillé par `test_separateur_et_ejecteur.py`.

### `Ejector.Mixing_Chamber` / `Diffuser` — vitesses par défaut utilisées en silence, `T` des sorties jamais calculée

- **Page concernée** : `docs/source/002-thermodynamic_cycles/ejecteur_tour_refroidissement.rst`.
- **Constat** : pris seuls, `Mixing_Chamber.v_1` et `Diffuser.v_3` valent
  100 m/s par défaut ; un chaînage manuel qui oublie de les recopier calcule sans
  rien signaler. Sur les trois étages `Outlet.T` reste `None` (pas de
  `calculate_properties`).
- **Traitement dans le guide** : pièges ; l'exemple recopie `v_1` et `v_3`.
- **Corrigé le 28/09/2026** : `v_1` / `v_3` sans défaut (absents → `ValueError`) ; `Outlet.calculate_properties()` sur Nozzle, Mixing_Chamber, Diffuser et Ejector. Verrouillé par `test_separateur_et_ejecteur.py`.

### `Frost.Air` — `HR_in` n'est pas lu ; `T_out` retranche la chaleur latente

- **Page concernée** : `docs/source/002-thermodynamic_cycles/givrage.rst`.
- **Reproduction** (2026-09-28) : `a = Air.Object(); a.calculate()` → `Q_lat =
  0.43271` ; avec `a.HR_in = 0.9` puis `calculate()`, même `Q_lat`, `w_in =
  0.0039` : seul `w_in` (en dur, comme dans le Modelica) est utilisé ; 3,9 g/kg à
  13 °C font ~42 % d'HR, pas les 50 % affichés. Par ailleurs `T_out = T_in −
  (Q_sens + Q_lat)/(m_a·Cp_a)` compte le latent dans la chute de température sèche.
- **Nature** : entrée décorative ; bilan en température au lieu d'enthalpie, sans exception.
- **Traitement dans le guide** : l'exemple règle `w_in` ; pièges.
- **Corrigé le 28/09/2026** : `HR_in` et `w_in` valent `None` par défaut (0,0039 si ni l'un ni l'autre n'est posé) ; `HR_in` est lu s'il est posé ; les deux posés et incohérents → `ValueError` ; valeurs employées publiées dans `w_in_used` / `HR_in_used` ; `T_out = T_in − Q_sens/(m_a·Cp_a)`. Changement de défaut signalé (calcul par défaut inchangé). Verrouillé par `test_Frost_defauts_corriges.py` ; `test_CroissanceDuGivre.py` ne pose plus HR_in=0,50 avec w_in=0,0039.

### `Frost.CroissanceDuGivre` — non-convergence de `fsolve` acceptée en silence ; unité de `Frost`

- **Page concernée** : `docs/source/002-thermodynamic_cycles/givrage.rst`.
- **Constat** (2026-09-28) : `if ier != 1: pass  # Convergence imparfaite : on
  accepte la meilleure estimation` — un profil non convergé entre dans l'état
  persistant (delta_f, rho_f) sans alerte (invariant n° 2). Le commentaire de
  `self.Frost` annonce des kg/m², le calcul et la colonne `Frost_kg` sont en kg.
- **Traitement dans le guide** : pièges, avec le conseil de surveiller `Ts`.
- **Corrigé le 28/09/2026** : `ier != 1` → `RuntimeError` avant toute mise à jour de l'état (delta_f, rho_f, Frost) ; `converged` / `residual` mesurés à chaque pas ; commentaire de `Frost` corrigé en kg. Verrouillé par `test_Frost_defauts_corriges.py` (`fsolve` en échec simulé par monkeypatch).

### `Frost.Fin` / `Frost.TubeFinGeometry` — surface calculée non utilisée, passage bouché sans alerte

- **Page concernée** : `docs/source/002-thermodynamic_cycles/givrage.rst`.
- **Constat** (2026-09-28) : `Fin.calculate()` calcule `A_fin` mais transmet
  `A_T = 0.506 * 0.304` en dur (sauf `A_T_override`). `TubeFinGeometry` : avec
  `delta_f = 1.2e-3`, `s` est ramené silencieusement à 1e-6 m (passage fermé dès
  1,12 mm/face), `S_min` a un plancher à 1e-6, `A_T` n'évolue pas avec le givre,
  `N_T` n'est pas utilisé.
- **Nature** : planchers de sécurité au lieu d'une exception nommée ; calcul mort.
- **Traitement dans le guide** : l'exemple montre la fermeture du passage ; pièges.
- **Corrigé le 28/09/2026** : `Fin.surface` vaut `'plaque_modelica'` par défaut (inchangé) ou `'ailette'` (A_fin) ; `A_T_source` est publié. `TubeFinGeometry` lève `PassageObstrueError` (sous-classe de `ValueError`) si `s <= 0` ou `S_min <= 0`, au lieu des planchers à 1e-6. `N_T` sert à `FrostedFinnedTubeHEX`, pas à la géométrie seule (dit dans la docstring). Verrouillé par `test_Frost_defauts_corriges.py`. **Reste ouvert** : `A_T` n'évolue pas avec le givre (entrée dédiée plus haut).

### `Aeraulic.FanSystemEffect` — `SR7-17` et `ER7-1` proposés mais non calculables ; docstring du nœud IHM inversée

- **Page concernée** : `docs/source/005-aeraulic/effet_systeme.rst`.
- **Reproduction** (2026-09-28) : `ashrae_code = 'SR7-17'`, `theta_deg = 20`,
  `area_ratio = 2.0` → `ValueError: l'axe 'Ao_over_A1' du fitting 'SR7-17' n'a
  pas d'attribut correspondant.` (axe absent de `_AXE_VERS_ATTRIBUT`) ; `ER7-1` →
  `ValueError: ce fitting publie 2 grandeurs ([None, 'Co'])…` (table non
  extraite). Les deux codes figurent pourtant dans la liste du nœud
  (`system_effect_codes()` de `PyqtSimulator/nodes/fan_system_effect.py`), dont
  la docstring dit « `ED7-*` au refoulement, `SR7-*` à l'aspiration » alors que
  le catalogue dit l'inverse (ED7-2 « Fan Inlet », SR7-5 à 12 « Fan Outlet »).
- **Nature** : refus propres, mais catalogue IHM proposant deux codes inutilisables.
- **Traitement dans le guide** : refus de SR7-17 exécuté ; ER7-1 et l'inversion en pièges.
- **Corrigé le 28/09/2026** : axe `Ao_over_A1` → attribut distinct `ao_over_A1` (SR7-17 : Co = 0,43 à 20°, Ao/A1 = 2, table p. 34.68) ; `ER7-1` refusé par `UnreliableFittingError` ; `calculable_codes()` / `refused_codes()` ; le nœud ne propose que les codes calculables, a un champ « Ao/A1 », docstring corrigée. Verrouillé par `test_dampers_and_system_effect.py` (+4) et `test_deployed_singularity_nodes.py` (+2).

### `Tank.StratifiedStorageTank` — `N = 3` accepté avec une couche de volume négatif, `N = 4` lève `ZeroDivisionError`

- **Pages concernées** : `docs/source/013-simulation-temporelle/ballon_stratifie_temps.rst`,
  `docs/source/002-thermodynamic_cycles/ballon_stratifie.rst`.
- **Reproduction** (mesurée le 2026-09-28) : `Object()` par défaut, `N = 3` →
  `Vstr = -1.667 m³`, `Hstr = -0.667 m`, températures rendues sans message ;
  `N = 4` → `ZeroDivisionError: float division by zero`. Dans un cycle de
  charge/puisage, `N = 3` finit sur une température de couche sous 0 °C
  (`ValueError` CoolProp « T below Tmelt »).
- **Trace** : `src/ThermodynamicCycles/Tank/StratifiedStorageTank.py`,
  `_init_geometry` : couches d'extrémité `2·Hball/N` chacune, donc
  `4·Hball/N ≥ Hball` dès que `N ≤ 4` ; la garde n'exige que `N >= 3`. Le nœud
  IHM (`nodes/stratified_storage.py`) borne à `max(3, …)`.
- **Traitement dans le guide** : plage « 5 couches minimum » et avertissement.
- **Corrigé le 28/09/2026** : `Hstr_1 + Hstr_N >= Hball` → `ValueError` (« N >= 5 » avec les défauts) ; 3-4 couches restent possibles avec des extrémités minces. Le nœud IHM borne encore à `max(3, …)` mais affiche désormais le refus. Verrouillé par `test_StratifiedStorageTank.py` (+4).

### Nœuds « Add » / « Multiply » (`nodes/operations.py`) — sur un courant de fluide, pression et enthalpie sont aussi additionnées ou multipliées

- **Page concernée** : `docs/source/013-simulation-temporelle/signaux_operations.rst`.
- **Reproduction** (mesurée le 2026-09-28) :
  `CalcNode_Mul.evalOperation(n, ["water", 2.0, 3e5, 293000.0], 2.0)` →
  `['water', 4.0, 600000.0, 586000.0]` ; `Add` de deux courants somme de même
  leurs pressions et leurs enthalpies (`_elementwise`).
- **Nature** : « comportement historique préservé » selon la docstring, mais sans
  sens physique : doubler un débit ne double ni la pression ni l'enthalpie
  massique. `Substract`, lui, rend une pression moyenne.
- **Traitement dans le guide** : avertissement ; renvoi vers le Mélangeur pour
  réunir deux courants.
- **Corrigé le 28/09/2026** : Multiply/Divide d'un courant par un nombre : débit seul ; Add de deux courants du même fluide : bilan du Mélangeur ; autres combinaisons courant/nombre ou courant/courant : `ValueError` (le nœud passe en erreur) ; Substract inchangé. Verrouillé par `test/PyqtSimulator/test_signal_generators.py` (9 tests ajoutés, `test_add_elementwise_array` converti).

### `IPMVP/IPMVP_input.xlsx` — classeur d'exemple présent dans `src/`, absent du paquet PyPI

- **Page concernée** : `docs/source/007-ipmvp/exemples.rst` (l'ancien exemple lisait
  `src/IPMVP/IPMVP_input.xlsx` et plantait sur `FileNotFoundError`).
- **Constat** (2026-09-28) : `setup.py` ne déclare en `package_data` que `*.ini` et
  `*.json` ; la roue ne contient que `IPMVP/IPMVP.py` et `IPMVP/__init__.py`. Un
  lecteur installé par `pip` n'a donc jamais ce classeur, et le chemin relatif
  `src/...` ne vaut que dans le dépôt privé.
- **Traitement dans le guide** : exemple rendu autonome (données mensuelles
  construites dans le code, dites comme telles).
- **Corrigé le 28/09/2026** : `setup.py` déclare `"IPMVP": ["IPMVP_input.xlsx"]` dans `package_data`. Le test cliquet `test_le_classeur_d_exemple_est_declare_dans_package_data` (xfail strict) n'est plus en xfail : son marqueur a été retiré le même jour, il verrouille désormais la correction.

### `IPMVP.regression_model` — `stat_t_*` incohérents quand `imposed_intercept` est fourni

- **Page concernée** : `docs/source/007-ipmvp/exemples.rst` (variante).
- **Constat** (2026-09-28) : `src/IPMVP/IPMVP.py`, `regression_model` : les
  coefficients viennent d'une régression **sans constante** sur `y - b0`, mais les
  erreurs-types viennent de `sm.OLS(y - b0, sm.add_constant(X_bl))`, c'est-à-dire
  d'un modèle **à constante libre**. Mesuré avec `imposed_intercept=0` : pente
  77,18 kWh/DJU divisée par l'erreur-type 0,7707 du modèle libre (dont la pente vaut
  53,36) → `stat_t_DJU = 100,1`, statistique sans signification. `stat_t_const`
  vaut 0 et est déclaré non conforme.
- **Nature** : le commentaire du code annonce des « erreurs-types cohérentes avec le
  modèle à ordonnée fixée » ; l'ajout de la constante le contredit.
- **Traitement dans le guide** : avertissement sous la variante.
- **Corrigé le 28/09/2026** : avec constante imposée, erreurs-types de `sm.OLS(y − b0, X)` (le modèle réellement ajusté) ; la constante n'a plus ni `serr_const` ni `stat_t_const`. Exemple du guide : `stat_t_DJU` 100,1 → 25,9. Écart restant documenté dans le code : `ddof` compte encore n − p − 1. Verrouillé par 3 tests (dont un recalcul indépendant de l'erreur-type par l'origine).

### `IPMVP.drop_outliers` — exclusion unilatérale des relevés aberrants

- **Pages concernées** : `docs/source/007-ipmvp/modeles_mathematiques.rst`,
  `exemples.rst`.
- **Reproduction** :
  ```python
  import numpy as np, pandas as pd
  from IPMVP.IPMVP import drop_outliers
  v = np.r_[100 + np.arange(40) % 5, 0.0, 200.0]   # z(0) = -4,6 ; z(200) = +4,4
  d, o = drop_outliers(pd.DataFrame({"c": v}), 3)
  print(len(v), len(d), o.values.ravel())          # 42 41 [200.]
  ```
- **Constat** : `df[(z_scores < seuil_z_scores).all(axis=1)]` compare le z-score
  **signé** : un relevé anormalement bas (compteur bloqué, mois non relevé) n'est
  jamais exclu.
- **Traitement dans le guide** : l'ancienne formule `|z| > seuil` de la page est
  corrigée ; avertissement « retirez les relevés nuls à la main ».
- **Corrigé le 28/09/2026** : test sur |z| : le relevé à 0 (z = −4,6) est exclu avec celui à 200 ; changement de comportement signalé dans la docstring (défaut 8 inchangé). Verrouillé par 2 tests ; guide `modeles_mathematiques.rst`, `exemples.rst`.

### `Electrical.TransformerEnergyBalance` — surcharge acceptée sans avertissement

- **Page concernée** : `docs/source/012-electrical/index.rst`.
- **Constat** (2026-09-28) : `S_ch = 1300` kVA sur `S_n = 1000` kVA, `n = 1` est
  calculé à `taux_charge_% = 130` sans exception ni avertissement ; les pertes
  cuivre sont extrapolées au carré hors du domaine de fonctionnement. De même,
  `average_energy_cost` ne vérifie pas que la somme des durées des postes vaut
  `period_hours` : une grille incomplète donne une moyenne fausse sans message.
- **Nature** : invariant n° 2 (domaine de validité nommé).
- **Traitement dans le guide** : pièges nommés dans la page.
- **Corrigé le 28/09/2026** : taux de charge > 100 % : `TransformerOverloadWarning` + colonne `surcharge` ; `on_overload="raise"` lève `ValueError` ; `average_energy_cost` lève `ValueError` si la somme des durées ≠ `period_hours`. Verrouillé par `test/Electrical/test_transformer_surcharge.py` (10 tests).

### `MeteoCiel_dayScraping` — `UnboundLocalError` quand la page n'a pas de tableau ; un jour manquant arrête tout l'historique

- **Page concernée** : `docs/source/008-meteo/meteociel.rst`.
- **Reproduction** : `requests.get` remplacé par une réponse `b'<html></html>'`, puis
  `MeteoCiel_dayScraping(7480, 2023, 1, 1)` → `UnboundLocalError: cannot access local
  variable 'df'`.
- **Constat** : `src/MeteoCiel/MeteoCiel_dayScraping.py:17-19` fait `return df` avant toute
  définition. `MeteoCiel_histoScraping` (`MeteoCiel_Scraping.py:27-33`) réessaie une fois
  sous un `except:` nu puis laisse remonter : les jours déjà téléchargés sont perdus.
- **Nature** : invariant n° 2 (erreur non nommée) ; robustesse d'un scraping à une requête
  par jour.
- **Traitement dans le guide** : piège signalé, conseil de découper la période.
- **Corrigé le 28/09/2026** : `MeteoCielAucuneDonnee` (nommée) au lieu d'`UnboundLocalError` ; l'historique réessaie une fois, saute le jour, le consigne dans `df_histo.attrs['jours_manquants']` et émet `MeteoCielJoursManquantsWarning` ; aucune journée → `MeteoCielAucuneDonnee`. Verrouillé par `test/MeteoCiel/test_MeteoCiel_scraping_hors_ligne.py` (requests simulé, 5 tests).

### `MeteoCiel_histoScraping` — `df_year` garde des colonnes `MultiIndex`, contrairement à `df_month`

- **Page concernée** : `docs/source/008-meteo/meteociel.rst`.
- **Constat** : `MeteoCiel_Scraping.py:112-116` renomme les colonnes de `df_day` et
  `df_month`, pas celles de `df_year` (`('DJU_Chauffage', '', 'sum')`…).
- **Traitement dans le guide** : piège signalé, contournement donné.
- **Corrigé le 28/09/2026** : colonnes simples `DJU_Chauffage`, `DJU_Rafraichissement`, `Température`. Verrouillé par un test hors ligne ; guide `meteociel.rst`.

### `OpenWeatherMap.SQlite_OpenWeatherMap` — marqueurs de conflit Git : `SyntaxError` à l'import

- **Page concernée** : `docs/source/008-meteo/openweathermap.rst`.
- **Reproduction** : `import OpenWeatherMap.SQlite_OpenWeatherMap` → `SyntaxError` sur
  `<<<<<<< HEAD` (fin du fichier). Le module appelle en outre `OpenWeatherMap()` (boucle
  `while True`) à l'import et fait `from get_weather import *` (import non qualifié).
- **Traitement dans le guide** : module déclaré inutilisable.
- **Corrigé le 28/09/2026** : marqueurs retirés, boucle lancée seulement sous `if __name__ == "__main__"`, import qualifié (`from OpenWeatherMap.get_weather import ...`), `matplotlib.pyplot` inutilisé retiré. Verrouillé par un test d'import (AST) ; guide `openweathermap.rst`.

### `Facture.TURPE` — période sans grille : `AttributeError` brut

- **Pages concernées** : `010-achat-energie/contrat_electricite.rst`, exemples TURPE.
- **Reproduction** : BT < 36 kVA CU4, facture du 2026-02-01 au 2026-02-28 (ou du
  2025-01-15 au 2025-02-14, à cheval sur deux grilles) → `calculate_turpe()`.
- **Trace** : `AttributeError: 'NoneType' object has no attribute 'get'`
  (`TURPE.py:666`, `coeff.get("b")`) : `get_TURPE_coef` renvoie `None`, non testé.
- **Nature** : invariant n° 2 — exception nommée attendue (période, grilles
  disponibles). Une facture à cheval sur deux grilles n'est pas proratisée.
- **Traitement dans le guide** : piège nommé, liste des grilles publiée par un bloc exécuté.
- **Corrigé le 28/09/2026** : `calculate_turpe` lève `GrilleTURPEIntrouvableError` (sous-classe de `LookupError`) avec la liste des grilles de la combinaison et, pour une facture à cheval, la date de coupure ; `get_TURPE_coef` garde son contrat (renvoie `None`). La proratisation entre deux grilles n'est pas implémentée (limite annoncée par le message). Verrouillé par `test/Facture/test_turpe_grilles_accise.py` (3 tests).

### `Facture.TURPE` — grilles qui se chevauchent : la première du fichier l'emporte

- **Constat** (2026-09-28) : HTA LU_pf « contrat unique » a deux grilles sur
  août-décembre 2025 (2025-02-01→2025-12-31 et 2025-08-01→2029-07-31) ;
  `get_TURPE_coef` renvoie la première trouvée (l'ancienne). Pour CU_pf, l'ordre du
  fichier donne au contraire la TURPE 7.
- **Traitement dans le guide** : piège « contrôlez la ligne Grille tarifaire de df_contrat ».
- **Corrigé le 28/09/2026** : la grille la plus récente (`start_date` la plus tardive) l'emporte ; les écartées vont dans `calc.grilles_ecartees` ; deux grilles de même date d'effet lèvent `GrilleTURPEAmbigueError`. Les 8 grilles TURPE 6 qui couraient jusqu'au 2025-12-31 s'arrêtent au 2025-07-31 (CRE, délibération n° 2025-78 du 13/03/2025 : TURPE 7 HTA-BT au 1er août 2025) — conséquence restée ouverte, entrée dédiée plus haut. Verrouillé par `test_turpe_grilles_accise.py` (ordre du fichier indifférent, ambiguïté, aucune TURPE 6 au-delà du 2025-07-31, HTA LU_pf sept. 2025 → TURPE 7).

### `coefficients_elec.json` — grille HTA CU_pf « TURPE 5 » 2021-08→2025-01 qui masque la TURPE 6

- **Constat** : l'entrée d'index 20 (TURPE 5, 2021-08-01→2025-01-31, b = 6,44
  uniforme, c = 0,0369 uniforme) précède l'entrée TURPE 6 de même période
  (b = 7,25…6,37, c = 0,0442…0,0084) : toute facture HTA CU_pf de cette période est
  calculée avec des coefficients plats.
- **Traitement dans le guide** : exemple d'audit déplacé en mars 2025, piège n° 1 du
  guide d'audit.
- **Corrigé le 28/09/2026** : l'entrée est retirée de `coefficients` et conservée sous `grilles_retirees` avec `motif_retrait` ; aucun coefficient modifié (les valeurs TURPE 6 CU_pf ne sont pas vérifiées sur la grille CRE, comme le reste du fichier). Verrouillé par un test : HTA CU_pf mars 2024 → TURPE 6, b0 = 7,25.

### `Facture.TURPE` — accise saisie absente du total des taxes

- **Reproduction** : `exemples/exemple_hta_lu_pf.rst` (`c_euro_kwh_CSPE_TICFE=0.0225`) →
  Fourniture 6,32 + TURPE 1 388,23 + Taxes 305,12 = 1 699,67, mais `Total HTVA` =
  1 700,55.
- **Cause** : `calculate_taxes_contrib` calcule `euro_taxes_contrib` au taux de la
  grille, avant que `calculate_montant` n'applique le taux saisi à `euro_CSPE_TICFE`
  et `euro_total`. `df_taxes` affiche le montant au taux saisi mais le coefficient et
  le « TOTAL TAXES » de la grille ; `plot()` utilise aussi le taux de la grille.
- **Traitement dans le guide** : piège nommé dans chaque page TURPE.
- **Corrigé le 28/09/2026** : l'accise est calculée une seule fois (`calculate_euro_CSPE_TICFE`) au taux saisi, sinon au taux de grille ; `euro_taxes_contrib`, `df_taxes`, `df_totaux`, `plot()` et `euro_total` sont cohérents ; `self.tarif` n'est plus réécrit. `exemple_hta_lu_pf` : fourniture + TURPE + taxes = total HTVA au centime. Verrouillé par `test_turpe_grilles_accise.py` et `France/test_TURPE.py` converti.

### `Facture.TURPE` — grilles à 4 postes : `kWh_pointe` ignoré par le TURPE, libellés décalés

- **Reproduction** : BT < 36 kVA CU4 avec `kWh_pointe=120` : la pointe est facturée
  en fourniture mais absente du CS variable ; dans `df_acheminement`, « CS Variable
  Pointe » porte le coefficient HPH et un montant nul, « CS Variable HPH » celui de
  HCH, etc.
- **Nature** : aucune alerte sur un poste inexistant ; libellés faux dans un tableau
  présenté comme auditable.
- **Corrigé le 28/09/2026** : `kWh_pointe` > 0 sur une grille à 4 classes lève `ValueError` (« reportez-les en HPH ») ; les lignes « CS Variable » sont HPH, HCH, HPB, HCB ; les tranches « CS Fixe … » publient leur montant annuel dans la colonne « Annuel ». Verrouillé par `France/test_TURPE-BTsup36.py` et `test_TURPE-BTinf36.py` convertis.

### `Facture.TURPE` — CG/CC : lignes au douzième, total proratisé au jour

- **Constat** : pour 28 à 31 jours, `euro_CG`/`euro_CC` (lignes de
  `df_acheminement`) = annuel/12, mais `euro_TURPE` utilise annuel × nb_jour/365 : la
  somme des lignes diffère du total (−0,26 EUR sur l'exemple BT CU4).
- **Corrigé le 28/09/2026** : `euro_TURPE` = somme des lignes de `df_acheminement` (CG, CC au douzième pour 28-31 jours) ; changement signalé (BT CU4 février +0,26 EUR, BT>36 février +3,37, HTA CU_pf déc. 2018 −1,42…). La convention (douzième vs prorata) n'est pas tranchée par une source : la bibliothèque garde celle déjà affichée. Verrouillé par 5 fichiers `France/test_TURPE*.py` convertis et `test_le_total_turpe_est_la_somme_des_lignes_du_tableau`.

### `Facture.TURPE` — `pourcentage_ENR` sans effet

- **Constat** : `kWh_ENR` est calculé mais `euro_ENR = kWh_Total × c_euro_kWh_ENR`,
  quel que soit le pourcentage.
- **Corrigé le 28/09/2026** : `euro_ENR = kWh_ENR × c_ENR` ; défaut de `pourcentage_ENR` passé à `None` (= 100 %, l'ancien comportement effectif) ; hors [0, 100] → `ValueError`. Changement : `pourcentage_ENR=0` explicite ne facture plus d'ENR (exemples HTA LU_pf du guide : fourniture 6,32 → 5,92). Verrouillé par des tests paramétrés None/100/40/0 + borne.

### `Facture.ATR_Transport_Distribution` — option TP inutilisable

- **Reproduction** : `input_Contrat(type_tarif_acheminement="TP", …)` →
  `KeyError: 'prix_proportionnel_euro_kWh'` (`ATR_Transport_Distribution.py:289`).
- **Cause** : la grille TP porte `souscription_annuelle_capacite_euro_kWh_j` et
  `terme_annuel_distance_euro_m`, le code lit `tarif_capacite`, `tarif_distance` et
  `prix_proportionnel_euro_kWh`. La branche TP additionne en outre
  `euro_an_ATRD_fixe_total` à lui-même (0) au lieu de l'abonnement fixe.
- **Corrigé le 28/09/2026** : la branche TP lit les clés de la grille, traite ces termes comme annuels, additionne l'abonnement ATRD, prend la CJN calculée en amont, n'a pas de terme proportionnel, exige `distance` (km → m, `ValueError` sinon) ; le terme distance entre dans l'acheminement, la CTA et l'assiette TVA abonnement. Verrouillé par `test_atr_df_sections.py::TestOptionTP`.

### `Facture.ATR_Transport_Distribution` — libellés et entrées ignorées

- **Constat** : `df_totaux` affiche « TVA 5,5% (fixe + CTA) » alors que le taux
  appliqué depuis le 2025-08-01 est 20 %. Seuils de proratisation différents
  (ATRD/ATRT au-delà de 35 jours, CTA au-delà de 31). `input_Tarif.
  abonnement_annuel_fournisseur`, `distribution_cta_rate` et `ticgn_rate` sont
  acceptés mais jamais lus.
- **Corrigé le 28/09/2026** : libellés TVA tirés du taux appliqué ; une seule règle de proratisation (`_prorata` : 28-35 jours → douzième, sinon prorata au jour) pour ATRD, ATRT, stockage, CTA et abonnement fournisseur (changement pour les factures < 28 j et 32-35 j) ; `abonnement_annuel_fournisseur` facturé ; `distribution_cta_rate` et `ticgn_rate` remplacent les grilles s'ils sont saisis. Verrouillé par `TestLibellesEtEntrees` (4 tests).

### `Facture.SONALGAZ_Elec` — codes BT 54M/54NM : `AttributeError`

- **Reproduction** : `Sonalgaz_Elec(input_Contrat("54M", PMD_kW=6),
  input_Facture("2025-01-01","2025-03-31", kWh_poste_unique=900)).calculate()`.
- **Trace** : `AttributeError: 'Sonalgaz_Elec' object has no attribute
  '_calculate_tranches'` (`SONALGAZ_Elec.py:148`).
- **Corrigé le 28/09/2026** : `_calculate_tranches` implémentée (tranches bornées, dernière ouverte), détail dans `df_fourniture_detail` ; au passage, le résumé HTB 31 (`KeyError 'pleine_cDA_kWh'`, masqué par un `try/except → skip`) est corrigé. Verrouillé par `test_sonalgaz_df_sections.py::TestSonalgazElecTranches54` et les codes 54M/54NM ajoutés aux 4 fichiers `Algerie/Electricite/test_sonalgaz_elec_2025_*.py`.

### `Facture.SONALGAZ_gaz` — tranche 4 facturée 100 fois trop cher

- **Reproduction** : code 23M, trimestre, 7 500 puis 7 503 thermies :
  `montant_energie` passe de 2 647,91 à 2 785,88 DA (+137,97 DA pour 3 thermies).
- **Cause** : `SONALGAZ_gaz.py`, tranche 4 : `energie_restante *
  coef["Tranche_4_cDA_thermie"]` sans `/100` (tranches 1 à 3 divisées).
- **Corrigé le 28/09/2026** : `_calculate_tranches` générique (÷100 pour toutes les tranches) ; défaut voisin corrigé : en 23NM la 3e tranche (au-delà de 2 500 thermies/mois) n'était pas facturée. Verrouillé par `TestSonalgazGazTranche4`.

### `AHU.Coil.CoolingCoil_Expert` — la déshumidification ne converge jamais

- **Page concernée** : `docs/source/003-ahu_modules/batteries.rst` (section
  « Batterie froide Expert »), nœud IHM « Cooling Coil Expert ».
- **Reproduction** (mesurée le 2026-09-28) :
  ```python
  from AHU.FreshAir import FreshAir
  from AHU.Coil import CoolingCoil_Expert
  from AHU.Connect import Air_connect
  AN = FreshAir.Object(); AN.T = 30; AN.RH = 60; AN.F_m3h = 5000; AN.calculate()
  CCE = CoolingCoil_Expert.Object(); CCE.w_target = 8; CCE.T_sat = 7
  Air_connect(CCE.Inlet, AN.Outlet); CCE.calculate()
  ```
- **Trace** : `ValueError: math domain error` dans `air_humide.Air_Pv_sat`, appelée
  par `fsolve` à T = −1319 °C. Même échec à 35 °C / 40 %, 25 °C / 95 %, et avec
  `Outlet_RH = 95`.
- **Cause mesurée** : `air_humide.Air_RH` rend `round(RH, 2)` ; le système résolu
  devient une fonction en escalier et `fsolve` diverge. En remplaçant, dans un
  essai hors dépôt, `Air_RH` par la même formule **sans arrondi**, le cas converge
  (12,3 °C, 90 %, Q_th = −60,8 kW).
- **Défauts associés** : (1) branche sensible : `Eff = (T_sat − T_target)/(T_in −
  T_sat)` sort **négative** (−0,478 pour 30 °C → 18 °C, T_sat 7 °C) et `FB` > 1 ;
  (2) branche de déshumidification : `Eff`/`FB` ne sont jamais recalculées (0,8 /
  0,2 de `__init__`) ; (3) `w_target < w_sat(T_sat)` : aucune action, sans
  avertissement (même comportement silencieux dans `CoolingCoil` à T_sat = 11 °C,
  mesuré dans la variante de la page).
- **Traitement dans le guide** : page documentée telle quelle, cas nominal publié
  avec son exception, recommandation d'employer `CoolingCoil`.
- **Corrigé le 28/09/2026** : le `fsolve` sur `Air_RH` arrondi est remplacé par une inversion directe de Pv_sat(T) (`brentq`, sans arrondi) : 12,29 °C, 90 %, −60,8 kW sur le cas du guide. Défauts associés corrigés : `Eff` sensible (0,522 au lieu de −0,478), `Eff` de déshumidification recalculée, `w_target < w_sat(T_sat)` → `ValueError`. `test_GenericAHU_recycling.py` remesuré (363,72 → 363,84 kWh). Verrouillé par `test/AHU/test_CoolingCoil_Expert.py`. **Reste ouvert** : le même silence dans `CoolingCoil` (entrée dédiée plus haut).

### `AHU.FreshAir.Old.AirMix` — débit d'air sec calculé avec `w` en g/kg

- **Page concernée** : `docs/source/003-ahu_modules/composants_cta.rst` (section
  « Anciennes versions — dossiers Old »).
- **Code** : `self.F_dry1 = self.Inlet1.F/(1+self.Inlet1.w)` (et `F_dry2`) — `w` est
  en g/kg ; le module courant `AHU.FreshAir.AirMix` divise bien par 1000.
- **Mesure** (depuis les sources, 2026-09-28) : air neuf −5 °C / 80 % 3000 m³/h +
  air repris 20 °C / 45 % 7000 m³/h → 6,48 °C avec l'ancien module, 12,03 °C avec
  le module courant.
- **Nature** : module hérité ; les dossiers `AHU/FreshAir/Old`,
  `AHU/Humidification/Old` et `AHU/Coil/old` n'ont pas d'`__init__.py` et **ne
  sont pas dans la roue PyPI** (vérifié sur `energysystemmodels-20260924003`,
  `find_packages(where="src")`). Aucun nœud ne les emploie. À supprimer ou à
  marquer comme tel dans le dépôt source ; rien à corriger côté utilisateur.
- **Corrigé le 28/09/2026** : division par 1000 rétablie ; les deux mélangeurs rendent 12,03 °C ; module marqué « ancien » dans sa docstring (toujours hors roue PyPI). Verrouillé par `test/AHU/test_AirMix_old.py` (charge le module par son chemin).

### Scènes d'exemple `PyqtSimulator/json` — sept scènes ne calculent pas ce qu'elles annoncent

- **Page concernée** : `docs/source/interface/scenes.rst` (générée par
  `tools/scenes_exemple.py`, qui ouvre chaque scène par
  `CalculatorSubWindow.fileLoad`, comme l'IHM). Relevé le 2026-09-28.
- **Ancien format non relu** — `1 - Cycles thermodynamiques/Rankine - centrale a
  vapeur.json`, `Turbine a gaz - modele detaille.json` : le `content` des nœuds est
  une **liste** (`[{'T': '27'}, {'P': '0.0356'}, {'fluid': 'water'}, …]`) que les
  nœuds actuels ignorent ; la source repart sur ses défauts (ammonia, 15 °C,
  1,01325 bar, 0,2778 kg/s), le compresseur sur 15 bar au lieu de 128, le
  réchauffeur sur 20 °C au lieu de 1065 °C. Aucun avertissement.
- **Boucles fermées sans nœud terminal** — `2 - Froid et cryogenie/Absorption a
  simple effet.json`, `Machine frigorifique bi-etagee.json` : `doEvalOutputs`
  n'évalue qu'à partir des nœuds `CalcNode_Output` / `Sensor` ; ces scènes n'en ont
  pas, rien n'est calculé à l'ouverture ni par « Simuler » (8 nœuds sur 8, 8 sur 9
  restent vides). Une évaluation topologique forcée ne termine pas (boucle).
- **Source au-dessus de la saturation** — `Rankine - cycle vapeur.json` (33 °C
  sous 0,05 bar, T_sat = 32,87 °C) et `Solaire a concentration (SEGS).json` (42 °C
  sous 0,082 bar, T_sat = 41,98 °C) : la source délivre de la vapeur ; la pompe
  impose le débit volumique de sa courbe (43,5 m³/h) et affiche −517 kW / −646 kW,
  un rendement de −0,187 et une HMT de 2,3·10⁷ m.
- **Turboréacteur** — `Turboreacteur.json` : tuyère réglée à `pout = 3.0` bar en
  aval d'une turbine qui sort à 2,4 bar → débit 0 kg/s, vitesse 0 m/s ; la turbine
  (14,69 MW) ne couvre pas le compresseur (16,27 MW).
- **Chaudière alimentée en ammoniac** — `4 - Composants et utilites/Chaudiere.json` :
  `choice_fluid = 'ammonia'` sur la source d'eau de chaudière.
- **Unité de débit avec exposant ignorée** — nœud `input.py` :
  `FLOW_UNIT_ATTR.get(s_unit, "F")` ; les scènes `Ballon stratifie.json`
  (`'m³/h'`) et `Compresseur.json` (`'Nm³/h'`) écrivent l'unité avec « ³ », absente
  de `FLOW_UNIT_ATTR` (`'m3/h'`, `'Nm3/h'`) : la valeur est prise en **kg/s** sans le
  dire (10 « m³/h » → 10 kg/s = 36,8 m³/h ; 4 « Nm³/h » d'eau → 4 kg/s).
- **Affichage de la source non rafraîchi par le solveur nodal** — sur les scènes
  hydrauliques résolues par le solveur nodal, le nœud Source affiche « Temp. effective
  15 °C / Pression effective 1,013 bar » (valeurs de construction) quelle que soit
  sa saisie — par exemple alors que la scène règle 70 °C / 3 bar
  (« Montage en melange ») ou 7 °C / 2,5 bar (« Eau glacee glycolee MEG 30 ») ; les
  capteurs aval lisent bien 70 °C et 7 °C.
- **Libellés** : le nœud Sortie affiche « Enthalpie (kJ/kg-K) » (c'est des kJ/kg) et
  colle titre et état (« Air vapeur2.07 ») ; le nœud Source_P_h a un réglage
  « enthalpie (kJ/kg-K) ».
- **Corrigé le 28/09/2026** : Rankine centrale et TG détaillée réécrites depuis l'ancien format ; Rankine vapeur (32 °C) et SEGS (41 °C) sous la saturation, pompe en « Débit imposé » 1 kg/s ; turboréacteur : turbine à 1,8 bar, tuyère à 0,265 bar ; chaudière alimentée en eau ; « m³/h » / « Nm³/h » → « m3/h » et le nœud Source (`nodes/input.py`) lit l'exposant et lève sur une unité inconnue ; bi-étagée ouverte par une source de coupure Source_P_h + nœud de contrôle. Verrouillé par `test/PyqtSimulator/test_scenes_exemple_corrigees.py` (13 tests, ouverture par `fileLoad`) ; `generate_gicquel_scenes.py` aligné ; `scenes.rst` régénéré. **Restent ouverts** (entrées dédiées plus haut) : la scène « Absorption a simple effet », et l'affichage de la source / les libellés, non traités par le lot.

### `openpyxl` et `requests` importés mais non déclarés dans `install_requires`

- **Pages concernées** : `009-pv-solaire/index.rst` (`to_excel`), `008-meteo/*`.
- **Constat** (2026-09-28) : `setup.py` ne déclare ni `openpyxl` (requis par
  `SolarSystem.to_excel`, qui lève désormais une `ImportError` explicite) ni
  `requests` (importé par `MeteoCiel` et `OpenWeatherMap`, tiré seulement
  indirectement).
- **Traitement dans le guide** : `pip install openpyxl` indiqué ; exemple protégé.
- **Corrigé le 28/09/2026** : `setup.py` déclare désormais `openpyxl` et `requests` dans `install_requires`.

## Relecture du 2026-12-10 : constats de novembre rejoués

Les entrées « relevé le 2026-11-22 » à « 2026-11-24 » ci-dessous ont été réexécutées. Sauf mention « corrigé », le défaut est **toujours là**. Non rejoués : `PlateHeatTransfer`, `Aeraulic`, `cavitation_state`, tracé de la chaudière fioul. Détendeur et compresseur corrigés par VB48 (lib `16ffdad0`) : pages `detente_distributeurs` et `chiller` mises à jour. Reste pour le Chiller : `evap_params` omis → `TypeError` de CoolProp. Reste pour le détendeur : titre de sortie non publié. Demande groupée : `EnergySystemModels/sprint/demande-loop-doc-fr-saisies-hors-domaine-2026-12-10.md`.

## AHU.FreshAir : `RH` > 100 % accepté sans erreur (relevé le 2026-11-22)
- `FreshAir.Object()` avec `RH = 120` calcule sans lever d'exception (sortie : T 20,2 °C, w cohérent avec une HR non physique).
- Attendu : `ValueError` hors de 0-100 %, comme le fait `Humidifier` pour une consigne au-delà de la saturation.
- Statut : ✅ CORRIGÉ (`1443c4e2`, 202612230630) (VB120), phrase de `cta_air_neuf` corrigée.

## AHU.air_humide : entrées hors domaine non contrôlées, `T_sat` en échec (relevé le 2026-11-22)
- `Air_w(RH=120, T_db=25)` -> 24.255 ; `Air_w(RH=-5, T_db=25)` -> -0.971 ; `Air_w(RH=50, T_db=300)` -> `None`. Attendu : `ValueError`.
- `ah.T_sat(8)` -> `UnboundLocalError: cannot access local variable 'w'`.
- Statut : `T_sat` ✅ CORRIGÉ (`1443c4e2`, 202612230630). `Air_w` reste non contrôlée hors domaine (les solveurs l'appellent ainsi) : pièges d'`air_humide` conservés.

## HeatTransfer.ParallelepipedicBody : dimensions négatives acceptées (relevé le 2026-11-22)
- `Object(L=-1, W=0.8, H=1.5, Ta=25, faces_config=…)` avec six faces à 60 °C calcule sans erreur : `get_total_heat_transfer()` = -789.57 W. Attendu : `ValueError` pour `L`, `W`, `H` <= 0.
- Une `faces_config` incomplète lève `KeyError: 'bottom'` (message peu explicite).
- Traitement dans le guide : section « Pièges d'usage » de `001-heat_transfer/corps_parallelepipedique.rst`.
- `Tp` < `Ta` (ex. 20 °C pour 25 °C) : `TypeError: type complex doesn't define __round__ method` levé par `PlateHeatTransfer.calculate` ; attendu : gain de chaleur négatif ou `ValueError` explicite.

## ThermodynamicCycles.Chiller / Compressor : dictionnaire omis ou vide ignoré, `print` de débogage (relevé le 2026-11-23)
- `Chiller(fluid='R134a', evap_params={'Ti_degC': 5})` puis `calculate_cycle()` : `TypeError: PropsSI(): incompatible function arguments` (`Compressor.py:67`, `HP` à `None`). Cause : `set_compressor_parameters` teste `if params:`, donc un dictionnaire absent **ou vide** (`{}`) n'applique aucun défaut (`Tcond_degC` reste `None`). Attendu : défauts appliqués, ou `ValueError` nommant le paramètre manquant.
- **Corrigé, revérifié le 2026-12-10** (plus aucune impression) : `Compressor.calculate` imprimait `test HP calculation <HP>` à chaque appel (`Compressor.py:56`) : ligne parasite dans toute sortie qui calcule un compresseur.
- Traitement dans le guide : section « Pièges » de `002-thermodynamic_cycles/chiller.rst` ; ligne parasite omise des sorties publiées.

## Hydraulic.EdgedBend : angle et diamètre non contrôlés, corrections « handbook » sans citation (relevé le 2026-11-23)
- **Angles corrigés avec le défaut `idelchik_6_7`, revérifié le 2026-12-10** : 90 rad, 270° et −90° refusés. `d_hyd = 0` rend toujours 0 Pa.
- `delta = 90` (degrés saisis au lieu de radians) : aucune erreur, `ksi_loc` 1,7625 au lieu de 0,9875, `dP` 929,9 Pa au lieu de 521,0 (+78 %) ; seul signal : `delta_deg` = 5156,6 dans le `df`. Attendu : `ValueError` hors de 0 < delta <= pi.
- `delta = math.radians(270)` et `math.radians(-90)` acceptés et rendus comme 90° (`ksi_loc` 0,9875, la formule en sin(delta/2) est paire et périodique).
- `d_hyd = 0` : `dP` = 0 Pa au lieu d'une erreur ; `d_hyd = -0.05` accepté (même perte que +0.05).
- `HandbookCorrections.handbook_local_multiplier` : facteurs ×1,1 (Re > 4e4) et ×1,05 (rapport a/b hors 0,6–1,7) sans `cite(...)` (invariant n°1 du dépôt).
- À confronter à la source : à 30° et 45°, le coude vif rend une perte **inférieure** au coude cintré 1,5 D de même diamètre (38,4 / 73,5 Pa ; 96,6 / 104,8 Pa, eau 60 °C, 2 kg/s, DN50). La forme publiée du diagramme d'Idel'chik pour le coude vif est à vérifier (présence éventuelle d'un coefficient dépendant de l'angle, non appliqué par le code) — non affirmé ici, l'ouvrage n'a pas été relu.
- **Confirmé le 2026-12-08, ouvrage relu** (Idel'chik 2008, Diagramme 6.7 p. 433) : ζ = C₁·**A**·ζ_loc, A imprimé en table (2,50 à 20°, 1,87 à 45°, 1,50 à 60°, 1,28 à 75°, 1,20 de 90° à 180°). `Hydraulic.EdgedBend` (et `Aeraulic.EdgedBend`, même formule) rend ζ_loc seul : ζ modèle 0,988 contre 1,188 publié à 90° (−16,9 %), 0,183 contre 0,318 à 45° (−42,4 %), 0,031 contre 0,125 à 20° (−75,6 %, la forme approchée de ζ_loc s'écartant aussi de sa table : 0,031 contre 0,05). Attendu : facteur A appliqué (table ou forme approchée A ≈ 0,95 + 33,5/δ de la même page), en option si le défaut doit rester figé. Mesure : section « Validation chiffrée » de `004-hydraulic/coudes_tes_singularites.rst`.
- **Mise à jour 2026-12-09** (lib 43f944f1) : option `zeta_model='idelchik_6_7'` (défaut inchangé, arbitrage de Zoheir). Exacte à 0,3 % de 60° à 180°. **Reste** : l'option multiplie A par la **forme approchée** de ζ_loc et non par la table imprimée p. 433 : +7,7 % à 45° (0,342 contre 0,318), +4,1 % à 30°, −39 % à 20° (0,076 contre 0,125). Attendu : ζ_loc lu dans la table (interpolé), la forme approchée en option. → **Fait le 2026-12-09 (lib 9c8c0383)** : option exacte aux dix angles de la table (revérifié par la doc, hydraulique et aéraulique). Reste ouvert : le défaut `historique` (arbitrage de Zoheir).
- `Hydraulic.CurvedBend.B1_TABLE` : le couple (3.0, 0.11) ne s'accorde pas avec la formule que le module applique (0,21/√3 = 0,121) ; 0,11 correspond à R₀/D₀ = 4 (0,105). Les abscisses des tables de B₁ de la p. 425 ne sont pas imprimées dans l'exemplaire détenu (police absente) : à vérifier sur un autre exemplaire avant toute correction.
- Traitement dans le guide : « Éprouver le modèle » et « Pièges nommés » de `004-hydraulic/coudes_tes_singularites.rst` (section `edged_bend`).

## ThermodynamicCycles.Condenser / Evaporator : états incohérents acceptés, profil qui s'allonge (relevé le 2026-11-23)
- `Condenser` avec une entrée déjà liquide (R134a 20 °C / 10 bar, 1 kg/s) : `Q_cond` = -23 534 W, sans message. Attendu : `ValueError` (ou avertissement) si `Inlet.h` < `Hl_sat`.
- `Condenser.subcooling = -5` : accepté ; `To` = 44,39 °C (au-dessus de `Tl_sat` 39,39 °C) mais `Ho` = `Hl_sat` (branche `subcooling <= 1e-6`) : `df` incohérent. Attendu : `ValueError` pour `subcooling` < 0.
- `Evaporator.calculate()` appelé deux fois sur le même objet : `Tfluid_i` passe de 20 à 40 éléments (`append` sans remise à zéro, `Evaporator.py`), `Qevap_i` reste à 20 ; `plt.plot(Qevap_i, Tfluid_i)` échoue. Attendu : liste réinitialisée à chaque appel.
- `Evaporator` : `Ti_degC` et `LP_bar` saisis ensemble -> `LP_bar` l'emporte en silence. `Ti_degC = 60` pour un liquide d'entrée à 40 °C : `Q_evap` = 172,9 kW/(kg/s) sans message (évaporation au-dessus de la température du liquide détendu).
- Traitement dans le guide : sections « Pièges » de `002-thermodynamic_cycles/condenseur_evaporateur.rst`.

## ThermodynamicCycles.Pump : courbe par défaut non centrifuge, refoulement hors de portée rendu sans exception (relevé le 2026-11-23)
- Courbe par défaut `X_F = [7, 50, 100, 150]`, `Y_hmt = [12, 60, 80, 68]` : la hauteur croît avec le débit jusqu'à ~100 m³/h (une centrifuge a sa hauteur maximale à débit nul). Eau 20 °C, 1 -> 2 bar : point rendu 5,80 m³/h sur la branche montante. Défaut sans source (invariant n°1).
- Pression de refoulement hors de portée (courbe 35 m à débit nul, 4,5 bar demandés) : `calculate()` ne lève rien, rend `F_m3h` = 0,1 (borne de recherche) avec `operating_point_found = False` ; même chose pour `Pdischarge` < `Inlet.P` (HMT -5,1 m). Le nœud IHM refuse, un script non : à confronter à l'invariant n°2.
- `X_F` et `Y_hmt` de longueurs différentes : `ValueError` de scikit-learn (« inconsistent numbers of samples: [3, 4] ») au lieu d'un message nommant les listes. `X_F` avec un débit répété (`[10, 10, 20, 30]`) accepté sans message.
- `Source` imprime `[SOURCE-CALLBACK] flow update…` et `New volumetric flow…` à chaque recalage par la pompe (lignes parasites dans les sorties).
- Traitement dans le guide : sections « Variante » et « Pièges » de `002-thermodynamic_cycles/pompe.rst`.

## ThermodynamicCycles.Refrigeration : aucune saisie contrôlée (relevé le 2026-11-23)
- `RefrigerationBangBang` avec `T_opening < T_closing` (-40 / -39 °C) : accepté ; le relais bascule à chaque pas (120 démarrages/h sur la dernière heure à pas de 10 s, température figée entre -39,02 et -38,92 °C). Attendu : `ValueError` si `T_opening <= T_closing`.
- `ColdStorageTank` : `Q_f_in` négatif, `V = 0` (-> `ZeroDivisionError` brute) et pas de temps sans borne acceptés. À 300 s de pas, la chambre réglée -40/-39 °C monte à -36,92 °C (Euler explicite sans garde de stabilité ni avertissement).
- Traitement dans le guide : « Cas limites » et « Pièges » de `002-thermodynamic_cycles/refrigeration.rst`.

## ThermodynamicCycles.Sink : pression figée au premier calcul, diphasique sans résultat, erreurs avalées (relevé le 2026-11-23)
- `Sink.calculate()` remplit `Po_bar` avec `Inlet.P` au premier appel ; au second, `Po_bar` est traité comme imposé et **écrase** `Inlet.P` (10 bar -> 2 bar en amont : `Inlet.P` revient à 1 000 000 Pa). Un puits réutilisé dans une boucle ou par l'IHM lit tout à la première pression. Attendu : ne pas réécrire l'attribut d'entrée `Po_bar`.
- Entrée diphasique (eau, 10 bar, titre 0,5) : `Q` et `F_m3h` calculés, puis `ThermoPropsSI("D", "P", …, "T", Tsat)` échoue sur la saturation ; le `except:` nu imprime « Error! please connect the sink… » et `df` reste vide.
- `try/except:` nu sur tout `calculate()` (et sur `To_degC`, repli à -273,15 °C) : aucune exception, même message pour port non raccordé, fluide inconnu (`"eau"`) ou diphasique (invariant n°2).
- Traitement dans le guide : « Cas limite » et « Pièges » de `002-thermodynamic_cycles/sink.rst`.

## ThermodynamicCycles.Source : débits concurrents et débit absent acceptés (relevé le 2026-11-23)
- `F = 2.0` et `F_m3h = 36.0` saisis ensemble : aucun message, `F` devient 9,982 kg/s (la dernière unité lue dans `calculate()` gagne : `F_Sm3h`, `F_Nm3h`, `F_m3s`, `F_m3h`, `F_kgh`, `F_Sm3s`, `F_Nm3s`). Attendu : `ValueError` si plusieurs débits sont renseignés.
- Aucun débit : `F = 0` sans message (toute la ligne aval calcule des puissances nulles).
- `on_flow_change` imprime `[SOURCE-CALLBACK] flow update…` / `New volumetric flow…` (déjà relevé avec la pompe).
- Traitement dans le guide : « Pièges » de `002-thermodynamic_cycles/fluid_source.rst`.

## ThermodynamicCycles.Expansion_Valve : pression aval non contrôlée, titre non publié (relevé le 2026-11-23)
- `Outlet.P` (10 bar) supérieure à `Inlet.P` (3,5 bar) : accepté, « détente » calculée vers la haute pression (sortie -0,11 °C), aucun message. Attendu : `ValueError` si `Outlet.P >= Inlet.P`.
- `Outlet.P` non renseigné : `TypeError: PropsSI(): incompatible function arguments` (CoolProp), qui ne nomme pas l'entrée manquante.
- Le titre de sortie (gaz de flash, grandeur clé d'un détendeur) n'est ni dans `df` ni sur `Outlet` ; le guide le calcule avec `ThermoPropsSI("Q", "P", …, "H", …)`.
- Traitement dans le guide : section `expansion_valve` de `002-thermodynamic_cycles/detente_distributeurs.rst`.

## ✅ CORRIGÉ (lib fb9bf578, revérifié le 2026-12-10) — ThermodynamicCycles.MVR : débit négatif accepté, ports sans état (relevé le 2026-11-23)
- `mdot_vapor = -1.0` : accepté, `W_comp_kW` = -44,73. Attendu : `ValueError` pour `mdot_vapor <= 0` (les autres entrées sont, elles, contrôlées).
- Après `calculate()`, `Inlet` / `Outlet` ne portent que `F` : `P` et `h` restent `None`, le modèle ne se chaîne pas par `Fluid_connect` à l'évaporateur qu'il est censé alimenter.
- Traitement dans le guide : « Pièges (MVR) » de `002-thermodynamic_cycles/dessalement_evaporation.rst`.

## Distillation.Deethanizer : cas inconnu non refusé, couple de pression non contrôlé (relevé le 2026-11-23)
- `solve(case=4)` : aucun contrôle à l'entrée ; les profils restent nuls, divisions par zéro en cascade (`Deethanizer.py:333`, `PengRobinson.py:392`) puis `numpy.linalg.LinAlgError: Array must not contain infs or NaNs`. Attendu : `ValueError` nommant les cas valides (1, 2, 3).
- `Deethanizer(pressure_profile=(27.5e5, -1.0))` accepté : `_build_pressure_profile` retourne le `linspace` du couple **avant** le contrôle « pression nulle ou négative », qui ne s'applique qu'à la liste complète.
- Traitement dans le guide : « Pièges » de `002-thermodynamic_cycles/distillation.rst`.

## ThermodynamicCycles.AbsorptionChiller : machine impossible publiée, titre plafonné en silence (relevé le 2026-11-23)
- Plage de dégazage négative (T_gen 65 °C, rejet 35 °C : -2,3 %) : `COP_out` 0,378 et `Q_gen` 264,3 kW publiés, seul `circulation_ratio` passe à `None`. Attendu : refus (ou statut) quand `degassing_range <= 0`.
- `LiBrH2O.concentration` renvoie la borne la plus proche hors domaine (« hors domaine : renvoyer la borne la plus proche ») : `X_concentrated` = 70,0 % à 110 et 130 °C, sans avertissement (invariant n°2). Le COP continue de croître (1,269 à 130 °C, rejet 30 °C) puisque `eta_II` est constant.
- `T_evap_degC = 40` > `T_cond_degC = 35` : COP -4,363 accepté.
- Traitement dans le guide : « Cas limites » et « Pièges (AbsorptionChiller) » de `002-thermodynamic_cycles/froid_absorption.rst`.

## ThermodynamicCycles.BoreholeHeatExchanger : limite du mauvais côté, conductivité négative acceptées (relevé le 2026-11-23)
- Dimensionnement en chauffage (`Q_W = -5000`) avec `T_fluid_limit_degC = 15` > `T_ground_degC = 10` : `length_m` = -591,9 m, sans message. Attendu : `ValueError` si la limite n'est pas du côté imposé par le signe de `Q_W`.
- `T_fluid_limit_degC == T_ground_degC` : `ZeroDivisionError` brute.
- `lambda_ground = -2.0` accepté : fluide moyen 29,6 °C en extraction. Aucune entrée physique n'est contrôlée (λ, α, Rb, rayon, durée hors du `E1(x>0)`).
- `_penalty` / `_bracket` comptent les `n_boreholes - 1` voisines toutes à `spacing_m` (approximation écrite en commentaire, sans citation) : majorant pour un champ en grille (9 sondes : longueur totale x 2,62 par rapport à une sonde isolée). À confronter à une méthode de champ publiée (g-functions).
- Traitement dans le guide : « Variante » et « Pièges (sonde) » de `002-thermodynamic_cycles/geothermie_solaire.rst`.

## ThermodynamicCycles.Electrolyzer : rendements hors bornes acceptés (relevé le 2026-11-24)
- `V_cell = 1.0` (sous la tension réversible de l'eau, ~1,23 V) accepté : `eta_HHV_out` 1,481, `Q_waste` -481,3 kW pour 1 MW. Attendu : `ValueError` sous la tension réversible.
- `eta_HHV = 1.2` et `eta_faraday = 1.5` acceptés (chaleur fatale négative) ; seuls `P_el_W < 0` et `V_cell <= 0` sont refusés.
- `n_cells = 0` avec `V_cell` : `ZeroDivisionError` brute.
- Les constantes `_HHV_H2`, `_LHV_H2`, `_F` du module ne passent pas par `cite(...)` (invariant n°1).
- Traitement dans le guide : « Pièges (Electrolyzer) » de `002-thermodynamic_cycles/hydrogene_piles.rst`.

## Combustion.NG_Boiler_Efficiency_EN1295X : saisies hors domaine non contrôlées (relevé le 2026-11-24)
- `flue_gas_temperature_C = 10` (sous l'ambiance) : rendement PCI 111,98 % sans message.
- `O2_measured = -0.01` accepté (93,31 %) ; `O2_measured = 0.25` -> `ValueError: Pressure out of range` (CoolProp), message qui ne nomme pas l'O2.
- `gas_composition = {'CH4': 0.5}` (somme 0,5) accepté sans normalisation ni avertissement (91,58 %).
- `ng_flow_Nm3h = -5` : rendement 0, sans erreur.
- `FlueGasPort.condensation_heat` : pression de vapeur saturante (Magnus, 610,78 · exp(17,2694 T/(T+237,29))), volume molaire 22,414 et cp 4,18 du condensat sans `cite(...)` (invariant n°1).
- Traitement dans le guide : « Pièges » de `002-thermodynamic_cycles/ng_boiler_efficiency.rst`.

## Combustion.NG_Heating_Value : constituants inconnus à zéro, Cp mal pondéré et mal étiqueté (relevé le 2026-11-24)
- Formule absente du tableau interne (`C2H4`, `H2S`, `He`, `ch4`…) : PCS, PCI, `b` et `Cp` mis à 0 sans message (`GasComponent.__init__`, branche `else`). 10 % de `C2H4` dans du méthane : PCS 9,96 kWh/Nm³ comme pour 10 % d'azote. Attendu : `ValueError` nommant la formule. `molar_mass` ignore tout élément hors C, H, O, N (`H2S` -> 2,016 g/mol ; `He` lu comme `H`).
- Somme des fractions non contrôlée ni normalisée (CH4 = 0,5 -> PCS divisé par deux).
- Ligne « Cp » : moyenne pondérée par les fractions **molaires** de Cp **massiques** (kJ/kg/K), affichée en `J/kg/K` (valeur 2,19).
- Deux lignes nommées « HHV vol » (MJ/Nm³ idéal et kWh/Nm³ corrigé de Z) : libellé ambigu, et la valeur kWh n'est pas sur la même base que la valeur MJ du même nom.
- Données du tableau (PCS, PCI, facteurs b, Cp) sans `cite(...)` alors que la page annonce ISO 6976 (invariant n°1).
- Traitement dans le guide : « Lire le résultat », « Cas limites » et « Pièges » de `002-thermodynamic_cycles/ng_heating_value.rst`.

## ThermodynamicCycles.Carnot_Cycle_Analysis : ratio > 1 et lift nul non contrôlés (relevé le 2026-11-24)
- `COP_Analysis.add_machine("…", Tc=7, Th=35, COP=12.0)` : ratio 1,09 (au-dessus de Carnot) accepté sans message. Attendu : `ValueError` (ou avertissement) pour un ratio >= 1, même règle pour `EER_Analysis` et `Efficiency_Analysis`.
- `Tc == Th` : `ZeroDivisionError` brute ; `Th < Tc` : COP de Carnot négatif accepté.
- Traitement dans le guide : « Pièges (analyse de Carnot) » de `002-thermodynamic_cycles/outils_diagrammes.rst`.

## Hydraulic.TA_Valve : référence courte refusée, `nb_tours` absent mal signalé (relevé le 2026-11-24)
- `dn = "DN65"` ou `dn = 65` : `ValueError: Diamètre nominal non valide` ; la page du guide affirmait jusqu'ici que ces écritures étaient acceptées (corrigée). À trancher côté lib : accepter la forme courte en la rattachant à une série, ou la documenter comme refusée.
- `nb_tours = None` : `TypeError: '<' not supported between instances of 'float' and 'NoneType'` au lieu d'un `ValueError` nommant le paramètre.
- Traitement dans le guide : « Pièges » et note `dn` de `004-hydraulic/TA_valve.rst`.

## Hydraulic.StraightPipe : inclinaison verticale par défaut (relevé le 2026-11-24)
- `alpha` vaut `pi/2` (tube **vertical**) par défaut. Sans effet tant que `include_static_head = False` (défaut), mais l'activer sur un tronçon dont on n'a pas saisi `alpha` ajoute `rho g L` : 250 m horizontaux deviennent 24,5 bar de colonne d'eau, et le calcul direct est refusé (« pression de sortie non physique »). Un défaut horizontal (`alpha = 0`) serait moins piégeant ; à arbitrer (changerait les scènes qui activent la hauteur statique sans saisir `alpha`).
- Les traces `StraightPipe: P_entrée détectée … bar` (unité fausse) ne sont plus imprimées par défaut (`DEBUG_STRAIGHTPIPE = False`) : la page du guide a été remise à jour (sortie publiée périmée).
- Traitement dans le guide : « Pièges » de `004-hydraulic/perte_pression_lineaire.rst`.

## Hydraulic.MovableFlap : angle hors tableau ramené à la borne en silence (relevé le 2026-11-24)
- `alpha_deg = 5` reçoit le zeta de 15° (11,0) et `alpha_deg = 120` celui de 90° (2,0), sans avertissement (`_lin_interp` borne aux extrémités). Pour un volet presque fermé, la perte est sous-estimée. Même chose pour `l_over_b > 10`. Attendu : refus ou avertissement hors du domaine du diagramme 4.23 (15–90°), conformément à l'invariant n°2.
- `ValueError('flap_type invalide')` ne liste pas les trois types acceptés.
- Traitement dans le guide : « Pièges » de `004-hydraulic/clapet_volet.rst`.

## Hydraulic.transient : formule de tube mince sans garde de domaine (relevé le 2026-11-24)
- `wave_speed(..., D_inner=0.05, wall_thickness=0.05, ...)` (épaisseur = diamètre) accepté : 1 475 m/s. La docstring déclare l'hypothèse « tube mince (e << Di) » et renvoie au tableau 1 de Frelin pour un tube épais, non implémenté. Attendu : refus ou avertissement au-delà d'un rapport e/Di à fixer depuis la source.
- `joukowsky_head(c, delta_V=-1.5)` rend -195 m sans commentaire (dépression aval) : comportement cohérent avec le signe, à dire dans la docstring.
- Traitement dans le guide : « Pièges » de `004-hydraulic/coups_de_belier.rst`.

## Hydraulic.control_valve : entrées physiques non bornées (relevé le 2026-11-24)
- `ff_factor(pv=250, pc=220.6)` (pv > pc) rend 0,662 sans message ; `dp_max_liquid(..., fl=1.5)` accepté (FL > 1 n'a pas de sens physique). Attendu : `OutOfRangeError` pour `pv >= pc` et `FL` hors de ]0 ; 1].
- `cavitation_state` ne vérifie pas `p2 < p1` ni la cohérence `dp = p1 - p2`.
- Table `N_CONSTANTS['Kv']` limitée à N9 (déclaré dans le code) : le guide renvoie vers Cv + conversion.
- Traitement dans le guide : « Pièges » de `004-hydraulic/dimensionnement_vannes.rst`.

## Hydraulic.SuddenExpansion / GradualExpansion : diamètres intervertis acceptés, angle nul brut (relevé le 2026-11-24)
- `SuddenExpansion` avec `d_hyd_small = 0.10` > `d_hyd_large = 0.05` : Borda-Carnot appliqué à un rétrécissement, zeta = (1 - 4)² = 9,00, sans message.
- `GradualExpansion` (corrélation par défaut `idelchik`, tableau) avec diamètres intervertis : zeta 0,105, sans message ; seule la voie `idelchik_formula` contrôle `F1/F0 >= 1`.
- `GradualExpansion.angle_deg = 0` : `ZeroDivisionError` (calcul de `length` par `tan(angle/2)`) avant tout contrôle ; le message « angle_deg doit être dans ]0, 180] » n'existe que dans `idelchik_diffuser_zeta`.
- Traitement dans le guide : « Pièges » de `004-hydraulic/elargissement_section.rst`.

## Hydraulic.EntranceShaft : h/D sous la table figé, schémas non décrits (relevé le 2026-11-24)

- **Mise à jour 2026-12-08** : depuis lib 10d006ec, les schémas 1 et 2 refusent h/D0 < 0,2 ; les schémas 3 à 6 ramènent toujours h/D < 0,1 à la borne sans message.
- `h_over_D` < 0,1 reçoit le zeta de 0,1 (schéma 2 : 48,0 à 0,02 comme à 0,1), sans avertissement (`_lin_interp` borne). Attendu : refus ou avertissement hors du domaine du diagramme 3.18.
- La docstring ne décrit pas les six profils (`scheme` 1..6) ni la cote `h` : l'utilisateur ne peut pas choisir le schéma sans l'ouvrage. Une ligne par schéma dans la docstring suffirait.
- `scheme = "4"` (texte) refusé avec le même message qu'un schéma inexistant.
- Traitement dans le guide : note et « Pièges » de `004-hydraulic/entree_conduite.rst`.

## Hydraulic.ScreenGrid : défaut 'legacy' qui sous-estime la perte, renforcement faible Re sans source (relevé le 2026-11-24)
- Déjà écrit dans le docstring du module, remesuré par le guide : le mode par défaut `zeta_model='legacy'` n'a que `((1-phi)/phi)^2` et sous-estime la forme complète d'Idel'chik (k0 = 1,3) de 14 / 39 / 54 / 81 / 91 % à phi = 0,3 / 0,5 / 0,6 / 0,8 / 0,9. Basculer le défaut sur `'idelchik'` reste un arbitrage (changement de résultats publiés).
- En faible Reynolds (Re 71), le mode `'legacy'` multiplie zeta par `1 + 0,2 (1e3/Re - 1)` (zeta 0,444 -> 1,616), renforcement sans source identifiée (dit par le docstring) — à retirer ou à sourcer.
- Traitement dans le guide : variante et « Pièges » de `004-hydraulic/grille_plaque.rst` (le guide écrit `zeta_model = "idelchik"` dans tous ses exemples).
- **Corrigé** (VB7, lib `b1505e25`, 10/12/2026) : défaut `idelchik`, correction du fil fin par `d_wire`. Page rejouée le même jour.
- **Reste ouvert, faible priorité** : `k0` négatif accepté (ζ = −1,56 à f 0,6, k0 −5). Fil de soie : `k0 = 2,1` (éq. 8.3 p. 577) donne 8 à 33 % de moins que 1,62 ζwir (diagramme 8.6 p. 598), les deux règles étant dans l'ouvrage.

## Connect.Fluid_connect : rebrancher un port déjà raccordé empile les débits (relevé le 2026-11-24)
- Même port d'entrée (`ErgunPackedBed.Inlet`) rebranché successivement sur des sources de 20, 200 puis 50 m³/h : débit vu 5,55 / 55,51 / **61,06 kg/s** (somme des sources précédentes), puis 74,94 kg/s au branchement suivant. Le nœud hydraulique garde toutes les branches (`connected_outlets` passe à 2, 3, 4) et la loi des nœuds les somme.
- Comportement **déjà documenté** dans `Connect.detach_port` (« F = N × F_source »), mais silencieux à l'usage : un script qui teste plusieurs débits en rebranchant le même composant obtient des résultats faux sans message. Piste : avertir (ou refuser) un `Fluid_connect` sur une entrée déjà reliée à une autre sortie, sauf intention explicite de mélange.
- Traitement dans le guide : « Pièges » de `004-hydraulic/lit_grains.rst` (`detach_port` montré) ; à reprendre dans `ports_connexions.rst`.

## Hydraulic.HooperMethod2K / DarbyMethod3K : coefficients par défaut sans source, tailles incohérentes acceptées (relevé le 2026-11-24)
- Défauts `K1 = 0.5`, `K_inf = 0.3` (et `Kd = 1.0` pour 3K) sans `cite(...)` (invariant n°1) : avec K1 = 0,5 le terme K1/Re est négligeable à tout Reynolds réaliste, et zeta = 0,45 (2K, D_in = 2) ne correspond à aucun raccord identifié. Attendu : pas de défaut (lever si K1/K_inf absents) ou une table de coefficients publiés (Hooper 1981, Darby) citée.
- `D_in_pouces` et `d_hyd` indépendants : `D_in_pouces = 8` avec `d_hyd = 0.05` accepté (zeta 0,4500 -> 0,3375). Attendu : dériver l'un de l'autre, ou contrôler la cohérence.
- Traitement dans le guide : « Pièges » de `004-hydraulic/methodes_2k_3k.rst` (exemple principal bâti sur `crane_valves`, sourcé).

## Hydraulic.Orifice : mode mince sans perte de ré-expansion, aucune saisie contrôlée (relevé le 2026-11-24)
- `_zeta_thin_orifice` = `0,5 (1 - beta²)² + 0,5/Re` : terme de contraction seul, sans la ré-expansion `(1 - beta²)²` que `_zeta_thick_orifice` ajoute. Mesuré (DN50, 10 m³/h) : l'orifice épais (L = 3d) sort **3,1 à 3,4 fois** plus résistant que le mince, de beta 0,3 à 0,7 ; physiquement, l'orifice à paroi mince (jet non recollé) est attendu le plus pénalisant. Le docstring annonce une formule de Hooper (`K1/Re + K_inf(1 + 1/D_in)`) que le code n'applique pas ; coefficients 0,5 / 0,5 sans `cite(...)`. À confronter aux diagrammes des diaphragmes d'Idel'chik (invariant n°4 : écrire l'écart chiffré).
- Aucun contrôle : `d = 0` -> dP = 0 Pa (trou fermé sans perte) ; `d < 0` accepté ; `d > D1` accepté ; `orifice_type` inconnu (`'epais'`) ou `L <= d` en mode `'thick'` -> retombée silencieuse sur le mode mince.
- Traitement dans le guide : avertissement de la variante et « Pièges » de `004-hydraulic/orifice.rst`.

## Hydraulic.SuddenContraction / GradualContraction : corrélation libre, confuseur inversé accepté (relevé le 2026-11-24)
- `SuddenContraction.correlation` : toute chaîne ne commençant pas par « hooper » donne la formule d'Idel'chik sans message (`"borda"` -> zeta 0,403, identique au défaut) ; le défaut lui-même s'écrit `"Idelcik"`. Attendu : liste fermée comme `GradualContraction.CORRELATIONS`.
- `GradualContraction` avec la corrélation par défaut (`idelchik`, tableau) et des diamètres intervertis : zeta 0,040 accepté ; seule `idelchik_formula` contrôle `F0/F1 <= 1`.
- `GradualContraction.angle_deg = 0` : `ZeroDivisionError` brute (même défaut que `GradualExpansion`).
- Traitement dans le guide : « Pièges » de `004-hydraulic/reduction_section.rst`.

## Hydraulic.Coil : branche « formule » moins résistante que le tube droit (relevé le 2026-11-24)
- Tube lisse 20 mm, 10 spires, eau 60 °C à 0,6 m³/h (Re 22 384) : en `lambda_source='auto'`, R0/d = 15 et 30 passent sur la formule (X = 4 087 et 2 890) et rendent lambda_el = 0,0216 et 0,0179, soit **2 822 / 4 665 Pa contre 3 299 / 6 598 Pa pour le même tube droit** (`StraightPipe`, K = 1,5 µm). Physiquement impossible : la courbure ajoute du frottement. La table du même diagramme donne 0,0327 / 0,0289 (4 267 / 7 528 Pa, au-dessus du droit).
- Écart formule / table mesuré : **-34 % et -38 %**, au-delà des « -6 à -12 % » écrits dans le docstring ; saut de lambda_el au changement de branche (0,0412 table à R0/d 8 -> 0,0216 formule à R0/d 15).
- Hypothèse à vérifier sur Idel'chik, diagramme 6.2 (non relu ici) : les trois formules en X visent un domaine de Reynolds plus bas (sous le Reynolds critique du serpentin), que le code ne contrôle pas. Attendu : borner la branche formule à son domaine de Re publié, ou au moins `lambda_el >= lambda_droit`.
- `R0/d < 3` et rugosité > 2e-4 : signalés (`out_of_domain`), pas refusés — conforme au docstring.
- Traitement dans le guide : avertissement de la variante de `004-hydraulic/serpentin.rst` (le guide recommande `lambda_source='table'`).

## Hydraulic.FreeDischarge : nom de profil inconnu accepté (relevé le 2026-11-24)
- `velocity_profile = "powerlaw"` ou `"turbulent"` : retombée silencieuse sur le profil uniforme (zeta 1,000 au lieu de 1,058 pour m = 7) ; `m_profile` ignoré sans message. Attendu : `ValueError` hors de `uniform | power_law`.
- Formule du profil en puissance sans `cite(...)` (page / équation d'Idel'chik section 11 non indiquées).
- Traitement dans le guide : « Pièges » de `004-hydraulic/sortie_libre.rst`.

## Valve3Way : verdict de check_sizing inversé, dimensionnement à F_max par défaut (relevé le 2026-11-24)
- `check_sizing()` : autorité > `authority_max` -> `verdict = "surdimensionnee"` alors que le message dit « vanne trop petite (DN/Kvs trop faible) » ; autorité < `authority_min` -> `"sous-dimensionnee"` avec le message « vanne trop grande ». Mesuré : DN15 (a 0,97) et DN25 (a 0,80) « surdimensionnee », DN50 (a 0,22) « sous-dimensionnee », pour 2 kg/s et 0,2 bar de branche. Les deux étiquettes sont à permuter (`Valve3Way.py`, `check_sizing`, branches `a < a_min` / `a > a_max`).
- `_design_flow()` retombe sur `F_max = 10 kg/s` quand `design_flow_kg_s` n'est pas saisi, même si le débit réel (`F_secondary`, ports) est connu : DN50 à 2 kg/s -> autorité 0,88 au lieu de 0,22. Attendu : prendre le débit calculé, ou refuser sans `design_flow_kg_s`.
- `control_mode` / `T_target` : régulation interne retirée (commentaire du code), attributs toujours présents et silencieusement ignorés (T_target 50 à 75 °C -> ouverture 50 %, départ 62,5 °C). Attendu : avertissement ou suppression des attributs. La page du guide affirmait encore la régulation (corrigée).
- Traitement dans le guide : `004-hydraulic/valve_3_voies.rst` (exemple refait avec `alpha` et `F_secondary`, avertissement sur le verdict).

## Hydraulic.BallValve : vanne fermée moins résistante qu'entrouverte, coefficients legacy 6,6 x Crane (relevé le 2026-11-24)
- Mode `legacy`, DN50 (2"), 10 m³/h d'eau : zeta 0,375 / 0,705 / 1,715 / 7,754 / **51,304** / **37,501** à 100 / 75 / 50 / 25 / 10 / **0 %** d'ouverture. Non monotone : la vanne fermée (`_apply_angle_factor` : `100 x K` à `ouverture <= 0`) perd moins qu'à 10 % (`K / (ouverture^2,2 + 0,001)`) et laisse passer tout le débit. Facteur `^2,2` et `+0,001` sans source (invariant n°1).
- Pleine ouverture : `legacy` zeta 0,375 contre `crane` 0,057 (K = 3 f_T, p. A-29), facteur 6,6, alors que le docstring attribue K1 = 0,5 / K_inf = 0,25 à « Hooper 1988, CRANE TP410 ».
- Mode `crane` : l'ouverture (`set_opening`) est ignorée (zeta constant de 100 à 0 %), sans avertissement.
- `set_opening()` appelle `calculate()` : avant `Fluid_connect`, `TypeError` CoolProp (ports vides).
- Traitement dans le guide : avertissement et « Pièges » de `004-hydraulic/vanne_boule.rst` (le guide recommande `source='crane'` en pleine ouverture).

## Hydraulic.ButterflyValve / RectangularButterflyValve : vanne fermée moins résistante, corrélation non publiée (relevé le 2026-11-24)
- `ButterflyValve`, mode `legacy`, DN100 (4"), 30 m³/h : zeta 0,375 / 0,475 / 1,058 / 6,574 / **77,669** / **37,500** à 100 / 75 / 50 / 25 / 10 / **0 %**. Même défaut que `BallValve` : `100 x K` à la fermeture contre `K / (cos³ + 0,001)` à 10 %, vanne fermée qui laisse passer le débit ; loi en 1/cos³ sans source.
- Pleine ouverture : `legacy` 0,375 contre Crane centric 0,720 (n = 45, p. A-29) ; double offset 1,184, triple offset 3,488. Le docstring attribue K1 = 0,4 / K_inf = 0,3 à « Hooper 1988, CRANE TP410 ».
- Mode `crane` : ouverture ignorée sans avertissement.
- `RectangularButterflyValve._zeta_quad` = `(1,56 / (1 - sin delta) - 1)^2` : « corrélation analytique pratique cohérente avec la tendance » (docstring), pas la courbe du diagramme 9.18 ; sans `cite(...)`, à confronter à la courbe (invariant n°1 / n°4).
- Traitement dans le guide : avertissement et « Pièges » de `004-hydraulic/vanne_papillon.rst`.

## Hydraulic.GlobeValve : « angle » relié au robinet en Y en mode Crane, vanne fermée passante (relevé le 2026-11-24)
- `config = "angle"` : `legacy` zeta 4,200 (plus résistant que le droit, 3,600) ; `crane` le relie à la famille `globe_y`, décrite par `crane_valves.ATTRIBUTION` comme « Y-pattern, inclined stem », et rend 1,045 (6 fois moins que le droit, 6,460). Un robinet d'angle n'est pas un robinet en Y : mapping à vérifier sur Crane TP-410 p. A-28 (les variantes « globe and angle » y sont distinctes) — non tranché ici.
- Loi d'ouverture `legacy` monotone (`exp(3 (1 - ouverture))`, sans source) mais vanne fermée passante (zeta 360, 2,77 kg/s sous 296 kPa) ; mode `crane` : ouverture ignorée.
- `config` inconnue : retombée silencieuse sur `straight` en mode `legacy` (`coeff_base.get(..., 'straight')`).
- Traitement dans le guide : « Pièges » de `004-hydraulic/vanne_soupape.rst`.

## HeatTransfer.PlateHeatTransfer : défaut « legacy » 66 fois trop fort sur une petite plaque verticale (relevé le 2026-11-24)
- Déjà mesuré et écrit dans le code (docstring et `test_convection_naturelle_cengel.py`), remesuré par le guide sur l'exemple 9-2 de Çengel (0,6 x 0,6 m, 90 / 30 °C, e = 0) : verticale 7 535,2 W (legacy) contre 114,6 W (cengel) pour 115 W publiés ; face vers le bas 124,3 contre 64,2 W (publié 64,2). Le défaut reste `correlation='legacy'` : arbitrage (changement de résultats publiés), mais un calcul neuf par défaut est faux d'un facteur 66 pour toute plaque verticale à Ra < 1e9 (moins de ~0,65 m).
- Face vers le haut hors domaine (Ra > 1,2e7, ex. 0,8 x 0,6 m à 60 / 25 °C) : `legacy` calcule sans avertir, `cengel` lève `OutOfRangeError` — à signaler au moins dans la voie `legacy` (invariant n°2).
- Traitement dans le guide : avertissement, variante et pièges de `transfert_chaleur.rst` (le guide recommande `correlation='cengel'`).

## HeatTransfer.CompositeWall : summary() rend un flux périmé après add_layer (relevé le 2026-11-24)
- `summary()` ne recalcule que si `self.Q is None` : après `calculate()` puis `add_layer(...)`, il rend l'ancien flux (5,67 kW au lieu de 2,96 kW pour 50 mm de laine ajoutés). Attendu : recalcul systématique, ou invalidation de `Q` dans `add_layer`.
- Conductivités `MATERIALS` et lames d'air sans source : déjà déclaré dans le docstring (dette invariant n°1).
- Traitement dans le guide : « Pièges du calcul enchaîné » de `001-heat_transfer/composite_wall_heat_transfer.rst`.

## Hydraulic.TA_Valve : le Kv au réglage n'est pas un attribut, donc pas un signal (relevé le 2026-11-24)
- Après `calculate()`, le Kv interpolé au nombre de tours n'existe que dans `df` (ligne « Kv », 55,4 pour STAF-DN100 à 3,8 tours) ; les attributs numériques sont `delta_P`, `q`, `nb_tours`, `rho`. `list_model_signals` n'en publie donc que 4 : l'afficheur multi-signaux et les liaisons de signal de l'IHM ne peuvent pas relayer le Kv, alors que le nœud *Vanne TA* l'affiche. Attendu : un attribut (ex. `Kv`) écrit par `calculate()`.
- Traitement dans le guide : section « Signaux publiés par la vanne d'équilibrage » de `004-hydraulic/TA_valve.rst` et pièges de la scène « Pompe et vanne d equilibrage » (`interface/scenes.rst`).

## Combustion.FuelOil_Boiler_Efficiency : plot() titré « combustible solide », barre « Pertes cendres » (relevé le 2026-11-26)
- `plot()` est hérité tel quel de `SolidFuel_Boiler_Efficiency` : sur une chaudière fioul, le titre affiche « Chaudière combustible solide — rendement … » et le tracé garde une barre « Pertes cendres » toujours nulle (le modèle fioul retire pourtant les lignes `Ash loss` de son `df`). Mesuré sur le cas du classeur (69 MW) : titre « Chaudière combustible solide — rendement LHV 94.53 % ». Les valeurs tracées sont justes. Attendu : titre paramétré par la classe (attribut de libellé) et barre des cendres omise quand `ash_loss` est nul par construction.
- Traitement dans le guide : légende de la figure et « Pièges » de `002-thermodynamic_cycles/chaudiere_fioul.rst`.

## ✅ CORRIGÉ le 2026-12-09 (lib ba38ee06, par défaut) — Hydraulic.TA_Valve : ΔP = (q/Kv)² sans le rapport de masse volumique ρ₁/ρ₀ de la définition du Kv (relevé le 2026-12-08)

- **Option** `densite_relative=True` (classe et nœud) : ΔP = (Q/Kv)²·ρ₁/ρ₀, ρ₀ = 999,10 kg/m³ (ISA-75.01.01 éq. 1). Appliquée **par défaut** depuis ba38ee06 ; `densite_relative=False` redonne l'ancien calcul. Revérifié par la doc le 2026-12-10 : ISA exemple 1, 459,8 kPa pour 460 sans réglage.
- `calculate()` et `calculate_inverse()` posent `delta_P = (q / kv)**2 * 1e5` (Pa) : la perte de charge ne dépend pas de la masse volumique. ANSI/ISA-75.01.01-2002 (IEC 60534-2-1 Mod), § 6.1.1.1, **éq. 1 p. 14** : C = (Q/N₁)·√((ρ₁/ρ₀)/ΔP), soit ΔP proportionnel à ρ₁/ρ₀ (ρ₀ = eau à 15 °C).
- Mesuré, STAF-DN100 à 3,8 tours (Kv 55,4), 40 m³/h : le modèle rend **52 131,5 Pa à toute température** ; l'éq. 1 donne 52 178,4 / 52 029,0 / 51 558,6 / 50 711,1 Pa à 7 / 25 / 50 / 80 °C, soit un écart du modèle de **−0,09 / +0,20 / +1,11 / +2,80 %**. Négligeable en eau glacée, ~3 % sur un réseau de chauffage à 80 °C (surestimation de ΔP, donc réglage en tours légèrement trop ouvert).
- Attendu : `delta_P = (q/kv)**2 * (rho/rho0) * 1e5`, rho0 cité (eau à 15 °C), en option si le défaut doit rester bit à bit (arbitrage de Zoheir). La valeur de N₁ (Table 1 de la norme) n'a pas été relue ici.
- Traitement dans le guide : encadré « Validation » de `004-hydraulic/TA_valve.rst`.

## Hydraulic.HooperMethod2K / DarbyMethod3K : sources non détenues, diamètre de Hooper ambigu (relevé le 2026-12-08)
- Hooper (*Chem. Eng.*, 17/08/1981) et Darby (1999) ne sont ni au registre `References` ni dans la bibliothèque (le Perry, qui reproduit les constantes, non plus) : les formules sont appliquées sans `cite(...)` (invariant n°1) et sans cas publié. Recoupées contre `fluids` 1.3.1 (`Hooper2K`, `Darby3K`) : écart < 1e-4 sur ζ de Re = 240 à 2,4e5.
- `D_in_pouces` est commenté « diamètre nominal » dans les deux modules ; la documentation de `fluids.Hooper2K` définit `Di` comme le diamètre **intérieur** en pouces (celle de `Darby3K` prend bien le NPS). En DN50 série 40 (2,067"), le terme turbulent de Hooper varie de 1,1 %. À trancher sur la publication de Hooper (source à fournir), non affirmé ici.
- Traitement dans le guide : section `validation_2k_3k` de `004-hydraulic/methodes_2k_3k.rst`.

## ✅ CORRIGÉ le 2026-12-08 (lib 7b9733b2) — Hydraulic.MovableFlap : deux tables sur trois attribuées au mauvais type de volet, pages fausses (relevé le 2026-12-08)

- **Corrigé** : graphes c et d réaffectés, lignes « ∞ » inventées retirées (l/b > 2 refusé au graphe d), graphe e ajouté (`double_top_bottom_hinged`), pages 270-272. Revérifié par la doc : quatre types exacts sur toutes les lignes imprimées.
- Idel'chik 2008, Diagramme 4.23, relu : il est aux pages imprimées **270-272** (le module et `test_idelchik_singularities.py` citent « p.306-308 » / « p.306 », qui sont les numéros de page du PDF + 1, pas ceux de l'ouvrage).
- `single_top_hinged` = graphe a (extraction, volet simple articulé en haut) : **exact** sur les lignes 1,0 / 2,0 / ∞.
- `double_top_hinged` porte les lignes 1,0 et 2,0 du **graphe b** (p. 271, sans légende de type dans l'exemplaire), pas celles du graphe d « Double, top-hinged flaps ». Écart au graphe d : 16 contre 14 à 15° (l/b 1) ; 21 contre 31 (−32 %), 13 contre 21 à 20° (l/b 2).
- `single_center_hinged` porte les lignes du **graphe d** (volets doubles), pas celles du graphe c « Single center-hinged flap » : 14 contre 46 à 15° (−70 %), 4,9 contre 11 à 30° (−55 %), 2,4 contre 2,0 à 90° (l/b 1).
- La troisième ligne (« ∞ », approchée par l/b = 10) de `double_top_hinged` (30, 18, 12, 8,0, 4,5, 3,0, 2,4) et de `single_center_hinged` (45, 28, 18, 12, 6,0, 3,8, 2,4) n'est imprimée dans aucun des graphes b, c, d. Le graphe c publie une ligne ∞ (59, 35, 21, 14, 5,0, 3,0, 2,4) ; le graphe e (un volet en haut, l'autre en bas) n'est pas modélisé.
- Attendu : tables réaffectées à leur graphe, lignes non publiées retirées (refus hors table), page 270-272. Mesure : section `validation_clapet_volet` de `004-hydraulic/clapet_volet.rst`.

## PyqtSimulator.scene_layout.arrange_scene : flèches d'entrée d'air retournées à contre-courant (relevé le 2026-12-08)
- Scène « Roue de recuperation (ASHRAE 2008 ch. 25 ex. 1) » : à l'ouverture, les deux nœuds d'entrée d'air (flèche) pointent vers la droite, dans le sens du fluide ; après « Arranger » (`CalculatorSubWindow.arrangeScene`), ils sont retournés en miroir et pointent vers la gauche, alors que leur prise de sortie reste à droite et le fluide part vers la droite. Les valeurs ne changent pas (positions seules).
- Attendu : `orient_to_flow` ne retourne pas un symbole de source dont la sortie est déjà du côté aval.
- Constaté en régénérant les figures du guide (`tools/scenes_exemple.py`, qui range désormais chaque scène par cette fonction avant l'export).

## ✅ CORRIGÉ le 2026-12-08 (lib 10d006ec) — Hydraulic.EntranceShaft : schémas 1 et 2 décalés d'une colonne (relevé le 2026-12-08)

- **Corrigé** : schémas 1 et 2 recalés (4,40 et 48,0 à h/D0 = 0,2), h/D0 < 0,2 refusé pour ces deux schémas. Revérifié par la doc : schémas 1, 2, 4, 6 exacts.
- Idel'chik 2008, Diagramme 3.18, **p. 211** (le module dit seulement « Diagram 3.18 ») : la table « Values of ζ » imprime « – » à h/D0 = 0,1 pour les schémas 1 (tête plane) et 2 (tête conique) ; leurs valeurs commencent à h/D0 = 0,2.
- `_zeta_table[1]` et `[2]` placent la première valeur imprimée (4,40 ; 48,0) à h/D0 = 0,1 : toute la ligne est **décalée d'une colonne vers la gauche**, la dernière valeur (1,06) étant dupliquée. Mesuré : schéma 1, h/D0 = 0,2 → 2,15 au lieu de 4,40 (−51 %) ; 0,5 → 1,35 au lieu de 1,58 (−15 %) ; schéma 2, 0,2 → 6,40 au lieu de 48,0 (−87 %) ; 0,3 → 2,72 au lieu de 6,40 (−58 %). La perte est sous-estimée.
- Schémas 3 à 6 conformes à l'impression.
- Attendu : lignes 1 et 2 recalées (première valeur à 0,2) et h/D0 < 0,2 refusé pour ces deux schémas (aucune valeur publiée), page citée. Mesure : `validation_entree_puits` de `004-hydraulic/entree_conduite.rst`.

## ✅ CORRIGÉ le 2026-12-08 (lib 21a49399) — Hydraulic.ThickGridPlate : coefficient τ faux (produit au lieu d'une puissance de 10), pages PDF (relevé le 2026-12-08)

- **Corrigé** : τ lu dans la colonne imprimée (défaut `tau_model='table'`), options `'formule'` ((2,4 − l̄)·10^(−φ), bornée à 0) et `'legacy'`. Revérifié par la doc : six points à ≤ 0,3 %. Coquilles de l'ouvrage relues p. 594 : 976 (l̄ 0,2, f 0,08) et 2382 (l̄ 0,6, f 0,04).
- Idel'chik 2008, Diagramme 8.3 « Grid made of thickened laths or perforated thick plate », relu à la **p. 594** de l'ouvrage (le module cite p. 617 / 630 / 638 : numéros du PDF + 1).
- La table imprime τ = 1,35 ; 1,22 ; 1,10 ; 0,84 ; 0,42 ; 0,24 ; 0,10 ; 0,02 ; 0 pour l/dh = 0 ; 0,2 ; 0,4 ; 0,6 ; 0,8 ; 1,0 ; 1,4 ; 2,0 ; ≥ 3. Ces valeurs (à l/dh ≤ 1) sont celles de τ = (2,4 − l̄)·10^(−φ(l̄)) : à l̄ = 0, 2,4 × 10^(−0,25) = 1,35.
- `_tau_formula` calcule `(2.4 - lbar) * phi` (produit) : 0,55 au lieu de 1,22 à l̄ = 0,2 ; 1,06 au lieu de 0,24 à l̄ = 1 ; **négatif** au-delà de l̄ = 2,4 (−0,46 à l̄ = 3, publié 0). `min(lbar, 1.0)` dans φ n'est pas non plus dans l'ouvrage.
- Effet mesuré sur ζ1 (λ = 0,02, f = 0,5) contre la table imprimée : −25 % (l/dh 0,2), −23 % (0,4), **+48 %** (1,0), +18 % (2,0), −29 % (3,0) ; f = 0,2, l/dh 1 : 46,6 au lieu de 31,4 (+49 %).
- Attendu : τ lu dans la colonne imprimée (interpolée) ou τ = (2,4 − l̄)·10^(−φ), borné à 0 ; page 594. Mesure : `validation_grilles_idelchik` de `004-hydraulic/grille_plaque.rst`.

### `Hydraulic.Coil` — `lambda_source="auto"` passe sous le tube droit (08/12/2026)

- **Source relue** : Idel'chik 2008, Diagramme 6.2, formules p. 426, table p. 427.
- **Constat** : le défaut `auto` applique la formule dès que X = Re·√(D0/2R0) est entre 50 et 5 000. À R0/D0 = 40, Re = 3·10⁴ (X = 3 354), elle donne λ_el = 0,014 ; la table donne 0,027 (−48 %) et un tube droit lisse 0,024 (Blasius). À R0/D0 = 3,1, Re = 10³ : 0,163 pour 0,190 (−14 %).
- **Formules transcrites fidèlement** : le défaut est le choix `auto`, pas la transcription.
- **Proposition** : défaut `table` dans son domaine, ou plancher λ_el ≥ λ du tube droit.
- **Doc** : `004-hydraulic/serpentin.rst` § validation_serpentin_idelchik conseille `table`.
- **Transmis** à loop-energysystemmodels (sprint/demande-loop-doc-fr-corrections-2026-12-08.md).

### `Hydraulic.TA_Valve` / `DpRegulator` — Kv max STAP / STAM / STAP-R sans source (08/12/2026)

- **Constat** : `TA_Valve.kv_values` porte les Kv max des STAP (DN15-100), STAM (DN15-50) et STAP-R sans citer la fiche IMI TA (les STAD et STAF, eux, citent leur PDF). Invariant n° 1 de la lib (aucune valeur sans citation).
- **Bibliothèque** : aucune fiche STAP/STAM dans `A:\OneDrive\Bibliographie` (recherche complète du 08/12).
- **Doc** : `004-hydraulic/regulateur_dp.rst` déclare la validation non faite et conseille `kv_max` relevé sur la fiche.
- **Transmis** à loop-energysystemmodels (sprint/demande-loop-doc-fr-corrections-2026-12-08.md).

### `HeatTransfer.PipeInsulationAnalysis` — propriétés de l'air à T_amb, h faux au-delà de 120 °C (08/12/2026)

- **Source relue** : Çengel & Ghajar 2015, exemple 9-1 p. 545 (propriétés à T_film).
- **Constat** (documenté dans `test/HeatTransfer/test_conduite_calorifugee_cengel.py`, non corrigé) : β = 0,0034 en dur, µ/k/Cp à T_amb, ρ humide à l'HR de la pièce évaluée à T_film. h : −0,2 % à 70 °C, −15 % à 200 °C, −76 % à 300 °C. Dittus-Boelter intérieur avec n = 0,4 pour un fluide refroidi (0,3) et bascule à Re 2 300.
- **Doc** : `001-heat_transfer/pipe_insulation_analysis.rst` § validation_conduite_cengel_9_1 (consigne : tuyau nu chaud à recalculer).
- **Transmis** à loop-energysystemmodels.

### ✅ CORRIGÉ le 2026-12-09 (lib 7c2aeee2) — `Tank.StratifiedStorageTank` — conduction non conservative aux couches d'extrémité (08/12/2026)

- **Corrigé** : une conductance par interface, λS/((H_i+H_i+1)/2), défaut `conduction_model='conservatif'` ; ancien calcul sous `'legacy'`. Revérifié par la doc : 0,0000 kWh en 48 h à U = 0 (contre +1,85 en `legacy`).

- **Constat** : `coef_diff_1 = λ·S/Hstr_1` (couche 1) mais la couche 2 cède `coef_diff_i·(T2−T1)` avec `coef_diff_i = λ·S/Hstr` ; Hstr_1 = 0,4 m, Hstr = 0,15 m (défauts). Les deux flux d'une même interface diffèrent : énergie créée ou détruite. Idem en bas (`coef_diff_N`).
- **Mesure** : U = 0, sans débit, après 2 h de charge à 70 °C : **+1,85 kWh en 48 h** (attendu 0). Au repos 60 → 12 °C, 72 h : moyenne 51,065 °C pour 51,281 (volume mélangé) ; avec λ = 0 : 51,393 (écart physique attendu, de signe opposé).
- **Proposition** : une seule conductance par interface, λ·S / ((H_i + H_{i+1})/2), appliquée avec des signes opposés aux deux couches.
- **Limite associée** : aucune correction d'inversion (haut 55,6 °C au-dessus de couches à 57,8 °C au repos).
- **Doc** : `002-thermodynamic_cycles/ballon_stratifie.rst` § validation_ballon_stratifie (consigne `lamda = 0` au repos).
- **Transmis** à loop-energysystemmodels.

## 2026-12-09 — `EchangeurCalandreDesignHEX` (ShellAndTubeDesignHEX.py) : Kern 1950 cité sans `cite()` et non détenu

- **Constat.** Les corrélations côté calandre (`h = 0,36 (λ/d_eq) Re^0,55 Pr^(1/3)`, frottement `exp(0,576 − 0,19 ln Re)`) sont attribuées à Kern, *Process Heat Transfer*, 1950, § 7, en commentaire seulement : aucune clé `kern` dans le registre, aucun appel `cite()`, et l'ouvrage n'est pas dans la bibliothèque (recherche du 09/12 dans les rubriques 200, 400 et 600).
- **Effet.** Invariant n° 1 non tenu ; le côté calandre ne peut pas être confronté à une source relue. La doc le déclare (page `echangeur_calandre`, encadré final).
- **À faire (lib).** Acquérir Kern 1950 ou une source secondaire détenue reprenant ces corrélations, puis ajouter la clé et les `cite()`.
- **Statut.** ouvert.

## 2026-12-09 — `test_SOFC_SOEC_Gicquel.py` : vérifications arithmétiques présentées comme reproductions

- **Fichier.** `test/ThermodynamicCycles/FuelCellSystem/test_SOFC_SOEC_Gicquel.py`.
- **Constat.** Le 23 % sur H₂ total est vérifié par `0.48 * 0.48` et le couplage SOFC + GT par `230/506` et `453/506` : aucun appel à la bibliothèque. `FuelCell` rend τ·ε = 21,12 % sur H₂ total. La puissance est comparée à « ~100 kW ± 3 », alors que Gicquel donne 101,16 kW (Table 18.1 p. 501) : le modèle rend 101,34 kW (+0,18 %). Script à `print()`, sans `assert` sur la plupart des contrôles.
- **Effet.** Le test laisse croire que la bibliothèque reproduit la cogénération SOFC + GT et le rendement de 23 %.
- **À faire (lib).** Comparer P_el à 101,16 kW ; supprimer ou requalifier les contrôles arithmétiques ; convertir en test `pytest`.
- **Statut.** ouvert.

## 2026-12-09 — `Carnot_Cycle_Analysis` : point au-delà de Carnot accepté sans alerte

- **Fichier.** `src/ThermodynamicCycles/Carnot_Cycle_Analysis.py` (`COP_Analysis`, `EER_Analysis`, `Efficiency_Analysis`, `add_machine`).
- **Constat.** Moran 2003 Ex. 6.1 p. 133-134 : rendement annoncé 0,41 entre 300 et 500 K, η_max 0,40, « the claim cannot be valid ». `Efficiency_Analysis.add_machine(..., eta=0.41)` l'enregistre avec `ratio_carnot = 1,025`, sans avertissement ni exception.
- **Effet.** Une mesure physiquement impossible (erreur de capteur, d'unité ou de base PCS/PCI) apparaît sur le tracé comme une machine « meilleure que Carnot ».
- **À faire (lib).** Lever une exception explicite (ou un avertissement nommé) quand le ratio dépasse 1 ; décision à prendre par la loop lib.
- **Statut.** ouvert.

## 2026-12-09 — `TranscriticalCO2.pression_optimale` : signes des éq. (13) et (15) de Liao 2000 mal recopiés — ✅ CORRIGÉ (lib 04f563fa, 09/12/2026 : 5 points exacts, page rétablie au cran 5)

- **Fichier.** `src/ThermodynamicCycles/Refrigeration/TranscriticalCO2.py` l. 81-92 ; test `test/ThermodynamicCycles/Refrigeration/test_transcritical_co2.py` (verrouille la valeur fausse, 2,778 × 40 + 9,34).
- **Source relue sur l'image.** Liao, Zhao & Jakobsen, Appl. Therm. Eng. 20 (2000), éq. (15) p. 840 : p_opt = (2,778 − 0,0157 te) tc + (0,381 te **− 9,34**) ; éq. (13) p. 839 : (2,7572 **+** 0,1304 te − 3,072 K/C)/(1 **+** 0,0538 te **+** 0,1606 K/C)·tc **−** (8,7946 **+** 0,02605 te − 105,48 K/C)/(1 **+** 0,05163 te **+** 0,2212 K/C). Fig. 10 : ≈ 102 bar à te 0, tc 40.
- **Mesure.** te 0 / tc 40 : 120,46 bar pour 101,78 (+18,4 %) ; te −5 / tc 35 : +21,1 % ; te 10 / tc 40 : +18,8 % ; éq. (13) te 10, K/C 0 : 143,46 pour 99,65 (+44 %) ; te 0, K/C 0,1 : −0,4 % (compensation).
- **Effet.** Pression de refoulement optimale d'un cycle CO₂ surestimée d'environ 19 bar : COP et dimensionnement faux.
- **À faire (lib).** Rétablir les signes, corriger le test (101,78 bar), ajouter un contrôle éq. (13) à K/C 0 ≈ éq. (15). Erreur de recopie avérée, pas un choix de modèle : pas d'option « legacy » nécessaire.
- **Statut.** ouvert, transmis à la loop lib.

## 2026-12-09 — `TurpeCalculator` : CTA d'une facture à cheval sur le 01/02/2026 au taux du dernier jour

- **Fichier.** `src/Facture/TURPE.py`, `calculate_euro_CTA` (l. 1295-1315) et `_mois_factures` (l. 334-358).
- **Constat (exécuté).** HTA CU_pf 250 kW, facture du 15/01 au 14/02/2026 (31 jours) : `facturation_fixe=None` → taux 15,00 % ; `"mois"` → 15,00 % ; `"jour"` → 18,80 % (moyenne jour par jour, 17 j à 21,93 % + 14 j à 15 %). Avec `None`, la facture de 28 à 31 jours est traitée « au mois » pour la CTA (appel `_mois_factures()` avec la composante par défaut "CG") et prend le taux de `facture.end`.
- **Pourquoi c'est un défaut.** Avec `None`, seuls CG et CC sont au douzième ; le soutirage fixe, qui pèse le plus dans l'assiette, reste au jour. Le taux appliqué à cette part n'a pas de raison d'être celui du dernier jour. Source de la règle de facturation de la CTA à cheval sur un changement de taux : non relue ici.
- **Attendu.** Soit une moyenne au jour pour la part proratisée au jour, soit une règle sourcée (facture réelle à cheval sur le 01/02/2026).
- **Doc.** Piège 6 de `010-achat-energie/contrat_electricite.rst`.

## 2026-12-09 — `Air_rho_hum` : constantes des gaz non sourcées (Ra = 287,66, Rv = 461), volume massique +0,22 %

**CORRIGÉ** (lib 52a74ab0, 09/12/2026) : éq. (28) d'ASHRAE 2021 par défaut (287,042 / 461,523) ; ancien calcul par `constantes_gaz="historique"`. Doc rejouée le même jour : 12 pages, sorties rafraîchies, v = 0,8962 pour 0,896.

- **Fichier.** `src/AHU/air_humide/air_humide.py`, `Air_rho_hum` l. 448-449.
- **Source relue.** ASHRAE Fundamentals 2021 SI, ch. 1, éq. (28) p. 1.10 : v = 0,287 042 (t + 273,15)(1 + 1,607 858 W)/p, soit R_da = 287,042 J/kg·K et R_w = R_da × 1,607 858 = 461,52.
- **Mesure (exécutée).** Example 1 p. 1.12 (40 °C sec, 20 °C humide) : volume massique tiré de `FreshAir` + `AirSensor` (débit volumique / débit d'air sec) 0,8982 m³/kg ; éq. (28) avec W du modèle 0,8962 ; publié 0,896 ; CoolProp `Vda` 0,8961. Écart +0,22 % = 287,66 / 287,042.
- **Effet.** Masse volumique sous-estimée de 0,2 % partout où elle sert : conversion m³/h → kg/s de `FreshAir`, débit volumique et débit normal de `AirSensor`, donc puissances des batteries aux débits volumiques. Faible, mais constante sans citation (invariant 1).
- **À faire (lib).** Prendre R_da = 287,042 et R_w = 461,524 (ou déléguer à CoolProp), avec `cite()` ; ancien calcul en option si des scènes en dépendent.
- **Statut.** ouvert, transmis à la loop lib.

## 2026-12-09 — `Heat_plate_exchanger.heat_transfer` annoncé en W, calculé en kW — ✅ CORRIGÉ (lib 3e760e1e, 09/12/2026 : commentaire en kW, valeurs inchangées)

- **Fichier.** `src/AHU/HeatRecovery/Heat_plate_exchanger.py` l. 49 (`# Transfert de chaleur (W)`), calcul l. 78 et 117 : `(Outlet1.h - Inlet1.h) * Inlet1.F_dry`, en kJ/kg × kg/s, donc en **kW**.
- **Preuve (exécutée).** ASHRAE HVAC S&E 2024, ch. 26, Example 5 p. 26.33-26.34 : 148 kW publiés, `heat_transfer` = 148,6.
- **Effet.** La doc FR écrivait « 53,5 W » pour 53,5 kW (corrigé côté doc). Un utilisateur qui lit le commentaire se trompe d'un facteur 1000.
- **À faire (lib).** Corriger le commentaire (kW) ; aucun changement de valeur.
- **Statut.** ouvert.

## 2026-12-09 — `Humidifier.df` : ligne `Q_th (kW)` divisée par 1000 — ✅ CORRIGÉ (lib 516db3e3, 09/12/2026 : df en kW, page rejouée)

- **Fichier.** `src/AHU/Humidification/Humidifier.py` l. 246 : `round(self.Q_th/1000, 3)` sous l'étiquette `'Q_th (kW)'` (l. 249), alors que `Q_th = (h_o − h_i) × F_dry` (l. 225) est déjà en kW.
- **Mesure (exécutée).** CTA d'air neuf de la doc (3 000 m³/h, 5 °C / 80 %, batterie à 20 °C, vapeur à 8 g/kg) : `HMD.Q_th` = 10,336 kW, `HMD.df` affiche `Q_th (kW) 0.01`.
- **Effet.** Le tableau d'un humidificateur vapeur annonce une puissance mille fois trop faible ; `HeatingCoil.df` affiche bien des kW (15,9), d'où une incohérence dans la même CTA.
- **À faire (lib).** Retirer `/1000` (ou renommer l'étiquette en MW, peu utile).
- **Statut.** ouvert, transmis à la loop lib.

## 2026-12-09 — `coefficients_elec.json` : aucune grille BT ≤ 36 kVA du 01/08/2021 au 31/07/2022

- **Fichier.** `src/Facture/coefficients_elec.json` (commit 32983a0a).
- **Constat (exécuté, annexe `grilles_turpe`).** Pour les 5 versions BT < 36 kVA (CU, CU4, MU4, MUDT, LU) et les 2 cadres, la grille TURPE 5 du 01/08/2020 s'arrête au 31/07/2021 et la suivante commence au 01/08/2022 (TURPE 6) : la première année du TURPE 6 (entré en vigueur le 01/08/2021) manque. Les autres domaines n'ont aucun trou.
- **Effet.** Toute facture BT ≤ 36 kVA d'août 2021 à juillet 2022 lève `GrilleTURPEIntrouvableError`.
- **À faire (lib).** Ajouter la grille TURPE 6 BT ≤ 36 kVA du 01/08/2021, relue dans la délibération de la CRE qui l'a fixée (référence non relue ici).
- **Statut.** ouvert, transmis à la loop lib.

## 2026-12-10 — `IPMVP.conformite_ipmvp` : statistique t comparée avec son signe

- **Fichier.** `src/IPMVP/IPMVP.py`, `conformite_ipmvp` : `float(x) >= stat_t_normale95`.
- **Constat (exécuté, page `007-ipmvp/exemples`).** Consommation décroissante avec la température extérieure : `stat_t_T_ext` = −180,5, déclaré non conforme. La règle est |t| > t(α/2, n−2) (Dodge, *The Concise Encyclopedia of Statistics*, 2009, p. 493).
- **Effet.** Toute variable explicative à effet négatif est rejetée, si significative soit-elle.
- **À faire (lib).** Comparer `abs(float(x))`.
- **Statut.** ouvert.

## 2026-12-10 — `IPMVP.regression_model` : `ddof` trop petit de 1 avec `imposed_intercept`

- **Constat (exécuté).** Écart déjà déclaré dans le code (« ÉCART CONNU, NON CORRIGÉ »), désormais chiffré contre une source : Dodge 2009 p. 496, régression par l'origine sur 12 points : ddof 11, s² = 1,8 ; le module donne ddof 10, s² = 1,976 (+10 %, `rmse` +5 %).
- **À faire (lib).** `ddof = n - p` quand la constante est imposée ; le cas de Dodge fait un test publié, la régression simple p. 494-495 et le ciment p. 460-461 (avec Y11 = 83,8, imprimé 83,9) aussi.
- **Statut.** ouvert.

## 2026-12-10 — `IPMVP.incertitude_savings` : erreur sur les coefficients du modèle omise

- **Constat (exécuté, page `007-ipmvp/mesure_economies`).** La précision vaut t·rmse·√m. La variance d'une prévision comporte aussi l'erreur d'estimation (Cornillon & Matzner-Løber, *Régression avec R*, 2011, éq. 1.7 p. 20), commune à tous les mois. Pour m mois : σ²·(m + sᵀ(XᵀX)⁻¹s), s = somme des lignes prédites (extension à la somme faite ici, pas lue dans le livre).
- **Effet.** Avec 57 mois de référence : ± 1 684 au lieu de 1 853 kWh sur 12 mois, ± 3 765 au lieu de 5 399 kWh sur 60 mois (43 % de plus). L'incertitude d'un contrat long est sous-estimée.
- **À faire (lib).** Option qui prend `X` de référence et de suivi ; ancien calcul conservé par défaut.
- **Statut.** ouvert.

## 2026-12-10 — `Facture.ATR_Transport_Distribution` : T4 au-delà de 500 MWh/j, option TP et grilles gaz fausses

- **Page.** `010-achat-energie/contrat_gaz`, section 4.5 (comparaison exécutée aux délibérations de la CRE).
- **Calcul T4.** Au-delà de 500 MWh/j, le tarif réduit est appliqué à toute la capacité. La CRE facture par tranches (2025-122 p. 10). À 501 MWh/j : 72 114 au lieu de 144 144 EUR/an de souscription.
- **Calcul TP.** Le coefficient de densité (1 ; 1,75 ; 3) du terme de distance n'existe pas (2025-122 p. 11).
- **Facture à cheval sur deux grilles.** Grille du premier jour appliquée à tout ; la CRE demande une répartition au nombre de jours (2025-122 p. 11).
- **Grilles ATRD.** 07/2025 : TP = grille de 2024, T4 > 500 à 143,94 au lieu de 144,00. 07/2023 : T1, T2 et TP saisis hors Rf. 07/2022 : aucune option exacte ; une seule grille couvre 07/2019 à 06/2023 alors que la CRE l'a fait évoluer chaque année. 07/2026 absente (2026-96 p. 19).
- **Stockage.** 04/2020 et 04/2021 à 0 (publié 78,63 et 185,11), 04/2022 à 139,07 (publié 261,08), 04/2026 absent (398,08) : 2026-63 p. 6.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-grilles-gaz-2026-12-10.md`.
- **Statut.** ouvert.

## 2026-12-10 — `Facture.SONALGAZ_Elec` : une taxe sur les produits énergétiques nulle est remplacée par 3 cDA/kWh

- **Page.** `010-achat-energie/guide_audit_facture`, section 10.3.7 et piège 9.
- **Constat.** `_calculate_taxe_produits_energetiques` remplace tout taux ≤ 0 par le défaut HTA. `EnergyBill.energy_products_tax_cDA_kWh = 0` est donc ignoré, alors que sa docstring réserve le défaut à `None`.
- **Mesuré.** Facture tarif 42 de février 2025 (test `test_sonalgaz_elec_pdf_250326094756_0001.py`), qui ne porte pas cette taxe : total 71 679,47 DA au lieu de 71 287,00 (+392,47). Exact avec `1e-9`.
- **Attendu.** `None` = défaut, 0 = pas de taxe ; défaut de `input_Facture` à `None` pour ne pas changer les factures existantes.
- **Non tranché.** TVA à 19 % sur tous les codes : vérifiée en HTA et haute pression, aucune source relue pour les ménages (codes 5x et 23).
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-sonalgaz-taxe-nulle-2026-12-10.md`.
- **Statut.** ouvert.

## 2026-12-10 — `Facture.HybridHeatDispatch.classify_periods` : la règle HTA du samedi n'est pas exprimable

- **Page.** `010-achat-energie/appoint_electrique_spot`.
- **Constat.** `weekend_off_peak` traite samedi et dimanche ensemble et la pointe est exclue le samedi : c'est la règle HTB. En HTA, seul le dimanche est entièrement en heures creuses et la pointe va du lundi au samedi (CRE 2025-78, p. 117 et 152). Les heures creuses ne peuvent pas non plus différer entre été et hiver (p. 119).
- **Mesuré.** Prix spot 2025, 1 MW : gain net de la souscription HCE seule 14 196 € avec la règle HTB, 7 488 € avec la règle HTA ; meilleure option 44 194 € contre 43 713 €.
- **Second point.** Le nœud 986 propose par défaut une accise de 22,50 €/MWh (tarif 02-07/2025) ; le tarif normal est de 26,58 de février à juillet 2026 et de 26,35 depuis août 2026 (`TURPE.ACCISE_TARIFS_NORMAUX`).
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-plages-hta-samedi-2026-12-10.md`.
- **Statut.** ouvert ; la page fournit sa propre fonction `plages_hta`.

## 2026-12-10 — `CEE` : pourcentages acceptés comme des fractions, erreur interne sur IND-UT-135

- **Page.** `011-cee/industrie`.
- **Constat 1.** `IND_UT_133(taux_freinage=30)` rend 41 625 MWh cumac au lieu de 416,25 : la fiche A28.1 prend 0,05 pour 5 %. Aucune borne. Le guide lui-même s'y était trompé. Même absence de borne sur `rendement` dans IND-UT-138 et IND-UT-139.
- **Constat 2.** `IND_UT_135` avec une consigne hors de 12-21 °C lève `UnboundLocalError` au lieu d'un message.
- **Attendu.** `ValueError` nommée si la fraction est hors de 0-1 et si la consigne sort de la plage de la fiche.
- **Par ailleurs.** 417 montants des 32 fiches industrielles comparés à leur section 5 : aucun écart.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-cee-bornes-2026-12-10.md`.
- **Statut.** en partie corrigé (VB23, lib `e2fff3ce`), vérifié le 2026-12-10 : `taux_freinage` hors de 0-1 refusé. Restent : `rendement` sans borne dans IND-UT-138 et 139 (40 pour 0,40 : 844 506 MWh cumac au lieu de 4 947), `UnboundLocalError` d'IND-UT-135.

## 2026-12-10 — `CEE.BAT_TH_116` : colonne ECS d'une rédaction remplacée avant son entrée en vigueur

- **Page.** `011-cee/tertiaire`.
- **Constat.** Le code suit la fiche A62.6 du JO du 30/08/2024. L'arrêté du 24/10/2024 (JO du 16/11/2024) l'a remplacée sous le même numéro, avec une autre colonne ECS.
- **Mesuré.** kWh cumac/m², classe A, code puis fiche : enseignement 82 / 30, commerces 30 / 32, hôtellerie 32 / 87, santé 87 / 82. Classe B : 38 / 13, 13 / 14, 14 / 40, 40 / 38. Bureaux et autres usages exacts.
- **Second point.** `BAT_TH_111(taux_couverture=0.5)` accepté pour 50 % : volume divisé par 100.
- **Par ailleurs.** 1 460 montants des 53 autres fiches tertiaires : aucun écart.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-cee-gtb-ecs-2026-12-10.md`.
- **Statut.** corrigé (VB23, lib `e2fff3ce`), vérifié le 2026-12-10 : 1 598 montants sur 1 598 ; taux en fraction refusé. Fonction `gtb` retirée de la page.

## 2026-12-10 — `CEE` résidentiel : « non » lu comme « oui », taux en fraction, version de BAR-TH-174/175

- **Page.** `011-cee/residentiel`.
- **Constat 1.** `BAR_TH_122(avec_bar_th_150="non")` vaut `True` : 434,7 MWh cumac au lieu de 652,0. L'exemple du guide s'y était trompé. Même défaut sur `BAT_TH_158(rooftop="non")`.
- **Constat 2.** `BAR_TH_102(taux_couverture=0.5)` accepté pour 50 % : volume divisé par 100.
- **Constat 3.** BAR-TH-174 et 175 : avertissement « le montant peut être faux » depuis le 01/09/2026, alors que la version A86.4 porte les mêmes montants.
- **Constat 4.** `BAR_TH_141` ignore `puissance_frigorifique` si `puissance_btu` est donné, même incohérent.
- **Par ailleurs.** 1 287 montants des 56 fiches résidentielles : aucun écart.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-cee-residentiel-2026-12-10.md`.
- **Statut.** constat 2 corrigé (VB23, lib `e2fff3ce`). Constats 1, 3 et 4 ouverts : 1 et 3 rejoués le 2026-12-10, inchangés.

## 2026-12-10 — `CEE` : 27 fiches supprimées encore applicables, saisies des fiches transport

- **Pages.** `011-cee/date_validite`, `011-cee/reseaux_transport`.
- **Constat 1.** Arrêté du 26/10/2026 (JO du 28) : 27 fiches supprimées le 29/10/2026. `validite_fiche` les dit toutes applicables au 10/12/2026 et `calcul_CEE` rend un volume sans alerte.
- **Constat 2.** `TRA_EQ_114` et `117` acceptent une masse en kg (1500) dans `masse_ordre_marche_t` : 172 600 au lieu de 116 000.
- **Constat 3.** `TRA_EQ_119(concentration=1000)` accepté : volume un million de fois trop petit.
- **Constat 4.** `TRA_EQ_101` et `107` : `UnboundLocalError` sur un texte inconnu.
- **Par ailleurs.** 1 542 montants des 47 fiches réseaux et transport : aucun écart.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-cee-suppressions-2026-12-10.md`.
- **Statut.** corrigé par la bibliothèque (VB25, `a242e1f5`, PyPI 202612100005), vérifié le 10/12/2026 ; pages 011-cee reprises.

## 2026-12-10 — `CEE` : barème AGRI-TH-108 périmé depuis le 29/10/2026, BAR-TH-159 et BAR-TH-168 supprimées

- **Pages.** `011-cee/agriculture`, `011-cee/date_validite`.
- **Constat 1.** AGRI-TH-108 a un nouveau barème (arrêté du 26/10/2026). Pour 500 kW, COP 4,1, 20 000 m² maraîchers : 7 800 MWh cumac rendus sans alerte, 28 000 attendus.
- **Constat 2.** BAR-TH-168 (supprimée le 04/11/2026) et BAR-TH-159 (le 25/11/2026) sont encore dites applicables. Total : 29 fiches.
- **Constat 3.** Bonifications modifiées au 16/11/2026 (arrêté du 05/11/2026) : non comparées.
- **Par ailleurs.** 93 montants des 25 fiches agricoles au 28/09/2026 : aucun écart.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-cee-automne-2026-2026-12-10.md`.
- **Statut.** corrigé (VB25, VB26, lib `3ab46a30`), vérifié le 2026-12-10 : AGRI-TH-108, 66 cas sans écart avec `pac_serre`, retirée du guide ; bonifications résidentielles, 36 coefficients sur 36 identiques au texte consolidé (AIDA). Reste : bonifications du transport non codées (VB50).

## 2026-12-10 — Chambre froide tout-ou-rien : démarrages sous-estimés de 19 % au pas par défaut

- **Page.** `013-simulation-temporelle/chambre_froide`.
- **Constat.** Pas de 30 s, bande de 1 K : 10,0 démarrages/h pour 12,33 exacts. Énergie et temps de marche justes. `RefrigerationBangBang` accepte aussi des seuils inversés.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-chambre-froide-pas-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB27, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## 2026-12-10 — `TimeSeriesTable` : heure d'hiver perdue, prix et débits additionnés

- **Page.** `013-simulation-temporelle/series_chronologiques`.
- **Constat 1.** Horodatages en double supprimés sans message : 24 kWh pour 25 le 25/10/2026 en heure locale.
- **Constat 2.** Dates texte à décalages mêlés : erreur brute de pandas.
- **Constat 3.** Somme par défaut pour `prix_EUR_MWh`, `debit_m3h`, `conso_kW`, `temp_drain_C`.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-timeseries-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB28, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## 2026-12-10 — PyqtSimulator : « 7,5 » devient 0 sans message

- **Page.** `013-simulation-temporelle/signaux_operations`.
- **Constat 1.** `CalcNode.num` ne lit pas la virgule décimale et rend 0 ; le nœud n'est pas en erreur. Vérifié sur Constante, Échelon et Source (température).
- **Constat 2.** La simulation temporelle prend une autre valeur (1) pour la même saisie.
- **Constat 3.** Substract et Mélangeur acceptent deux fluides différents.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-saisie-virgule-2026-12-10.md`.
- **Statut.** corrigé (VB29, lib `386961fc`, version 202612100003) ; page reprise le 10/12/2026. VB44 (liste illisible) corrigé aussi : lib `05a67e64`, version 202612100004, page reprise.

## 2026-12-10 — Batteries de CTA : `CoolingCoil` humidifie l'air, `HeatingCoilNUT` faux par défaut

- **Page.** `003-ahu_modules/batteries`.
- **Constat 1.** `CoolingCoil`, air plus sec que `w_target` : 7,26 g/kg en entrée, 7,72 en sortie ; 16,4 °C pour une consigne de 18. `Eff` négative dans le cas sensible.
- **Constat 2.** `HeatingCoilNUT` par défaut : −12,7 % sur Çengel 2015 ex. 11-6, −20 % sur l'exemple du guide. Juste avec `arrangement` et `cp_water_model`.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-batteries-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ : constat 1 (VB30, `78c6d297`), constat 2 (`1443c4e2`, 202612230630). Page rejouée.

## 2026-12-10 — Récupérateurs d'air : `T_efficiency` écrasée par `calculate()`

- **Pages.** `003-ahu_modules/composant_recuperateur_roue`, `composant_recuperateur_plaques`.
- **Constat 1.** L'efficacité réduite par `T_target` reste en mémoire : à −5 °C, après un calcul à 12 °C, 58,7 kW au lieu de 113,2 (roue), 37,1 au lieu de 71,5 (plaques).
- **Constat 2.** Roue : air rejeté à 112 % HR à −15 °C, 140 % à −20 °C, sans message.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-recuperateurs-2026-12-10.md`.
- **Statut.** ouvert. Après correction : reprendre les pièges des deux pages et le contrôle de la roue.

## 2026-12-10 — `GroupeFroidChargePartielle` : froid rendu supérieur à la capacité

- **Page.** `002-thermodynamic_cycles/groupe_froid_charge_partielle`.
- **Constat.** Capacité 1 000 kW, demande 1 300 kW : `q_froid_kW` = 1 300 et compresseur à 260 kW (200 au nominal), malgré l'avertissement et `plr` = 1.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-charge-partielle-2026-12-10.md`.
- **Statut.** ouvert. Après correction : retirer l'avertissement de la page, rejouer les cas limites.

## 2026-12-10 — Échangeurs segmentés : flux faux quand le maillage est doublé

- **Page.** `002-thermodynamic_cycles/echangeur_tubes_segmentes`.
- **Constat.** `SegmentedTubeEvaporator._h_interieur` calcule le flux avec `self.N`, même quand `N_used` est plus grand. Évaporateur de 6 m, 10 cellules au final : échange maximal 2 936 W/(m².K) depuis N = 5, 3 469 depuis N = 10.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-echangeurs-segmentes-2026-12-10.md`.
- **Statut.** ouvert. Après correction : retirer le dernier piège, rejouer le contrôle.

## 2026-12-10 — `HeadLossCurveElement` : courbe décroissante ou négative acceptée

- **Page.** `004-hydraulic/vannes_regulation_reseau`.
- **Constat.** Pertes `[20, 5, 0]` ou `[0, -5, -20]` acceptées sans message ; les valeurs négatives donnent le même débit que les positives (23,6 m³/h sur le réseau de la page).
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-courbe-de-perte-2026-12-10.md`. Mineur.
- **Statut.** ✅ CORRIGÉ (VB34, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## 2026-12-10 — `PlateGeometry` : cotes de l'ondulation non contrôlées

- **Page.** `002-thermodynamic_cycles/echangeur_plaques`.
- **Constat.** Amplitude négative acceptée : `UA` de −43,8 kW/K, eau froide sortie à 83,5 °C pour une eau chaude à 80 °C. Longueur d'onde nulle : `ZeroDivisionError`. Épaisseur négative acceptée. Cotes en millimètres : 1,1 kW au lieu de 219,5, sans message.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-plaques-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB35, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## 2026-12-10 — `ReseauTransitoire.avancer` : `fraction_tau` non contrôlé

- **Page.** `001-heat_transfer/reseau_transitoire`.
- **Constat.** `fraction_tau` négatif : l'état est rendu inchangé, sans message. À 3 : 2,6·10¹¹ °C, sans message. À 0 : `OverflowError`.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-reseau-transitoire-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB36, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## 2026-12-10 — `CondensationCalandreDesign` : encrassement ignoré, formules de tube en calandre

- **Page.** `002-thermodynamic_cycles/condenseur_calandre`.
- **Constat.** 1) `geo.fouling_resistance` sans effet : `U` = 966 W/m².K avec 0 comme avec 1,8·10⁻⁴ m².K/W. 2) Shah 2009 et Cavallini 2006 valent pour une condensation dans un tube ; la classe les applique autour d'un faisceau. 3) `puissance` ne dépend pas de la surface d'échange.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-condenseur-calandre-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB37, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## 2026-12-10 — `ConvectionDOE2` : une fraction de pluie pèse beaucoup trop

- **Page.** `001-heat_transfer/convection_vent`.
- **Constat.** Mur isolé, 4 m/s : 6 449 kWh/an sec, 6 597 avec une heure de pluie sur dix, 7 778 avec `pluie = 0.1` à chaque heure, pour la même durée. La température équivalente est pondérée par les conductances (1 000 W/m².K mouillé), pas par la durée.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-pluie-convection-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB38, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## 2026-12-10 — Absorption à l'ammoniac : vapeur du générateur saturée au lieu de surchauffée

- **Page.** `002-thermodynamic_cycles/absorption_froid_negatif`.
- **Constat 1.** `Desorber` prend `pair.h_vap(T_gen)`, vapeur saturée à T_gen (62 bar à 100 °C), au lieu de la vapeur à T_gen et P_cond. NH3-LiNO3, 100/30/25/−5 °C : 1 237 contre 1 478 kJ/kg, COP 0,708 au lieu de 0,614. Sans effet sensible pour LiBr-H2O.
- **Constat 2.** `Desorber` accepte un générateur trop froid : débit de vapeur négatif, sans erreur.
- **Constat 3.** `get_pair("NH3-LiNO3")` rend le modèle de Raoult : 11,9 % de NH3 pour 53,5 % publiés. Cristallisation jamais contrôlée. LiBr-H2O accepte un évaporateur à −5 °C.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-absorption-ammoniac-2026-12-10.md`.
- **Statut.** ouvert. Après correction : rejouer la page (premier piège, « Cas limites refusés »), `froid_absorption` et la page de scène Sun 1998.

## 2026-12-10 — `TwoStreamPinchBalanceHEX` : pincement entre deux points, entrées non contrôlées

- **Page.** `002-thermodynamic_cycles/echangeur_pincement`.
- **Constat 1.** Le point de rosée ou de bulle n'est pas un point du profil : puissance surestimée de 9,6 % avec 10 points, 0,8 % avec 40 (défaut), 0,3 % avec 100.
- **Constat 2.** `U` négatif accepté (surface négative) ; `pinch` négatif : « math domain error ».
- **Constat 3.** `TwoStreamPinchConstrainedDesignHEX` accepte un fluide qui condense : 23,4 kW au lieu de 92, sans avertir.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-pincement-2026-12-10.md`.
- **Statut.** ouvert. Après correction : rejouer « Cas limites » et le piège `n_segments`.

## 2026-12-10 — `Signals.dynamics` : entrées non contrôlées

- **Page.** `013-simulation-temporelle/retards_mesure`.
- **Constat.** `FirstOrderLag(tau_s < 0)` et `PlugFlowDelay(volume_m3 < 0)` suppriment le retard sans avertir. Un débit négatif est traité comme nul. Un seul `nan` contamine toutes les sorties suivantes de `FirstOrderLag`.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-retards-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB41, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## 2026-12-10 — Paquet PyPI : l'interface ne démarre pas (PRIORITAIRE)

- **Pages.** `quickstart`, `gui_tools`, `002-thermodynamic_cycles/groupe_froid_charge_partielle`, `chiller`.
- **Constat.** `ThermodynamicCycles/ChillerPerf` n'a pas de `__init__.py` : `find_packages` l'oublie. `PyqtSimulator` l'importe et s'arrête sur `ModuleNotFoundError`. Touchées : les 18 versions publiées du 03/12 au 09/12/2026, jusqu'à `202612090014`. Dernière bonne : `202611160001`.
- **Vérifié.** Dossier et `__init__.py` vide ajoutés à une copie du paquet : l'interface se charge, 185 éléments.
- **Constat 2.** Numéros à 11 et 12 chiffres mélangés : `20261209003` est plus petit que `202611160001` pour pip, qui l'ignore.
- **Constat 3.** `Compressor.calculate()` sans liaison ou sans `HP_bar`/`Tcond_degC` : erreur CoolProp illisible au lieu de `MissingInputError`.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-paquet-pypi-2026-12-10.md`.
- **Statut.** constat 1 corrigé (lib `5e3b4f6d`, paquet `202612100002`), vérifié le 2026-12-10 sur le paquet téléchargé : interface chargée, 185 éléments ; avertissements retirés. Constat 3 ouvert (VB43).

## 2026-12-10 — `TurpeCalculator` : puissances souscrites décroissantes acceptées

- **Pages.** `010-achat-energie/exemples/*` (HTA et BT > 36 kVA).
- **Constat.** Le TURPE impose P(i+1) ≥ P(i) (brochure Enedis au 01/08/2026, p. 10 et 15). 80 puis 60 kVA est accepté, part fixe trop basse, sans message.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-turpe-puissances-2026-12-10.md`.
- **Statut.** ouvert, priorité moyenne. Après correction : reprendre le piège « Puissances croissantes ».

## 2026-12-10 — `TAValveOptim` : vanne principale arrondie du mauvais côté

- **Page.** `004-hydraulic/equilibrage_reseau`.
- **Constat.** Les tours de la vanne principale sont arrondis au plus proche. Si l'arrondi la ferme, le circuit défavorisé passe sous sa perte minimale : message « pression insuffisante » et méthode `proportional` sur un réseau équilibré à 0,7 %.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-vanne-principale-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB46, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## 2026-12-10 — Interface : trois exemples livrés en échec, valeurs absurdes « convergées »

- **Page.** `gui_tools` (pièges) et les trois pages de scène concernées.
- **Constat 1.** Le nœud Sortie demande la pression critique d'un mélange de gaz, que CoolProp refuse : les deux scènes d'air comprimé s'affichent en échec.
- **Constat 2.** Deux `PortElectrique` de mêmes valeurs sont comparés par identité : « Non convergé » sur l'autoconsommation avec batterie.
- **Constat 3.** Détendeur à 25 bar après un condenseur à 18,7 bar, compresseur de rendement 1,6 : acceptés, statut `converged`.
- **Constat 4.** L'infobulle cite un bouton « Simuler (réseau nodal) » qui n'existe plus.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-interface-statuts-2026-12-10.md`.
- **Statut.** corrigé (lib `16ffdad0`), vérifié le 2026-12-10 : 117 scènes rejouées, 1 seule non convergée (compresseur à vitesse variable, attendu en calcul figé). `gui_tools` mis à jour.
- **Reste ouvert.** Le nouveau message conseille « Simulation temporelle ». Sur cette scène, ce menu échoue (« type de composant non traduit : legacy.opcode.90 »), car il ne traite que les réseaux hydrauliques. La bonne commande est « Simuler la scène sur toute la série », dans le nœud *Séries chronologiques*. Sous-refroidissement de −5 K au condenseur toujours accepté (`converged`). → Message corrigé par lib `eea339dd`, annoncé par la loop bibliothèque, non rejoué ici.

## 2026-12-10 — `FlashTankDynamique` : le port de purge publie la capacité, pas le débit purgé

- **Page.** Les deux scènes d'air comprimé (`interface/scenes`), piège écrit dans `tools/scenes_exemple.py`.
- **Constat.** Scène tout-ou-rien, pas 5 : compresseur 0,05 kg/s, `purge_flow` 0,00066 kg/s, mais `Drain.F` = 1,0 kg/s. Le nœud Sortie affiche 3 600 kg/h. Un composant branché sur la purge recevrait 1 500 fois trop de condensat.
- **Attendu.** `Drain.F = purge_flow`.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-purge-ballon-2026-12-10.md`.
- **Statut.** corrigé (VB51, `70dcbb53`, 202612100010) ; piège retiré, deux pages refaites le 2026-12-10.

## 2026-12-10 — Scène livrée « Volume de batiment - CTA et echangeur EC » : ne calcule rien, dite convergée

- **Page.** `interface/scenes/volume_de_batiment_cta_et_echangeur_ec`.
- **Constat.** La scène n'a plus que 3 nœuds sur 11 (remplacée par `33e40c78`, commit sur les références de chaudières). Le fil de signal n'a pas de voie affectée : aucun besoin calculé, statut `converged`.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-scene-volume-batiment-2026-12-10.md`.
- **Statut.** corrigé (VB52, `d2c8e388`, 202612100009) ; page refaite le 2026-12-10.

## 2026-12-10 — `SuddenContraction` / `SuddenExpansion` : correction de rugosité automatique jamais appliquée

- **Pages.** `004-hydraulic/reduction_section`, `004-hydraulic/elargissement_section`.
- **Constat.** Avec la corrélation par défaut, `Re_large` / `Re_small` reste à `None`. `apply_handbook_corrections = True` sans facteur ne change donc pas ζ, quel que soit le Reynolds. Les six autres modèles qui ont l'option appliquent bien × 1,1 au-delà de 40 000.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-corrections-rugosite-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB54, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## 2026-12-10 — `HEX.PlateHeatExchanger` : facteur de frottement contraire à l'article cité

- **Page.** `002-thermodynamic_cycles/echangeur_plaques` (piège exécuté).
- **Constat.** Le module cite l'équation 18 de Martin (1996), mais rend 1/(…) au lieu de 1/(…)², et emploie d'autres lois que les équations 6 à 10. À Re = 2 000 : 0,51 / 0,42 / 0,32 à 30 / 45 / 60°, contre 0,44 / 0,88 / 1,98 par `PlateVDI` et 0,94 mesuré à 45°. Les tests figent la mauvaise tendance.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-frottement-plaques-martin-2026-12-10.md`.
- **Statut.** ✅ corrigé (VB53, `84511437`, version 202612100011) : 0,44 / 0,88 / 1,98, comme `PlateVDI`. Piège retiré de la page.

## 2026-12-10 — Nœud « Volume de bâtiment » : air raccordé mais en erreur, besoin calculé sans ventilation

- **Page.** `interface/scenes/volume_de_batiment_cta_et_echangeur_ec`.
- **Constat.** Vanne à 10 % : la batterie est en erreur. Le volume affiche « ok » et 0,625 kW, moins que les 0,850 kW de la scène livrée, car il se calcule sans air neuf. La scène est bien en échec.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-volume-air-en-erreur-2026-12-10.md`.
- **Statut.** corrigé (VB55, `49fad608`, 202612100010), rejoué : vanne à 10 %, aucun besoin affiché. Page refaite le 2026-12-10.

## 2026-12-10 — `FreshAir.P` ignoré : CTA en altitude calculée au niveau de la mer

- **Pages.** `003-ahu_modules/cta_air_neuf`, `003-ahu_modules/composant_air_neuf`.
- **Constat 1.** `calculate()` remplace `P` par `Inlet.P`, toujours à 101 325 Pa. À 84 556 Pa : 16,0 kW au lieu de 13,3 et 13,9 kg/h de vapeur au lieu de 8,9. Avec `Inlet.P`, le calcul est juste (CoolProp : 13,34 kW et 8,84 kg/h).
- **Constat 2.** Nœud « Air Supply » : la pression corrige le débit massique, mais ni l'humidité absolue ni l'enthalpie.
- **Constat 3.** `Humidifier` : saturation calculée avec P = 101 325 Pa en dur. À 84 556 Pa, 16 g/kg est refusé (« HR = 103,9 % ») alors que l'air serait à environ 86 %.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-pression-air-neuf-2026-12-10.md`.
- **Statut.** corrigé (VB58, `dacad1d7`, 202612230530), rejoué : 0,875 kg/s, 13,3 kW et 8,9 kg/h par `P` comme par `Inlet.P`. Pages refaites le 2026-12-23.

## 2026-12-10 — CTA : réglages acceptés mais sans effet

- **Pages.** `003-ahu_modules/batteries`, `composant_humidificateur`, `generic_ahu`.
- **Constat 1.** `AirRecoveryAHU` : un `exchange_type` inconnu avec `heat_exchanger=True` donne un calcul sans récupérateur, sans message (batterie chaude 84,7 kW au lieu de 22,0). Une clé de `config` inconnue est acceptée.
- **Constat 2.** `CoolingCoil.T_target` vaut 0 °C par défaut : air à 28 °C et 32 %, sortie à 0,4 °C et 144 % d'humidité.
- **Constat 3.** Jamais lus : `CoolingCoil.Déshutype`, `CoolingCoil_Tc.Déshutype`, `CoolingCoil_Tc.w_target`, `Humidifier.RH_out_target`.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-reglages-sans-effet-cta-2026-12-10.md`.
- **Statut.** Constat 1 ✅ CORRIGÉ (`1443c4e2`, 202612230630) (VB59), `RH_out_target` retiré de l'interface. Constat 2 : `CoolingCoil` avertit seulement. `Déshutype` reste sans effet.

## 2026-12-10 — `Frost.FrostedFinnedTubeHEX` : frigoporteur sans effet, résultat dépendant du pas de temps

- **Page.** `002-thermodynamic_cycles/condenseur_evaporateur`.
- **Constat 1.** Paroi déduite de la surface du givre, pas du frigoporteur : `m_ref` de 0,05 à 5 kg/s ou frigoporteur à +20 °C à mi-parcours, même résultat (3 395 W, 941 g).
- **Constat 2.** Givrage de 30 min : 941 g au pas de 60 s, 802 à 10 s, 432 à 1 s (surface à +3,9 °C).
- **Constat 3.** `P_air` et `n_substeps_frost` jamais lus. `fluid_ref` inconnu, ou eau à −40 °C : saumure de repli sans message.
- **Demande.** `EnergySystemModels/sprint/demande-loop-doc-fr-echangeur-givrant-2026-12-10.md`.
- **Statut.** ✅ corrigé le 10/12/2026 (VB57, `7d31b842`, PyPI 202612100012). Section refaite, mentions « déconseillé » levées (it. 170). Reste : surface du givre −1,1 K après 1 h sur la figure 2.41, non expliqué.

## ThermodynamicCycles.Pump : second `calculate()` refusé en mode courbe, NPSH à l'ancienne température (relevé le 2026-12-10)

- **Statut.** ouvert, demande `sprint/demande-loop-doc-fr-pompe-second-calcul-2026-12-10.md`.
- `X_F`, `Y_hmt`, `Y_eta` prennent une dimension de plus à chaque calcul : le second lève « Found array with dim 3 », avec ou sans courbe saisie, avec ou sans pression de refoulement.
- `compute_npsh()` lit `Ti_degC` du dernier calcul : changer `Inlet.h` ne change pas le NPSH disponible, sans message.
- Traitement dans le guide : « Pièges du NPSH » de `002-thermodynamic_cycles/pompe.rst`.

## Objet recalculé : l'ancien résultat repris comme une saisie (relevé le 2026-12-10)

- **Statut.** ✅ corrigé le 10/12/2026 (VB61, `07945585`, PyPI 202612100013), vérifié (52 tests rejoués, compresseur et coude). Neuf vannes et raccords corrigés aussi (VB62, `cf9e3a8c`, PyPI 202612100014), vérifié (26 tests rejoués). Avant VB62 : neuf vannes et raccords (`BallValve`, `ButterflyValve`, `CheckValve`, `DarbyMethod3K`, `GateValve`, `GeneralValve`, `GlobeValve`, `HooperMethod2K`, `Orifice`) : `Inlet.P` modifiée au second calcul, `delta_P` juste. Demande `sprint/demande-loop-doc-fr-objet-recalcule-2026-12-10.md`.
- `Compressor` : `HP_bar` de 20 à 10 bar sur le même objet, 5,53 kW au lieu de 3,51 ; `Tcond_degC` de 40 à 60 °C, pression inchangée. `ReverseOsmosis`, `AmmoniaWater`, `BoreholeHeatExchanger`, `TwoStreamSteadyHEX` (`lmtd_inverse`) : même mécanisme, mesuré.
- Traitement dans le guide : règle dans `quickstart.rst`, démonstration dans `compressor.rst`, renvois dans `geothermie_solaire`, `froid_absorption`, `dessalement_evaporation`, `echangeurs`.
- Mesuré ensuite (it. 167) : `EchangeurCalandreDesignHEX` (`pas_tubes`), `AirCoolerDesignHEX` (`d_vent`), `FanSystemEffect` (`l_over_Le`), `Combustor_cantera` (`AIR_EXCESS`), `MultiEffectEvaporator` (`x_in`, port solution).
- `CurvedBend` : `R_0` vide figé à 20 mm par le calcul que lance le raccordement, donc **faux dès le premier calcul** (DN100 : 512,6 Pa au lieu de 52,4 ; `out_of_domain` à `True`).
- Guide repris à l'it. 175 : `compresseur_reutilise` rejoué, mises en garde retirées de huit pages. It. 177 : vannes retirées de la règle de `quickstart.rst`.

## `FlashTank.MulticomponentFlash` — flash non convergé rendu sans avertir, gaz nommé « liquid » (2026-12-10)

- **Convergence.** `calculate` sort de la boucle à `max_iter=50` sans erreur ni statut. CH4 0,75 / C3H8 0,25, PR, 270 K : à 98 bar Psi = 0,5426 au lieu de 0,5320 (437 itérations) ; à 101 bar Psi = 0,527 alors que le mélange est monophasique.
- **Phase.** `stability_test` nomme « liquid » tout mélange dont la cubique n'a qu'une racine : gaz naturel à 20 °C et 1 bar (Z = 0,997 ; 0,8 kg/m³).
- **Contournement écrit.** `melangeur_flash_stockage`, pièges : `stability_check = True`, `max_iter=2000`, phase à ne pas lire.
- **Demande.** `sprint/demande-loop-doc-fr-flash-convergence-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB63, `1443c4e2`, 202612230630) : `converged` et `residual` publiés, refus sans point fixe, phase nommée ou `None`. Pages rejouées.

## `Combustion.CyclingLosses` — la chaudière simulée en tout-ou-rien ne redémarre pas (2026-12-10)

- **Constat 1.** `regulation_pid = False` : `livree` tend vers `p_min` sans l'atteindre, le test `livree >= p_min` n'est vrai que par arrondi, après 37 pas de 60 s à `inertie_s = 60` ; jamais en 200 min à 120 s (défaut).
- **Constat 2.** Demande entre 0 et `p_min` : chaudière arrêtée tout du long, aucun cycle compté, chaleur non fournie comptée utile.
- **Constat 3.** `calculate()` avec `profil_demande` garde `charge_moyenne_kW` : 77,95 % (charge par défaut) contre 78,78 % par `simuler_profil()`.
- **Constat 4.** PID, pas de 60 s et `inertie_s` de 1 à 30 s : oscillation, jusqu'à 101 démarrages sur un palier à 90 %.
- **Guide corrigé.** `pertes_cycle` concluait à tort à +0,45 point pour le PID.
- **Demande.** `sprint/demande-loop-doc-fr-cyclage-chaudiere-2026-12-10.md`.
- **Statut.** ouvert. Après correction : rejouer « Mode simulation », retirer l'avertissement.

## `Hydraulic.StraightPipe` — pression de sortie gardée au second calcul ; options muettes avec `heat_loss` (2026-12-10)

- **Constat 1.** Même défaut que les neuf vannes de VB62. 500 m de DN100, eau à 20 °C, 8 kg/s, 5 bar : `L` saisie avant `Fluid_connect`, sortie à 4,54 bar ; saisie après, sortie à 4,92 et `Inlet.P` portée à 5,39. Idem quand `L` passe de 100 à 500 m sur le même objet. `delta_P` juste.
- **Constat 2.** `heat_loss=True` ignore sans message `include_static_head` (colonne de 20 m : 1,9 bar de trop), `transport_delay` et `transport_delay_s` (reste `None`) ; `df` reste vide.
- **Traitement dans le guide.** `perte_pression_lineaire` (pièges, section `conduite_eau_isolee`), règle de `quickstart`.
- **Demande.** `sprint/demande-loop-doc-fr-tuyau-recalcul-deperditions-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB65, `c947b3f6`, version 202612100015). Vérifié : sortie à 4,54 bar dans les deux ordres et après changement de `L` ; colonne de 20 m à 3,08 bar avec ou sans `heat_loss` ; `transport_delay` refusé avec `heat_loss`. Guide repris.

## `ReverseOsmosis` — saumure non contrôlée, unité du flux de sel (2026-12-10)

- **Constat 1.** `dP_bar` n'est comparé qu'à la pression osmotique de l'alimentation. 35 g/L, 65 bar, conversion 60 % : 3,45 kWh/m³ rendus sans message, alors que la saumure (87 g/L) demande 74 bar.
- **Constat 2.** `Js_flux` = `B_perm` × (g/L) / 1000 : mille fois trop petit en kg/(m²·s), unité non dite.
- **Constat 3.** van't Hoff idéal : 29,7 bar à 35 g/L contre 25,4 (Stoughton et Lietzke, cité par Seader 2011 p. 532).
- **Traitement dans le guide.** `dessalement_evaporation`, sections `osmose_conversion` et `validation_osmose_inverse`.
- **Demande.** `sprint/demande-loop-doc-fr-osmose-inverse-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB67, `1443c4e2`, 202612230630) : Saumure calculée et contrôlée, `Js_flux` en kg/(m²·s), deux lois de pression osmotique en option. Pages rejouées.

## `HEX.AirCoolerDesignHEX` — l'hiver compté deux fois dans les ventilateurs, par défaut (2026-12-10)

- **Constat.** `airflow_reference_degC = None` ramène le débit à `TminAmb`, puis la puissance est encore multipliée par (273,15 + Ti_air) / (273,15 + TminAmb). Feidt, BE 8 940, éq. 23 et 27 : débit à 20 °C, hiver une seule fois.
- **Effet.** Eau 20 kg/s, 85 → 45 °C, air à 30 °C, hiver à 5 °C : moteurs de 20 kW au lieu de 15. Exemple de Feidt : 99,7 m³/s au lieu de 94,6.
- **Traitement dans le guide.** `aerorefrigerant`, section `aerorefrigerant_ventilateurs` : saisir 20.
- **Demande.** `sprint/demande-loop-doc-fr-aerorefrigerant-ventilateur-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB68, `1443c4e2`, 202612230630) : référence 20 °C par défaut, ancien calcul avec `None`. Pages rejouées.

## `FluidPort` — 73 fluides CoolProp sur 135 refusés faute de conductivité thermique (2026-12-10)

- **Constat.** `calculate_properties` appelle `ThermoPropsSI('L', …)` sans repli : « Thermal conductivity model is not available ». Le fluide est refusé même pour un cycle, qui n'en a pas besoin.
- **Concernés.** R1233zd(E), R1336mzz(Z) et (E), R1234ze(Z), R1224yd(Z), R365mfc, SES36, Novec 649, siloxanes (MM, MDM, D4, D5), CO, H2S, éthylène…
- **Traitement dans le guide.** `compressor`, section `compresseur_fluide_sec` : fluides nommés, calcul par CoolProp seul.
- **Demande.** `sprint/demande-loop-doc-fr-fluides-sans-conductivite-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB66, `1a7c5aee`). Vérifié : 16 tests de la lib passés, huit fluides calculés dans le guide ; contournement retiré, section `pac_haute_temperature_fluide` ajoutée.

## `PV.Electrique` — kVA additionnés sans phase, module au-dessus de sa puissance crête (2026-12-10)

- **Constat 1.** `NoeudElectrique` additionne les puissances apparentes. Atelier 100 kW à cos φ 0,80 et onduleur de 60 kW : 65 kVA au lieu de 85. Juste seulement à cos φ égaux.
- **Constat 2.** `GenerateurPV.depuis_module` sans `s_dispo_kVA` : un module de 220 Wc rend 350 W sans message ; le refus ne vient qu'à U0²/4R = 365 W.
- **Constat 3.** `Onduleur` sans puissance maximale (dit dans la docstring).
- **Traitement dans le guide.** `009-pv-solaire`, section `pv_composants_chaine`.
- **Demande.** `sprint/demande-loop-doc-fr-pv-composants-electriques-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB69, `1443c4e2`, 202612230630) : P et Q additionnés séparément, module plafonné, puissance maximale d'onduleur en option. Pages rejouées.

## `Facture.EnergyBill`, famille TURPE — saisies ignorées sans message, réactif non calculé (2026-12-10)

- **Constat 1.** `kvarh_reactif`, `PMA_kW` et les kWh des postes Sonalgaz (`kWh_pleine`…) sont ignorés sans message en famille TURPE. 70 000 kvarh saisis : écart nul, 634,40 EUR manquants en janvier 2026.
- **Constat 2.** La composante CER n'est pas calculée par `Facture.TURPE` (`euro_an_CER = 0`), alors que `reactive_charge` publie 0.
- **Constat 3.** Puissances souscrites décroissantes acceptées (500 kW en pointe, 450 ensuite), contre la règle Pi+1 ≥ Pi (CRE 2025-78, p. 150).
- **Traitement dans le guide.** `guide_audit_facture`, section `facture_hta_complete`.
- **Demande.** `sprint/demande-loop-doc-fr-facture-turpe-saisies-ignorees-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB71, VB45, `1443c4e2`, 202612230630) : saisies non lues refusées, `kvarh_pointe_HPH` ajouté, puissances décroissantes refusées. Pages rejouées.

## `Facture.HybridHeatDispatch` — facture de gaz modifiée non relue (2026-12-10)

- **Constat 1.** `gas_bill` déjà calculée, puis `gas_price_EUR_kWh` changé : `calculate()` garde l'ancien coût marginal, sans message (40 376 EUR/an au lieu de 1 778 dans l'exemple du guide).
- **Constat 2.** `turpe_variable` donnée sans `domaine_tension` : le contrôle l'accepte, puis la part puissance échoue sur « Aucune grille TURPE None ».
- **Traitement dans le guide.** `appoint_electrique_spot`, section `appoint_prix_gaz`.
- **Demande.** `sprint/demande-loop-doc-fr-dispatch-facture-gaz-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB72, `1443c4e2`, 202612230630) : facture relue à chaque calcul, champs manquants nommés. Pages rejouées.

## `Facture.ATR_Transport_Distribution` — accise d'août 2026 et coefficient de CTA 2021-2022 (2026-12-10)

- **Constat 1.** Accise gaz : 16,39 EUR/MWh livré jusqu'au 31/12/2026 ; 16,66 publié du 01/08/2026 au 31/01/2027. Sans effet sur une facture complète, refusée faute de grille ATRT et ATRD après mars 2026.
- **Constat 2.** Coefficient de CTA : 0,8321 livré en 07/2021 et 07/2022 ; 0,8329 et 0,8413 publiés. Effet négligeable.
- **Contrôlé juste.** Accise 2018 à 07/2026 (10 taux), taux de CTA 2021 à 2025, coefficient 2023 à 2025.
- **Traitement dans le guide.** `contrat_gaz`, section 4.6.
- **Demande.** `sprint/demande-loop-doc-fr-taxes-gaz-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB19 et VB73, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## `HeatTransfer.CompositeWall`, `lame_air='cavite'` — vitrages courants refusés, lame réfléchissante trop isolante (2026-12-10)

- **Constat 1.** À la verticale, les lames de 12 à 30 mm (double vitrage courant) et les murs de plus de 40 épaisseurs de haut sont refusés : aucune corrélation entre Ra·Pr/(0,2+Pr) = 1e3 et Ra = 1e4, ni au-delà de H/L = 40.
- **Constat 2.** Contre ASHRAE Fundamentals 2021 ch. 26 table 3 (essais Robinson 1954) : −2 à +9 % avec des faces courantes jusqu'à 1,5 m de haut, mais jusqu'à +20 % à 40 mm et +34 % à 90 mm (flux descendant) avec une face réfléchissante.
- **Constat 3.** La table par défaut, dite non sourcée, a une source détenue équivalente : cette même table 3.
- **Traitement dans le guide.** `composite_wall_heat_transfer`, section `paroi_lame_air` : écarts dits, saisie de la valeur de table.
- **Demande.** `sprint/demande-loop-doc-fr-lames-air-ashrae-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB76, `1443c4e2`, 202612230630) : option `lame_air='ashrae'` (table 3) ; écart de `'cavite'` documenté. Pages rejouées.

## `Aeraulic.DuctSizing` — branche terminale au plus petit diamètre, débits non vérifiés (2026-12-10)

- **Constat 1.** `terminal=True` rend `serie[0]` quel que soit le débit : 900 m³/h en Ø 63 mm, 80 m/s, 13 134 Pa, sans alerte de vitesse. Le test sur l'exemple 8 passe parce que la série de l'exemple commence à 200 mm.
- **Constat 2.** Débit nul ou négatif accepté ; liste vide : `IndexError`. En regain statique, un `parent` inconnu ou placé après son aval retombe en silence sur le diamètre de départ.
- **Constat 3.** `Balancing.verify_balance` recalcule les débits comme si chaque chemin était indépendant, même avec un tronçon commun dans les pertes.
- **Traitement dans le guide.** `005-aeraulic/dimensionnement_gaines`.
- **Demande.** `sprint/demande-loop-doc-fr-dimensionnement-gaines-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB77, `1443c4e2`, 202612230630) : `D_m` obligatoire pour un raccordement terminal, débits et parents contrôlés. Pages rejouées.

## `Aeraulic.FanPower` — coût d'un ancien réglage, variateur perdu, heures négatives (2026-12-10)

- **Constat 1.** Une entrée modifiée sans `calculate()` : `cout_annuel` garde l'ancienne puissance sans message. 850 → 750 Pa : 5 078 €/an au lieu de 4 480.
- **Constat 2.** `cout_annuel(prix, heures)` après `energy_kWh_variateur(0.80)` refait le calcul à plein débit : 4 480 €/an au lieu de 2 294.
- **Constat 3.** `energy_kWh_variateur(0.8, -100)` rend une énergie négative.
- **Contrôlé juste.** Mérigoux BM 4 500 § 3.4 p. 28-29 : 3,05 kW pour 3 lus, 3,20 kW pour 3,15.
- **Traitement dans le guide.** `005-aeraulic/ventilateur`, section `ventilateur_cout`.
- **Demande.** `sprint/demande-loop-doc-fr-fanpower-cout-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB79, `1443c4e2`, 202612230630) : coût relu sur les réglages courants, variateur conservé, heures contrôlées. Pages rejouées.

## `Facture.SpotPriceFR` — gain d'un équipement flexible sous-estimé, deux saisies non contrôlées (2026-12-10)

- **Constat 1.** `AnnualHourlyPrice` prévoit trop peu d'heures très bon marché. Gain par MW sous 40 EUR/MWh, prix mensuels réels donnés : 54 kEUR pour 87 (2025, année 2024 rejouée), 65 pour 87 (scénario réel), 40 pour 79 (2024, année 2023 rejouée). Sous 20 EUR/MWh : 14 pour 31, 20 pour 31, 5 pour 30.
- **Constat 2.** `weather_year_scenario` accepte un facteur négatif ; seul `out_of_range_share` (100 %) le montre.
- **Constat 3.** `DayAheadPrice` garde ses tableaux par identité d'objet : une série modifiée sur place n'est pas relue (43,45 au lieu de 86,91 EUR/MWh après doublement). `backtest` avec fin avant début : `ValueError: No objects to concatenate`.
- **Contrôlé juste.** Table 7 p. 25 de Koechlin 2025 relue ; 30 jours de 2026 : erreur 17,09 EUR/MWh, naïve 23,26.
- **Traitement dans le guide.** `010-achat-energie/prix_spot_prevision`.
- **Demande.** `sprint/demande-loop-doc-fr-prix-spot-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB78, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## `Building.emetteur.RadiateurEauChaude` — retour plus chaud que le départ accepté (2026-12-10)

- **Constat.** `RadiateurEauChaude(1500 W, 75/65/20, n 1,3, t_depart_C=50, t_retour_C=60).calculer()` rend 939 W sans erreur. Le constructeur refuse déjà un point nominal à départ ≤ retour, pas le point de fonctionnement. Même chose par `puissance_a(t_retour)` avec un retour au-dessus du départ.
- **Contrôlé juste.** Régime 45/35 °C : 445 W, recalculé à la main (ΔT_ln 19,58 K pour 49,83 K, puissance 0,2968).
- **Traitement dans le guide.** `003-batiment/buildingrc`, section des émetteurs, piège nommé.
- **Demande.** `sprint/demande-loop-doc-fr-radiateur-retour-2026-12-10.md`.
- **Statut.** ouvert.

## `HeatTransfer.TransientNetwork.CapaciteThermique` — refusée par `ReseauTransitoire.noeud` (2026-12-10)

- **Constat.** La docstring dit « c'est `ReseauTransitoire` qui l'intègre », mais `ReseauTransitoire(1).noeud(CapaciteThermique(500.0))` lève `TypeError: float() argument must be ... not 'CapaciteThermique'`. Aucun module de `src/` ne l'instancie : la classe n'est utilisée que par son test.
- **Contrôlé juste.** `noeud(CapaciteThermique(500.0).capacite_J_K)` rend l'indice 0 ; capacité négative refusée par les deux.
- **Traitement dans le guide.** Piège nommé dans `001-heat_transfer/reseau_transitoire`.
- **Demande.** `sprint/demande-loop-doc-fr-capacite-thermique-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB83, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## `Separation.KremserCascade.ResultatCascade` — `residu_bilan_matiere` annoncé, absent (2026-12-10)

- **Constat.** La docstring dit « `residu_bilan_matiere` est MESURE, pas suppose (invariant n.3) » ; `hasattr(res, "residu_bilan_matiere")` rend `False` sur l'exemple 5.3 de Seader.
- **Contrôlé juste.** Bilan global refait à la main : entrée 965,0000 = sortie V1 + LN 965,0000 lbmol/h.
- **Traitement dans le guide.** Piège exécuté dans `002-thermodynamic_cycles/separation`.
- **Demande.** `sprint/demande-loop-doc-fr-kremser-residu-bilan-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB84, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## `energysystemmodels.domain.BoundaryCondition` — relue et contrôlée, jamais appliquée (2026-12-10)

- **Constat.** Scène « Pompe et vanne d'équilibrage » : `parse_model` rend deux `BoundaryCondition` (pression 1,01325 et 3,6 bar). Toutes passées à `value = 99.0` : `service.solve` rend des `component_results` identiques. Seul `SystemModel.validate` les lit (cible inconnue → `invalid_model`) ; `adapters/nodal_network.py` ne les consulte pas.
- **Risque.** Un modèle écrit à la main avec des conditions aux limites est calculé sans elles, sans avertissement.
- **Traitement dans le guide.** Piège exécuté dans `noyau_calcul`.
- **Demande.** `sprint/demande-loop-doc-fr-boundary-conditions-2026-12-10.md`.
- **Statut.** ✅ CORRIGÉ (VB85, `1181eeb2`, 202612231030). Pages rejouées à l'it. 291.

## `Hydraulic.CurvedBend` (et tout `TwoPortPressureMixin._propagate_pressure`) — sortie écrêtée à 1 bar en silence (2026-12-11)

- **Constat.** Eau 20 °C, 1,02 bar, 40 m³/h, coude d_hyd 0,05 m, R_0 0,05 m, 90° : `delta_P` = 3 830 Pa publié, mais `Outlet.P` = 100 000 Pa alors que `Inlet.P - delta_P` = 98 170 Pa. `_propagate_pressure` applique `max(MIN_VALID_PRESSURE_PA, pin - dp)` (1e5 Pa) sans exception ni drapeau.
- **Risque.** Ligne d'aspiration, circuit en dépression : loi des mailles rompue de 1 830 Pa sans avertissement (invariant n° 2 : « ne jamais retomber silencieusement sur une approximation »). Même plancher dans le sens amont (`max(floor, pout + dp)`).
- **Contrôlé juste.** `GeneralValve` (même mixin, n'appelle pas `_propagate_pressure`) rend 20 088 Pa en sortie pour 1,2 bar − 0,999 bar : pas d'écrêtage.
- **Traitement dans le guide.** Piège exécuté dans `004-hydraulic/propagation_pression`.
- **Statut.** ouvert.

## `Hydraulic.StraightPipe` — pression de sortie imposée réécrite (2026-12-11)

- **Constat.** Eau 20 °C, 4 bar, 20 m³/h, d_hyd 0,08 m, L 200 m : après `calculate()`, `Outlet.P = 2.0e5` rend `Outlet.P` = 200 000,772 Pa, `Inlet.P` = 232 409,748 Pa. L'entrée est remontée (écriture **non silencieuse**), ce qui déclenche `on_inlet_pressure_change` en « mode vérification » : `Outlet.P = None` puis recalcul direct à la masse volumique de la nouvelle entrée.
- **Risque.** Écart négligeable en eau (0,77 Pa), mais la sortie n'est plus une condition imposée (`_pp_outlet_value` = valeur calculée) : un recalcul suivant repart dans le sens direct. Sur un gaz, l'écart croît avec la variation de masse volumique.
- **Attendu.** Écriture silencieuse de l'entrée remontée, comme `TwoPortPressureMixin._set_p_silent`.
- **Traitement dans le guide.** Piège nommé dans `004-hydraulic/propagation_pression`.
- **Statut.** ouvert.

## `ThermodynamicCycles.SprayDryer.Object` — air de sortie sursaturé : erreur CoolProp brute (2026-12-11)

- **Constat.** Lait de l'exemple (121,1 g/s, 39,42 → 94,2 %, air à 160 °C, w_in 0,008) : sous 1,443 kg/s d'air sec, `calculate()` lève `ValueError: The output for key (7) with value (3.91576) is outside the range of validity` (1,2 kg/s). La ligne fautive est `RH_out_pct = HAPropsSI('R', …)` ; `T_air_out_degC` a déjà été écrit avec l'état sursaturé, `w_out` aussi.
- **Risque.** Message illisible pour l'ingénieur (« key (7) » = humidité relative, 392 %) ; objet laissé à moitié calculé. Invariant n° 2 : un cas hors domaine doit lever une exception nommée qui dit quoi changer.
- **Attendu.** Contrôle de `w_out` contre la saturation à la température de sortie avant `HAPropsSI('R')`, exception nommée (débit d'air minimal à fournir), sorties non écrites.
- **Traitement dans le guide.** Piège exécuté et figure dans `002-thermodynamic_cycles/dessalement_evaporation`.
- **Statut.** ouvert.

## `Hydraulic.network` — deux exemples de docstring qui ne s'exécutent pas (2026-12-11)

- **Constat.** (1) `AshraeFittingElement('EdgedBend', d=0.315, code='CD3-1', count=2)`, exemple de la docstring, lève `ValueError: parametre inconnu pour EdgedBend : 'code'` ; les paramètres acceptés sont `model='ashrae', ashrae_code='CD3-1'`. (2) `AshraeTeeElement('branch', 'ED5-1', d_common=0.30, d_branch=0.20, common='C', branch='B')` se construit mais lève au premier `dp()` : « ED5-1 est tabulé en As_over_Ac : renseigner `area_ratio_straight` ».
- **Risque.** L'ingénieur qui copie l'exemple de l'aide en ligne tombe sur une erreur dès le premier essai.
- **Attendu.** Exemples de docstring corrigés (`model='ashrae', ashrae_code=…` ; `area_ratio_straight=…` pour ED5-1), idéalement exécutés par un doctest.
- **Traitement dans le guide.** Figure `004_elements_reseau_perte_debit.svg` de `004-hydraulic/resolution_circuit` construite avec les paramètres corrects (`area_ratio_straight=1.0`).
- **Statut.** ouvert.

## `OpenWeatherMap.get_weather` — clé d'API envoyée en http non chiffré (2026-12-12)

- **Page concernée** : `docs/source/008-meteo/openweathermap.rst`.
- **Constat** : `get_weather()` construit `http://api.openweathermap.org/data/2.5/weather?lat=…&lon=…&appid=<clé>` (lignes 68 et 73) ; la clé part en clair dans l'adresse.
- **Proposition** : passer l'adresse en `https://`, après vérification que l'API y répond.
- **Statut** : ouvert. Signalé dans les pièges de la page.

## `FluidPort.set_humid_gas_mixture` — point de rosée 0,0 °C pour un gaz sec ou très peu humide (2026-12-12)

- **Page concernée** : `docs/source/ports_connexions.rst`.
- **Constat** : `FluidPort.py` l. 829-838 : si la pression partielle de vapeur est ≤ 610,78 Pa, ou s'il n'y a pas de H2O, `T_condensation = 0.0`. Exécuté : air sec (N2 79, O2 21) → 0,0 ; 0,4 % de vapeur sous 1 atm → 0,0, alors que CoolProp donne −5,52 °C.
- **Risque** : 0,0 °C se lit comme un point de rosée mesuré ; un gaz sec n'en a pas, et un gaz froid peu humide condense (ou givre) sous 0 °C.
- **Attendu** : `None` pour un gaz sans vapeur (comme le statut « non mesuré » de la bibliothèque) ; sous 611 Pa, le point de rosée réel (ou de givre), ou un refus explicite.
- **Statut** : ouvert. Signalé dans la page (figure et texte).

## `PyqtSimulator` — raccords « top » et « bottom » superposés au bord gauche (2026-12-23)

- **Page concernée** : `002-thermodynamic_cycles/chaudiere_recuperation` et sa scène (nœuds 791 et 792).
- **Constat** : `waste_heat_and_drives.py` déclare `("bottom", 50, 0, 0)` et `("top", 50, 0, 0)`, mais `_socket_spec_to_xy` ne connaît que `left`, `right` et `center`. Mesuré à l'ouverture de la scène : gaz (entrée 0), eau (entrée 1) et vapeur (sortie 1) tous trois en (0 ; 36) ; purge en (0 ; 58) au lieu du bas du symbole.
- **Risque** : dans l'IHM, on ne peut pas voir ni choisir quel raccord on relie ; eau et gaz peuvent être inversés. Le calcul de la scène livrée est juste (liaisons enregistrées par numéro).
- **Attendu** : côtés `top` et `bottom` pris en charge, ou positions des deux nœuds écrites avec `left`/`right`/`center` ; un côté inconnu devrait lever une erreur.
- **Traitement dans le guide** : signalé dans « Dans PyqtSimulator ».
- **Statut** : ouvert.

## `PyqtSimulator` — repère « dimensionnement » des symboles teinté en carré noir (2026-12-23)

- **Page concernée** : scène de la chaudière de récupération.
- **Constat** : la teinte d'état (`CompositionMode_SourceIn` dans `calc_node_base.py`) colore aussi les fonds blancs. Le cartouche de `iso_chaudiere_recuperation_dim.svg` (`fill="#ffffff"`) devient un rectangle noir dans la scène.
- **Risque** : repère illisible. 30 icônes de la palette contiennent un fond `#ffffff` ; les autres n'ont pas été vérifiées une à une.
- **Attendu** : fonds en `fill="none"`, ou teinte limitée aux traits.
- **Statut** : ouvert.

## `MechanicalDrive.JournalBearing` — palier très peu chargé : erreur d'huile au lieu du refus prévu (2026-12-23)

- **Page concernée** : `002-thermodynamic_cycles/reducteur_paliers`.
- **Constat** : géométrie de l'exemple 8.4 de Khonsari et Booser, `Oil_ISO_VG32`, sans `mu_inlet` ni `beta`. À 200 et 100 N : « palier trop peu chargé ». À 50 N : `OilPropertyError : Oil_ISO_VG32 : 151.80 degC hors du domaine [-10 ; 150] degC`. Avec `mu_inlet` et `beta`, le refus à 50 N est le bon.
- **Risque** : le message accuse l'huile, alors que la charge est en cause.
- **Attendu** : recherche de température bornée au domaine de l'huile, puis refus « palier trop peu chargé ».
- **Traitement dans le guide** : piège nommé.
- **Statut** : ouvert.

## Scène « Reseau enterre - aller et retour, caniveau » — titres de sorties tronqués (2026-12-23)

- **Constat** : les sorties s'appellent « Aller, arrivée (de) » et « Aller, arrivée (d'eau) » ; le générateur `generate_conduites_enterrees_scenes.py` prend un mot du titre du réseau (« Réseau **de** chaleur », « Réseau **d'eau** glacée »).
- **Attendu** : « (chaleur) » et « (eau glacée) ».
- **Statut** : ouvert, sans effet sur le calcul.

## `ThermodynamicCycles.StirredTankReactor` — échec de résolution à 440 K (2026-12-23)

- **Page concernée** : `002-thermodynamic_cycles/reacteurs_cinetiques`.
- **Constat** : exemple de l'éthylbenzène (Al-Malah 2017, ch. 15), `T = 440` au lieu de 400 K : `RuntimeError : CSTR : debit de sortie negatif (-9.53e-02)`. À 400 et 420 K, convergé.
- **Cause probable** : `scipy.optimize.root` part d'avancements nuls et passe par des débits négatifs quand la réaction est rapide.
- **Attendu** : continuation en volume ou en température, ou avancements bornés par les débits d'entrée.
- **Traitement dans le guide** : piège nommé.
- **Statut** : ouvert. Aucun résultat faux n'est rendu.

## `Distillation.ActivityColumn` — convergence lente quand un constituant disparaît (2026-12-23)

- **Page concernée** : `002-thermodynamic_cycles/colonne_nrtl`.
- **Constat** : isopropanol-eau, 20 étages, alimentation 10 mol/s à 30 % à l'étage 12, reflux 20 mol/s, distillat 4 mol/s : `not_converged` (résidu 3e-3) après 27 s ; 3 mol/s converge en 10 s. À 6-12 étages, moins de 1 s. Le résultat de la colonne C2 de Luyben dépend du dernier chiffre de la pression du rebouilleur (déjà noté dans la classe).
- **Attendu** : jacobien analytique et inconnues logarithmiques dès le départ.
- **Traitement dans le guide** : piège nommé, exemples à 6-12 étages.
- **Statut** : ouvert. Le statut rendu est juste.
