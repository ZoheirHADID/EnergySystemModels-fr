$ErrorActionPreference = 'Stop'
$noms = @('a', 'b', 'c', 'd', 'e', 'f', 'g')
$Jours = [int[]]@(1, 2, 3, 4, 5)

$b = @()
foreach ($j in $Jours) {
    $index = ([int]$j) - 1
    "   j=$j index=$index nom=$($noms[$index])"
    $b += $noms[$index]
}
'resultat : ' + ($b -join ' ')


