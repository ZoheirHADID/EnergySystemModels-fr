$ErrorActionPreference = 'Stop'
. 'A:\OneDrive\_Github_\EnergySystemModels\tools\creneaux-utc.ps1'

'jours=1..5 :'
(New-DeclencheursUtc -Jours 1, 2, 3, 4, 5) -split "`n" | Select-String 'DaysOfWeek' | ForEach-Object { '   ' + $_.Line.Trim() }

'--- contenu des balises :'
$noms = @('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')
$Jours = [int[]]@(1, 2, 3, 4, 5)
$balises = @()
foreach ($j in $Jours) { $balises += '<' + $noms[(([int]$j) - 1)] + '>' }
'   ' + ($balises -join '')
'   count=' + $balises.Count + ' dernier=' + $balises[-1]


