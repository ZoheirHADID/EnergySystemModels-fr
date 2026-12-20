$ErrorActionPreference = 'Stop'
$t = @('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')

'--- avec [Console]::Out :'
foreach ($j in 0, 1, 2, 3, 4, 5, 6) { [Console]::Out.WriteLine('   ' + $j + ' -> ' + $t[$j]) }

'--- avec Write-Output et separateur :'
foreach ($j in 0, 1, 2, 3, 4, 5, 6) { Write-Output ('   ' + $j + ' -> ' + $t[$j]) }

'--- index 5 seul, deux fois :'
[Console]::Out.WriteLine('   ' + $t[5])
[Console]::Out.WriteLine('   ' + $t[5])





