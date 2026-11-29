$ErrorActionPreference = 'Continue'
. 'A:\OneDrive\_Github_\EnergySystemModels\tools\creneaux-utc.ps1'

$b = New-DeclencheursUtc -Jours 1, 2, 3, 4, 5
'lignes : ' + ($b -split "`n").Count
$i = 0
foreach ($l in ($b -split "`n")) { $i++; '{0,2}: {1}' -f $i, $l }
'--- ordre attendu : DaysOfWeek AVANT WeeksInterval dans ScheduleByWeek'




