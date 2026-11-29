# Diagnostic : que produit le calcul des creneaux (aucune tache enregistree).
$ErrorActionPreference = 'Stop'
. 'A:\OneDrive\_Github_\EnergySystemModels\tools\creneaux-utc.ps1'

'--- fenetres creuses (heures UTC) :'
foreach ($f in (Get-FenetresUtc)) { '   {0}h -> {1}h UTC' -f $f[0], $f[1] }

'--- declencheurs produits :'
$xml = New-DeclencheursUtc -Jours 1, 2, 3, 4, 5
if (-not $xml) { '   AUCUN BLOC' }
foreach ($ligne in ($xml -split "`n")) {
    if ($ligne -match 'StartBoundary|Duration|Interval>|DaysOfWeek') { '   ' + $ligne.Trim() }
}
